// texto VISIBLE real (innerText) de una página en escritorio y móvil
const {chromium,devices}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const url=process.argv[2];
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const res={};
  for(const mode of ['desktop','movil']){
    const ctx=mode==='movil'?await b.newContext({...devices['iPhone 13']}):await b.newContext({viewport:{width:1440,height:900}});
    const p=await ctx.newPage(); await p.goto(url,{waitUntil:'load'}).catch(()=>{}); await p.waitForTimeout(1200);
    res[mode]=await p.evaluate(()=>document.body.innerText.split('\n').map(s=>s.trim()).filter(Boolean));
    await ctx.close();
  }
  const D=new Set(res.desktop), M=new Set(res.movil);
  console.log('### SOLO ESCRITORIO:'); res.desktop.filter(x=>!M.has(x)).forEach(x=>console.log('  '+x.slice(0,160)));
  console.log('### SOLO MÓVIL:'); res.movil.filter(x=>!D.has(x)).forEach(x=>console.log('  '+x.slice(0,160)));
  require('fs').writeFileSync(process.argv[3],res.desktop.join('\n'));
  require('fs').writeFileSync(process.argv[3].replace('.txt','.movil.txt'),res.movil.join('\n'));
  await b.close();
})();
