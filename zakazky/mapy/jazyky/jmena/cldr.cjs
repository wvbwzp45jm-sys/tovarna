// node cldr.cjs < {klíč: ISO} → krátká jména zemí z CLDR v Node (style short: Palestina bez „území“, Myanmar bez závorky)
const L=process.argv[2].split(" "),iso=JSON.parse(require("fs").readFileSync(0)),o={};
for(const l of L){const s=new Intl.DisplayNames([l],{type:"region",fallback:"none",style:"short"}),d=new Intl.DisplayNames([l],{type:"region",fallback:"none"});o[l]={};for(const[k,z]of Object.entries(iso))o[l][k]=["US","GB"].includes(z)?d.of(z):s.of(z)??d.of(z)??null}
console.log(JSON.stringify(o));
