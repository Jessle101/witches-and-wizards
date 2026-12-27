// Opens a built desktop app, waits for the game and takes a picture: node desktop.js "<program>" picture.png
const {spawn}=require('child_process'),fs=require('fs');const [,,exe,out,...more]=process.argv;
const p=spawn(exe,['--remote-debugging-port=9333',...more],{stdio:'inherit'}),wait=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{let page;for(let i=0;i<60&&!page;i++){await wait(1000);page=await fetch('http://127.0.0.1:9333/json').then(r=>r.json()).then(l=>l.find(x=>x.type==='page')).catch(()=>{})}
 const ws=new WebSocket(page.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let n=0;const send=(method,params={})=>new Promise(r=>{const id=++n;ws.addEventListener('message',function f(e){const m=JSON.parse(e.data);if(m.id===id){ws.removeEventListener('message',f);r(m.result)}});ws.send(JSON.stringify({id,method,params}))});
 const js=async x=>(await send('Runtime.evaluate',{expression:x,returnByValue:true,awaitPromise:true})).result.value;
 let ok=false;for(let i=0;i<30&&!ok;i++){await wait(1000);ok=await js("!!document.querySelector('canvas')")}await wait(2500);
 console.log('game shown:',ok,'|',await js("location.href+' secure='+isSecureContext+' '+(document.querySelector('#text')?.textContent||'')"));
 console.log('login server:',await js("fetch('https://swqddtrgnvhjjuehucfh.supabase.co/auth/v1/health').then(r=>r.status,e=>String(e))"));
 fs.writeFileSync(out,Buffer.from((await send('Page.captureScreenshot',{format:'png'})).data,'base64'));p.kill();process.exit(ok?0:1)})().catch(e=>{console.error(e);p.kill();process.exit(1)})
