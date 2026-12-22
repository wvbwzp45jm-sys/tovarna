// Soupis kreslení (Vojta 22. 12.): které čáry kreslí hráč, start kousku, jeden tah. Jen čte. node soupis.mjs > soupis.json
import { readFileSync, readdirSync } from "node:fs";
import { homedir } from "node:os";
const M = homedir() + "/kod/mirasky/", N = M + "dist/native/";
const J = await import(M + "hra/jadro.js"), O = await import(M + "hra/oblohy.js"), S = await import(M + "hra/scena.js"), D = await import(M + "hra/drobne.js"), P = { l: 32, r: 288, t: 104, b: 380 };
const js = (f) => JSON.parse(readFileSync(f, "utf8"));
J.nastavParametry(js(N + "parametry.json"));
const { rozbal } = await import(M + "hra/data.js"), bin = (f) => new Uint8Array(readFileSync(N + f));
const zaklad = rozbal(js(N + "data.json"), { hvezdy: bin("hvezdy.bin"), mlecna: bin("mlecna.bin") }), index = js(N + "oblohy/index.json");
const s0 = 256 / 1000, TOL = J.PARAM.tah.tolerance;   // 320 px: obrazec na 256 px volné šířky (jako test drobných kousků)
const komponenty = (E) => { const p = new Map(), f = (x) => { while (p.get(x) !== x) x = p.get(x); return x; }; for (const [a, b] of E) { for (const q of [a, b]) if (!p.has(q)) p.set(q, q); p.set(f(a), f(b)); } return new Set([...p.keys()].map(f)).size; };
const liche = (E) => { const d = new Map(); for (const [a, b] of E) { d.set(a, (d.get(a) || 0) + 1); d.set(b, (d.get(b) || 0) + 1); } return [...d].filter(([, n]) => n % 2).map(([k]) => k); };
const out = [];
for (const o of index.oblohy) {
  const data = o.vestavena ? zaklad : O.pouzij(zaklad, js(N + o.soubor));
  if (!o.vestavena && data.souhvezdi === zaklad.souhvezdi) { console.error(o.id, "obrazce IAU, přeskočeno"); continue; }
  const sv = J.priprav(data, { tiery: [data.souhvezdi.map((c) => c.id)] });
  for (const c of data.souhvezdi) {
    const s = sv[c.id], E = s.hrany, kusy = [], kryto = new Set(); let od = 0;
    for (const k of s.kousky) {
      if (od >= s.car) break;
      const r = Array.from({ length: k }, (_, i) => od + i), q = J.sHranami(sv, c.id, r); od += k;
      for (const [a, b] of q.hrany) { const [x, y] = [q.kousek[a], q.kousek[b]]; kryto.add(Math.min(x, y) + "-" + Math.max(x, y)); }
      const bq = q.kousek.map((i) => s.body[i].slice(1)), mm = D.vyber(bq, 0, s0, P)?.s ?? s0, kratke = q.hrany.filter(([a, b]) => Math.hypot(bq[a][0] - bq[b][0], bq[a][1] - bq[b][1]) * mm <= TOL).length;
      const l = liche(q.hrany), start = S.hranyVoditka({ hrany: q.hrany.map(([a, b]) => ({ a, b, sp: false })), spojeno: q.kousek.map((_, i) => i >= q.novych), voditko: "usek" });
      kusy.push({ hvezd: k, car: q.hrany.length, casti: komponenty(q.hrany), tahu: J.tahyKousku(q.kousek.length, q.hrany).length, prvniJeStart: !l.length || l.includes(0),
        navrat: Math.max(0, l.length / 2 - 1), voditkoPrvniTah: start.length, kratkePoPriblizeni: kratke });
    }
    const body = s.body.slice(0, s.car), izol = body.map((_, i) => i).filter((i) => !E.some((e) => e.includes(i)));
    const kratke = E.filter(([a, b]) => Math.hypot(body[a][1] - body[b][1], body[a][2] - body[b][2]) * s0 <= TOL).length;
    out.push({ obloha: o.id, nazevOblohy: o.nazev.cs, id: c.id, jmeno: c.jm.cs, hvezd: s.car, car: E.length, pokryto: kryto.size, bezCary: izol.length, casti: komponenty(E), tahuCele: J.tahyKousku(s.car, E).length, delkyTahu: J.tahyKousku(s.car, E).map((t) => t.length - 1), kratke, kusy });
  }
}
console.log(JSON.stringify(out));
