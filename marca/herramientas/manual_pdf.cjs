// Saca, del manual de marca que escribe manual.py:
//   - el PDF, marca/manual/motorigen-manual.pdf (cada página, A4 acostada);
//   - cada plantilla en PNG, a su tamaño real, en marca/manual/plantillas/;
//   - con una carpeta como argumento, una captura de cada página, para mirarlas.
// Uso: node manual_pdf.cjs [carpeta-de-capturas]
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');
(async () => {
  const dir = path.resolve(__dirname, '..', 'manual');
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.join(dir, 'index.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(dir, 'motorigen-manual.pdf'), printBackground: true, preferCSSPageSize: true });
  const q = await b.newPage({ viewport: { width: 1200, height: 900 }, deviceScaleFactor: 1 });
  await q.goto('file://' + path.join(dir, 'plantillas.html'));
  await q.evaluate(() => document.fonts.ready);
  let hechas = 0;
  for (const el of await q.$$('[data-plantilla]')) {
    const nombre = await el.getAttribute('data-plantilla');
    await el.screenshot({ path: path.join(dir, 'plantillas', nombre + '.png') });
    hechas++;
  }
  const carpeta = process.argv[2];
  let paginas = 0;
  if (carpeta) {
    fs.mkdirSync(carpeta, { recursive: true });
    const r = await b.newPage({ viewport: { width: 1200, height: 900 }, deviceScaleFactor: 1 });
    await r.goto('file://' + path.join(dir, 'index.html'));
    await r.evaluate(() => document.fonts.ready);
    const secs = await r.$$('section.pagina');
    for (let i = 0; i < secs.length; i++) {
      await secs[i].screenshot({ path: path.join(carpeta, `pagina-${String(i + 1).padStart(2, '0')}.png`) });
      paginas++;
    }
  }
  await b.close();
  console.log('listo: el PDF,', hechas, 'plantillas', paginas ? `y ${paginas} capturas` : '');
})();
