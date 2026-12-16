// Gemini (gemini.google.com, Pro hesap) görsel döngüsü — 16 Ara'da test edildi: 2720x1530, görünür filigran yok, kalite iyi.
// Kullanım: gemini.google.com/app sekmesine yapıştır. window.PRE='b49'; window.PR={6:'...',7:'...'} (index→istem) ; LOOP([6,7,...])
// Sekmeyi 'await SL(40000);LOG.length' çağrılarıyla aktif tut. Dosyalar Downloads'a PRE_img_NNN.png (1920x1080).
window.SL=ms=>new Promise(r=>setTimeout(r,ms));window.LOG=window.LOG||[];window.STOP=0;window.LOOPDONE=0;
window.ONE=async i=>{
 location.hash='';const nb=[...document.querySelectorAll('a,button')].find(b=>b.offsetParent&&/Yeni sohbet|New chat/.test(b.innerText||b.getAttribute('aria-label')||''));nb&&nb.click();await SL(3000);
 const before=new Set([...document.querySelectorAll('img')].map(x=>x.src));
 const c=document.querySelector('.ql-editor, rich-textarea [contenteditable=true]');if(!c)return 'nocomposer';c.focus();document.execCommand('selectAll');document.execCommand('delete');
 const t='Create exactly one image, landscape 16:9 aspect ratio. '+PR[i]+(/Persia|Isfahan|turban/.test(PR[i])?'':', no turban');document.execCommand('insertText',false,t);await SL(800);
 const s=[...document.querySelectorAll('button')].find(b=>b.offsetParent&&/gönder|send/i.test(b.getAttribute('aria-label')||''));if(!s)return 'nosend';s.click();
 const t0=Date.now();
 while(Date.now()-t0<240000){await SL(3000);
  const txt=(document.querySelector('main')?.innerText||'');
  if(/sınır|limit|daha sonra tekrar/i.test(txt.slice(-400))&&!document.querySelector('img[src^="blob:"]'))return 'LIMIT';
  const g=[...document.querySelectorAll('img')].filter(x=>x.naturalWidth>1000&&!before.has(x.src));
  if(g.length){await SL(4000);const im=g.at(-1);const cv=document.createElement('canvas');cv.width=1920;cv.height=1080;
   const r=im.naturalWidth/im.naturalHeight;let sw=im.naturalWidth,sh=im.naturalHeight,sx=0,sy=0;if(r>16/9){sw=sh*16/9;sx=(im.naturalWidth-sw)/2}else{sh=sw*9/16;sy=(im.naturalHeight-sh)/2}
   cv.getContext('2d').drawImage(im,sx,sy,sw,sh,0,0,1920,1080);const b=await new Promise(z=>cv.toBlob(z,'image/png'));
   const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=PRE+'_img_'+String(i).padStart(3,'0')+'.png';document.body.appendChild(a);a.click();a.remove();return 'ok '+im.naturalWidth+'x'+im.naturalHeight}}
 return 'timeout'};
window.LOOP=async(list)=>{for(const i of list){if(STOP)break;for(let q=0;q<3&&!STOP;q++){let r;const t=Date.now();try{r=await ONE(i)}catch(e){r='EX '+e}LOG.push([i,r,Math.round((Date.now()-t)/1000)]);if(/^ok/.test(r))break;if(r==='LIMIT'){STOP=1;break}await SL(5000)}}window.LOOPDONE=1};
