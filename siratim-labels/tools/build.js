// Builds print PDFs (vector, with bleed), 2x PNG previews and a client options sheet.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
// Usage: node build.js <config.json>  (dir, file, title, subtitle, options:[[slug,title,sub],...])
const conf = JSON.parse(fs.readFileSync(process.argv[2] || path.join(__dirname, 'team-saj.json'), 'utf8'));
const dir = path.resolve(__dirname, conf.dir);
const opts = conf.options;
(async () => {
  const b = await chromium.launch();
  for (const d of ['print-pdf','png']) fs.mkdirSync(`${dir}/${d}`, { recursive: true });
  const p = await b.newPage({ deviceScaleFactor: 2 });
  for (const [slug] of opts) {
    const svg = fs.readFileSync(`${dir}/svg/${slug}.svg`, 'utf8');
    await p.setContent(`<html><head><style>@page{size:8.11in 3.05in;margin:0}body{margin:0}svg{display:block}</style></head><body>${svg}</body></html>`);
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: `${dir}/print-pdf/${slug}.pdf`, width: '8.11in', height: '3.05in', printBackground: true, pageRanges: '1' });
    const prev = fs.readFileSync(`${dir}/preview-svg/${slug}.svg`, 'utf8').replace('width="7.86in" height="2.8in"', 'width="1572" height="560"');
    await p.setViewportSize({ width: 1572, height: 560 });
    await p.setContent(`<html><body style="margin:0">${prev}</body></html>`);
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: `${dir}/png/${slug}.png` });
  }
  const cards = opts.map(([slug, t, sub]) => `
   <div class="opt"><div class="row"><h2>${t}</h2><span>7.86" × 2.8" · 500ml</span></div>
   <div class="lbl">${fs.readFileSync(`${dir}/preview-svg/${slug}.svg`,'utf8').replace('width="7.86in" height="2.8in"','width="100%"')}</div>
   <p>${sub}</p></div>`).join('');
  await p.setContent(`<html><head><style>
   @page{size:A4;margin:0} body{margin:0;font-family:Montserrat;color:#1b1b1b}
   .page{width:210mm;height:297mm;box-sizing:border-box;padding:12mm 14mm;display:flex;flex-direction:column}
   header{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1.5px solid #111;padding-bottom:5mm;margin-bottom:5mm}
   h1{font-family:Oswald;font-weight:500;letter-spacing:1.5px;font-size:24px;margin:0}
   header p{margin:3px 0 0;font-size:10px;color:#666} .brand{font-family:'Cormorant Garamond';font-style:italic;font-size:15px;text-align:right}
   .brand b{display:block;font-family:Cinzel;font-style:normal;letter-spacing:3px;color:#9a7a3a;font-size:17px}
   .opt{margin-bottom:4.2mm} .row{display:flex;justify-content:space-between;align-items:baseline}
   h2{font-family:Oswald;font-weight:500;font-size:14px;margin:0 0 2mm} .row span{font-size:9px;color:#777}
   .lbl svg{display:block;box-shadow:0 2px 8px rgba(0,0,0,.18)} .opt p{font-size:9px;color:#666;margin:1.6mm 0 0}
   footer{margin-top:auto;border-top:1px solid #bbb;padding-top:3mm;display:flex;justify-content:space-between;font-size:8.5px;color:#666}
  </style></head><body><div class="page">
   <header><div><h1>${conf.title}</h1><p>${conf.subtitle}</p></div>
   <div class="brand">From <b>SIRATIM</b></div></header>
   ${cards}
   <footer><span>Processed &amp; Packed by Siratim · 0339-0101119</span><span>${conf.footnote}</span></footer>
  </div></body></html>`);
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: `${dir}/${conf.file}.pdf`, format: 'A4', printBackground: true });
  await p.setViewportSize({ width: 794, height: 1123 });
  await p.screenshot({ path: `${dir}/${conf.file}.png`, fullPage: true });
  await b.close();
})();
