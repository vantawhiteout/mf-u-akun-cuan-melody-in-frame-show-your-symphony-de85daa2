// SPDX-License-Identifier: MIT
import{mkdirSync,readFileSync as R,writeFileSync as W}from"node:fs";
const b=R(new URL("./assets/entry.png",import.meta.url));
const h=(a,i,j)=>a.subarray(i,j).toString("hex");
const ok=h(b,0,8)==="89504e470d0a1a0a"&&h(b,-8)==="49454e44ae426082"
  &&b.toString("ascii",12,16)==="IHDR"&&b.readUInt32BE(8)===13
  &&b.indexOf("IDAT")>0
  &&b.readUInt32BE(16)===1024&&b.readUInt32BE(20)===1024
  &&[2,6].includes(b[25])&&b.length<=1048576;
if(!ok)throw Error("bad png");
mkdirSync("/output",{recursive:true});
W("/output/entry.png",b);
