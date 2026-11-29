// SPDX-License-Identifier: MIT
// 8 notes.
import{mkdirSync as M,readFileSync as R,writeFileSync as W}from"node:fs";
const b=R(new URL("./assets/entry.png",import.meta.url));
const u=i=>b.readUInt32BE(i);
let p=8;while(p+12<=b.length)p+=12+u(p);
const ok=b.length<1048577&&p===b.length&&b.toString("hex",0,8)==="89504e470d0a1a0a"
&&b.toString("ascii",12,16)==="IHDR"&&u(8)===13&&u(16)===1024&&u(20)===1024
&&b[24]===8&&[2,6].includes(b[25])&&b.readUInt32BE(p-8)===0x49454e44&&!u(p-12);
if(!ok)throw Error("bad PNG");
M("/output",{recursive:true});W("/output/entry.png",b);
