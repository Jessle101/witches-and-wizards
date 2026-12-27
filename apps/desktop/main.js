// Shows the start page and the game, which are stored inside the app, at app://game/. Never change that address: saves live there.
const {app,BrowserWindow,Menu,net,protocol,session,shell}=require('electron'),path=require('path'),{pathToFileURL}=require('url');
const WWW=path.join(__dirname,'www'),HOME='app://game/index.html',DOWNLOADS='https://github.com/Jessle101/witches-and-wizards/releases',SITE='https://www.mystix.games';
protocol.registerSchemesAsPrivileged([{scheme:'app',privileges:{standard:true,secure:true,supportFetchAPI:true,stream:true}}]);
let win=null;
function open(){
  win=new BrowserWindow({width:1280,height:820,minWidth:360,minHeight:560,backgroundColor:'#17101f',autoHideMenuBar:true,title:'Witches and Wizards',
    icon:process.platform==='linux'?path.join(__dirname,'icon.png'):undefined,webPreferences:{sandbox:true,contextIsolation:true,nodeIntegration:false,autoplayPolicy:'no-user-gesture-required'}});
  win.webContents.setWindowOpenHandler(()=>({action:'deny'}));
  win.webContents.on('will-navigate',(e,url)=>{if(url.startsWith('app://game/'))return;e.preventDefault();if(url.startsWith(DOWNLOADS)||url===SITE||url.startsWith(SITE+'/'))shell.openExternal(url)});
  win.on('closed',()=>win=null);
  win.loadURL(HOME)}
if(!app.requestSingleInstanceLock())app.quit();
else{
  app.on('second-instance',()=>{if(win){if(win.isMinimized())win.restore();win.focus()}});
  app.on('window-all-closed',()=>app.quit());
  app.whenReady().then(()=>{
    protocol.handle('app',r=>{const u=new URL(r.url),f=path.join(WWW,decodeURIComponent(u.pathname));
      return u.host==='game'&&f.startsWith(WWW+path.sep)?net.fetch(pathToFileURL(f).toString()):new Response('',{status:404})});
    session.defaultSession.setPermissionRequestHandler((w,what,answer)=>answer(what==='fullscreen'));
    Menu.setApplicationMenu(Menu.buildFromTemplate([...(process.platform==='darwin'?[{role:'appMenu'}]:[]),{role:'editMenu'},{label:'View',submenu:[{role:'togglefullscreen'},{role:'resetZoom'},{role:'zoomIn'},{role:'zoomOut'}]},{role:'windowMenu'}]));
    open()})}
