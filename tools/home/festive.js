function festive(){
if(Date.now()>=Date.UTC(2026,11,31,16))return; /* ends 31 Dec 2026, midnight Singapore time */
var L=P.l,w={zh:['佳节快乐！','播放《Last Christmas》','关闭'],ms:['Salam perayaan!','Mainkan “Last Christmas”','Tutup'],ta:['பண்டிகை வாழ்த்துகள்!','“Last Christmas” கேளுங்கள்','மூடு']}[L]||['Happy holidays!','Play “Last Christmas”','Close'],V='E8gmARGvPlI';
if(!(W.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches))snow();
var shut=0;try{shut=sessionStorage.getItem('mcx')}catch(e){}if(shut)return;
var s=D.createElement('style');s.textContent='.mcx{all:revert;position:fixed;z-index:9000;left:20px;bottom:20px;box-sizing:border-box;width:320px;max-width:calc(100vw - 32px);border-radius:18px;background:#1d4a3b;color:#fff;box-shadow:0 0 0 2px #fff,0 12px 32px rgba(42,10,20,.3);font-family:inherit;animation:mcxi .5s cubic-bezier(.2,.9,.3,1.2) both}.mcx :not(svg,svg *){all:revert;box-sizing:border-box;font-family:"Fira Sans","Noto Sans SC","Noto Sans Tamil",system-ui,sans-serif}.mcx .r{display:flex;align-items:stretch}.mcx .p{flex:1;min-width:0;display:flex;align-items:center;gap:12px;min-height:64px;padding:8px 4px 8px 10px;border:0;border-radius:18px;background:none;color:#fff;text-align:left;cursor:pointer}.mcx .p svg{flex:none}.mcx .t{display:block;font-size:14px;line-height:1.35;color:#ffe2ad}.mcx .n{display:block;font-size:17px;line-height:1.3;font-weight:600;color:#fff}.mcx .x{flex:none;width:48px;border:0;border-radius:18px;background:none;color:#fff;font-size:26px;line-height:1;cursor:pointer}.mcx button:focus-visible{outline:3px solid #ffe2ad;outline-offset:-4px}.mcx .v{display:none;height:202px;padding:0 2px 2px}.mcx.on .v{display:block}.mcx iframe{display:block;width:100%;height:200px;border:0;border-radius:0 0 16px 16px}.mcx.on .p{cursor:default;min-height:46px;padding-left:16px}.mcx.on .p svg,.mcx.on .t{display:none}@keyframes mcxi{from{opacity:0;transform:translateY(24px)}}@media(max-width:760px){.mcx{left:16px;bottom:calc(88px + env(safe-area-inset-bottom,0px))}}@media(prefers-reduced-motion:reduce){.mcx{animation:none}}@media print{.mcx{display:none}}';
D.head.appendChild(s);
setTimeout(function(){
var c=D.createElement('div'),api;c.className='mcx';c.setAttribute('role','region');c.setAttribute('aria-label',w[0]);c.lang=L==='zh'?'zh-Hans':L||'en';
c.innerHTML='<div class="r"><button type="button" class="p"><svg width="44" height="44" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="22" fill="#d7263d"/><path d="M17 13.5v17l14-8.5z" fill="#fff"/></svg><span><span class="t"></span><span class="n"></span></span></button><button type="button" class="x">×</button></div><div class="v"><div></div></div>';
var p=c.querySelector('.p'),x=c.querySelector('.x'),v=c.querySelector('.v');c.querySelector('.t').textContent=w[0];c.querySelector('.n').textContent=w[1];x.setAttribute('aria-label',w[2]);
x.onclick=function(){c.remove();try{sessionStorage.setItem('mcx','1')}catch(e){}};
p.onclick=function(){if(c.classList.contains('on'))return;c.classList.add('on');c.querySelector('.n').textContent='Last Christmas, Wham!';
if(W.YT&&W.YT.Player)new W.YT.Player(v.firstChild,{width:'100%',height:'200',videoId:V,playerVars:{autoplay:1,playsinline:1,rel:0},events:{onReady:function(e){e.target.playVideo()}}});
else{var f=D.createElement('iframe');f.title='Last Christmas, Wham!';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.referrerPolicy='strict-origin-when-cross-origin';f.src='https://www.youtube.com/embed/'+V+'?autoplay=1&playsinline=1&rel=0';v.replaceChild(f,v.firstChild)}};
H.appendChild(c);
api=D.createElement('script');api.src='https://www.youtube.com/iframe_api';api.async=true;D.head.appendChild(api)},1500);
function snow(){
var cv=D.createElement('canvas'),g=cv.getContext('2d');if(!g)return;
var iw=W.innerWidth,ih=W.innerHeight,r=Math.min(2,W.devicePixelRatio||1),T=2600,n=Math.min(190,Math.round(iw*ih/5200)+30),F=[],S=[],i,t0=0;
cv.width=iw*r;cv.height=ih*r;cv.className='mcsnow';cv.setAttribute('aria-hidden','true');cv.style.cssText='position:fixed;left:0;top:0;width:100%;height:100%;z-index:9001;pointer-events:none';
['#6fb4dc','#a5d3ec','#8cc4e4'].forEach(function(col,k){var q=D.createElement('canvas'),h=q.getContext('2d'),a,b;q.width=q.height=96;h.translate(48,48);h.lineCap='round';
[[13,'rgba(255,255,255,.95)'],[6,col]].forEach(function(z){h.lineWidth=z[0];h.strokeStyle=z[1];h.beginPath();for(a=0;a<6;a++){h.save();h.rotate(a*Math.PI/3);h.moveTo(0,0);h.lineTo(0,-39);for(b=0;b<(k===1?1:2);b++){var y=-19-b*11,d=k===2?8:11-b*3;h.moveTo(-d,y-d*.8);h.lineTo(0,y);h.lineTo(d,y-d*.8)}h.restore()}h.stroke()});S.push(q)});
for(i=0;i<n;i++){var z=Math.random();F.push({x:Math.random()*iw,y:-ih*1.1+Math.random()*ih*1.65,v:ih*(.95+z*.5)/T,s:13+z*21,a:Math.random()*6,w:(Math.random()-.5)*.004,p:Math.random()*6,k:i%3})}
H.appendChild(cv);
function f(t){if(!t0)t0=t;var e=t-t0;if(e>=T){cv.remove();return}
g.setTransform(r,0,0,r,0,0);g.clearRect(0,0,iw,ih);g.globalAlpha=Math.min(1,e/150,(T-e)/500);
for(i=0;i<n;i++){var o=F[i],X=o.x+Math.sin(o.p+e/420)*14,Y=o.y+o.v*e;if(Y<-40||Y>ih+40)continue;g.save();g.translate(X,Y);g.rotate(o.a+o.w*e);g.drawImage(S[o.k],-o.s/2,-o.s/2,o.s,o.s);g.restore()}
requestAnimationFrame(f)}
requestAnimationFrame(f)}}
