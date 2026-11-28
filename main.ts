// SPDX-License-Identifier: MIT
import{mkdirSync as M,readFileSync as R,writeFileSync as W}from"node:fs";
const b=R(new URL("./assets/entry.png",import.meta.url));
const s=b.toString("hex");
const ok=/^89504e470d0a1a0a0000000d49484452/.test(s)
&&s.endsWith("0000000049454e44ae426082")
&&b.readUInt32BE(16)===1024&&b.readUInt32BE(20)===1024
&&b[24]===8&&[2,6].includes(b[25])&&b.length<=1048576;
if(!ok)throw Error("bad png");
M("/output",{recursive:true});W("/output/entry.png",b);
