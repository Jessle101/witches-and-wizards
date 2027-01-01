// Runs before the game. Takes over requestAnimationFrame so that a test can step the game itself, or let it run and time every frame.
(()=>{let s=20270101;Math.random=()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const real=window.requestAnimationFrame.bind(window);let q=new Map,id=1;const P=window.__p={mode:'real',log:[],seed:n=>{s=n},clock:0};
window.requestAnimationFrame=f=>{q.set(++id,f);return id};window.cancelAnimationFrame=i=>q.delete(i);
const run=t=>{const now=[...q.values()];q.clear();for(const f of now)f(t)};
let last=0;const loop=t=>{real(loop);if(P.mode!='real')return;const a=performance.now();run(t);P.log.push([t-last,performance.now()-a]);last=t};real(loop);
// n frames of ms each, as fast as possible. Gives the cost of each, painting included.
P.step=(n,ms=1000/60,flush=true)=>{const cv=document.getElementById('cv'),c=cv.getContext('2d'),mag=document.getElementById('mag'),out=[];for(let i=0;i<n;i++){P.clock+=ms;const a=performance.now();run(P.clock);const b=performance.now();if(flush){c.getImageData(0,0,1,1);if(mag&&!mag.hidden)mag.getContext('2d').getImageData(0,0,1,1);for(const k of ['cs','pr','ash','edge','talk']){const z=document.getElementById(k);if(z&&z.width>1&&z.offsetParent)z.getContext('2d').getImageData(0,0,1,1)}}out.push([b-a,performance.now()-b])}return out};
P.hold=()=>{P.mode='step';P.clock=performance.now()};P.free=()=>{P.mode='real';P.log=[];last=performance.now()};
// what a graphics chip would have to do: shapes, copies, changes of canvas
P.count=()=>{const C=CanvasRenderingContext2D.prototype,N=P.n={fill:0,stroke:0,text:0,img:0,fillRect:0,clip:0,grad:0,swap:0,area:0,read:0,bitmap:0,canvas:0,imgCanvas:0};let cur=null;const see=k=>{if(k.canvas!=cur){cur=k.canvas;N.swap++}};
 const w=(n,key,f)=>{const o=C[n];C[n]=function(...a){see(this);N[key]++;f&&f(this,a);return o.apply(this,a)}};w('fill','fill');w('stroke','stroke');w('fillText','text');w('strokeText','text');w('clip','clip');w('getImageData','read');
 w('fillRect','fillRect',(k,a)=>{const m=k.getTransform();N.area+=Math.min(k.canvas.width*k.canvas.height,Math.abs(a[2]*a[3]*(m.a*m.d-m.b*m.c)))});w('drawImage','img',(k,a)=>{const m=k.getTransform(),W=a.length>5?a[7]:a.length>3?a[3]:a[0].width,H=a.length>5?a[8]:a.length>3?a[4]:a[0].height;N.area+=Math.min(k.canvas.width*k.canvas.height,Math.abs(W*H*(m.a*m.d-m.b*m.c)));if(a[0] instanceof HTMLCanvasElement)N.imgCanvas++});
 for(const n of ['createRadialGradient','createLinearGradient']){const o=C[n];C[n]=function(...a){N.grad++;return o.apply(this,a)}}const b=window.createImageBitmap;window.createImageBitmap=(...a)=>{N.bitmap++;return b(...a)};const d=Object.getOwnPropertyDescriptor(HTMLCanvasElement.prototype,'width');Object.defineProperty(HTMLCanvasElement.prototype,'width',{...d,set(v){N.canvas++;d.set.call(this,v)}})}
})();
