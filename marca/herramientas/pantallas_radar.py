# El inicio de la página y del app de Motorigen, con el radar de motores y la
# consulta por serial (15 dic 2026). Es solo una imagen de cómo se vería: el
# dueño la pidió así («haz la imagen de como se veria»), sin construir el inicio
# todavía, y el logo sigue sin confirmar. Reusa las piezas y la hoja de
# pantallas_luz.py y genera dos secciones: 17, el inicio de la página, y 18, el
# del app. foto_usos.cjs las fotografía desde el 17 (ver marca/LEEME.md).
# Uso: python3 pantallas_radar.py [ruta-del-html]   (por omisión, en la carpeta temporal)
#
# Los datos son de muestra —la ciudad, las distancias, los negocios, lo que hay
# en bodega, las marcas de la consulta—, salvo los años, la cilindrada y las
# versiones de los Cummins, que salen de la base de motores de la EPA
# (docs/buscador-de-seriales.md §6): los años modelo de cada nombre, su
# cilindrada (en pulgadas cúbicas antes de 2015: 912 son 14,9 litros, 855 son
# 14,0, 661 son 10,8, 540 son 8,9 y 505 son 8,3) y las versiones del ISX15 de
# 2013, con su potencia y su torque.
import math
import os
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import pantallas_luz as luz  # noqa: E402  (importarlo no escribe nada)
from pantallas_luz import (COLOR, PAPEL, logo_compacto, simbolo_svg, icono, lampara,  # noqa: E402
                           boton, tarjeta, navegador, telefono, LUPA, CAMARA, PIN, ATRAS, VISTO, POR_MODELO)

RADAR_IC = icono('<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.2"/><path d="M12 12 18 6"/>')
CHEV = icono('<path d="m6.5 9.5 5.5 5.5 5.5-5.5"/>')
CASA = icono('<path d="M4 11.2 12 4.5l8 6.7V20H4z"/><path d="M10 20v-5.2h4V20"/>')
CAMPANA = icono('<path d="M6.2 16.5V11a5.8 5.8 0 0 1 11.6 0v5.5l1.6 2H4.6z"/><path d="M10 20.5a2.1 2.1 0 0 0 4 0"/>')
LISTA = icono('<path d="M8.5 6.5H20M8.5 12H20M8.5 17.5H20M4.2 6.5h.6M4.2 12h.6M4.2 17.5h.6"/>')
PERSONA = icono('<circle cx="12" cy="8.4" r="3.8"/><path d="M4.6 20.2c1.3-3.9 4-5.9 7.4-5.9s6.1 2 7.4 5.9"/>')


# ---------------------------------------------------------------- el dibujito del motor
def dibujo_motor(cil=6, largo=1.0, alto=1.0, ancho=134, oscuro=False):
    """Un motor en línea, de lado y con el frente a la izquierda. No es una foto
    ni el modelo exacto: dice la forma. Los cilindros se cuentan en las
    lumbreras del múltiple y en los tornillos de la tapa; el tamaño, contra la
    raya del piso, que es la misma en todos."""
    L, A = 88 * largo, alto
    x0 = 16 + (88 - L) / 2
    x1 = x0 + L
    yf = 66.0                  # el fondo del cárter, sobre el piso
    yb2 = yf - 12 * A          # la base del bloque
    yb1 = yb2 - 23 * A         # la cara de arriba del bloque
    yh = yb1 - 9 * A           # la de arriba de la culata
    yv = yh - 8.5 * A          # la tapa de válvulas
    if oscuro:
        trazo, bloque, culata, gris, tapa, mult, perno, piso = (
            '#7CC4D0', '#172026', '#1C262D', '#22303A', '#0B5C6B', '#2C3B45', '#7CC4D0', '#2B3036')
    else:
        trazo, bloque, culata, gris, tapa, mult, perno, piso = (
            '#15181C', '#FFFFFF', '#F1F4F6', '#E3E8EB', '#0B5C6B', '#C7D0D6', '#DCEBEE', '#D5DADF')
    s = f'stroke="{trazo}" stroke-width="1.4" stroke-linejoin="round"'
    p = []
    p.append(f'<path d="M3 67.6H119" stroke="{piso}" stroke-width="1.2"/>')
    # la campana del volante, atrás
    p.append(f'<path {s} fill="{gris}" d="M{x1 - 1:.1f} {yb1 + 1:.1f}C{x1 + 12 * A:.1f} {yb1 + 4 * A:.1f} '
             f'{x1 + 12 * A:.1f} {yf - 7 * A:.1f} {x1 - 1:.1f} {yf - 1:.1f}Z"/>')
    # el cárter
    p.append(f'<path {s} fill="{gris}" d="M{x0 + 7:.1f} {yb2:.1f}H{x1 - 10:.1f}L{x1 - 15:.1f} {yf:.1f}'
             f'H{x0 + 11:.1f}Z"/>')
    # el bloque, la culata y la tapa
    p.append(f'<rect {s} fill="{bloque}" x="{x0:.1f}" y="{yb1:.1f}" width="{L:.1f}" height="{yb2 - yb1:.1f}" rx="2"/>')
    p.append(f'<rect {s} fill="{culata}" x="{x0 + 2:.1f}" y="{yh:.1f}" width="{L - 4:.1f}" height="{yb1 - yh:.1f}" rx="1.5"/>')
    p.append(f'<rect {s} fill="{tapa}" x="{x0 + 6:.1f}" y="{yv:.1f}" width="{L - 14:.1f}" height="{yh - yv + 1:.1f}" rx="4"/>')
    for i in range(cil):
        cx = x0 + 13 + i * (L - 28) / (cil - 1)
        p.append(f'<circle cx="{cx:.1f}" cy="{(yv + yh) / 2 + .5:.1f}" r="1.35" fill="{perno}"/>')
    # el filtro de aceite, adelante, y el motor de arranque, atrás
    p.append(f'<rect {s} fill="{culata}" x="{x0 + L * .2:.1f}" y="{yb1 + 9 * A:.1f}" width="{7.5 * A:.1f}" '
             f'height="{yb2 - yb1 - 3 * A:.1f}" rx="2"/>')
    p.append(f'<rect {s} fill="{culata}" x="{x1 - 27:.1f}" y="{yb2 - 8.5 * A:.1f}" width="{13 * A:.1f}" '
             f'height="{6.4 * A:.1f}" rx="3"/>')
    # el múltiple de escape: una lumbrera por cilindro, hasta el turbo
    ini, fin = x0 + 9, x1 - 24
    paso = (fin - ini) / cil
    for i in range(cil):
        px = ini + i * paso + paso * .2
        p.append(f'<rect {s} fill="{mult}" x="{px:.1f}" y="{yb1 - 3.5 * A:.1f}" width="{paso * .6:.1f}" '
                 f'height="{6 * A:.1f}" rx="1.3"/>')
    p.append(f'<rect {s} fill="{mult}" x="{ini:.1f}" y="{yb1 + 1.6 * A:.1f}" width="{x1 - 16 - ini:.1f}" '
             f'height="{4.6 * A:.1f}" rx="2.3"/>')
    # el turbo
    cx, cy, r = x1 - 12, yb1 + 4 * A, 8.2 * A
    p.append(f'<rect {s} fill="{bloque}" x="{cx - 2.8 * A:.1f}" y="{cy - r - 4.2 * A:.1f}" width="{5.6 * A:.1f}" '
             f'height="{5.4 * A:.1f}" rx="1"/>')
    p.append(f'<circle {s} fill="{bloque}" cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"/>')
    p.append(f'<path {s} fill="none" d="M{cx + r * .42:.1f} {cy:.1f}A{r * .7:.1f} {r * .7:.1f} 0 1 1 {cx:.1f} {cy - r * .7:.1f}"/>')
    p.append(f'<circle {s} fill="{perno}" cx="{cx:.1f}" cy="{cy:.1f}" r="{r * .38:.1f}"/>')
    # adelante: la polea del cigüeñal, la de la bomba de agua y la correa
    pc, rc = (x0 - 1, yb2 - 1 * A), 6.6 * A
    pb, rb = (x0, yb1 + 4.2 * A), 4.8 * A
    p.append(f'<path {s} fill="none" d="M{pc[0] - rc:.1f} {pc[1]:.1f}L{pb[0] - rb:.1f} {pb[1]:.1f}"/>')
    p.append(f'<circle {s} fill="{gris}" cx="{pb[0]:.1f}" cy="{pb[1]:.1f}" r="{rb:.1f}"/>')
    p.append(f'<circle {s} fill="{gris}" cx="{pc[0]:.1f}" cy="{pc[1]:.1f}" r="{rc:.1f}"/>')
    p.append(f'<circle fill="{trazo}" cx="{pc[0]:.1f}" cy="{pc[1]:.1f}" r="{1.7 * A:.1f}"/>')
    alto_px = ancho * 62 / 122
    return (f'<svg class="motor-dib" viewBox="0 8 122 62" width="{ancho}" height="{alto_px:.1f}" '
            f'aria-hidden="true">{"".join(p)}</svg>')


# ---------------------------------------------------------------- el radar
def polar(r, grados):
    """Del centro hacia afuera (r de 0 a 1) y en grados de brújula: el porcentaje del cuadro."""
    a = math.radians(grados)
    return 50 + 48 * r * math.sin(a), 50 - 48 * r * math.cos(a)


def radar(lado, puntos, centro='Bogotá', km=True, haz=50, chico=False):
    """La ciudad en el centro; los anillos son las distancias. Cada punto es lo
    que hay cerca: la bodega con sus motores, un repuesto con su luz o un
    taller aliado."""
    anillos = ''.join(f'<circle class="anillo" cx="100" cy="100" r="{r}"/>' for r in (32, 64, 96))
    textos = ''
    if km:
        for r, t in zip((32, 64, 96), ('25 km', '100 km', '300 km')):
            textos += f'<text class="km" x="103" y="{100 - r + 8}">{t}</text>'
    hx = 100 + 96 * math.sin(math.radians(haz))
    hy = 100 - 96 * math.cos(math.radians(haz))
    svg = (f'<svg viewBox="0 0 200 200" aria-hidden="true"><path class="cruz" d="M100 4V196M4 100H196"/>'
           f'{anillos}<line class="haz" x1="100" y1="100" x2="{hx:.1f}" y2="{hy:.1f}"/>{textos}</svg>')
    barrido = (f'<i class="rad-barrido" style="background:conic-gradient(from {haz - 80}deg,'
               f'rgba(124,196,208,0) 0deg,rgba(124,196,208,.3) 80deg,rgba(124,196,208,0) 80.4deg)"></i>')
    marcas = ''
    for pt in puntos:
        x, y = polar(pt['r'], pt['g'])
        if pt['tipo'] == 'bodega':
            cosa = f'<span class="rad-bodega">{simbolo_svg(COLOR["grafito"], 9 if chico else 11)}</span>'
        elif pt['tipo'] == 'luz':
            cosa = lampara(pt['color'])
        else:
            cosa = '<i class="rad-rombo"></i>'
        rotulo = f'<span class="rad-rotulo">{pt["rotulo"]}</span>' if pt.get('rotulo') and not chico else ''
        marcas += f'<span class="rad-punto" style="left:{x:.1f}%;top:{y:.1f}%">{cosa}{rotulo}</span>'
    nombre = '' if chico else f'<b>{centro}</b>'
    return (f'<div class="radar{" chico" if chico else ""}" style="width:{lado}px;height:{lado}px">'
            f'{svg}{barrido}{marcas}<span class="rad-centro">{PIN}{nombre}</span></div>')


# Lo que hay cerca de la ciudad, de muestra: la bodega con dos motores, cinco
# repuestos de vendedores certificados, cada uno con su luz, y tres talleres aliados.
CERCA = [
    {'tipo': 'bodega', 'r': .27, 'g': 100, 'rotulo': 'Bodega · 12 km'},
    {'tipo': 'luz', 'r': .5, 'g': 32, 'color': 'verde', 'rotulo': 'Culata · 40 km'},
    {'tipo': 'luz', 'r': .55, 'g': 208, 'color': 'amarilla'},
    {'tipo': 'luz', 'r': .7, 'g': 318, 'color': 'verde'},
    {'tipo': 'luz', 'r': .82, 'g': 118, 'color': 'roja'},
    {'tipo': 'luz', 'r': .9, 'g': 252, 'color': 'verde'},
    {'tipo': 'taller', 'r': .37, 'g': 146},
    {'tipo': 'taller', 'r': .6, 'g': 156},
    {'tipo': 'taller', 'r': .76, 'g': 22},
]

LEYENDA_RADAR = (f'<span><span class="rad-bodega">{simbolo_svg(COLOR["grafito"], 9)}</span><b>2</b> motores</span>'
                 f'<span>{lampara("verde")}<b>5</b> repuestos, con su luz</span>'
                 f'<span><i class="rad-rombo"></i><b>3</b> talleres aliados</span>')


# ---------------------------------------------------------------- los datos
# Los modelos Cummins del ejemplo. Los años y la cilindrada, de la EPA; lo que
# hay en bodega, de muestra.
MODELOS = [
    ('ISX15', '14,9 L', '2010–2016', 6, 1.0, 1.0, ('hay', '2 en bodega'), True),
    ('X15', '14,9 L', '2017–2026', 6, 1.0, 1.0, ('no', 'Avíseme si llega'), False),
    ('N14', '14,0 L', 'hasta 2002', 6, .97, .96, ('hay', '1 en bodega'), False),
    ('ISM', '10,8 L', '1998–2008', 6, .9, .91, ('camino', '1 en camino'), False),
    ('ISL 9', '8,9 L', '2010–2016', 6, .85, .87, ('no', 'Avíseme si llega'), False),
    ('ISC 8.3', '8,3 L', '1998–2012', 6, .83, .85, ('hay', '1 en bodega'), False),
]
ANIOS_ISX15 = ['2010', '2011', '2012', '2013', '2014', '2015', '2016']
# El ISX15 de 2013 en la EPA: 18 versiones; estas son seis, con su potencia y su torque.
VERSIONES = [
    ('400', '410 hp', 'a 1.698 rpm', '1.450 lb-pie', 'a 1.000 rpm', False),
    ('425', '436 hp', 'a 1.698 rpm', '1.650 lb-pie', 'a 1.000 rpm', False),
    ('450', '461 hp', 'a 1.698 rpm', '1.550 o 1.650 lb-pie', 'a 1.000 rpm', False),
    ('450ST', '461 hp', 'a 1.698 rpm', '1.650 o 1.750 lb-pie', 'a 1.000 rpm', True),
    ('485', '471 hp', 'a 1.888 rpm', '1.650 o 1.850 lb-pie', 'a 1.200 rpm', False),
    ('500', '486 hp', 'a 1.888 rpm', '1.650 o 1.850 lb-pie', 'a 1.200 rpm', False),
]
MARCAS_RADAR = ['Cummins', 'Isuzu', 'Caterpillar', 'Detroit', 'International']
# En la consulta: en gris, las marcas de las que todavía sabemos poco (ejemplo).
MARCAS_CONSULTA = [('Cummins', 'elegida'), ('Caterpillar', ''), ('Detroit', ''), ('Volvo', ''), ('Mack', ''),
                   ('International', ''), ('PACCAR', ''), ('Isuzu', ''), ('Hino', 'gris'),
                   ('Mercedes-Benz', 'gris'), ('Weichai', 'gris'), ('Yuchai', 'gris')]
LEYENDA_GRIS = 'En gris, las marcas que todavía conocemos poco: se consultan igual, con la foto de la placa.'


def sel(etiqueta, valor, debajo=''):
    sub = f'<small>{debajo}</small>' if debajo else ''
    return f'<div class="sel"><span class="et">{etiqueta}</span><b>{valor}</b>{sub}{CHEV}</div>'


def tarjeta_modelo(m, ancho=128):
    nombre, litros, anios, cil, largo, alto, (estado, hay), activo = m
    marca = '<span class="elegido">Elegido</span>' if activo else ''
    return (f'<div class="modelo{" activo" if activo else ""}">{marca}{dibujo_motor(cil, largo, alto, ancho)}'
            f'<b>{nombre}</b><span class="meta">{litros} · {anios}</span>'
            f'<span class="hay {estado}"><i></i>{hay}</span></div>')


def chips_marcas():
    return '<div class="chips-marcas">' + ''.join(
        f'<span class="{c}">{m}</span>' for m, c in MARCAS_CONSULTA) + '</div>'


secciones = []


def seccion(num, titulo, contenido, nota='', fondo=PAPEL):
    secciones.append(f'<section data-pantalla="{num}"><header><span>{num}</span><h2>{titulo}</h2><p>{nota}</p></header>'
                     f'<div class="lienzo" style="background:{fondo}">{contenido}</div></section>')


# ---------------------------------------------------------------- 17 · El inicio de la página
def barra_inicio():
    enlaces = ''.join(f'<span class="{"activo" if e == "Radar" else ""}">{e}</span>'
                      for e in ['Radar', 'Motores', 'Repuestos', 'Consulta', 'Talleres aliados'])
    return (f'<div class="barra">{logo_compacto("#FFFFFF", 150)}<nav>{enlaces}</nav>'
            f'<span class="ini-entrar">Entrar</span><span class="mi-taller">Registrar mi taller</span></div>')


hero = (f'<div class="ini-hero"><div class="ini-izq"><span class="et">Radar de motores diésel</span>'
        f'<h1>Encuentre el motor que necesita.</h1>'
        f'<p class="bajada">Por su referencia o cerca de su ciudad, cada motor con la luz que dice cómo está.</p>'
        f'<div class="ini-caja"><div class="modos"><span class="activo">{RADAR_IC}Por referencia</span>'
        f'<span>{LUPA}Por serial</span></div>'
        f'<div class="sels">{sel("1 · Marca", "Cummins")}{sel("2 · Modelo", "ISX15", "14,9 L")}'
        f'{sel("3 · Año", "2013")}{sel("4 · Versión", "450ST", "461 hp")}</div>'
        f'<div class="fila-buscar"><div class="sel ciudad">{PIN}<span><span class="et">Cerca de</span>'
        f'<b>Bogotá</b></span>{CHEV}</div>{boton("Buscar en el radar")}</div></div></div>'
        f'<div class="ini-der">{radar(336, CERCA)}<div class="rad-leyenda">{LEYENDA_RADAR}</div></div></div>')

modelos = (f'<div class="ini-modelos"><div class="ini-cab"><div><h2>Los modelos que manejamos.</h2>'
           f'<p>El dibujo dice la forma y el tamaño; la foto real va en cada motor.</p></div>'
           f'<div class="marcas-tabs">' + ''.join(
               f'<span class="{"activo" if m == "Cummins" else ""}">{m}</span>' for m in MARCAS_RADAR)
           + '<span class="otra">¿Otra marca?</span></div></div>'
           f'<div class="mod-rejilla">{"".join(tarjeta_modelo(m) for m in MODELOS)}</div></div>')

filas_version = ''.join(
    f'<li class="{"activo" if act else ""}"><b>{v}</b><span>{hp}<small>{rpm}</small></span>'
    f'<span>{tor}<small>{rpm2}</small></span></li>' for v, hp, rpm, tor, rpm2, act in VERSIONES)
versiones = (f'<div class="ini-panel"><div class="cab-panel"><h3>El ISX15 de 2013: sus versiones.</h3>'
             f'<span class="etq-fuente">EPA</span></div>'
             f'<div class="anios">' + ''.join(
                 f'<span class="{"activo" if a == "2013" else ""}">{a}</span>' for a in ANIOS_ISX15) + '</div>'
             f'<div class="ver-cabeza"><span class="et">Versión</span><span class="et">Potencia</span>'
             f'<span class="et">Torque</span></div><ul class="versiones">{filas_version}</ul>'
             f'<p class="mas">Y 12 versiones más. <span class="enlace">Verlas todas</span></p>'
             f'<p class="nota-ver">¿No sabe la versión? La dice la placa del motor: consulte su serial.</p></div>')

consulta = (f'<div class="ini-panel"><div class="cab-panel"><h3>¿Ya tiene el motor? Consulte su serial.</h3></div>'
            f'<p class="sub-panel">Le contamos lo que dicen la placa, la EPA y la marca, con la fuente de cada dato.</p>'
            f'<div class="con-campo"><div class="campo"><span class="escrito">00000000</span></div>'
            f'{boton(CAMARA + "Foto de la placa", "contorno")}</div>'
            f'<div class="reconocido"><b class="ok">{VISTO}</b><span><b>El número tiene 8 cifras: parece un Cummins.</b> '
            f'¿Es otra marca? Elíjala abajo.</span></div>'
            f'<div class="con-marcas"><span class="et">Marcas</span>{chips_marcas()}'
            f'<p class="leyenda-gris"><i></i>{LEYENDA_GRIS}</p></div>'
            f'<div class="con-pie">{boton("Consultar", ancho=180)}</div></div>')

vitrina = (f'<div class="ini-vitrina"><div class="ini-cab"><div><h2>Lo último que llegó.</h2></div>'
           f'<span class="enlace">Ver todos los motores</span></div><div class="rejilla cuatro">' + ''.join(
               tarjeta(POR_MODELO[m], precio=False, alto_foto=150) for m in
               ['Cummins ISX15', 'Isuzu 4JJ1 · para NKR', 'Cummins ISC 8.3', 'Isuzu 4HK1 · para NPR']) + '</div></div>')

pagina = (barra_inicio() + hero + modelos + f'<div class="ini-dos">{versiones}{consulta}</div>' + vitrina)
seccion('17', 'El inicio de la página', navegador('motorigen.com', 'Motorigen · motores diésel', pagina),
        'Solo una imagen de cómo se vería; todavía no se construye, y el logo está sin confirmar. '
        'Datos de muestra, salvo los años, la cilindrada y las versiones, que son de la EPA.')


# ---------------------------------------------------------------- 18 · El inicio del app
tabs_app = ('<div class="app-tabs">' + ''.join(
    f'<span class="{"activo" if n == "Inicio" else ""}">{ic}{n}</span>' for ic, n in
    [(CASA, 'Inicio'), (RADAR_IC, 'Radar'), (CAMARA, 'Consultar'), (LISTA, 'Mis motores'), (PERSONA, 'Cuenta')])
    + '</div>')

cel_inicio = (f'<div class="app-top">{logo_compacto(COLOR["grafito"], 104)}'
              f'<span class="campana">{CAMPANA}<i></i></span></div>'
              f'<div class="app-saludo"><h3>Buenos días.</h3><p>{PIN}Taller de muestra · Bogotá</p></div>'
              f'<div class="app-radar">{radar(124, CERCA, km=False, chico=True)}<div>'
              f'<span class="et">Cerca de Bogotá</span><ul>'
              f'<li><span class="rad-bodega">{simbolo_svg(COLOR["grafito"], 8)}</span><b>2</b> motores</li>'
              f'<li>{lampara("verde")}<b>5</b> repuestos</li>'
              f'<li><i class="rad-rombo"></i><b>3</b> talleres</li></ul>'
              f'<span class="enlace-noche">Abrir el radar</span></div></div>'
              f'<div class="app-dos"><div><span class="ic">{dibujo_motor(6, 1, 1, 92)}</span>'
              f'<b>Por referencia</b><small>Marca, modelo, año y versión</small></div>'
              f'<div><span class="ic">{CAMARA}</span><b>Por serial</b><small>La foto de la placa o el número</small></div></div>'
              f'<div class="app-aviso">{CAMPANA}<span>Le avisamos cuando llegue<b>ISX15 · 2013 · 450ST</b></span></div>'
              f'{tabs_app}')

cel_referencia = (f'<div class="app-cabeza"><span class="volver">{ATRAS}</span><h3>Radar por referencia</h3></div>'
                  f'<div class="pasos4"><span class="hecho">Marca</span><span class="ahora">Modelo</span>'
                  f'<span>Año</span><span>Versión</span></div>'
                  f'<div class="app-marca"><span>Marca<b>Cummins</b></span><span class="enlace">Cambiar</span></div>'
                  f'<h3 class="app-titulo">Elija el modelo.</h3>'
                  f'<div class="app-modelos">{"".join(tarjeta_modelo(m, 104) for m in MODELOS)}</div>'
                  f'<div class="cel-fijo">{boton("Siguiente: el año", ancho=248)}</div>')

placa = ('<div class="placa"><i class="remache"></i><i class="remache"></i><i class="remache"></i>'
         '<i class="remache"></i><p>ENGINE SERIAL NO. <b>00000000</b></p><p>MODEL <b>ISX15 450ST</b></p>'
         '<p>CPL <b>0000</b> · DATE OF MFR <b>00/00</b></p><p class="raya"></p><p class="raya corta"></p></div>')
cel_consulta = (f'<div class="app-camara"></div>'
                f'<div class="app-cabeza clara"><span class="volver">{ATRAS}</span><h3>Consultar un serial</h3></div>'
                f'<div class="visor"><i></i><i></i><i></i><i></i>{placa}</div>'
                f'<p class="visor-texto">Apunte a la placa del motor.</p><span class="disparador"><i></i></span>'
                f'<div class="app-hoja"><span class="asa"></span><span class="et">O escriba el serial</span>'
                f'<div class="campo"><span class="escrito">00000000</span>{LUPA}</div>'
                f'<div class="reconocido"><b class="ok">{VISTO}</b><span><b>Parece un Cummins</b> (8 cifras).</span></div>'
                f'{chips_marcas()}<p class="leyenda-gris"><i></i>En gris, las marcas que todavía conocemos poco.</p></div>')

telefonos = (f'<div class="telefonos">{telefono(cel_inicio)}{telefono(cel_referencia)}'
             f'{telefono(cel_consulta, "#15191C", oscuro=True)}</div>'
             f'<div class="leyendas"><span>El inicio: el radar de su ciudad y las dos entradas, por referencia y por serial.</span>'
             f'<span>Por referencia: la marca, el modelo con su dibujo, el año y la versión.</span>'
             f'<span>Por serial: la foto de la placa o el número; en gris, las marcas que conocemos poco.</span></div>')
seccion('18', 'El inicio del app', telefonos,
        'El mismo radar y la misma consulta, en el celular, con el logo sin confirmar. Datos de '
        'muestra, salvo los años y la cilindrada de cada modelo, que son de la EPA.')


# ---------------------------------------------------------------- la hoja de estilos
CSS = '''
/* 17 · el inicio de la página */
.ini-entrar{font:600 14px 'Barlow';color:#fff;margin-left:4px}
.ini-hero{display:grid;grid-template-columns:1fr 340px;gap:34px;align-items:center;padding:34px 34px 30px 30px;background:radial-gradient(70% 110% at 84% 50%,#173C44 0,#15181C 64%)}
.ini-izq>.et{color:var(--petroleo-noche)}
.ini-hero h1{font:700 50px/1 'Barlow Semi Condensed';color:#fff;margin:10px 0 12px;letter-spacing:.2px}
.ini-hero .bajada{font:500 17px/1.4 'Barlow';color:#C9CFD4;max-width:520px;text-wrap:balance}
.ini-caja{margin-top:22px;background:#fff;border-radius:10px;padding:0 16px 16px;clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px)}
.modos{display:flex;gap:24px;margin:0 -16px 14px;padding:0 22px;border-bottom:1px solid var(--linea)}
.modos span{display:inline-flex;align-items:center;gap:7px;padding:13px 0 11px;font:600 14.5px 'Barlow';color:var(--texto2)}
.modos svg{width:17px;height:17px}
.modos .activo{color:var(--petroleo);box-shadow:inset 0 -2.5px 0 var(--petroleo)}
.sels{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.sel{position:relative;display:flex;flex-direction:column;justify-content:center;min-height:58px;padding:7px 26px 7px 11px;background:#fff;border:1px solid #C9D0D6;border-radius:6px}
.sel .et{font-size:10px;letter-spacing:.7px}
.sel b{font:700 18px/1.15 'Barlow Semi Condensed';white-space:nowrap}
.sel small{font:500 11.5px 'Barlow';color:var(--texto2);white-space:nowrap}
.sel>svg:last-child{position:absolute;right:8px;top:50%;width:16px;height:16px;margin-top:-8px;color:var(--texto2)}
.fila-buscar{display:flex;gap:8px;margin-top:8px}
.fila-buscar .sel{flex:1;flex-direction:row;align-items:center;justify-content:flex-start;gap:10px}
.fila-buscar .sel>span{display:flex;flex-direction:column}
.fila-buscar .sel>svg:first-child{width:20px;height:20px;flex:none;color:var(--petroleo)}
.fila-buscar .boton{height:58px;padding:0 28px;font-size:16px}
.ini-der{display:flex;flex-direction:column;align-items:center;gap:18px}
/* el radar */
.radar{position:relative;flex:none;border-radius:50%;background:radial-gradient(circle,#12343B 0,#0E1D22 58%,#0A1114 100%);box-shadow:inset 0 0 0 1px #24434A,0 0 0 7px rgba(124,196,208,.06),0 0 0 14px rgba(124,196,208,.03)}
.radar>svg{position:absolute;inset:0;width:100%;height:100%}
.radar .anillo{fill:none;stroke:rgba(124,196,208,.34);stroke-width:.7}
.radar .cruz{stroke:rgba(124,196,208,.14);stroke-width:.6;fill:none}
.radar .haz{stroke:rgba(124,196,208,.8);stroke-width:.9}
.radar .km{font:600 6.4px 'Barlow';fill:#7CC4D0}
.rad-barrido{position:absolute;inset:0;border-radius:50%}
.rad-punto{position:absolute;display:flex;align-items:center;transform:translate(-50%,-50%)}
.rad-punto .lampara{width:12px;height:12px}
.rad-rombo{display:block;flex:none;width:10px;height:10px;background:#7CC4D0;transform:rotate(45deg);box-shadow:0 0 0 2px rgba(124,196,208,.18),0 0 9px rgba(124,196,208,.65)}
.rad-bodega{display:flex;align-items:center;justify-content:center;flex:none;width:22px;height:22px;border-radius:50%;background:#fff;box-shadow:0 0 0 3px rgba(255,255,255,.18)}
.rad-rotulo{position:absolute;left:calc(100% + 7px);top:50%;transform:translateY(-50%);font:600 11.5px 'Barlow';color:#EEF1F3;white-space:nowrap;background:rgba(10,14,16,.88);padding:2px 7px;border-radius:3px}
.rad-centro{position:absolute;left:50%;top:50%;width:0;height:0}
.rad-centro svg{position:absolute;left:-10px;top:-18px;width:20px;height:20px;color:#fff;stroke-width:2.2;filter:drop-shadow(0 0 5px rgba(124,196,208,.9))}
.rad-centro b{position:absolute;left:0;top:5px;transform:translateX(-50%);font:700 13px 'Barlow Semi Condensed';color:#fff;letter-spacing:.3px;white-space:nowrap}
.radar.chico .rad-punto .lampara{width:8px;height:8px}
.radar.chico .rad-rombo{width:7px;height:7px}
.radar.chico .rad-bodega{width:15px;height:15px;box-shadow:0 0 0 2px rgba(255,255,255,.18)}
.radar.chico .rad-centro svg{left:-7px;top:-13px;width:14px;height:14px}
.radar.chico{box-shadow:inset 0 0 0 1px #24434A}
.rad-leyenda{display:flex;gap:16px;font:500 13px 'Barlow';color:#C9CFD4}
.rad-leyenda>span{display:flex;align-items:center;gap:7px;white-space:nowrap}
.rad-leyenda b{color:#fff;font-weight:600}
.rad-leyenda .lampara{width:11px;height:11px}
.rad-leyenda .rad-bodega{width:18px;height:18px;box-shadow:none}
.rad-leyenda .rad-rombo{width:9px;height:9px}
/* los modelos, con su dibujo */
.ini-modelos{padding:26px 26px 6px}
.ini-cab{display:flex;align-items:flex-end;justify-content:space-between;gap:20px;margin-bottom:14px}
.ini-cab h2{font-size:29px;line-height:1.05}
.ini-cab p{font:500 14px 'Barlow';color:var(--texto2);margin-top:5px}
.marcas-tabs{display:flex;gap:6px;align-items:center}
.marcas-tabs span{font:600 13.5px 'Barlow';padding:7px 12px;border-radius:5px;background:#fff;border:1px solid var(--linea);color:var(--grafito)}
.marcas-tabs .activo{background:var(--grafito);color:#fff;border-color:var(--grafito)}
.marcas-tabs .otra{background:none;border-color:transparent;color:var(--petroleo);text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1.5px}
.mod-rejilla{display:grid;grid-template-columns:repeat(6,1fr);gap:12px}
.modelo{position:relative;display:flex;flex-direction:column;background:#fff;border-radius:9px;padding:12px 12px 12px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px)}
.modelo.activo{background:var(--petroleo-claro)}
.modelo .elegido{position:absolute;right:8px;top:8px;font:600 10.5px 'Barlow';color:#fff;background:var(--petroleo);padding:2px 6px;border-radius:3px}
.modelo .motor-dib{display:block;margin:4px auto 8px}
.modelo b{font:700 20px/1.1 'Barlow Semi Condensed'}
.modelo .meta{font:500 12.5px 'Barlow';color:var(--texto2);margin-top:2px;white-space:nowrap}
.modelo .hay{display:inline-flex;align-items:center;gap:6px;margin-top:8px;font:600 12px 'Barlow';color:var(--petroleo);white-space:nowrap}
.modelo .hay i{width:7px;height:7px;border-radius:50%;background:var(--petroleo)}
.modelo .hay.camino i{background:none;box-shadow:inset 0 0 0 1.5px var(--petroleo)}
.modelo .hay.no{color:var(--texto2)}
.modelo .hay.no i{display:none}
/* las versiones y la consulta */
.ini-dos{display:grid;grid-template-columns:1fr 1fr;gap:16px;padding:14px 26px 6px}
.ini-panel{display:flex;flex-direction:column;background:#fff;border-radius:10px;padding:18px 20px 18px;clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px)}
.ini-panel h3{font-size:23px;line-height:1.1}
.cab-panel{display:flex;align-items:center;justify-content:space-between;gap:10px}
.etq-fuente{font:500 12px 'Barlow';color:var(--petroleo);background:var(--petroleo-claro);padding:2px 7px;border-radius:4px;white-space:nowrap}
.anios{display:flex;gap:6px;margin:14px 0 12px}
.anios span{flex:1;text-align:center;font:600 14px 'Barlow';padding:7px 0;border-radius:5px;background:var(--aluminio)}
.anios .activo{background:var(--grafito);color:#fff}
.ver-cabeza,.versiones li{display:grid;grid-template-columns:96px 1fr 1.3fr;gap:10px;padding:0 10px}
.ver-cabeza .et{font-size:10px}
.versiones li{align-items:baseline;padding:7px 10px;border-top:1px solid #edf0f2;font:600 14px 'Barlow'}
.versiones li:first-child{margin-top:5px}
.versiones li b{font:700 17px 'Barlow Semi Condensed'}
.versiones li small{display:block;font:500 11.5px 'Barlow';color:var(--texto2)}
.versiones li.activo{background:var(--petroleo-claro);border-radius:5px;border-top-color:transparent}
.versiones li.activo+li{border-top-color:transparent}
.mas{font:500 13.5px 'Barlow';color:var(--texto2);margin-top:8px;padding:0 10px}
.mas .enlace{font-size:13.5px;margin-left:4px}
.nota-ver{margin-top:auto;padding:10px 12px;font:500 13.5px/1.35 'Barlow';background:var(--aluminio);border-radius:6px}
.sub-panel{font:500 14px/1.4 'Barlow';color:var(--texto2);margin-top:6px}
.con-campo{display:flex;gap:8px;margin-top:14px}
.con-campo .campo{flex:1;width:auto;height:48px}
.escrito{font:600 17px 'Barlow';color:var(--grafito);letter-spacing:1.5px}
.con-campo .boton{height:48px}
.con-campo .boton svg{width:18px;height:18px;margin-right:8px}
.reconocido{display:flex;align-items:flex-start;gap:9px;margin-top:10px;padding:9px 12px;background:var(--petroleo-claro);border-radius:6px;font:500 13.5px/1.35 'Barlow'}
.reconocido .ok{flex:none;margin-top:0;background:var(--petroleo);color:#fff}
.reconocido b{font-weight:600}
.con-marcas{margin-top:14px}
.con-marcas>.et{display:block;margin-bottom:8px}
.chips-marcas{display:flex;flex-wrap:wrap;gap:6px}
.chips-marcas span{font:600 13.5px 'Barlow';padding:6px 11px;border-radius:5px;background:#fff;border:1px solid #C9D0D6;color:var(--grafito)}
.chips-marcas .elegida{background:var(--grafito);border-color:var(--grafito);color:#fff}
.chips-marcas .gris{color:#A3AAB1;border:1px dashed #C9CFD4;background:#F6F7F8}
.leyenda-gris{display:flex;align-items:flex-start;gap:8px;margin-top:10px;font:500 13px/1.4 'Barlow';color:var(--texto2)}
.leyenda-gris i{flex:none;width:22px;height:14px;margin-top:2px;border:1px dashed #C3C9CE;border-radius:3px;background:#F6F7F8}
.con-pie{display:flex;align-items:center;gap:14px;margin-top:auto;padding-top:14px}
/* la vitrina */
.ini-vitrina{padding:22px 26px 28px}
.ini-vitrina .ini-cab{align-items:baseline}
.rejilla.cuatro{grid-template-columns:repeat(4,1fr);gap:14px}
/* 18 · el app */
.app-top{display:flex;align-items:center;justify-content:space-between;padding:48px 16px 0}
.campana{position:relative;display:flex;width:24px;height:24px;color:var(--grafito)}
.campana svg{width:24px;height:24px}
.campana i{position:absolute;right:1px;top:1px;width:8px;height:8px;border-radius:50%;background:var(--petroleo);box-shadow:0 0 0 2px var(--aluminio)}
.app-saludo{padding:14px 16px 0}
.app-saludo h3{font-size:24px}
.app-saludo p{display:flex;align-items:center;gap:4px;font:500 12.5px 'Barlow';color:var(--texto2);margin-top:2px}
.app-saludo p svg{width:14px;height:14px}
.app-radar{display:grid;grid-template-columns:124px 1fr;gap:12px;align-items:center;margin:12px 14px 0;padding:12px;background:var(--grafito);border-radius:10px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px)}
.app-radar .et{color:#9AA3AB;font-size:9.5px;letter-spacing:.7px}
.app-radar ul{margin-top:5px}
.app-radar li{display:flex;align-items:center;gap:7px;font:500 12.5px 'Barlow';color:#C9CFD4;padding:2.5px 0}
.app-radar li b{color:#fff;font-weight:600;margin-right:-3px}
.app-radar li .lampara{width:10px;height:10px}
.app-radar li .rad-rombo{width:8px;height:8px;margin:0 1px}
.app-radar li .rad-bodega{width:15px;height:15px;box-shadow:none;margin-left:-2px}
.app-radar .enlace-noche{display:inline-block;margin-top:6px;font-size:12.5px}
.app-dos{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:8px 14px 0}
.app-dos>div{display:flex;flex-direction:column;background:#fff;border-radius:9px;padding:9px 10px 10px;clip-path:polygon(12px 0,100% 0,100% 100%,0 100%,0 12px)}
.app-dos .ic{display:flex;align-items:center;justify-content:center;height:54px;border-radius:6px;background:var(--aluminio)}
.app-dos .ic>svg:not(.motor-dib){width:28px;height:28px;color:var(--petroleo)}
.app-dos b{font:700 16px/1.1 'Barlow Semi Condensed';margin-top:7px}
.app-dos small{font:500 11.5px/1.3 'Barlow';color:var(--texto2);margin-top:2px}
.app-aviso{display:flex;align-items:center;gap:10px;margin:8px 14px 0;padding:10px 12px;background:var(--petroleo-claro);border-radius:8px}
.app-aviso>svg{width:20px;height:20px;color:var(--petroleo);flex:none}
.app-aviso span{font:500 11.5px 'Barlow';color:#3c4147}
.app-aviso b{display:block;font:700 15px 'Barlow Semi Condensed';color:var(--grafito)}
.app-tabs{position:absolute;left:0;right:0;bottom:0;display:grid;grid-template-columns:repeat(5,1fr);padding:8px 4px 22px;background:#fff;border-top:1px solid var(--linea)}
.app-tabs span{display:flex;flex-direction:column;align-items:center;gap:3px;font:600 10px 'Barlow';color:#7a8188;white-space:nowrap}
.app-tabs svg{width:21px;height:21px}
.app-tabs .activo{color:var(--petroleo)}
.app-cabeza{display:flex;align-items:center;gap:10px;padding:46px 14px 0}
.app-cabeza .volver{display:flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;background:#fff;color:var(--grafito)}
.app-cabeza h3{font-size:19px}
.pasos4{display:grid;grid-template-columns:repeat(4,1fr);gap:5px;padding:14px 14px 0}
.pasos4 span{display:flex;flex-direction:column;gap:5px;font:600 10.5px 'Barlow';color:#9AA3AB}
.pasos4 span::before{content:'';height:3px;border-radius:2px;background:#D5DADF}
.pasos4 .hecho{color:var(--grafito)}
.pasos4 .hecho::before{background:var(--grafito)}
.pasos4 .ahora{color:var(--petroleo)}
.pasos4 .ahora::before{background:var(--petroleo)}
.app-marca{display:flex;align-items:center;justify-content:space-between;margin:12px 14px 0;padding:8px 12px;background:#fff;border-radius:7px;font:500 12.5px 'Barlow';color:var(--texto2)}
.app-marca b{font:700 16px 'Barlow Semi Condensed';color:var(--grafito);margin-left:7px}
.app-marca .enlace{font-size:12.5px}
.app-titulo{font-size:21px;padding:12px 14px 0}
.app-modelos{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:8px 14px 0}
.app-modelos .modelo{padding:9px 10px 10px}
.app-modelos .modelo .motor-dib{margin:2px auto 5px}
.app-modelos .modelo b{font-size:17px}
.app-modelos .modelo .meta{font-size:11.5px}
.app-modelos .modelo .hay{font-size:11px;margin-top:5px}
.app-modelos .modelo .elegido{font-size:9.5px;right:6px;top:6px}
.app-camara{position:absolute;inset:0;background:radial-gradient(85% 55% at 50% 30%,#3B444B 0,#15191C 72%)}
.app-cabeza.clara{position:relative}
.app-cabeza.clara h3{color:#fff}
.app-cabeza.clara .volver{background:rgba(255,255,255,.16);color:#fff}
.visor{position:absolute;left:28px;right:28px;top:106px;height:148px}
.visor>i{position:absolute;width:26px;height:26px;border:0 solid #fff}
.visor>i:nth-child(1){left:0;top:0;border-width:3px 0 0 3px;border-radius:7px 0 0 0}
.visor>i:nth-child(2){right:0;top:0;border-width:3px 3px 0 0;border-radius:0 7px 0 0}
.visor>i:nth-child(3){left:0;bottom:0;border-width:0 0 3px 3px;border-radius:0 0 0 7px}
.visor>i:nth-child(4){right:0;bottom:0;border-width:0 3px 3px 0;border-radius:0 0 7px 0}
.placa{position:absolute;left:16px;right:16px;top:20px;bottom:20px;padding:12px 16px;background:linear-gradient(165deg,#DDE2E5 0,#B9C1C6 55%,#A7B0B6 100%);border-radius:4px;box-shadow:0 6px 16px rgba(0,0,0,.45),inset 0 0 0 1px rgba(255,255,255,.35);transform:rotate(-2deg)}
.placa .remache{position:absolute;width:6px;height:6px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#F3F5F6,#7D868C)}
.placa .remache:nth-child(1){left:5px;top:5px}
.placa .remache:nth-child(2){right:5px;top:5px}
.placa .remache:nth-child(3){left:5px;bottom:5px}
.placa .remache:nth-child(4){right:5px;bottom:5px}
.placa p{font:600 9px/1.55 'Barlow';color:#3A4046;letter-spacing:.6px;white-space:nowrap}
.placa p b{font:700 10.5px 'Barlow';color:#15181C;letter-spacing:1px}
.placa .raya{height:3px;margin-top:6px;background:rgba(58,64,70,.35);border-radius:2px}
.placa .raya.corta{width:60%;margin-top:4px}
.visor-texto{position:absolute;left:0;right:0;top:264px;text-align:center;font:600 13.5px 'Barlow';color:#fff}
.disparador{position:absolute;left:50%;top:290px;width:52px;height:52px;margin-left:-26px;border-radius:50%;border:3px solid #fff;padding:4px}
.disparador i{display:block;width:100%;height:100%;border-radius:50%;background:#fff}
.app-hoja{position:absolute;left:0;right:0;bottom:0;height:248px;padding:8px 14px 0;background:#fff;border-radius:18px 18px 0 0}
.app-hoja .asa{display:block;width:36px;height:4px;margin:0 auto 10px;border-radius:2px;background:#D5DADF}
.app-hoja>.et{display:block;margin-bottom:6px;font-size:10px}
.app-hoja .campo{width:auto;height:40px;justify-content:space-between}
.app-hoja .escrito{font-size:15px}
.app-hoja .reconocido{margin-top:8px;padding:7px 10px;font-size:12px}
.app-hoja .reconocido .ok{width:16px;height:16px}
.app-hoja .reconocido .ok svg{width:10px;height:10px}
.app-hoja .chips-marcas{gap:4px;margin-top:9px}
.app-hoja .chips-marcas span{font-size:11.5px;padding:3px 7px}
.app-hoja .leyenda-gris{font-size:11px;line-height:1.35;margin-top:8px;gap:6px}
.app-hoja .leyenda-gris i{width:16px;height:11px}
'''

if __name__ == '__main__':
    html = (f'<!doctype html><html lang="es"><meta charset="utf-8"><title>Motorigen · el radar y la consulta</title>'
            f'<style>{luz.FUENTES}{luz.RAIZ}{luz.CSS}{CSS}</style>{"".join(secciones)}</html>')
    destino = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tempfile.gettempdir(), 'motorigen-pantallas-radar.html')
    open(destino, 'w', encoding='utf-8').write(html)
    print(destino)
    print('ok', len(secciones))
