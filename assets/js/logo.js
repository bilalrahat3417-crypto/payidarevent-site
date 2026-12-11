/* logo animasyonu: fayton ara ara yazının üstünden geçer, yazıyı siler, döner ve yazı geri gelir */
(function(){const svg=document.querySelector('header .lg');if(svg&&!svg.querySelector('.lg-car'))return;if(!svg||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 const car=svg.querySelector('.lg-car'),wh=[...svg.querySelectorAll('.lg-wh')],clip=svg.querySelector('#lgclipr');
 const S=1.2292,TX=6.0,CX=TX+75*S,R=15*S,D=785.8-TX-140*S+8,FR=TX+142*S,W=845.8;
 const ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
 let x=0,dir=1;
 function draw(){const bob=Math.abs(Math.sin(x/9))*-1.6;
  car.setAttribute('transform',`translate(${x} ${bob}) translate(${CX} 0) scale(${dir} 1) translate(${-CX} 0)`);
  const a=(x/R)*57.2958*dir;wh.forEach(w=>{const c=+w.dataset.c;w.setAttribute('transform',`rotate(${a} ${c} 78)`)});
  const cut=FR+x;clip.setAttribute('x',x>1?cut:-20);clip.setAttribute('width',W)}
 function tween(from,to,ms){return new Promise(res=>{const t0=performance.now();(function f(n){const k=Math.min(1,(n-t0)/ms);x=from+(to-from)*ease(k);draw();k<1?requestAnimationFrame(f):res()})(t0)})}
 const wait=ms=>new Promise(r=>setTimeout(r,ms));
 async function flip(to){const from=dir,t0=performance.now();await new Promise(res=>{(function f(n){const k=Math.min(1,(n-t0)/260);dir=from+(to-from)*k;if(Math.abs(dir)<.04)dir=.04*Math.sign(to);draw();k<1?requestAnimationFrame(f):res()})(t0)});dir=to;draw()}
 async function tur(){if(document.hidden)return;await tween(0,D,2200);await wait(350);await flip(-1);await tween(D,0,2000);await flip(1)}
 draw();(async()=>{await wait(3500);for(;;){await tur();await wait(11000)}})();
})();
/* menü (mobil) */
(function(){const b=document.getElementById('burger'),h=document.getElementById('hdr');if(!b||!h)return;
 b.addEventListener('click',()=>{const o=h.classList.toggle('open');b.setAttribute('aria-expanded',String(o))});
 document.querySelectorAll('#nav a').forEach(a=>a.addEventListener('click',()=>{h.classList.remove('open');b.setAttribute('aria-expanded','false')}))})();
