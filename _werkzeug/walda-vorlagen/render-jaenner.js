const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const dir='/tmp/vl';
 for (const n of ['stimmung-jaenner','wellness','bingo']) { const p = await b.newPage({viewport:{width:794,height:1123}}); await p.goto('file://'+dir+'/'+n+'.html'); await p.waitForTimeout(400);
  await p.pdf({path: dir+'/out-'+n+'.pdf', format:'A4', printBackground:true}); await p.screenshot({path: dir+'/out-'+n+'.png'}); await p.close(); }
 for (const n of ['langsam','einesache']) { const p = await b.newPage({viewport:{width:430,height:932}, deviceScaleFactor:3}); await p.goto('file://'+dir+'/hg-'+n+'.html'); await p.waitForTimeout(300); await p.screenshot({path: dir+'/out-hg-'+n+'.png'}); await p.close(); }
 await b.close(); })();
