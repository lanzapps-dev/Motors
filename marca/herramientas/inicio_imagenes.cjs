// Fotografía la primera pantalla de cada opción del inicio (inicio_opciones.py),
// sin el mando y quieta en su final: en el computador (1440 × 900, al doble) y
// en el celular (390 × 844, al triple). Las fotos van a la carpeta que se le
// diga; con ellas, inicio_imagenes.py arma una imagen por opción.
// Uso: node inicio_imagenes.cjs [carpeta]
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');

const PAGINA = 'file://' + path.resolve(__dirname, '..', 'propuesta', 'inicio', 'index.html');
const CARPETA = process.argv[2] || '/tmp/motorigen-inicio';
// El mando no es parte del inicio, y sin él la barra de arriba vuelve a su sitio.
const SIN_MANDO = '.mando{display:none!important}.escenario{padding:0!important}body{--alto-mando:0px!important}';

(async () => {
  fs.mkdirSync(CARPETA, { recursive: true });
  const navegador = await chromium.launch();
  for (const [equipo, ancho, alto, escala] of [['computador', 1440, 900, 2], ['celular', 390, 844, 3]]) {
    const pagina = await navegador.newPage({ viewport: { width: ancho, height: alto }, deviceScaleFactor: escala });
    await pagina.emulateMedia({ reducedMotion: 'reduce' });
    for (const op of ['a', 'b', 'c']) {
      // Con otra consulta en la dirección, el navegador vuelve a cargar la página.
      await pagina.goto(PAGINA + '?' + op + equipo + '#' + op + '-quieto');
      await pagina.addStyleTag({ content: SIN_MANDO });
      await pagina.evaluate(() => document.fonts.ready);
      await pagina.waitForTimeout(300);
      await pagina.screenshot({ path: path.join(CARPETA, `${op}-${equipo}.png`) });
      console.log(`✓ ${op} · ${equipo}`);
    }
    await pagina.close();
  }
  await navegador.close();
})();
