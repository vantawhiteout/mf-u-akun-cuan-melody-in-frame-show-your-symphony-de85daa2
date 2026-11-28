// SPDX-License-Identifier: MIT
import{mkdirSync as M,readFileSync as R,writeFileSync as W}from"node:fs";
const b=R(new URL("./assets/entry.png",import.meta.url));
let p=8;while(p+12<=b.length)p+=12+b.readUInt32BE(p);
const ok=b.length<=1048576&&p===b.length
&&b.subarray(0,8).toString("hex")==="89504e470d0a1a0a"
&&b.toString("ascii",12,16)==="IHDR"
&&b.readUInt32BE(16)===1024&&b.readUInt32BE(20)===1024
&&b[24]===8&&b.toString("ascii",p-8,p-4)==="IEND";
if(!ok)throw Error("bad png");
M("/output",{recursive:true});W("/output/entry.png",b);
