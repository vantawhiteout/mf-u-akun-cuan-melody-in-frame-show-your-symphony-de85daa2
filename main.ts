// SPDX-License-Identifier: MIT
import{mkdirSync as M,readFileSync as R,writeFileSync as W}from"node:fs";
const b=R(new URL("./assets/entry.png",import.meta.url)),u=i=>b.readUInt32BE(i);
let p=8,d=0;
while(p+12<=b.length){d|=+(u(p+4)===0x49444154&&u(p)>0);p+=12+u(p)}
if(b.length>1048576||p!==b.length||!d||u(0)!==0x89504e47||u(4)!==0x0d0a1a0a
||u(12)!==0x49484452||u(8)!==13||u(16)!==1024||u(20)!==1024
||b[24]!==8||![2,6].includes(b[25])||b[26]||b[27]||b[28]
||u(p-8)!==0x49454e44||u(p-12))throw Error("bad PNG");
M("/output",{recursive:true});W("/output/entry.png",b);
