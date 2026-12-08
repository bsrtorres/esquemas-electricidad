# Comprueba las ecuaciones RS del solucionario con un simulador sencillo de LOGO!:
# bloques RS con prioridad al Reset, evaluados uno tras otro en cada ciclo (en orden
# directo y en orden inverso), M8 solo en el primer ciclo, temporizadores con retardo
# a la conexión y contadores por flanco. Cada máquina tiene un modelo físico mínimo.
import re, sys
from datos import EJERCICIOS

def compila(expr):
    e = expr.replace("·", " and ").replace("+", " or ")
    e = re.sub(r"/\s*([A-Za-z_]\w*)", r"(not \1)", e)
    e = re.sub(r"\b([A-Za-z_]\w*)\b", lambda m: m.group(1) if m.group(1) in ("and", "or", "not") else f"V['{m.group(1)}']", e)
    return compile(e, expr, "eval")

class PLC:
    def __init__(self, ex, orden=1, timers=None, counter=None, extra=None):
        self.rs = [(x, compila(s), compila(r)) for x, s, r, _ in ex["rs"]][::orden]
        self.extra = [(n, compila(s), compila(r)) for n, s, r in (extra or [])]
        self.V = {x: False for x, *_ in ex["rs"]}
        for n, *_ in self.extra: self.V[n] = False
        self.timers = timers or {}      # nombre -> (etapa trigger, ciclos)
        self.cnt = {k: 0 for k in self.timers}
        self.counter = counter          # (nombre, entrada cnt, reset expr, ON)
        self.cval = 0; self.cprev = False
        self.first = True
    def ciclo(self, I):
        V = self.V; V.update(I); V["M8"] = self.first; self.first = False
        for t, (trg, n) in self.timers.items():
            self.cnt[t] = self.cnt[t] + 1 if V[trg] else 0
            V[t] = self.cnt[t] >= n
        for n, s, r in self.extra + self.rs:
            S, R = eval(s, {}, {"V": V}), eval(r, {}, {"V": V})
            V[n] = False if R else (True if S else V[n])
        if self.counter:
            name, inp, rexp, on = self.counter
            if eval(compila(rexp), {}, {"V": V}): self.cval = 0
            elif V[inp] and not self.cprev: self.cval += 1
            self.cprev = V[inp]; V[name] = self.cval >= on
        return {x for x in V if re.fullmatch(r"X\d+", x) and V[x]}

def corre(ex, planta, ciclos, orden, **kw):
    # Devuelve la secuencia de situaciones estables (las que duran más de un ciclo).
    # Un solapamiento de un ciclo entre la etapa que entra y la que sale es normal.
    plc = PLC(ex, orden, **kw); runs = []; I = planta.entradas(set(), 0)
    for k in range(ciclos):
        act = plc.ciclo(I)
        assert len(act) >= 1, f"Ej {ex['n']}: ninguna etapa activa en ciclo {k}"
        key = tuple(sorted(act, key=lambda x: int(x[1:])))
        if runs and runs[-1][0] == key: runs[-1][1] += 1
        else: runs.append([key, 1])
        planta.paso(act); I = planta.entradas(act, k)
    hist = []
    for key, n in runs:
        if n > 1 and (not hist or hist[-1] != key): hist.append(key)
    return hist

# ---------- modelos físicos ----------
class Cil:  # cilindro: posición 0..10
    def __init__(s): s.p = 0
    def mueve(s, sale, entra):
        if sale and not entra: s.p = min(10, s.p + 1)
        if entra and not sale: s.p = max(0, s.p - 1)

class P4:  # cabina 0..20 (P0, P1, P2), puerta de cabina y puertas de planta
    def __init__(s): s.cab = Cil(); s.cab.p = 0; s.pc = Cil(); s.pa1 = Cil(); s.pa2 = Cil(); s.k = 0
    def paso(s, a):
        sube = "X2" in a or "X4" in a; baja = "X8" in a
        if sube: s.cab.p = min(20, s.cab.p + 1)
        if baja: s.cab.p = max(0, s.cab.p - 1)
        reposo = a == {"X0"} and s.cab.p == 0
        s.pc.mueve("X1" in a or "X7" in a, "X3" in a or "X5" in a or reposo)
        s.pa1.mueve("X3" in a, "X3" not in a); s.pa2.mueve("X5" in a, "X5" not in a)
    def entradas(s, a, k): return {"I1": k in range(5, 8), "I2": k in range(200, 203), "I3": s.cab.p == 0, "I4": s.cab.p == 10,
        "I5": s.cab.p == 20, "I6": s.pc.p == 10, "I7": s.pa1.p == 10, "I8": s.pa2.p == 10, "I10": False}

class P6:
    def __init__(s): s.c = Cil()
    def paso(s, a): s.c.mueve("X1" in a, "X2" in a)
    def entradas(s, a, k): return {"I1": k in range(5, 8) or k in range(60, 63), "I2": s.c.p == 0, "I3": s.c.p == 10, "I4": False}

class P7:
    def __init__(s): s.d = Cil()
    def paso(s, a): s.d.mueve("X1" in a, "X3" in a)
    def entradas(s, a, k): return {"I1": k in range(5, 8), "I2": s.d.p == 0, "I3": s.d.p == 10, "I4": False}

class P8:  # caja en la cinta: posición -10..10; cajas: alta, baja
    def __init__(s): s.x = 0; s.cajas = [False]; s.alta = True
    def paso(s, a):
        if "X1" in a: s.x = min(10, s.x + 1)
        if "X2" in a: s.x = max(-10, s.x - 1)
        if "X0" in a and abs(s.x) == 10 and s.cajas: s.x = 0; s.alta = s.cajas.pop(0)
    def entradas(s, a, k): return {"I1": k in range(5, 8) or k in range(40, 43), "I2": s.alta, "I3": s.x == 10, "I4": s.x == -10, "I5": False}

class P9:
    def __init__(s): s.a = Cil(); s.b = Cil(); s.vb = 0
    def paso(s, a):
        s.a.mueve("X1" in a, "X3" in a)
        s.vb += 1  # B va a mitad de velocidad
        if s.vb % 2 == 0: s.b.mueve("X2" in a, "X3" in a)
    def entradas(s, a, k): return {"I1": k in range(5, 8), "I2": s.a.p == 0, "I3": s.a.p == 10, "I4": s.b.p == 0, "I5": s.b.p == 10, "I6": False}

class P10:
    def __init__(s): s.c = Cil(); s.golpes = 0
    def paso(s, a):
        prev = s.c.p; s.c.mueve("X1" in a, "X2" in a)
        if prev == 9 and s.c.p == 10: s.golpes += 1
    def entradas(s, a, k): return {"I1": k in range(5, 8), "I2": s.c.p == 0, "I3": s.c.p == 10, "I4": False}

class P11:
    def paso(s, a): pass
    def entradas(s, a, k): return {"I1": k in range(5, 8), "I2": False}

class P12:
    def __init__(s): s.pal = 0; s.mesa = Cil(); s.e = Cil()
    def paso(s, a):
        if "X1" in a: s.pal = min(5, s.pal + 1)
        s.mesa.mueve("X2" in a, "X4" in a); s.e.mueve("X3" in a, "X4" in a)
        if "X3" in a and s.e.p == 10: s.pal = 99
    def entradas(s, a, k): return {"I1": k in range(5, 8), "I2": s.pal == 0, "I3": s.pal == 5, "I4": s.mesa.p == 0, "I5": s.mesa.p == 10, "I6": s.e.p == 0, "I7": s.e.p == 10, "I8": False}

if __name__ == "__main__":
    EX = {e["n"]: e for e in EJERCICIOS}
    fallos = 0
    def comprueba(n, planta_f, ciclos, esperado, **kw):
        global fallos
        for orden in (1, -1):
            h = corre(EX[n], planta_f(), ciclos, orden, **kw)
            seq = [" ".join(k) for k in h]
            ok = seq == esperado
            fallos += not ok
            print(f"Ej {n:2} orden {'directo' if orden == 1 else 'inverso'}: {'OK' if ok else 'FALLO'}  {' → '.join(seq)}")
    
    comprueba(4, P4, 400, ["X0", "X1", "X2", "X3", "X6", "X7", "X8", "X0", "X1", "X4", "X5", "X6", "X7", "X8", "X0"],
              timers={"T1": ("X6", 20)}, extra=EX[4]["aux"])
    comprueba(6, P6, 100, ["X0", "X1", "X2", "X0", "X1", "X2", "X0"])
    comprueba(7, P7, 80, ["X0", "X1", "X2", "X3", "X0"], timers={"T1": ("X2", 5)})
    comprueba(8, P8, 80, ["X0", "X1", "X0", "X2", "X0"])
    comprueba(9, P9, 80, ["X0", "X1 X2", "X3", "X0"])
    comprueba(10, P10, 120, ["X0", "X1", "X2", "X1", "X2", "X1", "X2", "X0"], counter=("C1", "X2", "X0 + I4", 3))
    comprueba(11, P11, 60, ["X0", "X1", "X2", "X3", "X0"], timers={"T1": ("X1", 3), "T2": ("X2", 10), "T3": ("X3", 4)})
    comprueba(12, P12, 100, ["X0", "X1", "X2", "X3", "X4", "X0"])
    sys.exit(1 if fallos else 0)
