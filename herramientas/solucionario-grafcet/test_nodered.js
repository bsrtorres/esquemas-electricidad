// Comprueba los flujos de Node-RED generados por nodered.py: ejecuta el código del
// nodo de función de cada ejercicio contra un modelo físico sencillo de la máquina,
// con una lectura del LOGO! cada 200 ms, y compara la secuencia de etapas.
// Uso: node test_nodered.js
const fs = require('fs'), path = require('path');
const DIR = path.join(__dirname, '..', '..', 'grafcet', 'nodered');
const CICLO = 200;   // ms entre lecturas

function carga(n) {
  const f = fs.readdirSync(DIR).find(x => x.startsWith(`ejercicio${n}-`));
  const nodes = JSON.parse(fs.readFileSync(path.join(DIR, f), 'utf8'));
  return nodes.find(x => x.type === 'function').func;
}

function corre(n, planta, ciclos) {
  const code = carga(n), store = {};
  let t = 1e6;
  const context = { get: k => store[k], set: (k, v) => { store[k] = v; } };
  const node = { status: () => {} };
  const fn = new Function('msg', 'context', 'node', 'Date', code);
  const Q = {}, runs = [];
  for (let k = 0; k < ciclos; k++) {
    const I = planta.entradas(k);
    const msg = { payload: {} };
    for (let i = 1; i <= 16; i++) msg.payload['I' + i] = !!I['I' + i];
    const r = fn(msg, context, node, { now: () => t });
    if (r) r.forEach(m => { if (m && m.topic && m.topic[0] === 'Q') Q[m.topic] = m.payload; });
    const e = store.etapas;
    if (e === 'ninguna') throw new Error(`Ej ${n}: ninguna etapa activa en la lectura ${k}`);
    if (runs.length && runs[runs.length - 1][0] === e) runs[runs.length - 1][1]++; else runs.push([e, 1]);
    planta.paso(Q, k);
    t += CICLO;
  }
  const hist = [];
  for (const [e, c] of runs) if (c > 1 && hist[hist.length - 1] !== e) hist.push(e);
  return { hist, runs };
}

class Cil {   // cilindro o recorrido: posición 0..max
  constructor(max = 10, p = 0) { this.p = p; this.max = max; }
  mueve(sale, entra) {
    if (sale && !entra) this.p = Math.min(this.max, this.p + 1);
    if (entra && !sale) this.p = Math.max(0, this.p - 1);
  }
}
const pulso = (k, ...ks) => ks.some(a => k >= a && k < a + 3);

const PLANTAS = {
  1: { ciclos: 260, esperado: 'X0 X1 X2 X4 X6 X7 X0 X1 X3 X5 X6 X7 X0', f: () => new class {
    constructor() { this.carro = new Cil(); this.d1 = new Cil(); this.e1 = new Cil(); this.d2 = new Cil(); this.e2 = new Cil();
      this.piezas = ['metal', 'plast']; this.enCinta = 0; }
    paso(Q) {
      this.carro.mueve(Q.Q6, Q.Q7);
      this.d1.mueve(Q.Q2, !Q.Q2 && !Q.Q3); this.e1.mueve(Q.Q3, !Q.Q3);
      this.d2.mueve(Q.Q4, !Q.Q4 && !Q.Q5); this.e2.mueve(Q.Q5, !Q.Q5);
      this.enCinta = Q.Q1 ? this.enCinta + 1 : 0;
      if (Q.Q6 && this.carro.p === 1) this.piezas.shift();
    }
    entradas(k) {
      const pz = this.enCinta >= 4 ? this.piezas[0] : null;
      return { I1: pulso(k, 5, 130), I2: this.carro.p === 0, I3: pz === 'metal', I4: pz === 'plast',
        I5: this.d1.p === 10, I6: this.e1.p === 10, I7: this.d2.p === 10, I8: this.e2.p === 10, I9: false, I10: this.carro.p === 10 };
    }
  } },
  2: { ciclos: 500, esperado: 'X0 X1 X2 X3 X4 X5 X8 X0 X1 X2 X6 X7 X8 X0', f: () => new class {
    constructor() { this.L = 0; this.calor = 0; this.env = 0; }
    paso(Q) {
      if (Q.Q1 || Q.Q2) this.L++;
      if (Q.Q8) this.L = Math.max(0, this.L - 1);
      this.calor = Q.Q4 ? this.calor + 1 : 0;
      this.env = Q.Q5 ? this.env + 1 : 0;
    }
    entradas(k) {
      return { I1: pulso(k, 5, 250), I2: this.L === 0, I3: this.L >= 10, I4: k >= 200, I5: this.L >= 20,
        I6: this.calor >= 5, I7: this.env >= 5, I9: false };
    }
  } },
  3: { ciclos: 400, esperado: 'X0 X1 X2 X3 X7 X8 X0 X1 X2 X4 X5 X6 X7 X8 X0', f: () => new class {
    constructor() { this.m = new Cil(); this.h = new Cil(30); }
    paso(Q) {
      this.m.mueve(Q.Q1, Q.Q6);
      this.h.mueve(Q.Q2 || Q.Q3, Q.Q4 || Q.Q5);
    }
    entradas(k) {
      return { I1: pulso(k, 5, 150), I2: true, I3: this.m.p === 0, I4: k >= 120, I5: this.m.p === 10,
        I6: this.h.p === 0, I7: this.h.p === 10, I8: this.h.p === 20, I9: this.h.p === 30, I10: false };
    }
  } },
  4: { ciclos: 500, esperado: 'X0 X1 X2 X3 X6 X7 X8 X0 X1 X4 X5 X6 X7 X8 X0', f: () => new class {
    constructor() { this.cab = new Cil(20); this.pc = new Cil(); this.pa1 = new Cil(); this.pa2 = new Cil(); }
    paso(Q) {
      this.cab.mueve(Q.Q2, Q.Q6);
      const reposo = this.cab.p === 0 && !Object.values(Q).some(Boolean);
      this.pc.mueve(Q.Q1, Q.Q3 || Q.Q4 || reposo);   // en planta baja y parada, la puerta se abre
      this.pa1.mueve(Q.Q3, !Q.Q3); this.pa2.mueve(Q.Q4, !Q.Q4);
    }
    entradas(k) {
      return { I1: pulso(k, 5), I2: pulso(k, 200), I3: this.cab.p === 0, I4: this.cab.p === 10, I5: this.cab.p === 20,
        I6: this.pc.p === 10, I7: this.pa1.p === 10, I8: this.pa2.p === 10, I10: false };
    }
  } },
  5: { ciclos: 300, esperado: 'X0 X1 X2 X3 X2 X3 X5 X6 X7 X0', f: () => new class {
    constructor() { this.pte = new Cil(); this.coche = true; this.barrera = 0; }
    paso(Q) {
      this.pte.mueve(Q.Q3, Q.Q4);
      this.barrera = Q.Q7 ? this.barrera + 1 : 0;
      if (this.barrera >= 5) this.coche = false;
    }
    entradas(k) {
      return { I1: pulso(k, 5), I2: this.coche, I3: this.pte.p === 0, I4: this.pte.p === 10, I6: false };
    }
  } },
  6: { ciclos: 100, esperado: 'X0 X1 X2 X0 X1 X2 X0', f: () => new class {
    constructor() { this.c = new Cil(); }
    paso(Q) { this.c.mueve(Q.Q1, Q.Q2); }
    entradas(k) { return { I1: pulso(k, 5, 60), I2: this.c.p === 0, I3: this.c.p === 10, I4: false }; }
  } },
  7: { ciclos: 120, esperado: 'X0 X1 X2 X3 X0', f: () => new class {
    constructor() { this.d = new Cil(); }
    paso(Q) { this.d.mueve(Q.Q1, Q.Q2); }
    entradas(k) { return { I1: pulso(k, 5), I2: this.d.p === 0, I3: this.d.p === 10, I4: false }; }
  } },
  8: { ciclos: 100, esperado: 'X0 X1 X0 X2 X0', f: () => new class {
    constructor() { this.x = 0; this.alta = true; this.cajas = [false]; }
    paso(Q) {
      if (Q.Q1) this.x = Math.min(10, this.x + 1);
      if (Q.Q2) this.x = Math.max(-10, this.x - 1);
      if (!Q.Q1 && !Q.Q2 && Math.abs(this.x) === 10 && this.cajas.length) { this.x = 0; this.alta = this.cajas.shift(); }
    }
    entradas(k) { return { I1: pulso(k, 5, 40), I2: this.alta, I3: this.x === 10, I4: this.x === -10, I5: false }; }
  } },
  9: { ciclos: 100, esperado: 'X0 X1 + X2 X3 X0', f: () => new class {
    constructor() { this.a = new Cil(); this.b = new Cil(); this.vb = 0; }
    paso(Q) { this.a.mueve(Q.Q1, Q.Q3); if (++this.vb % 2 === 0) this.b.mueve(Q.Q2, Q.Q4); }
    entradas(k) { return { I1: pulso(k, 5), I2: this.a.p === 0, I3: this.a.p === 10, I4: this.b.p === 0, I5: this.b.p === 10, I6: false }; }
  } },
  10: { ciclos: 150, esperado: 'X0 X1 X2 X1 X2 X1 X2 X0', f: () => new class {
    constructor() { this.c = new Cil(); }
    paso(Q) { this.c.mueve(Q.Q1, Q.Q2); }
    entradas(k) { return { I1: pulso(k, 5), I2: this.c.p === 0, I3: this.c.p === 10, I4: false }; }
  } },
  11: { ciclos: 120, esperado: 'X0 X1 X2 X3 X0', f: () => new class {
    paso() {}
    entradas(k) { return { I1: pulso(k, 5), I2: false }; }
  } },
  12: { ciclos: 120, esperado: 'X0 X1 X2 X3 X4 X0', f: () => new class {
    constructor() { this.pal = 0; this.mesa = new Cil(); this.e = new Cil(); }
    paso(Q) {
      if (Q.Q1) this.pal = Math.min(5, this.pal + 1);
      this.mesa.mueve(Q.Q2, Q.Q5); this.e.mueve(Q.Q3, Q.Q4);
      if (Q.Q3 && this.e.p === 10) this.pal = 99;
    }
    entradas(k) { return { I1: pulso(k, 5), I2: this.pal === 0, I3: this.pal === 5, I4: this.mesa.p === 0, I5: this.mesa.p === 10,
      I6: this.e.p === 0, I7: this.e.p === 10, I8: false }; }
  } },
};

// Reset a mitad de ciclo: con el Reset pulsado una sola lectura, todo vuelve a X0
function pruebaReset(n) {
  const code = carga(n), store = {}; let t = 1e6;
  const context = { get: k => store[k], set: (k, v) => { store[k] = v; } };
  const fn = new Function('msg', 'context', 'node', 'Date', code);
  const reset = { 1: 'I9', 2: 'I9', 3: 'I10', 4: 'I10', 5: 'I6', 6: 'I4', 7: 'I4', 8: 'I5', 9: 'I6', 10: 'I4', 11: 'I2', 12: 'I8' }[n];
  const lee = I => { const p = {}; for (let i = 1; i <= 16; i++) p['I' + i] = !!I['I' + i]; fn({ payload: p }, context, { status() {} }, { now: () => t }); t += CICLO; };
  lee({}); lee({});
  // fuerza una etapa intermedia y luego Reset de una sola lectura
  store.st.V.X0 = false; store.st.V.X1 = true;
  lee({ [reset]: true }); lee({});
  return store.etapas === 'X0';
}

let fallos = 0;
for (const n of Object.keys(PLANTAS).map(Number)) {
  const P = PLANTAS[n];
  let txt;
  try {
    const { hist } = corre(n, P.f(), P.ciclos);
    const seq = hist.join(' ').replace(/ \+ /g, '+').split(' ').join(' → ');
    const ok = hist.join(' ') === P.esperado;
    const okR = pruebaReset(n);
    fallos += !ok + !okR;
    txt = `${ok ? 'OK   ' : 'FALLO'} reset ${okR ? 'OK' : 'FALLO'}  ${seq}` + (ok ? '' : `\n          esperado: ${P.esperado}`);
  } catch (e) { fallos++; txt = 'FALLO ' + e.message; }
  console.log(`Ej ${String(n).padStart(2)}: ${txt}`);
}
process.exit(fallos ? 1 : 0);
