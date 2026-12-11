# La marca: los archivos del logo.

**Lo que hay aquí es una propuesta** (11 dic 2026): la placa de origen, que
espera el sí del dueño (`docs/logo.md`). Con su sí, los archivos finales van a
`marca/logo/`.

- `propuesta/` — el logo en SVG, un formato de dibujo que se ve nítido en
  cualquier tamaño: `motorigen-horizontal.svg`, `motorigen-vertical.svg`,
  `motorigen-compacto.svg`, `motorigen-simbolo.svg` y `motorigen-nombre.svg`.
  Y `usos/`, una imagen por uso: la hoja del logo, la placa sobre el motor, el
  celular, la camisa, la puerta del taller aliado, la página web y la caja de
  importación.
- `herramientas/` — los programas que dibujan todo eso:
  - `logo_svg.py` dibuja el logo con las letras de `letras/` convertidas en
    trazos y lo guarda en `propuesta/`.
  - `kern.py` lee de la letra el espacio entre cada par de letras.
  - `usos.py` arma una página con los siete usos.
  - `foto_usos.cjs` fotografía esa página, una imagen por uso.
- `letras/` — la letra Barlow (Barlow Semi Condensed y Barlow) con su
  licencia, la SIL Open Font License 1.1 (`OFL.txt`): se puede usar, modificar
  y repartir, también en un logo comercial, sin pagar.

## Cómo volver a sacarlos.

Hace falta Python 3 con fontTools (`pip install fonttools`) y, para las
imágenes, Node con Playwright (en las sesiones en la nube de Claude Code,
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

Con `2` en lugar de `1` al final, las imágenes salen a doble resolución (2400
píxeles de ancho), para mirarlas de cerca.
