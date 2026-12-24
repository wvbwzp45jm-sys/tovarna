// Znamení těles týden po týdnu (pondělí až neděle UTC) z výpočtu hry (jen čtení). node polohy.mjs <telesa.json> <od RRRR-MM-DD> <týdnů>
import fs from "fs"; import os from "os";
const { telesa } = await import(os.homedir() + "/kod/mirasky/hra/telesa.js"); const j = JSON.parse(fs.readFileSync(process.argv[2])), T = j.telesa || j;
const R = Math.PI / 180, lon = (ra, d, jd) => { const e = (23.43929 - .0130042 * (jd - 2451545) / 36525) * R; ra *= R; d *= R; return ((Math.atan2(Math.sin(ra) * Math.cos(e) + Math.tan(d) * Math.sin(e), Math.cos(ra)) / R) + 360) % 360; };
const t0 = Date.parse(process.argv[3] + "T00:00:00Z"), J = { Mercury: "Merkur", Venus: "Venuše", Mars: "Mars", Jupiter: "Jupiter", Saturn: "Saturn" }, out = [];
const bod = (ms) => { const jd = ms / 864e5 + 2440587.5, x = telesa(T, jd, 0, 0), l = { Slunce: lon(x.slunce.ra, x.slunce.dec, jd) }; for (const p of x.planety) if (J[p.id]) l[J[p.id]] = lon(p.ra, p.dec, jd); l.faze = (lon(x.mesic.ra, x.mesic.dec, jd) - l.Slunce + 360) % 360; return l; };
for (let w = 0; w < +process.argv[4]; w++) { const a = t0 + w * 6048e5, d = [0, 1, 2, 3, 4, 5, 6, 7].map((k) => bod(a + k * 864e5)), r = { od: new Date(a).toISOString().slice(0, 10), z: {} };
  for (const p of Object.keys(d[0])) if (p !== "faze") { const s = new Set(d.map((q) => q[p] / 30 | 0)); r.z[p] = s.size === 1 ? [...s][0] : null; }
  const f = bod(a + 3.5 * 864e5).faze; r.mesic = ["nov", "dorusta", "uplnek", "ubyva"][Math.floor(((f + 45) % 360) / 90)]; out.push(r); }
console.log(JSON.stringify(out));
