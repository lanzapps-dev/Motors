# Los tres conceptos del logo de Motorigen, para que el dueño elija (16 dic 2026).
# A · La placa de origen: lo que el motor lleva remachado (el logo de logo_svg.py).
# B · El bloque: lo que el motor lleva grabado (el número, con punzones).
# C · La marca de embarque: lo que la caja lleva pintado al salir de su país.
# Los tres con la misma letra (Barlow) y los mismos colores, para que se compare
# la idea y no el color. Genera la página con las láminas 19 a 24; foto_usos.cjs
# la fotografía (ver marca/LEEME.md).
# Uso: python3 conceptos.py [ruta-del-html]   (por omisión, en la carpeta temporal)
import os, sys, tempfile
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import pathops
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from logo_svg import (Fuente, NOMBRE, DESCRIPTOR, n, horizontal, compacto, simbolo, placa,
                      o_del_origen, TRACK_NOMBRE, TEXTO_DESC, S_DESC, lados)
from kern import kern

# ---------------------------------------------------------------------------
# Herramientas de trazo: las letras como caminos que se pueden cortar y unir.
# ---------------------------------------------------------------------------
ANCHA = Fuente('Barlow-Bold.ttf')          # la Barlow de ancho normal, para el bloque

def _camino(fuente, letra):
    p = pathops.Path()
    fuente.gs[fuente.glifo(letra)].draw(p.getPen(glyphSet=fuente.gs))   # la É viene armada
    return p

def _rect(x0, y0, x1, y1):
    p = pathops.Path(); pen = p.getPen()
    pen.moveTo((x0, y0)); pen.lineTo((x1, y0)); pen.lineTo((x1, y1)); pen.lineTo((x0, y1)); pen.closePath()
    return p

def _a_svg(p, x=0, base=0, s=1.0):
    """Un camino en unidades de la letra (y hacia arriba) a un d de SVG (y hacia abajo)."""
    pen = SVGPathPen(None, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
    p.draw(TransformPen(pen, (s, 0, 0, -s, x, base)))
    return pen.getCommands()

def _union(caminos):
    total = pathops.Path()
    for c in caminos:
        total = pathops.op(total, c, pathops.PathOp.UNION)
    return total

def _mover(p, dx, dy=0):
    q = pathops.Path()
    p.draw(TransformPen(q.getPen(), (1, 0, 0, 1, dx, dy)))
    return q

def posiciones(fuente, texto, track=0):
    """Dónde empieza cada letra de una línea, con el kerning de la letra (como Fuente.linea)."""
    pos, salida = 0, []
    for i, letra in enumerate(texto):
        salida.append((letra, pos))
        pos += fuente.avance(letra)
        if i < len(texto) - 1:
            sig = texto[i + 1]
            if letra != ' ' and sig != ' ':
                pos += kern(fuente.f, fuente.kt, fuente.glifo(letra), fuente.glifo(sig))
            pos += track
    return salida, pos

# ---------------------------------------------------------------------------
# C · La marca de embarque: la letra cortada en plantilla.
# Una plantilla de lámina no puede tener islas: el centro de la O se caería.
# Por eso lleva «puentes», y aquí van SOLO donde la plantilla los necesita
# (el centro de cada letra cerrada), ninguno de adorno.
# ---------------------------------------------------------------------------
CON_TALLO = set('BDPR')     # el puente va pegado al tallo, como en las plantillas de siempre
DOS_PUENTES = set('O0QD')   # arriba y abajo: la O queda en dos mitades firmes
_huecos = {}

def huecos(fuente, letra):
    """Las cajas de los huecos cerrados de una letra: los contornos que caen dentro de otro."""
    clave = (id(fuente), letra)
    if clave not in _huecos:
        cs = [c.bounds for c in _camino(fuente, letra).contours]
        dentro = lambda a, b: a != b and a[0] > b[0] and a[1] > b[1] and a[2] < b[2] and a[3] < b[3]
        _huecos[clave] = [a for a in cs if any(dentro(a, b) for b in cs)]
    return _huecos[clave]

def letra_esten(fuente, letra, puente):
    """La letra con sus puentes, en unidades de la letra."""
    p = _camino(fuente, letra)
    for (x0, y0, x1, y1) in huecos(fuente, letra):
        if letra in CON_TALLO:
            a, b = x0 - 1, x0 + puente
        else:
            cx = (x0 + x1) / 2
            a, b = cx - puente / 2, cx + puente / 2
        p = pathops.op(p, _rect(a, y1 - 2, b, 800), pathops.PathOp.DIFFERENCE)
        if letra in DOS_PUENTES:
            p = pathops.op(p, _rect(a, -100, b, y0 + 2), pathops.PathOp.DIFFERENCE)
    return p

def linea_esten(fuente, texto, x, base, s=1.0, track=0, puente=54):
    """Una línea entera en plantilla. Devuelve (d, ancho)."""
    lugares, ancho = posiciones(fuente, texto, track)
    caminos = [_mover(letra_esten(fuente, l, puente), px) for l, px in lugares if l != ' ']
    return _a_svg(_union(caminos), x, base, s), ancho * s

PUENTE_NOMBRE = 54          # un poco más de un tercio del tallo (141)
PUENTE_DESC = 62            # en el descriptor, más ancho para que se vea en chico

def nombre_esten(x=0, base=700, s=1.0):
    return linea_esten(NOMBRE, 'MOTORIGEN', x, base, s, TRACK_NOMBRE, PUENTE_NOMBRE)

def desc_esten(texto, x, base, ancho, s=S_DESC):
    """El descriptor en plantilla, justificado al ancho pedido (como el de la A)."""
    natural = DESCRIPTOR.ancho(texto, s, 0)
    track = ((ancho - natural) / (len(texto) - 1)) / s
    return linea_esten(DESCRIPTOR, texto, x, base, s, track, PUENTE_DESC)

def rotulo_esten(texto, x, base, alto, track=60, peso='semi'):
    """Cualquier rótulo de la caja en plantilla (ORIGEN, el serial). alto = alto de mayúscula."""
    f = DESCRIPTOR if peso == 'semi' else NOMBRE
    s = alto / 700
    return linea_esten(f, texto, x, base, s, track, PUENTE_DESC if f is DESCRIPTOR else PUENTE_NOMBRE)

def logo_c(tinta='#15181C'):
    """El nombre en plantilla y, debajo, el descriptor del mismo ancho de tinta."""
    d_nom, w = nombre_esten(0, 700, 1.0)
    iz_n, de_n = lados(NOMBRE, 'M')[0], lados(NOMBRE, 'N')[1]
    iz_d, de_d = lados(DESCRIPTOR, 'M')[0] * S_DESC, lados(DESCRIPTOR, 'S')[1] * S_DESC
    tinta_w = w - iz_n - de_n
    d_desc, _ = desc_esten(TEXTO_DESC, iz_n - iz_d, 1000, tinta_w + iz_d + de_d)
    return (f'<path fill="{tinta}" d="{d_nom}"/><path fill="{tinta}" d="{d_desc}"/>'), w, 1000

# ---------------------------------------------------------------------------
# B · El bloque: MOT / ORI / GEN en nueve celdas iguales, como el número que la
# fábrica le graba al bloque con punzones (cada letra en su celda). Las dos
# filas de abajo dicen ORIGEN; la R del centro es de motoR y de oRigen.
# La celda se probó cuadrada (767) y más justa (730, 700): con 700 las filas
# no se separan y se lee como un solo bloque, aunque quede un poco más alto que
# ancho (16 dic 2026).
# ---------------------------------------------------------------------------
FILAS = ('MOT', 'ORI', 'GEN')
GAP_B = 100
CELDA_B = 700
ANCHO_B, ALTO_B = 3 * CELDA_B, 3 * 700 + 2 * GAP_B      # 2100 por 2300

def i_de_remate(cx, base, s=1.0, ancho=460, tallo=141, barra=122):
    """La I con remates, como en las letras de punzón: llena su celda igual que las demás."""
    a, b = ancho / 2, tallo / 2
    return (f'M{n(cx-a*s)} {n(base-700*s)}H{n(cx+a*s)}V{n(base-(700-barra)*s)}H{n(cx+b*s)}V{n(base-barra*s)}'
            f'H{n(cx+a*s)}V{n(base)}H{n(cx-a*s)}V{n(base-barra*s)}H{n(cx-b*s)}V{n(base-(700-barra)*s)}H{n(cx-a*s)}Z')

_cajas = {}
def _caja(fuente, letra):
    if (id(fuente), letra) not in _cajas:
        _cajas[(id(fuente), letra)] = _camino(fuente, letra).bounds
    return _cajas[(id(fuente), letra)]

def celda(letra, cx, base, s=1.0, fuente=ANCHA):
    """Una letra centrada (por su tinta) en una celda cuyo centro es cx."""
    if letra == 'I':
        return i_de_remate(cx, base, s)
    x0, _, x1, _ = _caja(fuente, letra)
    return fuente.trazo(letra, cx - (x0 + x1) / 2 * s, base, s)

def bloque_b(x=0, y=0, alto=ALTO_B):
    """El bloque de tres por tres con su esquina arriba a la izquierda en (x, y)."""
    s = alto / ALTO_B
    d = []
    for i, fila in enumerate(FILAS):
        base = y + (700 + i * (700 + GAP_B)) * s
        for j, letra in enumerate(fila):
            d.append(celda(letra, x + (j + .5) * CELDA_B * s, base, s))
    return ' '.join(d)

CELDA_LINEA = 660           # en una sola línea, celdas más justas

def linea_b(x=0, base=700, s=1.0):
    """MOTORIGEN en una línea de nueve celdas iguales. Devuelve (d, ancho)."""
    d = [celda(l, x + (j + .5) * CELDA_LINEA * s, base, s) for j, l in enumerate('MOTORIGEN')]
    return ' '.join(d), 9 * CELDA_LINEA * s

DESC_B = ('MOTORES', 'DIÉSEL', 'IMPORTADOS')
S_DESC_B, TRACK_DESC_B = 0.27, 140

def logo_b(tinta='#15181C'):
    """El bloque y, a su derecha, el descriptor en tres renglones, uno frente a cada fila.
    Sin raya en medio: con ella se leía como una tabla (se probó, 16 dic 2026)."""
    partes = [f'<path fill="{tinta}" d="{bloque_b(0, 0)}"/>']
    x_txt = ANCHO_B + 200
    ancho = 0
    for i, palabra in enumerate(DESC_B):
        centro = 350 + i * (700 + GAP_B)
        d, w = DESCRIPTOR.linea(palabra, x_txt, centro + 350 * S_DESC_B, S_DESC_B, TRACK_DESC_B)
        partes.append(f'<path fill="{tinta}" d="{d}"/>')
        ancho = max(ancho, w)
    return ''.join(partes), x_txt + ancho, ALTO_B

def logo_b_linea(tinta='#15181C'):
    """La versión en una línea: MOTORIGEN de celdas iguales y el descriptor debajo, del mismo ancho."""
    d, w = linea_b(0, 700, 1.0)
    iz = CELDA_LINEA / 2 - (_caja(ANCHA, 'M')[2] - _caja(ANCHA, 'M')[0]) / 2
    de = w - CELDA_LINEA / 2 + (_caja(ANCHA, 'N')[2] - _caja(ANCHA, 'N')[0]) / 2
    iz_d, de_d = lados(DESCRIPTOR, 'M')[0] * S_DESC, lados(DESCRIPTOR, 'S')[1] * S_DESC
    natural = DESCRIPTOR.ancho(TEXTO_DESC, S_DESC, 0)
    ancho = (de - iz) + iz_d + de_d
    track = ((ancho - natural) / (len(TEXTO_DESC) - 1)) / S_DESC
    d_desc, _ = DESCRIPTOR.linea(TEXTO_DESC, iz - iz_d, 1000, S_DESC, track)
    return f'<path fill="{tinta}" d="{d}"/><path fill="{tinta}" d="{d_desc}"/>', w, 1000

def linea_punzon(texto, x, base, alto, celda_rel=0.86):
    """Un rótulo a golpe de punzón: cada carácter centrado en una celda igual. Devuelve (d, ancho)."""
    s, c = alto / 700, 700 * celda_rel
    d = [celda(l, x + (j + .5) * c * s, base, s) for j, l in enumerate(texto) if l != ' ']
    return ' '.join(d), len(texto) * c * s

# ---------------------------------------------------------------------------
# Las láminas. Mismo papel, misma letra y mismos colores en los tres conceptos.
# ---------------------------------------------------------------------------
import usos
from usos import DEFS, texto, medir, recortado, remache, qr, TINTA, PAPEL, LETRAS_URL

GRIS, LINEA, PETROLEO, PETROLEO_CLARO, BLANCO = '#5A6169', '#D5DADF', '#0B5C6B', '#DCEBEE', '#FFFFFF'
DEFS_MAS = '''
<linearGradient id="acero" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c3c8cd"/><stop offset=".45" stop-color="#a2a9b0"/>
<stop offset=".7" stop-color="#bcc2c7"/><stop offset="1" stop-color="#959ca3"/></linearGradient>
<filter id="rayado" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".002 .7" numOctaves="2" seed="3"/>
<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .3 0"/></filter>
<filter id="sombra-chica" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#000" flood-opacity=".35"/></filter>
<linearGradient id="fondo-celular" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d6a76"/><stop offset="1" stop-color="#23292f"/></linearGradient>
'''

def g(contenido, x, y, s):
    return f'<g transform="translate({n(x)} {n(y)}) scale({s:.5f})">{contenido}</g>'

def centrado(contenido, w, h, cx, cy, ancho=None, alto=None):
    """Pone un dibujo de w×h centrado en (cx, cy), del ancho o del alto pedido."""
    s = ancho / w if ancho else alto / h
    return g(contenido, cx - w * s / 2, cy - h * s / 2, s)

def panel(x, y, w, h, fondo=BLANCO, extra=''):
    return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" fill="{fondo}" {extra}/>'

def rotulo(x, y, t, color=GRIS, anchor='start'):
    return texto(x, y, t.upper(), 10.5, 700, color, 1.6, anchor=anchor)

def partir(t, ancho, tam=12.5):
    lineas, actual = [], ''
    for palabra in t.split():
        prueba = (actual + ' ' + palabra).strip()
        if actual and medir(prueba, 'Barlow-Medium.ttf', tam) > ancho:
            lineas.append(actual); actual = palabra
        else:
            actual = prueba
    return lineas + [actual]

def pie(x, y, t, ancho, color=GRIS, tam=12.5, inter=16.5):
    return ''.join(texto(x, y + i * inter, l, tam, 500, color, 0, fam='Barlow') for i, l in enumerate(partir(t, ancho, tam)))

def hundido(d, s, cara, borde='#101214', luz='#ffffff', fuerza=1.0):
    """Un trazo hundido a golpe de punzón. d en unidades locales; s pasa de esas unidades a píxeles."""
    k = fuerza / s
    return (f'<path d="{d}" fill="{luz}" opacity=".3" transform="translate({n(.8*k)} {n(1*k)})"/>'
            + recortado(d, f'<rect x="-99999" y="-99999" width="199999" height="199999" fill="{borde}"/>'
                           f'<path d="{d}" fill="{cara}" transform="translate({n(1.1*k)} {n(1.4*k)})"/>'))

def metal(x, y, w, h, tono='#2c3035'):
    return (panel(x, y, w, h, tono) + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" filter="url(#ruido)" opacity=".9"/>'
            + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#luz)"/>')

TABLAS = ['#c9a877', '#c19f6c', '#cdae7f', '#c4a372', '#c7a674']
def madera(x, y, w, h, tablas=5, travesanos=True, ancho_trav=34):
    p = []
    for i in range(tablas):
        yy = y + i * h / tablas
        p.append(f'<rect x="{n(x)}" y="{n(yy)}" width="{n(w)}" height="{n(h/tablas)}" fill="{TABLAS[i % 5]}"/>')
        p.append(f'<rect x="{n(x)}" y="{n(yy)}" width="{n(w)}" height="{n(h/tablas)}" filter="url(#madera)" opacity=".8"/>')
        if i:
            p.append(f'<rect x="{n(x)}" y="{n(yy - 1.2)}" width="{n(w)}" height="2.4" fill="#5e4528" opacity=".45"/>')
    if travesanos:
        for xx in (x, x + w - ancho_trav):
            p.append(f'<rect x="{n(xx)}" y="{n(y)}" width="{ancho_trav}" height="{n(h)}" fill="#b8955f"/>'
                     f'<rect x="{n(xx)}" y="{n(y)}" width="{ancho_trav}" height="{n(h)}" filter="url(#madera)" opacity=".9"/>')
    return ''.join(p)

def franja(x, y, w, h, t):
    """La franja oscura de abajo de «de dónde sale», con su pie en claro."""
    lineas = partir(t, w - 40, 12.5)
    alto = 22 + 16.5 * len(lineas)
    return (f'<rect x="{x}" y="{n(y + h - alto)}" width="{w}" height="{n(alto)}" fill="#0e1012" opacity=".72"/>'
            + ''.join(texto(x + 20, y + h - alto + 20 + i * 16.5, l, 12.5, 500, '#E6E8EA', 0, fam='Barlow') for i, l in enumerate(lineas)))

# Las piezas de cada concepto, en un solo lugar --------------------------------
def logo_a(tinta):
    return horizontal(tinta)

def simbolo_a(tinta):
    pl, o = simbolo(0, 0, 1000)
    return f'<path fill="{tinta}" fill-rule="evenodd" d="{pl}{o}"/>', 1000, 1000

def simbolo_b(tinta):
    return f'<path fill="{tinta}" d="{bloque_b(0, 0)}"/>', ANCHO_B, ALTO_B

def nombre_c(tinta):
    d, w = nombre_esten(0, 700, 1.0)
    return f'<path fill="{tinta}" d="{d}"/>', w, 700

def icono(concepto, x, y, lado):
    """El ícono de la app de cada concepto."""
    r = lado * .23
    if concepto == 'A':
        c, w, h = simbolo_a(PAPEL)
        return f'<rect x="{n(x)}" y="{n(y)}" width="{n(lado)}" height="{n(lado)}" rx="{n(r)}" fill="{TINTA}"/>' + centrado(c, w, h, x + lado/2, y + lado/2, ancho=lado*.6)
    if concepto == 'B':
        c, w, h = simbolo_b(PAPEL)
        return f'<rect x="{n(x)}" y="{n(y)}" width="{n(lado)}" height="{n(lado)}" rx="{n(r)}" fill="{TINTA}"/>' + centrado(c, w, h, x + lado/2, y + lado/2, alto=lado*.6)
    c, w, h = nombre_c(TINTA)
    return (f'<rect x="{n(x)}" y="{n(y)}" width="{n(lado)}" height="{n(lado)}" rx="{n(r)}" fill="{PAPEL}" stroke="#cfcbc3" stroke-width="{n(max(.6, lado/120))}"/>'
            + centrado(c, w, h, x + lado/2, y + lado/2, ancho=lado*.8))

def marca_chica(concepto, x, y, lado):
    """Lo que va de favicon: el símbolo de A, el bloque de B, el ícono de C (no tiene otro)."""
    if concepto == 'A':
        c, w, h = simbolo_a(TINTA); return centrado(c, w, h, x + lado/2, y + lado/2, ancho=lado)
    if concepto == 'B':
        c, w, h = simbolo_b(TINTA); return centrado(c, w, h, x + lado/2, y + lado/2, alto=lado)
    return icono('C', x, y, lado)

X3, COL = (0, 380, 760), 360

def fila_chicos(concepto, x, y, w, h, nota):
    """El ícono de 64 y la marca a 32 y a 16, con lo que se lee en cada tamaño."""
    p = [panel(x, y, w, h), rotulo(x + 20, y + 30, 'En chico')]
    p.append(icono(concepto, x + 24, y + 48, 64))
    p.append(texto(x + 56, y + 130, 'ícono 64 px', 10.5, 500, GRIS, 0, fam='Barlow', anchor='middle'))
    p.append(marca_chica(concepto, x + 112, y + 80, 32))
    p.append(texto(x + 128, y + 130, '32 px', 10.5, 500, GRIS, 0, fam='Barlow', anchor='middle'))
    p.append(marca_chica(concepto, x + 160, y + 96, 16))
    p.append(texto(x + 168, y + 130, '16 px', 10.5, 500, GRIS, 0, fam='Barlow', anchor='middle'))
    p.append(pie(x + 204, y + 62, nota, w - 224))
    return ''.join(p)

laminas = []
def lamina(num, titulo, nota, cuerpo, alto):
    laminas.append(f'<section data-uso="{num}"><header><span>{num}</span><h2>{titulo}</h2><p>{nota}</p></header>'
                   f'<svg viewBox="0 0 1120 {alto}" width="1120" height="{alto}"><defs>{DEFS}{DEFS_MAS}</defs>'
                   f'<rect width="1120" height="{alto}" fill="{PAPEL}"/>{cuerpo}</svg></section>')

# A · la placa del motor, dibujada en 620×360 y puesta del tamaño que se pida --
def placa_a(x, y, ancho, con_qr=True):
    q = [f'<g filter="url(#sombra)"><path d="{placa(0, 0, 620, 360, 58, 12)}" fill="url(#aluminio)"/></g>',
         recortado(placa(0, 0, 620, 360, 58, 12), '<rect width="620" height="360" filter="url(#vetas)" opacity=".55"/>'),
         f'<path d="{placa(0, 0, 620, 360, 58, 12)}" fill="none" stroke="#7d848b" stroke-width="1.2"/>',
         f'<path d="{placa(10, 10, 600, 340, 52, 6)}" fill="none" stroke="#5d646b" stroke-opacity=".55" stroke-width="1"/>',
         remache(40, 78), remache(594, 26), remache(594, 334), remache(26, 334)]
    c, w, h = horizontal('#202428')
    q.append(f'<g transform="translate(74.9 40) scale({300/w:.5f})" opacity=".45">{horizontal("#ffffff")[0]}</g>')
    q.append(f'<g transform="translate(74 40) scale({300/w:.5f})">{c}</g>')
    q.append('<line x1="40" y1="132" x2="580" y2="132" stroke="#4e555c" stroke-width="1.2"/>')
    for i, (et, val) in enumerate([('N.º DE SERIE', '00000000'), ('MODELO', 'ISX15'), ('ORIGEN', 'EE. UU.')]):
        yy = 172 + i * 54
        q.append(texto(48, yy, et, 11.5, 600, '#3b4147', 2))
        q.append(texto(48, yy + 26, val, 23, 700, '#1c2024', 1.2))
    if con_qr:
        q.append('<line x1="390" y1="150" x2="390" y2="320" stroke="#4e555c" stroke-width="1.2"/>')
        q.append('<rect x="420" y="156" width="150" height="150" fill="#e3e6e8" stroke="#3b4147" stroke-width="1"/>')
        q.append(qr(427, 163, 136))
        q.append(texto(495, 328, 'HOJA DE VIDA · ESCANEE', 11, 600, '#3b4147', 1.6, anchor='middle'))
    return g(''.join(q), x, y, ancho / 620)

# 19 · Concepto A · La placa de origen ------------------------------------------
def lamina_a():
    p = [panel(0, 0, 740, 340), rotulo(24, 34, 'El logo')]
    c, w, h = logo_a(TINTA)
    p.append(centrado(c, w, h, 370, 180, ancho=540))
    # De dónde sale: la placa que se remacha a cada motor
    p.append(metal(760, 0, 360, 340))
    p.append(rotulo(780, 34, 'De dónde sale', '#B9BEC3'))
    p.append(placa_a(795, 62, 290))
    p.append(franja(760, 0, 360, 340, 'La placa que se le remacha a cada motor, con su serial y su origen. El logo es esa placa.'))
    # Fila 2: por qué tiene esa forma
    y = 360
    x = X3[0]
    p += [panel(x, y, COL, 220), rotulo(x + 20, y + 30, 'La O de Origen')]
    s, base, ox = 0.15, y + 166, x + COL / 2 - 274 * 0.15
    d_o, _ = o_del_origen(ox, base, s)
    p.append(f'<path d="{NOMBRE.trazo("O", ox, base, s)}" fill="none" stroke="{LINEA}" stroke-width="1.4"/>')
    p.append(f'<path d="{d_o}" fill="{TINTA}" fill-rule="evenodd"/>')
    X0, Y0, cc = ox + 41 * s, base - 708 * s, 220 * s
    p.append(f'<line x1="{n(X0 - 16)}" y1="{n(Y0 + cc + 16)}" x2="{n(X0 + cc + 16)}" y2="{n(Y0 - 16)}" stroke="{PETROLEO}" stroke-width="1.3" stroke-dasharray="4 3"/>')
    p.append(texto(X0 - 14, Y0 + 4, '45°', 13, 700, PETROLEO, 0, anchor='end'))
    p.append(pie(x + 20, y + 184, 'La única letra que cambia: pierde la esquina, como una placa cortada.', COL - 40))
    x = X3[1]
    p += [panel(x, y, COL, 220), rotulo(x + 20, y + 30, 'La placa')]
    c, w, h = simbolo_a(TINTA)
    p.append(centrado(c, w, h, x + COL / 2, y + 100, ancho=104))
    p.append(pie(x + 20, y + 184, 'El símbolo es la placa misma, con la O calada: se lee a 16 píxeles.', COL - 40))
    x = X3[2]
    p += [panel(x, y, COL, 220), rotulo(x + 20, y + 30, 'La esquina, en todo')]
    p.append(f'<path d="{placa(x + 24, y + 52, 150, 96, 14, 6)}" fill="#2b3035"/>')
    p.append(recortado(placa(x + 24, y + 52, 150, 96, 14, 6), f'<rect x="{x+24}" y="{y+52}" width="150" height="96" filter="url(#ruido)" opacity=".6"/>'))
    p.append(texto(x + 99, y + 105, 'la foto del motor', 11, 500, '#c9ccd0', 0, fam='Barlow', anchor='middle'))
    p.append(f'<path d="{placa(x + 190, y + 52, 146, 38, 10, 5)}" fill="{TINTA}"/>')
    p.append(texto(x + 263, y + 76, 'Ver la hoja de vida', 12.5, 600, PAPEL, 0.2, anchor='middle'))
    p.append(f'<path d="{placa(x + 190, y + 102, 94, 26, 7, 4)}" fill="#fff" stroke="#bdbab2"/>')
    p.append(texto(x + 237, y + 119.5, 'Con garantía', 11, 500, '#2e3135', 0, fam='Barlow', anchor='middle'))
    p.append(pie(x + 20, y + 184, 'La misma esquina pasa a las fotos, los botones y las etiquetas: un solo gesto.', COL - 40))
    # Fila 3: en oscuro, en metal y en chico
    y = 600
    p += [panel(X3[0], y, COL, 160, TINTA), rotulo(X3[0] + 20, y + 30, 'En oscuro', '#8E959C')]
    c, w, h = logo_a(PAPEL); p.append(centrado(c, w, h, X3[0] + COL / 2, y + 92, ancho=270))
    p.append(panel(X3[1], y, COL, 160, 'url(#aluminio)'))
    p.append(f'<rect x="{X3[1]}" y="{y}" width="{COL}" height="160" filter="url(#vetas)" opacity=".5"/>')
    p.append(rotulo(X3[1] + 20, y + 30, 'Grabado en metal', '#3b4147'))
    c, w, h = logo_a('#ffffff'); p.append(f'<g opacity=".45">{centrado(c, w, h, X3[1] + COL / 2 + .9, y + 92.9, ancho=270)}</g>')
    c, w, h = logo_a('#23272c'); p.append(centrado(c, w, h, X3[1] + COL / 2, y + 92, ancho=270))
    p.append(fila_chicos('A', X3[2], y, COL, 160, 'Se lee igual de grande que de chico: el símbolo aguanta los 16 px.'))
    lamina(19, 'Concepto A · La placa de origen.',
           'Lo que el motor lleva remachado: la placa que dice de dónde viene. El símbolo es esa placa, con la O de Origen calada.',
           ''.join(p), 760)

# 20 · Concepto B · El bloque ---------------------------------------------------
def lamina_b():
    p = [panel(0, 0, 740, 340), rotulo(24, 34, 'El logo')]
    c, w, h = logo_b(TINTA)
    p.append(centrado(c, w, h, 370, 180, alto=196))
    # De dónde sale: el número grabado en el bloque, a punzón
    p.append(metal(760, 0, 360, 340, '#3a3f45'))
    p.append(rotulo(780, 34, 'De dónde sale', '#B9BEC3'))
    p.append('<rect x="792" y="70" width="296" height="150" rx="5" fill="#4c535a"/>'
             '<rect x="792" y="70" width="296" height="150" rx="5" filter="url(#rayado)" opacity=".7"/>'
             '<rect x="792" y="70" width="296" height="150" rx="5" fill="none" stroke="#24282c" stroke-opacity=".6"/>')
    # Solo el número: el modelo va en la placa de datos, no grabado en el bloque.
    d, w = linea_punzon('00000000', 0, 700, 700)
    s = 40 / 700
    p.append(g(hundido(d, s, '#3e444a'), 940 - w * s / 2, 165 - 700 * s, s))
    p.append(franja(760, 0, 360, 340, 'El número que la fábrica le graba al bloque, letra por letra y cada una en su espacio. Es el que se calca para la impronta.'))
    # Fila 2: por qué tiene esa forma
    y = 360
    x = X3[0]
    p += [panel(x, y, COL, 220), rotulo(x + 20, y + 30, 'Celdas iguales')]
    s = 118 / ALTO_B
    bx, by = x + 40, y + 46
    celdas = ''.join(f'<rect x="{j*CELDA_B}" y="{i*(700+GAP_B)}" width="{CELDA_B}" height="700" fill="none" stroke="{PETROLEO}" stroke-width="{n(1/s)}"/>'
                     for i in range(3) for j in range(3))
    letras = ''.join(f'<path fill="{PETROLEO if l == "I" else TINTA}" d="{celda(l, (j + .5) * CELDA_B, 700 + i * (700 + GAP_B))}"/>'
                     for i, fila in enumerate(FILAS) for j, l in enumerate(fila))
    p.append(g(celdas + letras, bx, by, s))
    ix, iy = bx + 2.5 * CELDA_B * s + 230 * s, by + (800 + 60) * s
    p.append(f'<line x1="{n(ix + 4)}" y1="{n(iy)}" x2="{n(bx + 3 * CELDA_B * s + 26)}" y2="{n(iy)}" stroke="{PETROLEO}" stroke-width="1.2"/>')
    p.append(texto(bx + 3 * CELDA_B * s + 32, iy + 4, 'la I con remates', 12, 600, PETROLEO, 0, fam='Barlow'))
    p.append(pie(x + 20, y + 184, 'Nueve letras en nueve celdas iguales, como un número grabado a punzón. La I lleva remates para llenar la suya.', COL - 40))
    x = X3[1]
    p += [panel(x, y, COL, 220), rotulo(x + 20, y + 30, 'Motor y origen')]
    bx, by = x + 40, y + 46
    m1, m2 = 70, 40
    origen = f'<rect x="{-m2}" y="{800 - m2}" width="{ANCHO_B + 2*m2}" height="{1500 + 2*m2}" fill="{PETROLEO_CLARO}"/>'
    motor = (f'<path d="M{-m1} {-m1}H{ANCHO_B + m1}V750H{2 * CELDA_B + m1 * .6}V{1500 + m1}H{-m1}Z" fill="none" '
             f'stroke="{PETROLEO}" stroke-width="{n(1.4/s)}" stroke-dasharray="{n(5/s)} {n(3.5/s)}"/>')
    p.append(g(origen + motor + f'<path fill="{TINTA}" d="{bloque_b(0, 0)}"/>', bx, by, s))
    lx = bx + ANCHO_B * s + 22
    p.append(texto(lx, by + 350 * s + 5, 'MOTOR', 13, 700, PETROLEO, 1.5))
    p.append(texto(lx, by + 1550 * s + 5, 'ORIGEN', 13, 700, PETROLEO, 1.5))
    p.append(f'<line x1="{n(lx - 10)}" y1="{n(by + 800 * s)}" x2="{n(lx - 10)}" y2="{n(by + 2300 * s)}" stroke="{PETROLEO}" stroke-width="1.2"/>')
    p.append(pie(x + 20, y + 184, 'MOTOR y ORIGEN se cruzan en el centro y comparten la O y la R. Las dos filas de abajo dicen ORIGEN.', COL - 40))
    x = X3[2]
    p += [panel(x, y, COL, 220), rotulo(x + 20, y + 30, 'En una línea')]
    c, w, h = logo_b_linea(TINTA)
    p.append(centrado(c, w, h, x + COL / 2, y + 104, ancho=290))
    p.append(pie(x + 20, y + 184, 'Para los espacios angostos, las mismas celdas en una línea: la barra de la página, la firma del correo.', COL - 40))
    # Fila 3
    y = 600
    p += [panel(X3[0], y, COL, 160, TINTA), rotulo(X3[0] + 20, y + 30, 'En oscuro', '#8E959C')]
    c, w, h = logo_b(PAPEL); p.append(centrado(c, w, h, X3[0] + COL / 2, y + 94, alto=92))
    p.append(panel(X3[1], y, COL, 160, 'url(#acero)'))
    p.append(f'<rect x="{X3[1]}" y="{y}" width="{COL}" height="160" filter="url(#rayado)" opacity=".8"/>')
    p.append(rotulo(X3[1] + 20, y + 30, 'Estampado en lámina', '#3b4147'))
    s = 96 / ALTO_B
    p.append(g(hundido(bloque_b(0, 0), s, '#8d949b', borde='#2a2f34'), X3[1] + COL / 2 - ANCHO_B * s / 2, y + 46, s))
    p.append(fila_chicos('B', X3[2], y, COL, 160, 'A 64 px se lee. A 16 px queda la forma del bloque, ya no las letras.'))
    lamina(20, 'Concepto B · El bloque.',
           'Lo que el motor lleva grabado: el número que la fábrica le marca al bloque, letra por letra. Nueve letras en nueve celdas iguales.',
           ''.join(p), 760)

# 21 · Concepto C · La marca de embarque -------------------------------------------
_mascaras = [0]
def plantilla(x, y, w, h, d, sx, sy, s):
    """La lámina de la plantilla con el nombre calado: por los huecos se ve lo de abajo."""
    _mascaras[0] += 1
    i = f'calado{_mascaras[0]}'
    return (f'<mask id="{i}" maskUnits="userSpaceOnUse" x="{x}" y="{y}" width="{w}" height="{h}">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff"/>'
            f'<g transform="translate({n(sx)} {n(sy)}) scale({s:.5f})"><path d="{d}" fill="#000"/></g></mask>'
            f'<g filter="url(#sombra-chica)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="url(#aluminio)" mask="url(#{i})"/></g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" filter="url(#vetas)" opacity=".35" mask="url(#{i})"/>')

def lamina_c():
    p = [panel(0, 0, 740, 340), rotulo(24, 34, 'El logo')]
    c, w, h = logo_c(TINTA)
    p.append(centrado(c, w, h, 370, 180, ancho=540))
    # De dónde sale: la caja que sale del país de origen
    p.append(madera(760, 0, 360, 340, 5, False))
    p.append('<rect x="760" y="0" width="38" height="340" fill="#b8955f"/><rect x="760" y="0" width="38" height="340" filter="url(#madera)" opacity=".9"/>')
    p.append(rotulo(820, 34, 'De dónde sale', '#5e4528'))
    c, w, h = nombre_c('#1a1b1c')
    pintado = [centrado(c, w, h, 955, 92, ancho=230)]
    d1, w1 = rotulo_esten('ORIGEN: EE. UU.', 0, 700, 700, 70, 'bold')
    pintado.append(g(f'<path fill="#1a1b1c" d="{d1}"/>', 840, 132, 22 / 700))
    d2, w2 = rotulo_esten('ISX15 · SERIE 00000000', 0, 700, 700, 70)
    pintado.append(g(f'<path fill="#1a1b1c" d="{d2}"/>', 840, 172, 14 / 700))
    p.append(f'<g filter="url(#pintura)" opacity=".9">{"".join(pintado)}</g>')
    p.append(franja(760, 0, 360, 340, 'La marca que se le pinta a la caja de cada motor antes de salir de su país, con plantilla.'))
    # Fila 2
    y = 360
    x = X3[0]
    p += [panel(x, y, COL, 220), rotulo(x + 20, y + 30, 'Los puentes')]
    s = 100 / 700
    lugares, ancho = posiciones(NOMBRE, 'OR', TRACK_NOMBRE)
    d, w = linea_esten(NOMBRE, 'OR', 0, 700, 1.0, TRACK_NOMBRE, PUENTE_NOMBRE)
    ox, oy = x + COL / 2 - w * s / 2, y + 56
    p.append(g(f'<path fill="{TINTA}" d="{d}"/>', ox, oy, s))
    # una flecha a cada puente, sacada de los mismos huecos con que se cortan
    (hx0, _, hx1, _), = huecos(NOMBRE, 'O')
    (rx0, _, _, _), = huecos(NOMBRE, 'R')
    _, o_abajo, _, o_arriba = _caja(NOMBRE, 'O')
    flechas = [(lugares[0][1] + (hx0 + hx1) / 2, o_arriba, 'arriba'),
               (lugares[0][1] + (hx0 + hx1) / 2, o_abajo, 'abajo'),
               (lugares[1][1] + rx0 + PUENTE_NOMBRE / 2, 700, 'arriba')]
    for fx, fy, lado in flechas:
        px, py = ox + fx * s, oy + (700 - fy) * s
        if lado == 'arriba':
            p.append(f'<path d="M{n(px)} {n(py - 3)}l-4 -7h8z" fill="{PETROLEO}"/>')
        else:
            p.append(f'<path d="M{n(px)} {n(py + 3)}l-4 7h8z" fill="{PETROLEO}"/>')
    p.append(pie(x + 20, y + 184, 'Puentes solo donde la plantilla los necesita para que el centro no se caiga: en la O y en la R. Ninguno de adorno.', COL - 40))
    x = X3[1]
    p += [panel(x, y, COL, 220), rotulo(x + 20, y + 30, 'La plantilla')]
    p.append(madera(x + 20, y + 44, COL - 40, 120, 3, False))
    d, w = nombre_esten(0, 700, 1.0)
    s = 250 / w
    sx, sy = x + COL / 2 - 125, y + 62
    p.append(plantilla(x + 36, y + 52, COL - 72, 54, d, sx, sy, s))
    pint = g(f'<path fill="#1a1b1c" d="{d}"/>', sx, y + 120, s)
    p.append(f'<g filter="url(#pintura)" opacity=".88">{pint}</g>')
    p.append(pie(x + 20, y + 184, 'Se corta una vez en lámina y se pinta donde haga falta: la caja, la estiba, la pared del taller.', COL - 40))
    x = X3[2]
    p += [panel(x, y, COL, 220), rotulo(x + 20, y + 30, 'Todo se marca igual')]
    for txt, alto, peso, yy in (('ORIGEN: EE. UU.', 24, 'bold', 84), ('ISX15 · SERIE 00000000', 15, 'semi', 118), ('ESTE LADO ARRIBA', 15, 'semi', 146)):
        dd, ww = rotulo_esten(txt, 0, 700, 700, 70, peso)
        p.append(g(f'<path fill="{TINTA}" d="{dd}"/>', x + 22, y + yy - alto, alto / 700))
    p.append(pie(x + 20, y + 184, 'El origen, el modelo y el serial salen con la misma letra que el nombre: la caja habla sola.', COL - 40))
    # Fila 3
    y = 600
    p += [panel(X3[0], y, COL, 160, TINTA), rotulo(X3[0] + 20, y + 30, 'En oscuro', '#8E959C')]
    c, w, h = logo_c(PAPEL); p.append(centrado(c, w, h, X3[0] + COL / 2, y + 92, ancho=270))
    p.append(madera(X3[1], y, COL, 160, 3, False))
    p.append(rotulo(X3[1] + 20, y + 30, 'Pintado en madera', '#5e4528'))
    c, w, h = logo_c('#1a1b1c')
    p.append(f'<g filter="url(#pintura)" opacity=".9">{centrado(c, w, h, X3[1] + COL / 2, y + 92, ancho=270)}</g>')
    p.append(fila_chicos('C', X3[2], y, COL, 160, 'Sin símbolo chico: el ícono lleva el nombre entero y a 16 px no se lee.'))
    lamina(21, 'Concepto C · La marca de embarque.',
           'Lo que la caja lleva pintado al salir de su país: la letra de plantilla con que se marca la carga, hecha nombre.',
           ''.join(p), 760)

# Las tres en lo mismo: la caja, el motor y la pantalla ---------------------------
NOMBRES = {'A': 'A · La placa de origen', 'B': 'B · El bloque', 'C': 'C · La marca de embarque'}

def rotulos_abajo(y, notas):
    """Debajo de cada escena: qué concepto es y lo que se ve en ella."""
    p = []
    for k, x in zip('ABC', X3):
        p.append(texto(x, y, NOMBRES[k], 19, 700, TINTA, 0.2))
        p.append(pie(x, y + 22, notas[k], COL - 10))
    return ''.join(p)

def textos_pintados(x, y, ancho, tinta='#1a1b1c'):
    """Los rótulos de la caja con letra corriente, como se pintarían con A o con B."""
    return (texto(x, y, 'ISX15 · ORIGEN: EE. UU.', 19, 700, tinta, 1.6)
            + texto(x, y + 30, 'N.º DE SERIE 00000000', 15, 600, tinta, 1.4))

def lamina_cajas():
    p = ['<rect width="1120" height="470" fill="#b9b4aa"/>', '<rect width="1120" height="470" filter="url(#ruido)" opacity=".3"/>',
         '<rect x="0" y="420" width="1120" height="50" fill="#8f8a81"/><rect x="0" y="420" width="1120" height="50" filter="url(#ruido)" opacity=".4"/>']
    for k, x in zip('ABC', X3):
        cx, cy, cw, ch = x + 10, 96, 340, 340
        p.append(f'<g filter="url(#sombra)"><rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" fill="#c8a675"/></g>')
        p.append(madera(cx, cy, cw, ch, 5, True, 30))
        pint = []
        if k == 'A':
            c, w, h = logo_a('#1a1b1c'); pint.append(centrado(c, w, h, cx + cw / 2, cy + 112, ancho=236))
            pint.append(textos_pintados(cx + 52, cy + 206, 236))
        elif k == 'B':
            c, w, h = logo_b('#1a1b1c'); pint.append(centrado(c, w, h, cx + cw / 2, cy + 108, alto=104))
            pint.append(textos_pintados(cx + cw / 2 - w * (104 / h) / 2, cy + 206, 236))
        else:
            c, w, h = logo_c('#1a1b1c'); pint.append(centrado(c, w, h, cx + cw / 2, cy + 112, ancho=236))
            d1, w1 = rotulo_esten('ISX15 · ORIGEN: EE. UU.', 0, 700, 700, 60, 'bold')
            pint.append(g(f'<path fill="#1a1b1c" d="{d1}"/>', cx + 52, cy + 206 - 14, 14 / 700))
            d2, w2 = rotulo_esten('SERIE 00000000', 0, 700, 700, 60)
            pint.append(g(f'<path fill="#1a1b1c" d="{d2}"/>', cx + 52, cy + 236 - 11, 11 / 700))
        p.append(f'<g filter="url(#pintura)" opacity=".9">{"".join(pint)}</g>')
    p.append(rotulos_abajo(510, {
        'A': 'El logo se pinta con plantilla, como cualquier logo: se lee, pero la caja no es su terreno.',
        'B': 'El bloque pintado se ve como un sello: firme y fácil de reconocer de lejos.',
        'C': 'Aquí la letra ya es de plantilla: el nombre y los rótulos hablan el mismo idioma.'}))
    lamina(22, 'Los tres, en la caja que sale del origen.',
           'Un ISX15 que sale de EE. UU., marcado con cada concepto: así llega a la bodega y así lo recibe el taller.',
           ''.join(p), 580)

def lamina_motor():
    p = [metal(0, 0, 1120, 440)]
    p.append('<rect x="-20" y="30" width="1160" height="54" rx="18" fill="#353a40"/><rect x="-20" y="30" width="1160" height="54" rx="18" filter="url(#ruido)" opacity=".7"/>'
             '<rect x="-20" y="80" width="1160" height="9" fill="#000" opacity=".25"/>')
    p += [usos.perno(190, 57), usos.perno(560, 57), usos.perno(930, 57)]
    # A · la placa remachada
    p.append(placa_a(X3[0] + 30, 160, 300))
    # B · la lámina estampada
    x, y, w, h = X3[1] + 30, 152, 300, 190
    p.append(f'<g filter="url(#sombra)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="url(#acero)"/></g>')
    p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" filter="url(#rayado)" opacity=".8"/>')
    p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" stroke="#5d646b" stroke-width="1"/>')
    p += [remache(x + 16, y + 16, 6), remache(x + w - 16, y + 16, 6), remache(x + 16, y + h - 16, 6), remache(x + w - 16, y + h - 16, 6)]
    s = 112 / ALTO_B
    p.append(g(hundido(bloque_b(0, 0), s, '#8d949b', borde='#2a2f34'), x + 34, y + 39, s))
    for i, linea in enumerate(('ISX15', '00000000', 'ORIGEN: EE. UU.')):
        d, ww = linea_punzon(linea, 0, 700, 700)
        sl = 11 / 700
        p.append(g(hundido(d, sl, '#8d949b', borde='#2a2f34'), x + 152, y + 62 + i * 34 - 11, sl))
    # C · la etiqueta pintada, colgada con alambre
    x, y, w, h = X3[2] + 80, 120, 200, 266
    p.append(f'<path d="M{x + w/2} {y + 26} C{x + w/2 - 30} {y - 30} {x + w/2 + 40} {y - 60} {x + w/2 + 10} -10" fill="none" stroke="#9aa0a6" stroke-width="2.2"/>')
    tarjeta = [f'<g filter="url(#sombra)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="#d3b98e"/></g>',
               f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" filter="url(#ruido)" opacity=".25"/>',
               f'<circle cx="{x + w/2}" cy="{y + 26}" r="13" fill="#c2a578" stroke="#a88c60" stroke-width="1.2"/>',
               f'<circle cx="{x + w/2}" cy="{y + 26}" r="5.5" fill="#24282c"/>']
    pint = []
    c, ww, hh = nombre_c('#1a1b1c'); pint.append(centrado(c, ww, hh, x + w / 2, y + 74, ancho=160))
    pint.append(f'<rect x="{x + 20}" y="{y + 100}" width="{w - 40}" height="2" fill="#1a1b1c"/>')
    for i, (txt, alto, peso) in enumerate((('ISX15', 17, 'bold'), ('ORIGEN: EE. UU.', 15, 'bold'), ('SERIE', 10, 'semi'), ('00000000', 15, 'bold'))):
        d, wd = rotulo_esten(txt, 0, 700, 700, 60, peso)
        yb = y + 136 + [0, 32, 58, 80][i]
        pint.append(g(f'<path fill="#1a1b1c" d="{d}"/>', x + 22, yb - alto, alto / 700))
    tarjeta.append(f'<g filter="url(#pintura)" opacity=".9">{"".join(pint)}</g>')
    p.append(f'<g transform="rotate(-3 {x + w/2} {y})">{"".join(tarjeta)}</g>')
    p.append(rotulos_abajo(480, {
        'A': 'La placa de aluminio, remachada: el logo, el serial, el origen y el QR de su hoja de vida.',
        'B': 'Una lámina de acero estampada a punzón: el bloque, el modelo, el serial y el origen.',
        'C': 'Una etiqueta de cartón amarrada con alambre, pintada con plantilla. Es la más barata, y la más frágil.'}))
    lamina(23, 'Los tres, en el motor.',
           'La pieza que cada motor lleva puesta al venderse. Las tres dicen de dónde viene.',
           ''.join(p), 560)

def lamina_pantallas():
    p = []
    for k, x in zip('ABC', X3):
        p.append(texto(x, 22, NOMBRES[k], 19, 700, TINTA, 0.2))
        # el ícono entre las demás apps
        y = 44
        p.append(f'<rect x="{x}" y="{y}" width="{COL}" height="168" rx="22" fill="url(#fondo-celular)"/>')
        tonos = ['#9aa3ab', '#7f8a93', None, '#8d969e']
        for j, tono in enumerate(tonos):
            ix = x + 30 + j * 80
            if tono:
                p.append(f'<rect x="{ix}" y="{y + 34}" width="60" height="60" rx="14" fill="{tono}" opacity=".85"/>'
                         f'<rect x="{ix + 12}" y="{y + 104}" width="36" height="6" rx="3" fill="#fff" opacity=".4"/>')
            else:
                p.append(icono(k, ix, y + 34, 60))
                p.append(texto(ix + 30, y + 112, 'Motorigen', 11, 500, '#fff', 0, fam='Barlow', anchor='middle'))
        p.append(rotulo(x, y + 194, 'El ícono, entre las demás apps'))
        # la pestaña del navegador, a tamaño real
        y = 262
        p.append(f'<rect x="{x}" y="{y}" width="{COL}" height="46" rx="8" fill="#e2dfd9"/>')
        p.append(f'<path d="M{x + 10} {y + 46} L{x + 14} {y + 14} Q{x + 15} {y + 8} {x + 22} {y + 8} L{x + 262} {y + 8} Q{x + 269} {y + 8} {x + 270} {y + 14} L{x + 274} {y + 46} Z" fill="#fff"/>')
        p.append(marca_chica(k, x + 28, y + 19, 16))
        p.append(texto(x + 54, y + 32, 'Motorigen · Motores diésel imp…', 12.5, 500, '#2b2e32', 0, fam='Barlow'))
        p.append(texto(x + 256, y + 32, '×', 14, 500, '#7a7d80', 0, fam='Barlow'))
        p.append(rotulo(x, y + 72, 'La pestaña, a tamaño real'))
        # la barra de la página
        y = 364
        p.append(f'<rect x="{x}" y="{y}" width="{COL}" height="64" fill="#fff"/><rect x="{x}" y="{y + 63}" width="{COL}" height="1" fill="{LINEA}"/>')
        # el nombre a la misma altura en los tres (22 px de mayúscula), para comparar parejo
        s = 22 / 700
        if k == 'A':
            c, w, h = compacto(TINTA)
            p.append(g(c, x + 22, y + 21 + 60 * s, s))
        elif k == 'B':
            d, w = linea_b(0, 700, 1.0)
            p.append(g(f'<path fill="{TINTA}" d="{d}"/>', x + 22, y + 21, s))
        else:
            c, w, h = nombre_c(TINTA)
            p.append(g(c, x + 22, y + 21, s))
        for j in range(3):
            p.append(f'<rect x="{x + COL - 44}" y="{y + 24 + j * 7}" width="22" height="2.4" fill="{TINTA}"/>')
        p.append(rotulo(x, y + 90, 'La barra de la página'))
    lamina(24, 'Los tres, en el celular y en la página.',
           'El ícono entre las demás apps, la pestaña del navegador a tamaño real y la barra de arriba. Aquí se ve cuánto aguanta cada uno en chico.',
           ''.join(p), 470)

def pagina():
    css = f'''
@font-face{{font-family:'Barlow Semi Condensed';font-weight:500;src:url({LETRAS_URL}BarlowSemiCondensed-Medium.ttf)}}
@font-face{{font-family:'Barlow Semi Condensed';font-weight:600;src:url({LETRAS_URL}BarlowSemiCondensed-SemiBold.ttf)}}
@font-face{{font-family:'Barlow Semi Condensed';font-weight:700;src:url({LETRAS_URL}BarlowSemiCondensed-Bold.ttf)}}
@font-face{{font-family:'Barlow';font-weight:400;src:url({LETRAS_URL}Barlow-Regular.ttf)}}
@font-face{{font-family:'Barlow';font-weight:500;src:url({LETRAS_URL}Barlow-Medium.ttf)}}
@font-face{{font-family:'Barlow';font-weight:600;src:url({LETRAS_URL}Barlow-SemiBold.ttf)}}
@font-face{{font-family:'Barlow';font-weight:700;src:url({LETRAS_URL}Barlow-Bold.ttf)}}
body{{margin:0;background:#cfccc5;font-family:'Barlow',sans-serif;color:{TINTA}}}
section{{width:1200px;padding:34px 40px 40px;box-sizing:border-box;background:{PAPEL};margin:0 0 24px}}
header{{display:flex;align-items:baseline;gap:14px;margin:0 0 18px}}
header span{{font:700 15px 'Barlow Semi Condensed';background:{TINTA};color:{PAPEL};padding:3px 9px 2px}}
header h2{{font:700 30px 'Barlow Semi Condensed';margin:0;letter-spacing:.2px;white-space:nowrap}}
header p{{margin:0 0 0 auto;font:500 14px 'Barlow';color:#55585c;max-width:560px;text-align:right}}
svg{{display:block}}'''
    return (f'<!doctype html><html lang="es"><meta charset="utf-8"><title>Motorigen · tres conceptos de logo</title>'
            f'<style>{css}</style>{"".join(laminas)}</html>')

if __name__ == '__main__':
    lamina_a(); lamina_b(); lamina_c(); lamina_cajas(); lamina_motor(); lamina_pantallas()
    destino = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tempfile.gettempdir(), 'motorigen-conceptos.html')
    open(destino, 'w', encoding='utf-8').write(pagina())
    print(destino)
    print('ok', len(laminas))
