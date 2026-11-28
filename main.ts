// SPDX-License-Identifier: MIT
// Top3: card, framed+intro, crop.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
const p = readFileSync(new URL("./assets/entry.png", import.meta.url));
if (p.subarray(0,8).toString("hex")!=="89504e470d0a1a0a"||p.toString("ascii",12,16)!=="IHDR"||p.readUInt32BE(8)!==13||![2,6].includes(p[25])||p.readUInt32BE(16)!==1024||p.readUInt32BE(20)!==1024||p.subarray(-8).toString("hex")!=="49454e44ae426082"||p.length>1048576) throw Error("bad png");
mkdirSync("/output",{recursive:true});
writeFileSync("/output/entry.png", p);
