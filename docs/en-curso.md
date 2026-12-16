# Lo que está a medias.

Lo que una sesión deja a medias para otra (`CLAUDE.md` §3). Se lee antes que
nada; lo que se termina se tacha aquí y va a su sitio, y cuando no queda nada,
el archivo se borra.

- **El manual de marca** (aprobado el 16 dic: `docs/manual.md`). Se está
  haciendo, una vez, con lo que dice la propuesta:
  - la fuente de la marca, `marca/tokens/motorigen.json` (los colores, la
    luz, los testigos, las letras, la escala, la esquina y el logo), de la
    que sale `marca/tokens/motorigen.css`;
  - el programa, `marca/herramientas/manual.py` (con sus piezas en
    `manual_piezas.py`, la marca en `manual_marca.py` y el día a día en
    `manual_dia.py`), que escribe `marca/manual/index.html` y
    `marca/manual/plantillas.html`;
  - `marca/herramientas/manual_pdf.cjs`, que saca el PDF
    (`marca/manual/motorigen-manual.pdf`) y cada plantilla en PNG
    (`marca/manual/plantillas/`), y los textos de WhatsApp para copiar
    (`marca/manual/plantillas/whatsapp.md`).
  Al terminar: mirar cada página en su captura, enviársela al dueño, y poner
  al día `marca/LEEME.md`, `CLAUDE.md` (§2 y el mapa), `docs/plan.md` §5 y
  el README.
