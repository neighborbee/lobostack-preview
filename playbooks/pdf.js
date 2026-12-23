const p=require('/Users/anthonylobosco/developer/lsshots/node_modules/puppeteer-core');
const fs=require('fs');const dir=__dirname;
const names={'00-how-to-sell-it':'How to sell it','01-new-in-the-seat':'Playbook 01 · New in the Seat','02-renewal-bill-check':'Playbook 02 · Renewal + Bill Check','03-warm-network':'Playbook 03 · Warm Network','04-msp-partners':'Playbook 04 · MSP Partners'};
(async()=>{const b=await p.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new'});
for(const [slug,name] of Object.entries(names)){
const g=await b.newPage();await g.goto('file://'+dir+'/'+slug+'.html',{waitUntil:'networkidle0',timeout:60000});await new Promise(r=>setTimeout(r,800));
const ft=`<div style="width:100%;padding:0 0.45in;font-family:Helvetica,Arial,sans-serif;font-size:8px;color:#4A5568;display:flex;justify-content:space-between"><span>LoboStack Sales Playbooks · ${name}</span><span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span><span style="color:#E8622C;font-weight:bold">Dec 22, 2026</span></div>`;
await g.pdf({path:dir+'/'+slug+'.pdf',format:'Letter',printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:ft});
await g.close();}
await b.close();})();
