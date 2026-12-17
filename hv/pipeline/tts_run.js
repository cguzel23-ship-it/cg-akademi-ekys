// TTS kuyruğu (17 Ara'da çalıştı, ~50 sn/parça). Önce generate-speech sayfasında 'Create new dialog' + bir blok ekle, sağ panelden GERÇEK tıklamayla Speaker1=Zali, Speaker2=Neno seç; tts_cap.js'teki XHR kancası + MKWAV yapıştırılır, sonra bu dosya.
// UYARI: Bu sekme çalışırken BAŞKA SEKMEDE (görsel döngüsü vb.) iş YAPMA. Arka planda kalan sekme metin kutularını yarım güncelliyor; parça 3/5/7 bir önceki parçanın metniyle karıştı.
// Her parçayı ASR ile kendi metnine karşı denetle (yalnız ilk/son cümle yetmez).
window.SL=ms=>new Promise(r=>setTimeout(r,ms));
window.WF=async(fn,ms)=>{const t=Date.now();while(Date.now()-t<ms){const r=fn();if(r)return r;await SL(200)}return null};
window.BLK=()=>[...document.querySelectorAll('div.speech-block-card')];
window.SPK=i=>[...BLK()[i].querySelectorAll('button')].find(b=>/^Speaker/.test(b.innerText.trim())).innerText.split('\n')[0].trim();
window.RUNB=()=>[...document.querySelectorAll('button')].find(b=>/^(Run|Stop)/.test(b.innerText.trim()));
window.ERRT=()=>(document.body.innerText.match(/[^\n]*(daily limit|Quota exceeded|Failed to generate|reached your|rate limit|permission denied)[^\n]{0,150}/gi)||[]);
// setTA, ZST, EST: tts_defs.js
window.SETST=async(i,v)=>{for(let q=0;q<4;q++){const b=BLK()[i];[...b.querySelectorAll('button')].find(x=>x.getAttribute('aria-label')==='Style').click();const ta=await WF(()=>document.querySelector('.cdk-overlay-container textarea'),4000);if(!ta){document.querySelector('.cdk-overlay-backdrop')?.click();await SL(600);continue}ta.focus();setTA(ta,v);ta.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',keyCode:13,bubbles:true}));await SL(400);document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}));await SL(300);document.querySelector('.cdk-overlay-backdrop')?.click();await SL(400);return}throw new Error('style '+i)};
window.ALT=async function(c){
if(document.hidden)throw new Error('sekme arka planda');
while(BLK().length<c.length){[...document.querySelectorAll('button')].find(b=>/Add speech block/.test(b.innerText)).click();await SL(800)}
while(BLK().length>c.length){[...BLK().at(-1).querySelectorAll('button')].find(x=>x.getAttribute('aria-label')==='Delete speech block').click();await SL(600)}
for(let i=0;i<c.length;i++){setTA(BLK()[i].querySelector('textarea'),c[i][1]);await SETST(i,c[i][0]==='Z'?ZST:EST);const want=c[i][0]==='Z'?'Speaker 1 - Zali':'Speaker 2 - Neno';if(SPK(i)!==want)throw new Error('ses '+i+' '+SPK(i))}
await SL(800);for(let i=0;i<c.length;i++)if(BLK()[i].querySelector('textarea').value!==c[i][1])throw new Error('metin '+i);
if(document.hidden)throw new Error('sekme arka planda');
if(!document.querySelector('button[aria-label="No API key selected"]')){window.STOP='UCRETLI ANAHTAR';throw new Error('UCRETLI ANAHTAR')}
RUNB().click()};
// Kuyruk: Q=[[ 'b48',3,chunks[3] ], ...]; STOP=0; RUNQ(); sonra 42 sn'lik 'await SL(42000);stt()' çağrıları.
window.Q=[];window.RES=[];window.LOGS=[];window.CUR='';
window.RUNQ=async()=>{window.JOBDONE=0;while(Q.length&&!window.STOP){const [B,i,c]=Q[0];let ok=0;for(let tr=0;tr<3&&!ok&&!window.STOP;tr++){CUR=B+'_'+i+' t'+tr;try{CAP.clear();await ALT(c);await SL(3000);for(let k=0;k<300;k++){const t=RUNB()?.innerText.trim()||'';if(/^Run/.test(t)&&!RUNB().disabled&&k>2)break;await SL(1000)}await SL(1000);const r=MKWAV();const er=ERRT();if(r.parts>0&&r.sec>20){const a=document.createElement('a');a.href=URL.createObjectURL(r.blob);a.download=B+'_aud_'+i+'.wav';document.body.appendChild(a);a.click();a.remove();RES.push([B,i,Math.round(r.sec)]);ok=1}else{LOGS.push(CUR+' parts'+r.parts+' '+(er.at(-1)||'').slice(0,200));if(/limit|quota|reached/i.test(er.at(-1)||''))window.STOP='LIMIT'}}catch(e){LOGS.push(CUR+' EXC '+e.message)}await SL(4000)}if(!ok)break;Q.shift()}window.JOBDONE=1};
window.stt=()=>JSON.stringify({res:RES.slice(-4),n:RES.length,left:Q.length,CUR,log:LOGS.slice(-3),STOP:window.STOP,done:window.JOBDONE});
