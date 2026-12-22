// node measure.mjs page.html...  -> one JSON line per page: objective defects + default-look tells
import {createRequire} from 'module';import {execSync} from 'child_process';import path from 'path';import fs from 'fs';
const require=createRequire(execSync('npm root -g').toString().trim()+'/');const {chromium}=require('playwright');
const axe=fs.readFileSync(require.resolve('axe-core/axe.min.js'),'utf8');
const b=await chromium.launch({channel:'chrome'}).catch(()=>chromium.launch());
await Promise.all(process.argv.slice(2).map(async f=>{
 const r={page:path.basename(path.dirname(f)),kb:Math.round(fs.statSync(f).size/1024)};
 for(const w of [1440,390,320]){const p=await b.newPage({viewport:{width:w,height:w>1000?900:844}});let e=0;p.on('pageerror',()=>e++);
  await p.goto('file://'+path.resolve(f),{waitUntil:'load',timeout:20000}).catch(()=>{});
  await p.evaluate(async()=>{for(let y=0;y<document.documentElement.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}scrollTo(0,0)});await p.waitForTimeout(900);
  r['over'+w]=await p.evaluate(()=>Math.max(0,document.documentElement.scrollWidth-innerWidth));
  if(w===320){await p.close();continue}
  await p.evaluate(axe);const v=await p.evaluate(async()=>(await axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','wcag22aa']})).violations.map(x=>x.id+':'+x.nodes.length));r['axe'+w]=v;
  if(w===390)r.smallTargets=await p.evaluate(()=>[...document.querySelectorAll('button,a[href],input,select')].filter(e=>{const q=e.getBoundingClientRect();return q.width&&q.height&&q.height<32&&getComputedStyle(e).display!=='inline'}).length);
  if(w===1440)Object.assign(r,{errors:e},await p.evaluate(()=>{
   const vis=e=>{const q=e.getBoundingClientRect(),s=getComputedStyle(e);return q.width>1&&q.height>1&&s.visibility!=='hidden'};
   const own=e=>[...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent.trim()).join('');
   const els=[...document.body.querySelectorAll('*')].filter(e=>own(e)&&vis(e)&&!['SCRIPT','STYLE'].includes(e.tagName));
   const n=f=>els.filter(f).length,cs=e=>getComputedStyle(e),txt=document.body.innerText;
   const bg=(cs(document.body).backgroundColor==='rgba(0, 0, 0, 0)'?cs(document.documentElement):cs(document.body)).backgroundColor,[R,G,B]=(bg.match(/[\d.]+/g)||[]).map(Number);
   return{bg,cream:R>235&&G>228&&R-B>=5&&R>=G,fonts:[...new Set(els.map(e=>cs(e).fontFamily.split(',')[0].replace(/"/g,'')))],
    mono:n(e=>/mono|courier|menlo/i.test(cs(e).fontFamily.split(',')[0])&&!e.closest('pre,code')),caps:n(e=>cs(e).textTransform==='uppercase'&&own(e).length>3),
    small:n(e=>parseFloat(cs(e).fontSize)<12),italicHead:[...document.querySelectorAll('h1 *,h2 *')].filter(e=>cs(e).fontStyle==='italic').length,
    pills:n(e=>{const s=cs(e);return !e.closest('button,a,input,select,label')&&parseFloat(s.borderRadius)>=99&&e.getBoundingClientRect().height<40&&own(e).length>2&&(s.backgroundColor!=='rgba(0, 0, 0, 0)'||s.borderTopWidth!=='0px')}),
    emdash:(txt.match(/—/g)||[]).length,middot:(txt.match(/ · /g)||[]).length,arrows:(txt.match(/[→↗]/g)||[]).length,numbered:(txt.match(/^\s*0[1-9]\b/gm)||[]).length,
    headPeriod:[...document.querySelectorAll('h1,h2,h3')].filter(e=>/\.$/.test(e.innerText.trim())).length,imgs:document.images.length,focus:[...document.styleSheets].some(s=>{try{return [...s.cssRules].some(r=>/focus/.test(r.cssText))}catch{return false}}),reduced:document.documentElement.innerHTML.includes('prefers-reduced-motion')}}));
  await p.close()}
 console.log(JSON.stringify(r))}));
await b.close();
