'use strict';

// Native desktop reference. The document is inert and has no preload.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {app,BrowserWindow} = require('electron');
const work = fs.mkdtempSync(path.join(require('node:os').tmpdir(),'desktop-media-'));
app.setPath('userData', work);
app.disableHardwareAcceleration();
app.once('quit',()=>fs.rmSync(work,{recursive:true,force:true}));
const timer = setTimeout(()=>app.exit(2),15000);
app.whenReady().then(async()=>{
  const w=new BrowserWindow({show:false,webPreferences:{
    sandbox:true,contextIsolation:true,nodeIntegration:false,webSecurity:true,
  }});
  const wc=w.webContents;
  wc.session.webRequest.onBeforeRequest((request,complete)=>{
    complete({cancel:!request.url.startsWith('data:text/html,')});
  });
  await w.loadURL('data:text/html,<title>Media</title>');
  const measure=()=>{
    const features={};
    for (const [name,values] of [
      ['hover',['hover','none']],['any-hover',['hover','none']],
      ['pointer',['fine','coarse','none']],['any-pointer',['fine','coarse','none']],
      ['forced-colors',['active','none']],
    ]) {
      for (const value of ['', ...values]) {
        const query='('+name+(value?': '+value:'')+')';
        const sheet=document.createElement('style');
        sheet.textContent='@media '+query+' { main { --selected: yes } }';
        const target=document.createElement('main');
        document.body.append(sheet,target);
        const active=getComputedStyle(target).getPropertyValue('--selected').trim()==='yes';
        if (active!==matchMedia(query).matches) throw Error('Different media predicates');
        features[query]=active;
        sheet.remove();
        target.remove();
      }
    }
    const outer=document.createElement('main');
    outer.innerHTML='<section><b></b></section>text<span></span><aside></aside>';
    document.body.append(outer);
    const scope=outer.firstElementChild;
    const match=()=>[':has([data-control])',':has(> b[data-control])',
      ':has(+ span)',':has(+ aside)',':has(~ aside)',':has(+ span + aside)',
      ':has(aside, .inside)',':has(> section)'].map(s=>scope.matches(s));
    const before=match();
    scope.firstElementChild.setAttribute('data-control','');
    scope.firstElementChild.className='inside';
    return {features,before,after:match()};
  };
  const sample=await wc.executeJavaScript('('+measure.toString()+')()');
  assert.deepEqual(sample.before,[false,false,true,false,true,true,false,false]);
  assert.deepEqual(sample.after,[true,true,true,false,true,true,true,false]);
  console.log(JSON.stringify({electron:process.versions.electron,platform:process.platform,...sample}));
  clearTimeout(timer);
  w.destroy();
  app.quit();
}).catch(error=>{console.error(error);app.exit(1);});
