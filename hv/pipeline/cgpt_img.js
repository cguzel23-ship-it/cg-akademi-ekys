// ChatGPT görsel döngüsü (15 Ara'da 182 görsel hatasız). chatgpt.com sekmesine javascript_tool ile yapıştır.
// Önce: window.PRE='b47'; window.PR=[...tam istemler (prompts.json) ...]  — raw.githubusercontent fetch CSP ile engelli, istemleri yapıştır.
// Başlat: LOOPDONE=0;STOP=0;LOG=[];LOOP(START,PR.length). Sekmeyi 'await SL(42000);LOG.length' çağrılarıyla aktif tut (boşta 35 sn → 220 sn).
window.SL=ms=>new Promise(r=>setTimeout(r,ms));window.LOG=[];window.SIZES=new Set();window.STOP=0;window.LOOPDONE=0;
window.vis=q=>[...document.querySelectorAll(q)].find(e=>e.offsetParent);
window.imgs=()=>[...document.querySelectorAll('main img')].filter(i=>i.offsetParent&&i.naturalWidth>700); // gizli eski main'ler sayılmaz
window.ONE=async i=>{
 [...document.querySelectorAll('a,button')].find(b=>b.offsetParent&&b.innerText.trim()==='Yeni sohbet').click();await SL(2500);
 for(let k=0;k<20&&imgs().length;k++)await SL(500);if(imgs().length)return 'oldimg';
 const c=vis('.ProseMirror');if(!c)return 'nocomposer';c.focus();document.execCommand('selectAll');document.execCommand('delete');await SL(300);
 const t='Create exactly one image, landscape 16:9 aspect ratio. '+PR[i]+', no turban';document.execCommand('insertText',false,t);await SL(900);
 if(vis('.ProseMirror').innerText.trim()!==t.trim())return 'textmismatch';
 const s=vis('button[data-testid="send-button"]')||[...document.querySelectorAll('button')].find(b=>b.offsetParent&&/gönder|send/i.test(b.getAttribute('aria-label')||''));if(!s)return 'nosend';s.click();
 const t0=Date.now();let seen=0;
 while(Date.now()-t0<420000){await SL(3000);const x=(vis('main')?.innerText||'').replace(t,'');
  // DİKKAT: istemde 'limit...' geçerse yanlış LIMIT verir (b54/52 'limited choices'); istemden çıkar.
  if(/limit|yenilen/i.test(x)&&!imgs().length)return 'LIMIT '+x.slice(-300);
  if(/technical error|teknik bir|bir hata oluştu|something went wrong/i.test(x)&&!imgs().length)return 'ERR';
  const g=imgs(),busy=vis('button[data-testid="stop-button"]')||[...document.querySelectorAll('button')].some(b=>b.offsetParent&&/durdur/i.test(b.getAttribute('aria-label')||''));
  if(g.length&&!busy){if(++seen<2)continue;const b=await (await fetch(g.at(-1).src,{credentials:'include'})).blob();if(b.size<60000)return 'small';if(SIZES.has(b.size))return 'DUP';SIZES.add(b.size);
   const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=PRE+'_img_'+String(i).padStart(3,'0')+'.png';document.body.appendChild(a);a.click();a.remove();return 'ok'}}
 return 'timeout'};
window.LOOP=async(a,b)=>{for(let i=a;i<b&&!STOP;i++)for(let q=0;q<3&&!STOP;q++){let r;const t=Date.now();try{r=await ONE(i)}catch(e){r='EX '+e}LOG.push([i,r,Math.round((Date.now()-t)/1000)]);if(r==='ok')break;if(/^LIMIT/.test(r)){STOP=1;break}await SL(5000)}window.LOOPDONE=1};
