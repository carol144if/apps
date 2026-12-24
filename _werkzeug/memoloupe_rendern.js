// Übungsblatt (PDF, 2 Seiten A4) und Vorschaubild zum Teilen für memoloupe/ erzeugen.
// Aufruf im Hauptordner: node _werkzeug/memoloupe_rendern.js   (braucht Playwright)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const web = path.resolve(__dirname, '../memoloupe');
const orte = [
  ['w0', 'An der Haustür', 'Karotten', 'Karotten mit wilden grünen Haaren.'],
  ['w1', 'Im Flur', 'Tee', 'Eine Teekanne, die pfeift.'],
  ['w2', 'In der Küche', 'Schokolade', 'Eine Tafel Schokolade, so groß wie eine Tür.'],
  ['w3', 'Im Wohnzimmer', 'Zitronen', 'Zitronen, so sauer, dass Sie das Gesicht verziehen.'],
  ['w4', 'Auf dem Bett', 'Kekse', 'Kekse, aus denen Krümel rieseln.'],
];
const schrift = `
@font-face{font-family:G;font-weight:800;src:url(schrift/gabarito-800.woff2)}
@font-face{font-family:A;font-weight:400;src:url(schrift/atkinson-400.woff2)}
@font-face{font-family:A;font-weight:700;src:url(schrift/atkinson-700.woff2)}
*{box-sizing:border-box;margin:0}body{font-family:A;color:#17202e}h1,h2{font-family:G;line-height:1.05;letter-spacing:-.01em}`;
const blatt = `<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Memoloupe: Übungsblatt „Fünf Dinge, fünf Orte“</title><style>${schrift}
@page{size:A4;margin:0}section{width:210mm;height:297mm;padding:14mm 16mm 12mm;display:flex;flex-direction:column;break-after:page}section:last-child{break-after:auto}
h1{font-size:30pt}.vor{font-size:14.5pt;line-height:1.4;margin:3mm 0 5mm;max-width:165mm}
ol{list-style:none;padding:0;flex:1;display:grid;grid-template-rows:repeat(5,1fr);gap:3.5mm}li{display:grid;grid-template-columns:44mm 1fr;gap:8mm;align-items:center;min-height:0}
li img{width:44mm;height:41mm;object-fit:cover;object-position:50% 100%;border-radius:5mm}h2{font-size:24pt;margin:.5mm 0 1mm}li p{font-size:14.5pt;line-height:1.35}
.linie{border-bottom:.5mm solid #17202e;height:13mm}footer{display:flex;align-items:center;gap:4mm;font-size:12pt;margin-top:5mm}footer img{width:11mm;border-radius:2.5mm}</style></head><body>
<section><h1>Fünf Dinge, fünf Orte</h1><p class="vor">Seite 1: Gehen Sie in Gedanken durch die Wohnung. Schauen Sie jedes Bild in Ruhe an und lesen Sie den Satz dazu. Dann drehen Sie das Blatt um.</p>
<ol>${orte.map(([b, o, d, s]) => `<li><img src="bilder/wohnung-${b}.webp" alt=""><div><p>${o}</p><h2>${d}</h2><p>${s}</p></div></li>`).join('')}</ol>
<footer><img src="symbol.png" alt=""><span>Merktricks für den Alltag: <b>memoloupe.lupenapps.com</b></span></footer></section>
<section><h1>Und jetzt aus dem Kopf</h1><p class="vor">Seite 2: Gehen Sie den Weg noch einmal. Was lag an jedem Ort? Nehmen Sie sich Zeit. Danach vergleichen Sie mit Seite 1.</p>
<ol>${orte.map(([b, o]) => `<li><img src="bilder/wohnung-${b}-leer.webp" alt=""><div><h2>${o}</h2><div class="linie"></div></div></li>`).join('')}</ol>
<footer><img src="symbol.png" alt=""><span>Merktricks für den Alltag: <b>memoloupe.lupenapps.com</b></span></footer></section></body></html>`;
const teilen = `<!doctype html><html lang="de"><head><meta charset="utf-8"><style>${schrift}
body{width:1200px;height:630px;background:#9dc382;position:relative;overflow:hidden}h1{position:absolute;left:72px;top:150px;font-size:104px}
p{position:absolute;left:76px;top:396px;font-size:36px;line-height:1.35;width:520px}img{position:absolute;right:-10px;bottom:-22px;width:610px}</style></head><body>
<h1>Merken ist<br>ein Trick.</h1><p>Memoloupe: die App mit Merktricks für den Alltag</p><img src="bilder/memo-gross-tag.webp" alt=""></body></html>`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  const laden = async (inhalt) => {
    const datei = path.join(web, '_tmp.html');
    fs.writeFileSync(datei, inhalt);
    await p.goto('file://' + datei, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    fs.unlinkSync(datei);
  };
  await laden(blatt);
  await p.pdf({ path: path.join(web, 'memoloupe-uebungsblatt.pdf'), preferCSSPageSize: true, printBackground: true, tagged: true });
  await laden(teilen);
  await p.screenshot({ path: path.join(web, 'bilder/teilen.png') });
  await b.close();
})();
