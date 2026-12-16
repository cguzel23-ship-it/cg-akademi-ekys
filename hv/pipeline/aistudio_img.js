// AI Studio ÜCRETSİZ görsel döngüsü (16 Ara'da çalıştı, ~20-30 sn/görsel, 1376x768). aistudio.google.com/prompts/new_chat?model=gemini-3.1-flash-image sekmesine yapıştır.
// 'No API key selected' değilse kendiliğinden durur. Model günlük limiti (~50) dolunca sıradaki modele geçer (auto).
// Sonra: window.PR=await (await fetch('https://raw.githubusercontent.com/cguzel23-ship-it/cg-akademi-ekys/<commit>/hv/bNN/prompts_v2.json')).json();
//        window.nm=i=>'bNN_img_'+String(i).padStart(3,'0')+'.png'; AUTOEND=0;STOP=0; auto([6,7,8].map(i=>[nm(i),PR[i]]));
// Sekmeyi 'await sleep(42000);stt()' çağrılarıyla aktif tut (browser_batch'te 3'lü).
window.sleep=ms=>new Promise(r=>setTimeout(r,ms));
window.imgs=()=>[...document.querySelectorAll('img')].filter(i=>/^(data:image|blob:)/.test(i.src)&&i.naturalWidth>300);
window.waitFor=async(fn,ms)=>{const t=Date.now();while(Date.now()-t<ms){const r=fn();if(r)return r;await sleep(250);}return null;};
window.ensurePanel=async()=>{ if(!document.querySelector('mat-select')){ document.querySelector('button[aria-label="Toggle run settings panel"]')?.click(); await sleep(1200);} };
window.setAspect=async()=>{ await ensurePanel(); const ms=[...document.querySelectorAll('mat-select')].find(m=>/Auto|:\d/.test(m.innerText)); if(!ms) return 'noms'; if(/16:9/.test(ms.innerText)) return 'already'; ms.click(); const o=await waitFor(()=>[...document.querySelectorAll('mat-option')].find(o=>o.innerText.trim()==='16:9'),4000); if(o){o.click(); await sleep(500);} return ms.innerText; };
window.dlNew=async(name)=>{ const nw=imgs().filter(i=>!window.s0.includes(i.src.slice(-60))); const i=nw[nw.length-1]; const bl=await (await fetch(i.src)).blob(); const a=document.createElement('a'); a.href=URL.createObjectURL(bl); a.download=name; document.body.appendChild(a); a.click(); a.remove(); return bl.size; };
window.newChat=async()=>{ if(imgs().length===0 && !document.querySelector('ms-chat-turn')) return await setAspect(); document.querySelector('button[aria-label="New chat"]').click(); const d=await waitFor(()=>[...document.querySelectorAll('button')].find(b=>/Discard and continue/i.test(b.innerText)),1500); if(d){d.click();} await waitFor(()=>imgs().length===0&&!document.querySelector('ms-chat-turn'),6000); await sleep(600); return await setAspect(); };
window.ERR=/Failed to generate|daily limit|Quota exceeded|reached your|rate limit|permission denied/gi;
window.errs=()=>(document.body.innerText.match(ERR)||[]).length;
window.gen=async(p)=>{ const a=await newChat(); const ta=await waitFor(()=>document.querySelector('textarea'),5000); ta.focus(); ta.select(); document.execCommand('insertText',false,p); await sleep(600);
 window.s0=imgs().map(i=>i.src.slice(-60)); window.e0=errs();
 if(!document.querySelector('button[aria-label="No API key selected"]')){window.STOP=1;throw new Error('ÜCRETLİ ANAHTAR BAĞLI');}
 const b=[...document.querySelectorAll('button')].find(b=>/^\s*Run/.test(b.innerText)); b.click(); return a; };
window.waitImg=async(maxs)=>{ const t0=Date.now(); while(Date.now()-t0<maxs*1000){ const nw=imgs().filter(i=>!window.s0.includes(i.src.slice(-60))); if(nw.length) return 'ok'; if(errs()>window.e0) return 'err '+((document.body.innerText.match(/[^\n]*(daily limit|Quota exceeded|Failed to generate|reached your|rate limit|permission denied)[^\n]{0,150}/gi)||[]).pop()); await sleep(1500);} return 'wait'; };
window.runBatch=async(items)=>{ window.st={done:[],err:[],cur:null};
 for(const [name,p] of items){ if(window.STOP){st.cur='STOPPED';return;} st.cur=name; let ok=false;
  for(let tr=0;tr<3&&!ok&&!window.STOP;tr++){ try{ await gen(p); const r=await waitImg(150);
   if(r==='ok'){ await sleep(800); await dlNew(name); st.done.push(name); ok=true; }
   else { st.err.push(name+':'+r); if(/limit|quota|reached|permission/i.test(r)){ st.cur='LIMIT'; return; } } }
   catch(e){ st.err.push(name+':EXC '+e.message); }
   await sleep(1000);} }
 st.cur='END'; };
window.pick=async id=>{let b=()=>document.getElementById('model-carousel-row-models/'+id);if(!b()){document.querySelector('ms-model-selector button, button.model-selector-card')?.click();await waitFor(b,5000);}if(!b())return 'nopick';b().click();await sleep(2500);return document.querySelector('ms-model-selector')?.innerText.slice(0,60)||'picked';};
window.MODELS=['gemini-3.1-flash-image','gemini-nano-banana-2.1','gemini-nano-banana-3','gemini-3-pro-image','gemini-3.1-flash-lite-image','gemini-2.5-flash-image'];window.MI=0;window.MLOG=[];
window.auto=async(list)=>{window.ALL=[];let rest=list;while(rest.length&&MI<MODELS.length&&!STOP){MLOG.push([MODELS[MI],await pick(MODELS[MI]),rest[0][0]]);await runBatch(rest);ALL.push(...st.done);rest=rest.filter(x=>!st.done.includes(x[0]));if(st.cur==='LIMIT'){MI++;continue;}break;}window.REST=rest;window.AUTOEND=1;};
window.stt=()=>JSON.stringify([ALL.length+(AUTOEND?0:st.done.length),st.err.slice(-2).map(x=>x.slice(0,120)),st.cur,MLOG.map(x=>x[0]+'@'+x[2])]);
// Düşünme düzeyini Minimal yap (2.1'de görsel başına ~35 sn → ~23 sn):
window.setAspect0=window.setAspect;window.setAspect=async()=>{const r=await setAspect0();try{const ms=[...document.querySelectorAll('mat-select')].find(m=>/^\s*(Medium|High)/.test(m.innerText));if(ms){ms.click();const o=await waitFor(()=>[...document.querySelectorAll('mat-option')].find(o=>/^(Minimal|Low)/.test(o.innerText.trim())),3000);if(o)o.click();else document.querySelector('.cdk-overlay-backdrop')?.click();await sleep(400);}}catch(e){}return r};
