// SPDX-License-Identifier: MIT
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
const png = readFileSync(new URL("./assets/entry.png", import.meta.url));
if (png.subarray(0,8).toString("hex")!=="89504e470d0a1a0a"||png.subarray(-8).toString("hex")!=="49454e44ae426082"||png.readUInt32BE(16)!==1024||png.readUInt32BE(20)!==1024||png.length>1048576) throw Error("bad png");
mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.png", png);
