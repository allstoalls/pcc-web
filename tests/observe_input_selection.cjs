'use strict';

// Read only the offsets and direction of synthetic controls in an inert page.
const fs = require('node:fs');
const path = require('node:path');
const {app, BrowserWindow} = require('electron');
const home = fs.mkdtempSync(path.join(require('node:os').tmpdir(), 'input-selection-'));
app.setPath('userData',home);
app.disableHardwareAcceleration();
app.once('quit',()=>fs.rmSync(home,{recursive:true,force:true}));
const timer=setTimeout(()=>app.exit(2),15000);
app.whenReady().then(async()=>{
  const window=new BrowserWindow({show:false,webPreferences:{
    sandbox:true,contextIsolation:true,nodeIntegration:false,webSecurity:true,
  }});
  const wc=window.webContents;
  wc.session.webRequest.onBeforeRequest((request,complete)=>{
    complete({cancel:!request.url.startsWith('data:text/html,')});
  });
  await window.loadURL('data:text/html,<title>Input selection</title>');
  const observe=()=>{
    const cases={};
    for (const type of ['text','password','file']) {
      const element=document.createElement('input');
      element.type=type;
      const trace=cases[type]={};
      function sample(key) {
        trace[key]=[element.selectionStart,element.selectionEnd,element.selectionDirection];
      }
      const apply=(key,fn)=>{
        try {fn();sample(key);} catch (error) {trace[key]=[error.name,error.message];}
      };
      sample('new');
      if(type==='file'){
        apply('setStart',()=>{element.selectionStart=0;});
        apply('range',()=>element.setSelectionRange(0,1));
        apply('select',()=>element.select());
        continue;
      }
      element.setAttribute('value','A😀B');
      sample('default');
      element.setSelectionRange(1,1,'backward');
      sample('detached');
      element.setSelectionRange(0,0);
      document.body.append(element);
      element.focus();
      sample('focus');
      element.value='a😀bc';
      sample('assign');
      element.setSelectionRange(1,3,'backward');
      sample('chosen');
      element.value='a😀bc';
      sample('same');
      element.selectionStart=4;
      sample('startAfter');
      element.selectionDirection='backward';
      sample('collapsedBackward');
      element.selectionEnd=2;
      sample('endBefore');
      element.selectionDirection='unknown';
      sample('direction');
      element.setSelectionRange(-1,8,'forward');
      sample('clamped');
      element.selectionStart=null;
      sample('nullable');
      element.value='A\r\n😀';
      sample('changed');
      element.setSelectionRange(2,1,'backward');
      sample('reversed');
      element.select();
      sample('select');
      element.setSelectionRange(0,2);
      sample('omitted');
      element.setSelectionRange(1,2,'backward');
      sample('surrogate');
      element.selectionStart=0;
      sample('extend');
      apply('arity',()=>element.setSelectionRange(1));
      element.type='file';
      sample('file');
      element.remove();
    }
    return cases;
  };
  const cases=await wc.executeJavaScript('('+observe.toString()+')()');
  console.log(JSON.stringify({electron:process.versions.electron,platform:process.platform,cases}));
  clearTimeout(timer);
  window.destroy();
  app.quit();
}).catch(error=>{console.error(error);app.exit(1);});
