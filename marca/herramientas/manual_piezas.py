# Las piezas del manual de marca de Motorigen (16 dic 2026; docs/manual.md):
# la fuente de la marca leída una vez, la hoja de estilos de las páginas, el
# marco de cada página y lo que se repite (las muestras de color, el logo en
# sus versiones, las reglas). Las piezas de la luz —la lámpara, el semáforo, el
# tablero de los testigos— son las de las pantallas aprobadas el 16 dic
# (pantallas_luz.py), para que el manual enseñe exactamente lo que se aprobó.
import os, sys, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from logo_svg import horizontal, compacto, vertical, simbolo, bloque, n, S_DESC
from pantallas_luz import (lampara, semaforo, tablero, luz_foto, qr, ICONO, NOMBRE,
                           PLAY, CAMARA, PIN, SELLO, CSS as CSS_PANTALLAS)

FUENTE = json.load(open(os.path.join(AQUI, '..', 'tokens', 'motorigen.json'), encoding='utf-8'))
C = {k: v['hex'] for k, v in FUENTE['color'].items()}
LUZ = FUENTE['luz']
for k, v in LUZ.items():
    C['luz-' + k] = v['hex']
VERSION = 'Versión 1 · 16 de diciembre de 2026'

# ---------------------------------------------------------------- las cuentas del color
def rgb(hexa):
    h = hexa.lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def cmyk(hexa):
    """El CMYK de partida, sin perfil de color: la imprenta lo ajusta con su prueba."""
    r, g, b = (v / 255 for v in rgb(hexa))
    k = 1 - max(r, g, b)
    if k >= 1:
        return (0, 0, 0, 100)
    return tuple(round(v * 100) for v in ((1 - r - k) / (1 - k), (1 - g - k) / (1 - k), (1 - b - k) / (1 - k), k))


def contraste(a, b):
    """El contraste de dos colores, como lo cuenta la norma de accesibilidad (WCAG)."""
    def lum(hexa):
        def canal(v):
            v /= 255
            return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
        r, g, bb = (canal(v) for v in rgb(hexa))
        return 0.2126 * r + 0.7152 * g + 0.0722 * bb
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return f'{(la + 0.05) / (lb + 0.05):.1f}'.replace('.', ',') + ' a 1'


# ---------------------------------------------------------------- el logo
def _svg(cont, vb, ancho=None, alto=None, clase='logo'):
    x, y, w, h = vb
    if ancho is None:
        ancho = alto * w / h
    alto = ancho * h / w
    return (f'<svg class="{clase}" viewBox="{n(x)} {n(y)} {n(w)} {n(h)}" width="{n(ancho)}" '
            f'height="{n(alto)}" aria-hidden="true">{cont}</svg>')


def _caja(tipo, tinta):
    """El dibujo y su caja (x, y, ancho, alto) de cada versión del logo."""
    if tipo == 'horizontal':
        c, w, h = horizontal(tinta)
        return c, (0, 0, w, h)
    if tipo == 'compacta':
        c, w, h = compacto(tinta)
        return c, (0, -60, w, h + 60)
    if tipo == 'vertical':
        c, w, h = vertical(tinta)
        return c, (0, 0, w, h)
    if tipo == 'nombre':
        d_nom, d_desc, w = bloque(0, 700, 1000)
        return (f'<path fill="{tinta}" fill-rule="evenodd" d="{d_nom}"/><path fill="{tinta}" d="{d_desc}"/>',
                (0, 0, w, 1000))
    pl, o = simbolo(0, 0, 1000)
    return f'<path fill="{tinta}" fill-rule="evenodd" d="{pl}{o}"/>', (0, 0, 1000, 1000)


def logo(tipo, tinta=None, ancho=None, alto=None):
    c, vb = _caja(tipo, tinta or C['grafito'])
    return _svg(c, vb, ancho, alto)


# Lo que mide cada versión, en las unidades del dibujo, para sacar su tamaño
# más pequeño de la regla de la letra: el descriptor tiene que leerse.
CAP = 700                      # la altura de las mayúsculas de Barlow, en sus unidades
CAP_DESCRIPTOR = CAP * S_DESC  # el descriptor va a la cuarta parte del nombre


def minimos():
    """El ancho más pequeño de cada versión, en píxeles y en milímetros."""
    lg = FUENTE['logo']
    salida = {}
    for tipo in ('horizontal', 'vertical', 'nombre', 'compacta', 'simbolo'):
        _, (_, _, w, h) = _caja(tipo, '#000')
        if tipo == 'simbolo':
            salida[tipo] = (lg['simbolo_minimo_px'], lg['simbolo_minimo_mm'])
            continue
        if tipo == 'compacta':
            px, mm = lg['nombre_minimo_px'] / CAP, lg['nombre_minimo_mm'] / CAP
        else:
            px, mm = lg['descriptor_minimo_px'] / CAP_DESCRIPTOR, lg['descriptor_minimo_mm'] / CAP_DESCRIPTOR
        salida[tipo] = (round(w * px), round(w * mm))
    return salida


# ---------------------------------------------------------------- las fuentes y la hoja
FUENTES = ''.join(
    f"@font-face{{font-family:'{d['familia']}';font-weight:{peso};src:url(../letras/{archivo})}}"
    for d in FUENTE['letra'].values() for peso, archivo in d['pesos'].items())

RAIZ = ':root{' + ''.join(f'--{k}:{v};' for k, v in C.items()) + '}'

CSS = '''
@page{size:297mm 210mm;margin:0}
*,*:before,*:after{box-sizing:border-box}
html{background:#cfccc5}
body{margin:0;padding:24px 0;font-family:'Barlow',sans-serif;color:var(--grafito);font-variant-numeric:tabular-nums;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pagina{position:relative;width:297mm;height:210mm;margin:0 auto 24px;background:#fff;overflow:hidden;padding:13mm 16mm 17mm;display:flex;flex-direction:column;box-shadow:0 2px 14px rgba(0,0,0,.16)}
@media print{html{background:none}body{padding:0}.pagina{margin:0;box-shadow:none;break-after:page}}
.pagina.oscura{background:var(--grafito);color:#fff}
.pagina.aluminio{background:var(--aluminio)}
.pagina>header{display:flex;align-items:center;gap:12px;margin:0 0 7mm}
.pagina>header .num{font:700 13px 'Barlow Semi Condensed';background:var(--grafito);color:#fff;padding:3px 9px 2px;clip-path:polygon(7px 0,100% 0,100% 100%,0 100%,0 7px)}
.pagina>header h2{font:700 30px/1.1 'Barlow Semi Condensed';margin:0;letter-spacing:.2px}
.pagina>header .parte{margin-left:auto;font:600 11px 'Barlow';color:var(--texto2);letter-spacing:1.2px;text-transform:uppercase}
.pagina>footer{position:absolute;left:16mm;right:16mm;bottom:7mm;display:flex;justify-content:space-between;align-items:center;font:500 10px 'Barlow';color:var(--texto2)}
.pagina.oscura>footer{color:#9AA3AB}
.cuerpo{flex:1;min-height:0;position:relative}
h3{font:700 19px/1.15 'Barlow Semi Condensed';margin:0 0 6px}
h4{font:700 14px/1.2 'Barlow Semi Condensed';margin:0 0 4px;letter-spacing:.2px}
p{margin:0}
.lead{font:500 17px/1.42 'Barlow';max-width:640px;text-wrap:pretty}
.texto{font:500 13px/1.45 'Barlow';color:#30353a;text-wrap:pretty}
.texto+.texto{margin-top:7px}
.nota{font:500 11px/1.4 'Barlow';color:var(--texto2);text-wrap:pretty}
.dato{font-family:'Barlow Semi Condensed';font-variant-numeric:tabular-nums}
.col2{display:grid;grid-template-columns:1fr 1fr;gap:9mm}
.col3{display:grid;grid-template-columns:repeat(3,1fr);gap:7mm}
.col4{display:grid;grid-template-columns:repeat(4,1fr);gap:5mm}
.reglas{list-style:none;margin:0;padding:0;display:grid;gap:7px}
.reglas li{position:relative;padding-left:20px;font:500 12.5px/1.4 'Barlow';color:#30353a;text-wrap:pretty}
.reglas li:before{content:'';position:absolute;left:0;top:5px;width:9px;height:9px;background:var(--petroleo);clip-path:polygon(3px 0,100% 0,100% 100%,0 100%,0 3px)}
.reglas b{color:var(--grafito)}
.recuadro{background:var(--aluminio);border-radius:8px;padding:14px 16px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px)}
.recuadro.blanco{background:#fff}
.recuadro.grafito{background:var(--grafito);color:#fff}
.etiqueta{font:600 10.5px 'Barlow';letter-spacing:1px;text-transform:uppercase;color:var(--texto2);margin-bottom:6px;display:block}
.muestra-texto{font-family:'Barlow';color:var(--grafito)}
.cuadro-logo{display:flex;align-items:center;justify-content:center;border-radius:8px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px)}
.pie-cuadro{font:500 11.5px/1.35 'Barlow';color:#30353a;margin-top:7px;text-wrap:pretty}
.pie-cuadro b{display:block;font:700 13px 'Barlow Semi Condensed';color:var(--grafito);margin-bottom:1px}
.chip{display:inline-flex;align-items:center;gap:6px;height:26px;padding:0 10px;font:600 12.5px 'Barlow';border-radius:5px;clip-path:polygon(6px 0,100% 0,100% 100%,0 100%,0 6px)}
.chip.lleno{background:var(--grafito);color:#fff}
.chip.petroleo{background:var(--petroleo);color:#fff}
.chip.claro{background:var(--petroleo-claro);color:var(--petroleo)}
.chip.contorno{background:var(--linea);padding:1.5px}
.chip.contorno>span{display:flex;align-items:center;height:100%;padding:0 9px;background:#fff;color:var(--grafito);border-radius:4px;clip-path:polygon(5px 0,100% 0,100% 100%,0 100%,0 5px)}
.indice{columns:2;column-gap:12mm;list-style:none;margin:0;padding:0}
.indice li{display:flex;align-items:baseline;gap:8px;break-inside:avoid;padding:5px 0;border-bottom:1px solid var(--linea);font:500 13px 'Barlow'}
.indice li b{font:700 13px 'Barlow Semi Condensed';width:22px;color:var(--petroleo)}
.indice li span{margin-left:auto;font:600 12px 'Barlow Semi Condensed';color:var(--texto2)}
.indice li.parte{border:0;padding:10px 0 3px;font:700 11px 'Barlow';letter-spacing:1.2px;text-transform:uppercase;color:var(--texto2)}
.mensaje{background:#fff;border-radius:8px;padding:10px 12px;box-shadow:0 1px 1.5px rgba(0,0,0,.12);font:500 13px/1.42 'Barlow';color:#1d2125;white-space:pre-line;text-wrap:pretty}
.mensaje .hueco{background:var(--petroleo-claro);color:var(--petroleo);border-radius:3px;padding:0 3px;font-weight:600}
.chat{background:#E9E4DC;border-radius:10px;padding:12px;display:grid;gap:8px;align-content:start}
.chat .quien{font:600 10.5px 'Barlow';letter-spacing:.8px;text-transform:uppercase;color:#6d6458}
'''

# Las piezas de la luz traen su hoja de las pantallas aprobadas; solo se toman
# sus reglas de la luz, los testigos, la foto y los botones, sin el marco de
# aquellas páginas (section, body).
CSS_LUZ = '\n'.join(l for l in CSS_PANTALLAS.split('\n')
                    if l.startswith(('.lampara', '.luz', '.semaforo', '.tablero', '.testigo',
                                     '.foto', '.boton', '.precio')))


def con_linea(estilo, corte, radio, contenido='', linea='var(--linea)', alto=None):
    """Un fondo claro con una línea de 1 px alrededor, también en la esquina
    cortada: un borde o un outline los recorta el clip-path. La de dentro se
    corta 0,59 px menos, para que la línea de la diagonal mida lo mismo."""
    a = f'height:{alto};' if alto else ''
    c2 = n(corte - 0.59)
    return (f'<div style="{a}padding:1px;background:{linea};border-radius:{radio}px;'
            f'clip-path:polygon({corte}px 0,100% 0,100% 100%,0 100%,0 {corte}px)">'
            f'<div style="height:100%;border-radius:{radio - 1}px;{estilo};'
            f'clip-path:polygon({c2}px 0,100% 0,100% 100%,0 100%,0 {c2}px)">{contenido}</div></div>')


def pagina(num, titulo, parte, cuerpo, clase='', pie=True):
    cab = (f'<header><span class="num">{num}</span><h2>{titulo}</h2>'
           f'<span class="parte">{parte}</span></header>') if titulo else ''
    piep = (f'<footer><span>Motorigen · Manual de marca · {VERSION}</span>'
            f'<span class="dato">{num}</span></footer>') if pie else ''
    return f'<section class="pagina {clase}">{cab}<div class="cuerpo">{cuerpo}</div>{piep}</section>'


def reglas(*items):
    return '<ul class="reglas">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def hueco(t):
    return f'<span class="hueco">{t}</span>'
