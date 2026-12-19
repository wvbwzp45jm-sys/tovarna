import fs from "fs";
const R = "/Users/hub/kod/mirasky/dist/mirasky-hra/";
const { rozbal } = await import(R + "data.js");
const { spocitejTiery } = await import(R + "obloha.js");
const d0 = JSON.parse(fs.readFileSync(R + "data.json"));
const bin = { hvezdy: new Uint8Array(fs.readFileSync(R + "hvezdy.bin")), mlecna: new Uint8Array(fs.readFileSync(R + "mlecna.bin")) };
const data = rozbal(d0, bin);
const d = { rok: 2026, mesic: 12, den: 19 };
const out = {};
for (const [k, phi] of [["praha", 50], ["sydney", -30]]) { const t = spocitejTiery(data, phi, d); out[k] = { tiery: t.tiery, nazvy: t.nazvy }; }
out.souhvezdi = data.souhvezdi.map(c => ({ id: c.id, cs: c.jm.cs, en: c.jm.en, body: c.body, tah: c.tah, jasne: c.jasne, zverokruh: c.zverokruh, dec: c.dec }));
fs.writeFileSync("tiery.json", JSON.stringify(out));
console.log(out.praha.tiery.map(t => t.length), out.sydney.tiery.map(t => t.length), out.praha.nazvy);
