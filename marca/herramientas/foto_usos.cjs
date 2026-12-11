// Fotografía cada sección de la página de usos del logo, una imagen por uso.
// Uso: node foto_usos.cjs <página.html> <carpeta-de-salida> [escala]
// Con escala 2 salen a doble resolución (2400 px de ancho), para mirar de cerca.
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');
(async () => {
  const [pagina, salida, escala] = process.argv.slice(2);
  if (!pagina || !salida) {
    console.error('Uso: node foto_usos.cjs <página.html> <carpeta-de-salida> [escala]');
    process.exit(1);
  }
  fs.mkdirSync(salida, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 900 }, deviceScaleFactor: Number(escala || 1) });
  await p.goto('file://' + path.resolve(pagina));
  await p.evaluate(() => document.fonts.ready);
  const secs = await p.$$('section');
  for (let i = 0; i < secs.length; i++) {
    await secs[i].screenshot({ path: path.join(salida, `uso-${i}.png`) });
  }
  await b.close();
  console.log('listo', secs.length);
})();
