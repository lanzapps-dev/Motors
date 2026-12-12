// Fotografía cada sección de una página de la marca (los usos del logo, o las
// pantallas con la línea de color), una imagen por sección.
// Uso: node foto_usos.cjs <página.html> <carpeta-de-salida> [escala] [primero]
// Con escala 2 salen a doble resolución (2400 px de ancho), para mirar de cerca.
// «primero» es el número de la primera imagen (por omisión, 0): las pantallas
// empiezan en el 7 para seguir a los usos del logo sin pisarlos.
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');
(async () => {
  const [pagina, salida, escala, primero] = process.argv.slice(2);
  if (!pagina || !salida) {
    console.error('Uso: node foto_usos.cjs <página.html> <carpeta-de-salida> [escala] [primero]');
    process.exit(1);
  }
  const desde = Number(primero || 0);
  fs.mkdirSync(salida, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 900 }, deviceScaleFactor: Number(escala || 1) });
  await p.goto('file://' + path.resolve(pagina));
  await p.evaluate(() => document.fonts.ready);
  const secs = await p.$$('section');
  for (let i = 0; i < secs.length; i++) {
    await secs[i].screenshot({ path: path.join(salida, `uso-${desde + i}.png`) });
  }
  await b.close();
  console.log('listo', secs.length);
})();
