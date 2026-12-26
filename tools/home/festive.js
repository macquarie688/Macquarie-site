function festive(){
if(Date.now()>=Date.UTC(2026,11,31,16))return; /* ends 31 Dec 2026, midnight Singapore time */
if(!(W.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches))snow();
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
