// Fotografía las tres opciones del inicio (inicio_opciones.py), quietas en su
// final, en el computador (1440) y en el celular (390), y revisa que nada se
// salga de su ancho. Las fotos van a la carpeta que se le diga; sin carpeta,
// solo revisa.
// Uso: node inicio_opciones.cjs [carpeta]
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');

const PAGINA = 'file://' + path.resolve(__dirname, '..', 'propuesta', 'inicio', 'index.html');
const CARPETA = process.argv[2];
const EQUIPOS = [
  { nombre: 'computador', ancho: 1440, alto: 900 },
  { nombre: 'celular', ancho: 390, alto: 844 },
];

(async () => {
  const navegador = await chromium.launch();
  let problemas = 0;
  for (const eq of EQUIPOS) {
    const pagina = await navegador.newPage({ viewport: { width: eq.ancho, height: eq.alto }, deviceScaleFactor: 1 });
    // Quietas: sin el giro del radar, la foto no depende del instante.
    await pagina.emulateMedia({ reducedMotion: 'reduce' });
    for (const op of ['a', 'b', 'c']) {
      // Con otra consulta en la dirección, el navegador vuelve a cargar la página.
      await pagina.goto(PAGINA + '?' + op + '#' + op + '-quieto');
      // En el celular, el mando va abajo y fijo: en la foto de la página entera
      // quedaría encima de lo que pase por ahí. No es parte del inicio.
      if (eq.nombre === 'celular') {
        await pagina.addStyleTag({ content: '.mando{display:none!important}.escenario{padding-bottom:0!important}' });
      }
      await pagina.evaluate(() => document.fonts.ready);
      await pagina.waitForTimeout(300);
      // Lo que se sale: cualquier elemento del inicio más ancho que su página.
      const fuera = await pagina.evaluate(() => {
        const raiz = document.querySelector('.inicio');
        const ancho = raiz.getBoundingClientRect().right;
        const lista = [];
        raiz.querySelectorAll('*').forEach((el) => {
          const r = el.getBoundingClientRect();
          if (!r.width) return;
          // los carruseles del celular se deslizan: lo de dentro puede pasar del borde
          if (el.closest('.rejilla-modelos,.rejilla-motores,.marcas-tabs,.entradas-tabs,.modos,.anios')) return;
          // el haz del radar es un cuadrado girado dentro de un círculo: se ve redondo
          if (el.closest('.giro')) return;
          if (r.right > ancho + 1 || r.left < -1) {
            lista.push(`${el.tagName.toLowerCase()}.${[...el.classList].join('.')} (${Math.round(r.left)}–${Math.round(r.right)})`);
          }
        });
        return lista.slice(0, 12);
      });
      const ancho = await pagina.evaluate(() => document.documentElement.scrollWidth);
      if (ancho > eq.ancho || fuera.length) {
        problemas++;
        console.log(`✗ ${op} · ${eq.nombre}: ancho ${ancho}`, fuera);
      } else {
        console.log(`✓ ${op} · ${eq.nombre}: nada se sale`);
      }
      if (CARPETA) {
        fs.mkdirSync(CARPETA, { recursive: true });
        await pagina.screenshot({ path: path.join(CARPETA, `${op}-${eq.nombre}.png`), fullPage: true });
        await pagina.screenshot({ path: path.join(CARPETA, `${op}-${eq.nombre}-entrada.png`) });
      }
    }
    await pagina.close();
  }
  await navegador.close();
  process.exit(problemas ? 1 : 0);
})();
