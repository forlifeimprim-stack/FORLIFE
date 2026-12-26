// LETTRE=02 node planche-auto.js : instants utiles (un par réplique, au milieu du dernier sous-titre) pour « rendre.js planche »
const L = process.env.LETTRE, r = JSON.parse(require("fs").readFileSync(`${__dirname}/reperes/${L}.js`, "utf8").split("=").slice(1).join("="));
console.log(r.r.flatMap(q => q.blocs.length > 3 ? [q.blocs[1][0] + .6, q.fin - .1] : [q.fin - .1]).map(x => x.toFixed(2)).join(" "));
