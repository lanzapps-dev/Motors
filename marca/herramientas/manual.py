# El manual de marca de Motorigen (aprobado el 16 dic 2026; docs/manual.md).
# Junta las páginas de la marca (manual_marca.py) y las del día a día
# (manual_dia.py), las numera, arma el índice y escribe:
#   marca/manual/index.html       el manual, para verlo en la web y sacar el PDF
#   marca/manual/plantillas.html  cada plantilla a su tamaño real, para el PNG
#   marca/manual/plantillas/whatsapp.md  los textos de WhatsApp, para copiarlos
#   marca/tokens/motorigen.css    los colores de la fuente, para la página, el CRM y la app
# El PDF y los PNG los saca manual_pdf.cjs (ver marca/LEEME.md).
# Uso: python3 manual.py
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from manual_piezas import FUENTE, C, FUENTES, RAIZ, CSS, CSS_LUZ, pagina
import manual_marca as marca
import manual_dia as dia

MANUAL = os.path.join(AQUI, '..', 'manual')
TOKENS = os.path.join(AQUI, '..', 'tokens')


def armar():
    paginas = ([marca.portada, None] + marca.PAGINAS + dia.PAGINAS + [dia.contraportada])
    # Primero los títulos, para el índice; la página 2 es «Cómo se usa».
    hechas = []
    for i, f in enumerate(paginas):
        if f is None:
            hechas.append(None)
            continue
        hechas.append(f())
    indice, parte_antes = [], None
    for num, p in enumerate(hechas, 1):
        if not p or not p[0] or num == 2:
            continue
        titulo, parte = p[0], p[1]
        if parte and parte != parte_antes:
            indice.append(f'<li class="parte">{parte}</li>')
            parte_antes = parte
        indice.append(f'<li><b>{num:02d}</b>{titulo}<span></span></li>')
    hechas[1] = marca.como_se_usa('<ul class="indice">' + ''.join(indice) + '</ul>')
    html = []
    for num, (titulo, parte, cuerpo, clase) in enumerate(hechas, 1):
        pie = 'sin-pie' not in clase
        html.append(pagina(f'{num:02d}', titulo, parte, cuerpo, clase.replace('sin-pie', ''), pie))
    return html


def escribir():
    os.makedirs(os.path.join(MANUAL, 'plantillas'), exist_ok=True)
    paginas = armar()
    doc = ('<!doctype html><html lang="es"><meta charset="utf-8">'
           '<meta name="viewport" content="width=device-width,initial-scale=1">'
           '<title>Motorigen · Manual de marca</title>'
           f'<style>{FUENTES}{RAIZ}{CSS}{CSS_LUZ}{dia.CSS}</style>{"".join(paginas)}</html>')
    open(os.path.join(MANUAL, 'index.html'), 'w', encoding='utf-8').write(doc)
    reales = ('<!doctype html><html lang="es"><meta charset="utf-8"><title>Motorigen · plantillas</title>'
              f'<style>{FUENTES}{RAIZ}{CSS}{CSS_LUZ}{dia.CSS}body{{padding:0;background:#fff}}'
              f'[data-plantilla]{{margin:0 0 40px}}</style>{dia.plantillas_reales()}</html>')
    open(os.path.join(MANUAL, 'plantillas.html'), 'w', encoding='utf-8').write(reales)
    open(os.path.join(MANUAL, 'plantillas', 'whatsapp.md'), 'w', encoding='utf-8').write(dia.textos_whatsapp())
    css = ('/* Los colores de Motorigen, sacados de motorigen.json por manual.py: no se edita a mano. */\n'
           ':root{\n' + ''.join(f'  --{k}:{v};\n' for k, v in C.items()) + '}\n')
    open(os.path.join(TOKENS, 'motorigen.css'), 'w', encoding='utf-8').write(css)
    print('ok', len(paginas), 'páginas')


if __name__ == '__main__':
    escribir()
