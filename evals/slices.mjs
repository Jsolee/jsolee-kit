// node slices.mjs outdir page... -> outdir/<code>/{d1..d6,m1..m3}.jpg, viewport by viewport as a visitor scrolls
import {createRequire} from 'module';import {execSync} from 'child_process';import path from 'path';import fs from 'fs';
const require=createRequire(execSync('npm root -g').toString().trim()+'/');const {chromium}=require('playwright');
const [,,out,...pages]=process.argv;const b=await chromium.launch({channel:'chrome'});
const q=pages.flatMap(f=>[[f,'d',1440,900,6],[f,'m',390,844,3]]);
await Promise.all([1,2,3,4,5,6].map(async()=>{for(let j;j=q.shift();){const [f,k,w,h,max]=j,d=`${out}/${path.basename(path.dirname(f))}`;fs.mkdirSync(d,{recursive:true});
 const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+path.resolve(f),{waitUntil:'load',timeout:20000}).catch(()=>{});await p.waitForTimeout(1800);
 let last=-1;for(let i=1;i<=max;i++){const y=await p.evaluate(()=>Math.round(scrollY));if(y===last)break;last=y;await p.screenshot({path:`${d}/${k}${i}.jpg`,quality:80,type:'jpeg'});await p.mouse.move(w/2,h/2);await p.mouse.wheel(0,h-60);await p.waitForTimeout(1300)}
 await p.close()}}));await b.close();
