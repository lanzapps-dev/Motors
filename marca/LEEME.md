# La marca: el logo y su manual.

**El logo es la placa de origen**: el dueño la eligió el 16 dic 2026 entre
tres conceptos («si creo que la A es la mejor»; `docs/logo.md`). Lo que hay
aquí es la propuesta: el color quedó el mismo día, con la luz de cada motor
(`docs/estado.md`), y los archivos finales van a `marca/logo/` cuando el
abogado confirme el nombre.

- `propuesta/` — el logo en SVG, un formato de dibujo que se ve nítido en
  cualquier tamaño: `motorigen-horizontal.svg`, `motorigen-vertical.svg`,
  `motorigen-compacto.svg`, `motorigen-simbolo.svg` y `motorigen-nombre.svg`. Y
  `usos/`, una imagen por uso: la hoja del logo, la placa sobre el motor, el
  celular, la camisa, la puerta del taller aliado (vieja desde el 16 dic), la
  página web y la caja de importación. Y del 7 al 10, la primera línea de color
  y sus pantallas: la vitrina, la hoja de vida de un motor y el celular
  (`docs/linea.md`), a la que el dueño dijo «No» el 12 dic (`docs/estado.md`). Y
  del 11 al 16, la segunda versión, con la luz de cada motor y sus cuatro
  testigos, que pidió ver el 15 dic y aprobó el 16: la luz, la vitrina, la hoja
  de vida, el buscador de seriales, los repuestos cerca y el celular
  (`docs/estado.md` §5). Y el 17 y el 18, solo en imagen, el inicio de la página
  y del app con el radar de motores y la consulta por serial
  (`docs/decisiones.md`, 15 dic). Y del 19 al 24, los tres conceptos de logo que
  se le dieron a elegir —la placa de origen, la elegida; el bloque y la marca de
  embarque—, cada uno en su hoja, y los tres en la caja, en el motor y en la
  pantalla (`docs/logo.md`, «Los tres conceptos»). Y `inicio/`, las tres
  opciones del inicio que pidió el 17 dic —A, el tablero, la elegida ese día;
  B, el origen; C, la vitrina—: `index.html`, una sola página con las tres, para verlas animadas
  en el computador y en el celular, y `opcion-a.png`, `opcion-b.png` y
  `opcion-c.png`, su primera pantalla (`docs/decisiones.md`, 17 dic).
- `manual/` — **el manual de marca**, hecho el 16 dic 2026 como se aprobó
  (`docs/manual.md`): `index.html`, para verlo en el navegador, y
  `motorigen-manual.pdf`, el mismo en 28 hojas A4 acostadas, en dos partes —la
  marca y el día a día—. Y `plantillas/`: cada plantilla en PNG, a su tamaño
  real —la tarjeta de un motor, la foto «Separado», el recibo de la separación,
  la publicación de Marketplace, la foto de perfil y el certificado de
  garantía—, y `whatsapp.md`, los textos de WhatsApp para copiarlos.
  `plantillas.html` las tiene juntas.
- `tokens/` — la fuente de la marca: `motorigen.json` dice los colores, la luz
  y sus testigos, los tres precios, los estados de la venta, las letras, la
  escala, la esquina cortada y el tamaño más pequeño del logo. De él leen el
  manual, la página, el CRM y la app; `motorigen.css` es lo mismo en variables
  de CSS, y lo escribe el manual.
- `herramientas/` — los programas que dibujan todo eso:
  - `logo_svg.py` dibuja el logo con las letras de `letras/` convertidas en
    trazos y lo guarda en `propuesta/`.
  - `kern.py` lee de la letra el espacio entre cada par de letras.
  - `usos.py` arma una página con los siete usos.
  - `pantallas.py` arma otra con la línea de color y sus pantallas.
  - `pantallas_luz.py` arma la segunda versión, con la luz de cada motor, sin
    tocar la primera.
  - `pantallas_radar.py` arma el inicio de la página y del app, con el radar
    y la consulta, con las piezas y la hoja de `pantallas_luz.py`.
  - `conceptos.py` arma los tres conceptos de logo con las piezas de
    `logo_svg.py` y de `usos.py`, y corta la letra de plantilla con
    skia-pathops.
  - `foto_usos.cjs` fotografía cada página, una imagen por sección.
  - `manual.py` arma el manual con sus tres partes: `manual_piezas.py` (lo
    común: la hoja, los colores y el tamaño más pequeño del logo),
    `manual_marca.py` (la marca) y `manual_dia.py` (el día a día y las
    plantillas).
  - `manual_pdf.cjs` saca del manual el PDF y cada plantilla en PNG.
  - `inicio_opciones.py` arma las tres opciones del inicio en una sola página,
    con su mando y las letras dentro, con las piezas de `manual_piezas.py`,
    `pantallas_luz.py` y `pantallas_radar.py`.
  - `inicio_opciones.cjs` la fotografía quieta, en el computador y en el
    celular, y revisa que nada se salga de su ancho.
  - `inicio_imagenes.cjs` saca la primera pantalla de cada opción, e
    `inicio_imagenes.py` arma con ellas una imagen por opción.
- `letras/` — la letra Barlow (Barlow Semi Condensed y Barlow) con su
  licencia, la SIL Open Font License 1.1 (`OFL.txt`): se puede usar, modificar
  y repartir, también en un logo comercial, sin pagar.

## Cómo volver a sacarlos.

Hace falta Python 3 con fontTools (`pip install fonttools`) —y, para los
conceptos, skia-pathops (`pip install skia-pathops`)— y, para las imágenes,
Node con Playwright (en las sesiones en la nube de Claude Code,
Playwright ya viene instalado). Desde la carpeta `marca/herramientas/`, el
logo:

```bash
python3 logo_svg.py
```

La página con los usos:

```bash
python3 usos.py /tmp/motorigen-usos.html
```

Y sus imágenes:

```bash
node foto_usos.cjs /tmp/motorigen-usos.html ../propuesta/usos 1
```

Con `2` en lugar de `1` (la escala), las imágenes salen a doble resolución
(2400 píxeles de ancho), para mirarlas de cerca.

La página con la línea de color y sus pantallas:

```bash
python3 pantallas.py /tmp/motorigen-pantallas.html
```

Y sus imágenes, numeradas desde el 7 para seguir a los usos (el último número
es el de la primera):

```bash
node foto_usos.cjs /tmp/motorigen-pantallas.html ../propuesta/usos 1 7
```

La página con la luz de cada motor y sus pantallas, la segunda versión:

```bash
python3 pantallas_luz.py /tmp/motorigen-pantallas-luz.html
```

Y sus imágenes, desde el 11:

```bash
node foto_usos.cjs /tmp/motorigen-pantallas-luz.html ../propuesta/usos 1 11
```

El inicio de la página y del app, con el radar y la consulta:

```bash
python3 pantallas_radar.py /tmp/motorigen-pantallas-radar.html
```

Y sus imágenes, desde el 17:

```bash
node foto_usos.cjs /tmp/motorigen-pantallas-radar.html ../propuesta/usos 1 17
```

Los tres conceptos de logo:

```bash
python3 conceptos.py /tmp/motorigen-conceptos.html
```

Y sus imágenes, desde el 19:

```bash
node foto_usos.cjs /tmp/motorigen-conceptos.html ../propuesta/usos 1 19
```

El manual de marca, después de cambiar algo en `tokens/motorigen.json` o en
sus programas:

```bash
python3 manual.py
```

Y su PDF y sus plantillas en PNG (con una carpeta al final, además, una
captura de cada página, para mirarlas):

```bash
node manual_pdf.cjs
```

Las tres opciones del inicio, después de cambiar algo en `inicio_opciones.py`:

```bash
python3 inicio_opciones.py
```

Revisar que nada se salga (con una carpeta al final, además, una foto de cada
opción entera):

```bash
node inicio_opciones.cjs /tmp/motorigen-inicio-revision
```

Y sus imágenes, en `propuesta/inicio/`:

```bash
node inicio_imagenes.cjs /tmp/motorigen-inicio
```

```bash
python3 inicio_imagenes.py /tmp/motorigen-inicio
```
