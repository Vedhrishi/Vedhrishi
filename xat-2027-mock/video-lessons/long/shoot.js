const {chromium}=require('playwright'),fs=require('fs');const D=JSON.parse(fs.readFileSync('deck.json')),css=fs.readFileSync('css.css','utf8');
(async()=>{const b=await chromium.launch();let bad=0;
await Promise.all(D.map(async v=>{const p=await b.newPage({viewport:{width:1080,height:1920}});fs.mkdirSync('fr/'+v.id,{recursive:true});
 const tot=v.scenes.reduce((a,s)=>a+s.b.length,0);let done=0;
 for(let i=0;i<v.scenes.length;i++){const s=v.scenes[i],hasP=s.b.some(x=>typeof x!=='string');
  await p.setContent(`<!DOCTYPE html><html><head><style>:root{--c:${v.c}}${css}</style></head><body><header class="${hasP?'t':''}"><small>${v.head}: ${v.name}</small><h1>${s.t}</h1></header><main>${s.h}</main><footer><div id="cap"></div></footer><div class="bar"></div></body></html>`);
  await p.evaluate(()=>document.fonts.ready);
  for(let j=0;j<s.b.length;j++){done++;const x=s.b[j],pause=typeof x!=='string',secs=pause?x[1]:1;
   for(let k=0;k<secs;k++){await p.evaluate(({j,pause,n,cap,w})=>{const g=(a,f)=>document.querySelectorAll('['+a+']').forEach(e=>f(e,j>=+e.getAttribute(a)));
     g('data-b',(e,on)=>e.classList.toggle('hid',!on));g('data-x',(e,on)=>e.classList.toggle('x',on));g('data-k',(e,on)=>e.classList.toggle('k',on));g('data-h',(e,on)=>e.classList.toggle('on',on));
     const c=document.querySelector('.cd');if(c){c.classList.toggle('on',pause);c.textContent=n}
     document.getElementById('cap').textContent=cap;document.getElementById('cap').style.fontSize=cap.length>165?'38px':'44px';document.querySelector('.bar').style.width=w+'%'},{j,pause,n:secs-k,cap:pause?'Pause the video if you need longer.':x,w:100*done/tot});
    await p.screenshot({path:`fr/${v.id}/${i}_${j}_${k}.jpg`,type:'jpeg',quality:95});}
   const o=await p.evaluate(()=>{const m=document.querySelector('main'),r=[...m.children].filter(e=>!e.classList.contains('cd')).map(e=>e.getBoundingClientRect()),h=document.querySelector('header h1').getBoundingClientRect(),c=document.getElementById('cap').getBoundingClientRect();return{top:Math.min(...r.map(x=>x.top)),bot:Math.max(...r.map(x=>x.bottom)),h:h.bottom,c:c.bottom}});
   if(o.top<360||o.bot>1555||o.h>345||o.c>1900){bad++;console.log('FIT',v.id,i,j,JSON.stringify(o))}
  }}}));
 console.log('bad',bad);await b.close()})().catch(e=>{console.error(e);process.exit(1)});
