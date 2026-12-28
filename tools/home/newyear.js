/* New Year 2027 fireworks: 1 January 2027 only (Singapore time), once per visit. ?fireworks=1 shows it any day. A tap closes it early. */
function newyear(){
var t=Date.now(),pre=q.get('fireworks')==='1',still=W.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches;
if(!pre){if(t<Date.UTC(2026,11,31,16)||t>=Date.UTC(2027,0,1,16))return;try{if(sessionStorage.getItem('mcny'))return;sessionStorage.setItem('mcny','1')}catch(e){}}
var w={zh:['新年快乐','愿您新的一年，脊椎更好，生活更好。'],ms:['Selamat Tahun Baru','Tulang belakang lebih sihat, hidup lebih baik.'],ta:['புத்தாண்டு வாழ்த்துகள்','சிறந்த முதுகெலும்பு, சிறந்த வாழ்க்கை.']}[P.l]||['Happy New Year','Better Spine, Better Life.'];
var b=D.createElement('div'),cv=D.createElement('canvas'),g=cv.getContext('2d');if(!g)return;
b.className='mcny';b.setAttribute('role','status');b.style.cssText='position:fixed;left:0;top:0;width:100%;height:100%;z-index:9001;background:rgba(12,8,30,.94);opacity:0;transition:opacity .5s;cursor:pointer;overflow:hidden';
cv.setAttribute('aria-hidden','true');cv.style.cssText='position:absolute;left:0;top:0;width:100%;height:100%';b.appendChild(cv);
var x=D.createElement('div');x.style.cssText='position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center;color:#fff;padding:0 20px;font-family:inherit;text-shadow:0 2px 18px rgba(12,8,30,.95),0 0 4px rgba(12,8,30,.9)';
[[w[0],'font-size:clamp(28px,7vw,60px);font-weight:600;line-height:1.2'],['2027','font-size:clamp(88px,25vw,220px);font-weight:700;line-height:1;color:#ffd76a;letter-spacing:.01em'],[w[1],'font-size:clamp(17px,4.4vw,26px);line-height:1.4;margin-top:10px']].forEach(function(z){var p=D.createElement('div');p.textContent=z[0];p.style.cssText=z[1];x.appendChild(p)});
b.appendChild(x);D.getElementById('mc').appendChild(b);
var iw=W.innerWidth,ih=W.innerHeight,r=Math.min(1.5,W.devicePixelRatio||1),T=7000,end=0,t0=0,last=0,next=0,R=[],S=[],C=['#ffd76a','#ff5a6e','#6fd3ff','#8df0a8','#ff9ae0','#ffffff','#ffa24a'],U=Math.min(iw,ih);
cv.width=iw*r;cv.height=ih*r;
function shut(){if(end)return;end=1;b.style.opacity=0;b.style.pointerEvents='none';setTimeout(function(){b.remove()},550)}
b.onclick=shut;D.addEventListener('keydown',function k(e){if(e.key==='Escape'){shut();D.removeEventListener('keydown',k)}});
requestAnimationFrame(function(){requestAnimationFrame(function(){b.style.opacity=1})});
if(still){setTimeout(shut,4000);return}
function rnd(a,z){return a+Math.random()*(z-a)}
function boom(o){var n=iw<600?64:96,v=U*rnd(.42,.72),c2=C[Math.random()*C.length|0],ring=Math.random()<.25;for(var i=0;i<n;i++){var a=i/n*6.283+rnd(-.05,.05),s=v*(ring?1:Math.sqrt(rnd(.05,1)));S.push({x:o.x,y:o.y,u:Math.cos(a)*s,v:Math.sin(a)*s,e:0,l:rnd(1.1,1.9),c:i%3?o.c:c2,k:Math.random()<.3})}}
function f(n){if(end&&!b.isConnected)return;if(!t0){t0=last=n}var e=n-t0,d=Math.min(.04,(n-last)/1000),i,o;last=n;
if(e>T)shut();
if(e>=next&&e<T-1700){var big=e>T-2500,m=big?4:e<100?3:1+(Math.random()<.5);for(i=0;i<m;i++){var ty=ih*rnd(.08,.8),tt=rnd(.55,.85);R.push({x:iw*rnd(.08,.92),y:ih,y0:ih,ty:ty,e:0,l:tt,c:C[Math.random()*C.length|0]})}next=e+rnd(240,430)}
g.setTransform(r,0,0,r,0,0);g.globalCompositeOperation='destination-out';g.globalAlpha=1;g.fillStyle='rgba(0,0,0,'+Math.min(.5,d*8)+')';g.fillRect(0,0,iw,ih);g.globalCompositeOperation='lighter';g.lineCap='round';
R=R.filter(function(o){o.e+=d;var p=Math.min(1,o.e/o.l),y=o.y0+(o.ty-o.y0)*(1-(1-p)*(1-p));g.globalAlpha=.9;g.strokeStyle=o.c;g.lineWidth=2.4;g.beginPath();g.moveTo(o.x,o.y);g.lineTo(o.x,y);g.stroke();o.y=y;if(p>=1){boom(o);return false}return true});
var dr=Math.pow(.2,d);
S=S.filter(function(o){o.e+=d;if(o.e>o.l)return false;var X=o.x,Y=o.y;o.u*=dr;o.v=o.v*dr+ih*.11*d;o.x+=o.u*d;o.y+=o.v*d;var q1=1-o.e/o.l;g.globalAlpha=o.k&&q1<.5?q1*2*Math.random():Math.min(1,q1*1.6);g.strokeStyle=o.c;g.lineWidth=1.2+q1*2;g.beginPath();g.moveTo(X,Y);g.lineTo(o.x+.1,o.y);g.stroke();return true});
requestAnimationFrame(f)}
requestAnimationFrame(f)}
