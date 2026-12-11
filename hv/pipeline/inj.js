window.sleep=ms=>new Promise(r=>setTimeout(r,ms));
window.imgs=()=>[...document.querySelectorAll('img')].filter(i=>/^(data:image|blob:)/.test(i.src)&&i.naturalWidth>300);
window.waitFor=async(fn,ms)=>{const t=Date.now();while(Date.now()-t<ms){const r=fn();if(r)return r;await sleep(250);}return null;};
window.ensurePanel=async()=>{ if(!document.querySelector('mat-select')){ document.querySelector('button[aria-label="Toggle run settings panel"]')?.click(); await sleep(1200);} };
window.setAspect=async()=>{ await ensurePanel(); const ms=[...document.querySelectorAll('mat-select')].find(m=>/Auto|:\d/.test(m.innerText)); if(!ms) return 'noms'; if(/16:9/.test(ms.innerText)) return 'already'; ms.click(); const o=await waitFor(()=>[...document.querySelectorAll('mat-option')].find(o=>o.innerText.trim()==='16:9'),4000); if(o){o.click(); await sleep(500);} return ms.innerText; };
window.newChat=async()=>{ if(imgs().length===0 && !document.querySelector('ms-chat-turn')) return await setAspect();
 document.querySelector('button[aria-label="New chat"]').click();
 const d=await waitFor(()=>[...document.querySelectorAll('button')].find(b=>/Discard and continue/i.test(b.innerText)),5000); if(d){d.click();}
 await waitFor(()=>imgs().length===0,6000); await sleep(800); return await setAspect(); };
window.gen=async(p)=>{ const a=await newChat(); const ta=await waitFor(()=>document.querySelector('textarea'),5000); ta.focus(); ta.select(); document.execCommand('insertText',false,p); await sleep(500);
 window.s0=imgs().map(i=>i.src.slice(-60)); window.e0=(document.body.innerText.match(/Failed to generate|daily limit|Quota exceeded/gi)||[]).length;
 const b=[...document.querySelectorAll('button')].find(b=>/^\s*Run/.test(b.innerText)); b.click(); return a; };
window.waitImg=async(maxs)=>{ const t0=Date.now(); while(Date.now()-t0<maxs*1000){ const nw=imgs().filter(i=>!window.s0.includes(i.src.slice(-60))); if(nw.length) return 'ok'; const e=(document.body.innerText.match(/Failed to generate|daily limit|Quota exceeded/gi)||[]).length; if(e>window.e0) return 'err '+((document.body.innerText.match(/(daily limit|Quota exceeded|Failed to generate)[^\n]{0,100}/gi)||[]).pop()); await sleep(2000);} return 'wait'; };
window.dlNew=async(name)=>{ const nw=imgs().filter(i=>!window.s0.includes(i.src.slice(-60))); const i=nw[nw.length-1]; const bl=await (await fetch(i.src)).blob(); const a=document.createElement('a'); a.href=URL.createObjectURL(bl); a.download=name; document.body.appendChild(a); a.click(); a.remove(); return bl.size; };
window.runBatch=async(items)=>{ window.st={done:[],err:[],cur:null,asp:[]};
 for(const [name,p] of items){ if(window.STOP){window.st.cur='STOPPED';return;} window.st.cur=name; let ok=false;
  for(let tr=0;tr<3&&!ok;tr++){ try{ const a=await gen(p); window.st.asp.push(a); const r=await waitImg(150);
   if(r==='ok'){ await sleep(800); await dlNew(name); window.st.done.push(name); ok=true; }
   else { window.st.err.push(name+':'+r); if(/limit|quota/i.test(r)){ window.st.cur='LIMIT'; return; } } }
   catch(e){ window.st.err.push(name+':EXC '+e.message); }
   await sleep(1000);} }
 window.st.cur='END'; };
window.PR = await (await fetch('https://raw.githubusercontent.com/cguzel23-ship-it/cg-akademi-ekys/a1b24286a7f7308a9685c70393dd82674654fe97/hv/b34/prompts.json')).json();
