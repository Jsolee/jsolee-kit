// node shot.mjs <page.html> <outdir>  -> desktop.png (first screen), full.png, mobile.png, mobile-full.png + problems
import {createRequire} from 'module';import {execSync} from 'child_process';import path from 'path';import fs from 'fs';
const require=createRequire(execSync('npm root -g').toString().trim()+'/');const {chromium}=require('playwright');
const [,,file,out]=process.argv;fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({channel:'chrome'}).catch(()=>chromium.launch());
for(const [n,w,h] of [['desktop',1440,900],['mobile',390,844]]){
 const p=await b.newPage({viewport:{width:w,height:h}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('requestfailed',r=>errs.push('failed '+r.url()));p.on('response',r=>r.status()>399&&errs.push(r.status()+' '+r.url()));
 await p.goto('file://'+path.resolve(file),{waitUntil:'load',timeout:20000}).catch(e=>errs.push(e.message));await p.waitForTimeout(1800);
 await p.screenshot({path:`${out}/${n}.png`});
 await p.evaluate(async()=>{for(let y=0;y<document.documentElement.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,90))}scrollTo(0,0)});await p.waitForTimeout(500);
 await p.screenshot({path:`${out}/${n}-full.png`,fullPage:true});
 console.log(n,'scrollWidth',await p.evaluate(()=>document.documentElement.scrollWidth),'of',w,errs.length?errs:'no errors');await p.close()}
await b.close();
