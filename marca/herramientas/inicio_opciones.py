# Tres opciones del inicio de la página de Motorigen (17 dic 2026). El dueño:
# «dejame ver 3 opciones de home, en algunas cosas quiero que sea animado, pero
# no mucho para que siga viéndose serio, esto debe ser algo muy puntual antes
# de escribir todo el codigo» (docs/decisiones.md, 17 dic).
#
# Las tres dicen lo mismo y en el mismo orden —el de docs/estrategia.md §3, sin
# quitar nada del inicio dibujado el 15 dic (pantallas_radar.py)— y cambian la
# entrada, el tono y lo poco que se mueve:
#   A · El tablero: de noche. El radar gira despacio y cada punto se enciende
#       cuando el haz lo toca; cada motor hace la prueba de luces al aparecer,
#       como el tablero de un camión al girar la llave.
#   B · El origen: de día. El viaje de un motor se dibuja una vez, de Florida a
#       la bodega de Medellín, donde se prende su luz.
#   C · La vitrina: blanca, los motores primero. Cada uno prende su luz al
#       aparecer, y el serial se escribe solo en la consulta.
# Lo que se mueve, se mueve una vez —salvo el radar de A, que es un radar—, y
# con «reducir el movimiento» encendido en el teléfono todo queda quieto en su
# final.
#
# Sale una sola página con las tres y su mando: cambiar de opción, verla en
# computador o en celular y repetir la animación. Las letras van dentro,
# recortadas a lo que se usa, para que se abra igual en cualquier parte. La
# página se acomoda al ancho de su marco (consultas de contenedor), y por eso
# el modo «Celular» del computador enseña lo mismo que un teléfono de verdad.
#
# Datos de muestra: los motores, sus fechas y las cuentas. Son de verdad los
# años, la cilindrada y las versiones de los Cummins (de la EPA, como el 15
# dic), las ciudades de la bodega y de los aliados (dato 12), sus distancias en
# línea recta desde Bogotá y su rumbo, el horario (pregunta 61) y lo que dice
# cada texto, que sale de lo decidido.
#
# Uso: python3 inicio_opciones.py [ruta]   (por omisión, marca/propuesta/inicio/index.html)
import base64
import io
import math
import os
import sys

from fontTools import subset
from fontTools.ttLib import TTFont

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from manual_piezas import C, FUENTE, logo, CSS_LUZ  # noqa: E402
from pantallas_luz import (lampara, luz_foto, tablero, icono, simbolo_svg,  # noqa: E402
                           LUPA, CAMARA, PIN, PLAY, VISTO)
from pantallas_radar import dibujo_motor, VERSIONES, ANIOS_ISX15  # noqa: E402

DESTINO = os.path.join(AQUI, '..', 'propuesta', 'inicio', 'index.html')

# ---------------------------------------------------------------- los íconos
CHAT = icono('<path d="M20.4 11.7a8.4 8.4 0 0 1-12.3 7.4l-4.6 1.3 1.4-4.3a8.4 8.4 0 1 1 15.5-4.4z"/>')
MENU = icono('<path d="M4 7h16M4 12h16M4 17h16"/>')
CHEV = icono('<path d="m6.5 9.5 5.5 5.5 5.5-5.5"/>')
FLECHA = icono('<path d="M5 12h14M13.5 6.5 19 12l-5.5 5.5"/>')
RADAR_IC = icono('<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.2"/><path d="M12 12 18 6"/>')
RAYO = icono('<path d="M13.2 3 5.5 13.4h5.6L10.4 21l7.7-10.4h-5.6z"/>')
CAMION = icono('<path d="M2.8 6.2h11v9.6h-11zM13.8 9.4h3.9l3.5 3.6v2.8h-7.4"/><circle cx="7" cy="17.6" r="1.9"/>'
               '<circle cx="17.2" cy="17.6" r="1.9"/>')
RELOJ = icono('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.4V12l3.1 2"/>')
BODEGA = icono('<path d="M3.5 20V9.2L12 4l8.5 5.2V20"/><path d="M7.5 20v-6.5h9V20M7.5 16.7h9"/>')
LISTA = icono('<path d="M8.5 6.5H20M8.5 12H20M8.5 17.5H20M4.2 6.5h.6M4.2 12h.6M4.2 17.5h.6"/>')
OTRA_VEZ = icono('<path d="M4.5 12a7.5 7.5 0 1 0 2.2-5.3"/><path d="M4.5 4.5v4h4"/>')


# ---------------------------------------------------------------- los datos
# Lo que hay cerca de Bogotá. La distancia es en línea recta y el rumbo, el de
# la brújula, los dos calculados con las coordenadas de cada ciudad: Medellín,
# 239 km al 316; Cali, 307 km al 243; Cúcuta, 394 km al 26. El aliado de Bogotá
# va junto al centro.
CIUDAD = 'Bogotá'
ANILLOS = (150, 300, 450)
PUNTOS = [
    {'tipo': 'bodega', 'km': 239, 'g': 316, 'rotulo': 'Medellín', 'lado': 'der'},
    {'tipo': 'aliado', 'km': 307, 'g': 243, 'rotulo': 'Cali', 'lado': 'der'},
    {'tipo': 'aliado', 'km': 394, 'g': 26, 'rotulo': 'Cúcuta', 'lado': 'izq'},
    {'tipo': 'aliado', 'km': 42, 'g': 62, 'rotulo': None, 'lado': 'der'},
]

# Los modelos Cummins del 15 dic: los años y la cilindrada, de la EPA; lo que
# hay, de muestra. Lo que no tenemos dice «Encárguelo» (§7 de la estrategia).
MODELOS = [
    ('ISX15', '14,9 L', '2010–2016', 1.0, 1.0, 'hay', '2 en bodega', True),
    ('X15', '14,9 L', '2017–2026', 1.0, 1.0, 'no', 'Encárguelo', False),
    ('N14', '14,0 L', 'hasta 2002', .97, .96, 'hay', '1 en bodega', False),
    ('ISM', '10,8 L', '1998–2008', .9, .91, 'camino', '1 en camino', False),
    ('ISL 9', '8,9 L', '2010–2016', .85, .87, 'no', 'Encárguelo', False),
    ('ISC 8.3', '8,3 L', '1998–2012', .83, .85, 'hay', '1 en bodega', False),
]
MARCAS = ['Cummins', 'Isuzu', 'Caterpillar', 'Detroit Diesel']
MARCAS_CONSULTA = [('Cummins', 'elegida'), ('Caterpillar', ''), ('Detroit', ''), ('International', ''),
                   ('Isuzu', ''), ('Volvo', ''), ('Mack', ''), ('Hino', 'gris'), ('Weichai', 'gris')]

T_VERDE = [('arranque', 'verde', 'Prende'), ('garantia', 'verde', '3 meses'),
           ('completo', 'verde', 'Completo'), ('papeles', 'verde', 'Al día')]

# Lo último que llegó. Cada uno enseña una luz y lleva sus precios, hasta tres
# (estrategia §3 y §4): la luz dice cómo está hoy y el cliente escoge.
LLEGARON = [
    {'modelo': 'Cummins ISX15', 'anio': '2016', 'luz': 'verde', 'video': True, 'quien': 'De Motorigen · Medellín',
     't': T_VERDE, 'precios': ['Prendido', 'Con garantía']},
    {'modelo': 'Isuzu 4JJ1 · para NKR', 'anio': '2017', 'luz': 'apagada', 'detalle': 'La luz se prende con la prueba.',
     'nuevo': True, 'quien': 'De Motorigen · Medellín',
     't': [('arranque', 'apagada', 'Por probar'), ('garantia', 'apagada', 'Al probarlo'),
           ('completo', 'verde', 'Completo'), ('papeles', 'verde', 'Al día')],
     'precios': ['Sin probar', 'Prendido', 'Con garantía']},
    {'modelo': 'Cummins ISC 8.3', 'anio': '2009', 'luz': 'amarilla', 'detalle': 'Le falta el turbo.', 'video': True,
     'quien': 'Aliado certificado · Cali',
     't': [('arranque', 'verde', 'Prende'), ('garantia', 'verde', '2 meses'),
           ('completo', 'amarilla', 'Sin turbo'), ('papeles', 'verde', 'Al día')],
     'precios': ['Prendido', 'Con garantía']},
    {'modelo': 'Isuzu 4HK1 · para NPR', 'anio': '2015', 'luz': 'verde', 'video': True, 'quien': 'De Motorigen · Medellín',
     't': [('arranque', 'verde', 'Prende'), ('garantia', 'verde', '1 mes'),
           ('completo', 'verde', 'Completo'), ('papeles', 'verde', 'Al día')],
     'precios': ['Con garantía'], 'estado': 'Separado'},
]
POR_PROBAR = [('arranque', 'apagada', 'Por probar'), ('garantia', 'apagada', 'Al probarlo'),
              ('completo', 'verde', 'Completo'), ('papeles', 'verde', 'Al día')]
# Lo que viene en camino: con su luz apagada y la fecha en que llega
# (estrategia §6). La estación en que va, de muestra.
VIENEN = [
    {'modelo': 'Cummins X15', 'anio': '2018', 'estacion': 'En aduana · Buenaventura', 'llega': 'Llega hacia el 20 ene'},
    {'modelo': 'Isuzu 4HK1 · para NPR', 'anio': '2016', 'estacion': 'Embarcado', 'llega': 'Llega hacia el 3 feb'},
    {'modelo': 'Cummins ISM', 'anio': '2007', 'estacion': 'Comprado · Florida, EE. UU.', 'llega': 'Llega hacia el 17 feb'},
]
# El viaje de un motor, en sus cinco estaciones (estrategia §6). Las fechas, de muestra.
ESTACIONES = [
    ('Comprado', 'Florida, EE. UU.', '12 nov'),
    ('Embarcado', 'En el puerto de salida', '18 nov'),
    ('En aduana', 'Buenaventura', '2 dic'),
    ('En bodega', 'Medellín: aquí se prueba y se prende su luz', '9 dic'),
    ('Entregado', 'En su taller', None),
]
ENTRADAS = [
    ('disponibles', 'Disponibles', '24 motores', 'En nuestra bodega y, si no lo tenemos, en las de los aliados.', BODEGA),
    ('camino', 'En camino', '8 motores', 'Desde EE. UU., con la fecha en que llegan. Se separan antes.', CAMION),
    ('encargar', 'Encargar', 'Respuesta en 48 h', 'Si no lo tenemos, se lo conseguimos un 20 % más barato.', LISTA),
]


# ---------------------------------------------------------------- las piezas
def nav(op):
    tinta = '#FFFFFF' if op == 'a' else C['grafito']
    enlaces = ''.join(f'<a class="{"activo" if e == "Motores" else ""}">{e}</a>' for e in
                      ['Motores', 'En camino', 'Encargar', 'Consultar un serial', 'Aliados', 'Para talleres'])
    return (f'<header class="nav"><div class="ancho">{logo("compacta", tinta, ancho=148)}<nav>{enlaces}</nav>'
            f'<div class="der"><a class="entrar">Entrar</a><span class="boton chico">{CHAT}<span>Escríbanos</span></span>'
            f'<span class="menu" aria-label="Menú">{MENU}</span></div></div></header>')


def sel(etiqueta, valor, debajo='', vacio=False):
    sub = f'<small>{debajo}</small>' if debajo else ''
    return f'<div class="sel{" vacio" if vacio else ""}"><span class="et">{etiqueta}</span><b>{valor}</b>{sub}{CHEV}</div>'


def ciudad():
    return f'<div class="sel ciudad">{PIN}<span><span class="et">Su ciudad</span><b>{CIUDAD}</b></span>{CHEV}</div>'


def buscador(op):
    """El radar del 15 dic: por referencia, por serial (una sola casilla, que
    entiende también el VIN y la foto de la placa: pregunta 30) y, los de
    generador, también por su potencia (pregunta 69)."""
    modos = (f'<div class="modos" role="tablist"><button class="activo" data-modo="ref">{RADAR_IC}<span class="largo">Por referencia</span>'
             f'<span class="corto">Referencia</span></button>'
             f'<button data-modo="serial">{LUPA}<span class="largo">Por serial</span><span class="corto">Serial</span>'
             f'</button><button data-modo="gen">{RAYO}<span class="largo">De generador</span>'
             f'<span class="corto">Generador</span></button></div>')
    ref = (f'<div class="panel-modo" data-panel="ref"><div class="sels">'
           f'{sel("1 · Marca", "Cummins")}{sel("2 · Modelo", "ISX15", "14,9 L")}'
           f'{sel("3 · Año", "2013")}{sel("4 · Versión", "450ST", "461 hp")}</div>'
           f'<div class="fila-buscar">{ciudad()}<span class="boton grande">Buscar en el radar</span></div></div>')
    serial = (f'<div class="panel-modo" data-panel="serial" hidden><div class="fila-serial">'
              f'<div class="campo"><span class="et">Serial, VIN o placa</span><b class="dato">00000000</b></div>'
              f'<span class="boton contorno grande"><span>{CAMARA}Foto de la placa</span></span></div>'
              f'<p class="ayuda">Lo reconoce solo: el serial del motor, el VIN del camión o la foto de su placa.</p>'
              f'<div class="fila-buscar">{ciudad()}<span class="boton grande">Buscar en el radar</span></div></div>')
    gen = (f'<div class="panel-modo" data-panel="gen" hidden><div class="sels tres">'
           f'{sel("1 · Marca", "Cummins")}{sel("2 · Modelo", "KTA38")}'
           f'{sel("O su potencia", "En kVA o kW", vacio=True)}</div>'
           f'<p class="ayuda">Solo el motor, sin la planta.</p>'
           f'<div class="fila-buscar">{ciudad()}<span class="boton grande">Buscar en el radar</span></div></div>')
    return f'<div class="buscador" data-pestanas="modo">{modos}{ref}{serial}{gen}</div>'


def polar(r, grados):
    a = math.radians(grados)
    return 50 + 48 * r * math.sin(a), 50 - 48 * r * math.cos(a)


def radar(variante='noche', km=True, rotulos=True):
    """La ciudad del cliente en el centro; los anillos son las distancias. Cada
    punto es dónde está lo que se vende: la bodega de Motorigen o un aliado."""
    anillos = ''.join(f'<circle class="anillo" cx="100" cy="100" r="{r}"/>' for r in (32, 64, 96))
    textos = ''
    if km:
        textos = ''.join(f'<text class="km" x="103" y="{100 + r - 3}">{k} km</text>'
                         for r, k in zip((32, 64, 96), ANILLOS))
    fondo = (f'<svg class="fondo" viewBox="0 0 200 200" aria-hidden="true"><path class="cruz" d="M100 4V196M4 100H196"/>'
             f'{anillos}{textos}</svg>')
    giro = ('<div class="giro"><i></i><svg viewBox="0 0 200 200" aria-hidden="true">'
            '<line class="haz" x1="100" y1="100" x2="100" y2="4"/></svg></div>')
    marcas = ''
    tinta = C['grafito'] if variante == 'noche' else '#FFFFFF'
    for p in PUNTOS:
        x, y = polar(p['km'] / ANILLOS[-1], p['g'])
        if p['tipo'] == 'bodega':
            cosa = f'<span class="rad-bodega">{simbolo_svg(tinta, 12)}</span>'
        else:
            cosa = '<i class="rad-rombo"></i>'
        rot = f'<span class="rad-rotulo">{p["rotulo"]}</span>' if p['rotulo'] and rotulos else ''
        marcas += (f'<span class="rad-punto {p["lado"]}" style="left:{x:.1f}%;top:{y:.1f}%;--g:{p["g"]}">'
                   f'{cosa}{rot}</span>')
    nombre = f'<b>{CIUDAD}</b>' if rotulos else ''
    return (f'<div class="radar {variante}">{fondo}{giro}{marcas}'
            f'<span class="rad-centro">{PIN}{nombre}</span></div>')


def leyenda_radar(variante='noche'):
    tinta = C['grafito'] if variante == 'noche' else '#FFFFFF'
    return (f'<div class="rad-leyenda"><span><span class="rad-bodega">{simbolo_svg(tinta, 10)}</span>'
            f'Bodega de Motorigen</span><span><i class="rad-rombo"></i>Aliados certificados</span></div>'
            f'<p class="rad-nota">De Medellín a su ciudad, de 1 a 3 días.</p>')


def entradas(op, pestanas=False):
    """Debajo del radar, las tres entradas para quien solo quiere mirar."""
    if pestanas:
        return ('<div class="entradas-tabs" role="tablist">' + ''.join(
            f'<button class="{"activo" if i == 0 else ""}" data-vista="{k}">{ic}<span>{t}</span>'
            f'<small>{c}</small></button>' for i, (k, t, c, _, ic) in enumerate(ENTRADAS))
            + '<span class="enlace">Ver todos los motores</span></div>')
    return '<div class="entradas">' + ''.join(
        f'<a class="entrada"><span class="ic">{ic}</span><span class="txt"><b>{t}</b><small class="dato">{c}</small>'
        f'<span>{d}</span></span><span class="fl">{FLECHA}</span></a>' for k, t, c, d, ic in ENTRADAS) + '</div>'


def precios(lista, elegido=None):
    return '<div class="precios">' + ''.join(
        f'<div class="pr{" elegido" if i == elegido else ""}"><span>{n}</span><b class="dato">$ XX.XXX.XXX</b>'
        f'<small>Mecánicos y talleres: <b class="dato">$ XX.XXX.XXX</b></small></div>'
        for i, n in enumerate(lista)) + '</div>'


def tarjeta(m, i=0, anima=False):
    """Cada motor dice, en este orden: la foto con su luz, sus cuatro testigos,
    la marca y el modelo, su origen, dónde está, de quién es y sus precios, y un
    solo botón: «Separar» (estrategia §3)."""
    extra = luz_foto(m['luz'], m.get('detalle'))
    if m.get('nuevo'):
        extra += '<span class="etq-foto">Llegó esta semana</span>'
    elif m.get('llega'):
        extra += f'<span class="etq-foto">{m["llega"]}</span>'
    elif m.get('video'):
        extra += f'<span class="video">{PLAY} Video de la prueba</span>'
    chip = f'<span class="chip-estado">{m["estado"]}</span>' if m.get('estado') else ''
    pie = ('<div class="pie-motor"><span class="enlace">Hoja de vida</span>'
           + ('' if m.get('estado') else '<span class="boton">Separar</span>') + '</div>')
    donde = m['quien'] + (f' · {m["estacion"]}' if m.get('estacion') else '')
    return (f'<article class="motor"{" data-anima" if anima else ""} style="--i:{i}">'
            f'<div class="foto">{extra}<span class="texto-foto">Foto real del motor</span></div>'
            f'<div class="motor-cuerpo">{tablero(m["t"])}'
            f'<div class="motor-titulo"><h3>{m["modelo"]} <small>· {m["anio"]}</small></h3>{chip}</div>'
            f'<p class="motor-dato dato">Serial 00000000 · Origen: EE. UU.</p>'
            f'<p class="motor-quien">{donde}</p>{precios(m["precios"], m.get("elegido"))}{pie}</div></article>')


def vitrina(anima=False, cabeza=True):
    cab = ('<div class="sec-cab"><div><h2>Lo último que llegó.</h2><p>Cada motor dice cómo está, lo bueno y lo malo: '
           'la luz, sus cuatro testigos y sus precios, que ve todo el mundo.</p></div>'
           '<span class="enlace">Ver todos los motores</span></div>') if cabeza else ''
    return (f'{cab}<div class="rejilla-motores">'
            + ''.join(tarjeta(m, i, anima) for i, m in enumerate(LLEGARON)) + '</div>')


def en_camino_tarjetas(anima=False):
    mot = [dict(m, luz='apagada', detalle='La luz se prende con la prueba.', quien='De Motorigen',
                t=POR_PROBAR, precios=['Sin probar', 'Prendido', 'Con garantía']) for m in VIENEN]
    return '<div class="rejilla-motores tres">' + ''.join(tarjeta(m, i, anima) for i, m in enumerate(mot)) + '</div>'


def encargo():
    return ('<div class="encargo"><div><h3>Se lo conseguimos.</h3><p>Díganos qué motor necesita. En 48 horas hábiles '
            'le decimos si se consigue, un 20 % más barato que uno disponible. Pedirlo no cuesta nada.</p></div>'
            f'<div class="sels tres">{sel("El motor", "Cummins ISX15 · 2013")}'
            f'{sel("Para qué lo quiere", "Para instalar")}{sel("Para cuándo", "Este mes")}</div>'
            f'<div class="fila-buscar">{ciudad()}<span class="boton grande">Encargar</span></div></div>')


def modelos():
    tarj = ''.join(
        f'<div class="modelo{" activo" if act else ""}">{"<span class=elegido>Elegido</span>" if act else ""}'
        f'{dibujo_motor(6, la, al, 128)}<b>{nom}</b><span class="meta">{lit} · {an}</span>'
        f'<span class="hay {est}"><i></i>{hay}</span></div>'
        for nom, lit, an, la, al, est, hay, act in MODELOS)
    marcas = ''.join(f'<span class="{"activo" if m == "Cummins" else ""}">{m}</span>' for m in MARCAS)
    return (f'<div class="sec-cab"><div><h2>Los modelos que manejamos.</h2><p>El dibujo dice la forma y el tamaño; '
            f'la foto real va en cada motor.</p></div><div class="marcas-tabs">{marcas}'
            f'<span class="gen">{RAYO}De generador</span></div></div><div class="rejilla-modelos">{tarj}</div>')


def versiones():
    filas = ''.join(
        f'<li class="{"activo" if act else ""}"><b class="dato">{v}</b><span>{hp}<small>{rpm}</small></span>'
        f'<span>{tor}<small>{rpm2}</small></span></li>' for v, hp, rpm, tor, rpm2, act in VERSIONES)
    anios = ''.join(f'<span class="{"activo" if a == "2013" else ""}">{a}</span>' for a in ANIOS_ISX15)
    return (f'<div class="panel"><div class="cab-panel"><h3>El ISX15 de 2013: sus versiones.</h3>'
            f'<span class="etq-fuente">Fuente: EPA</span></div><div class="anios">{anios}</div>'
            f'<div class="ver-cabeza"><span class="et">Versión</span><span class="et">Potencia</span>'
            f'<span class="et">Torque</span></div><ul class="versiones">{filas}</ul>'
            f'<p class="mas">Y 12 versiones más. <span class="enlace">Verlas todas</span></p>'
            f'<p class="nota-ver">¿No sabe la versión? La dice la placa del motor: consulte su serial.</p></div>')


def consulta(anima=False):
    """La consulta del serial, como quedó el 17 dic (buscador-de-seriales §9):
    lo primero, gratis; el informe, por WhatsApp, con el mensaje que envía el
    cliente: nos escribe él primero."""
    chips = ''.join(f'<span class="{c}">{m}</span>' for m, c in MARCAS_CONSULTA)
    return (f'<div class="panel consulta"{" data-anima" if anima else ""}><div class="cab-panel">'
            f'<h3>¿Ya tiene el motor? Consulte su serial.</h3></div>'
            f'<p class="sub-panel">Gratis: la marca, el modelo y si tenemos uno así. El año, la potencia y de dónde '
            f'viene, en un informe por WhatsApp.</p>'
            f'<div class="fila-serial"><div class="campo"><span class="et">Serial, VIN o placa</span>'
            f'<b class="dato"><span class="escribe">00000000</span><i class="cursor"></i></b></div>'
            f'<span class="boton contorno"><span>{CAMARA}Foto de la placa</span></span></div>'
            f'<div class="reconocido"><b class="ok">{VISTO}</b><span><b>Cummins ISX15.</b> Tenemos 2 así en la bodega de '
            f'Medellín.</span></div>'
            f'<div class="informe"><span class="boton grande">{CHAT}Recibir el informe por WhatsApp</span>'
            f'<p>Se abre su WhatsApp con el mensaje ya escrito; usted lo envía.</p>'
            f'<p class="aviso-datos">[Junto al botón, el aviso de datos personales —Ley 1581 de 2012—, que revisa '
            f'el abogado.]</p></div>'
            f'<div class="con-marcas"><span class="et">¿No es la marca? Elíjala</span><div class="chips-marcas">{chips}'
            f'</div><p class="leyenda-gris"><i></i>En gris, las marcas que todavía conocemos poco: se consultan igual, '
            f'con la foto de la placa.</p></div></div>')


def viaje(anima=False, llega=4, titulo=True):
    """El viaje de un motor en sus cinco estaciones, en línea: de lado en el
    computador y de arriba abajo en el celular."""
    est = ''
    for n, (nombre, donde, fecha) in enumerate(ESTACIONES, 1):
        clase = 'hecha' if n <= llega else 'falta'
        luz = (f'<span class="luz-est">{lampara("verde")}Prende, con garantía</span>' if n == 4 else '')
        punto = simbolo_svg(C['grafito'], 15) if n == llega else n
        est += (f'<li class="estacion {clase}{" bodega" if n == 4 else ""}{" aqui" if n == llega else ""}" '
                f'style="--n:{n}"><span class="punto dato">{punto}</span><b>{nombre}</b><span class="donde">{donde}</span>'
                f'<span class="fecha dato">{fecha or "Pendiente"}</span>{luz}</li>')
    cab = ('<p class="viaje-titulo"><span class="et">El viaje de un motor</span>'
           '<b>Cummins ISX15 · Serial 00000000</b></p>') if titulo else ''
    return (f'<div class="viaje"{" data-anima" if anima else ""} style="--avance:{(llega - 1) / 4}">{cab}'
            f'<div class="pista"><div class="via"><i></i></div><ol>{est}</ol></div>'
            f'<p class="viaje-nota">Si va a otra ciudad, entre la bodega y su taller: «En camino a su ciudad», '
            f'de 1 a 3 días.</p></div>')


# El arco del viaje (B): una curva de Florida a su taller, con las estaciones
# repartidas por su largo. Se calcula aquí para que el marcador sepa cuándo
# pasa por cada una.
ARCO_VB = (1200, 230)
ARCO = ((40, 178), (330, 24), (870, 24), (1160, 150))


def _bezier(t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = ARCO
    u = 1 - t
    return (u ** 3 * x0 + 3 * u * u * t * x1 + 3 * u * t * t * x2 + t ** 3 * x3,
            u ** 3 * y0 + 3 * u * u * t * y1 + 3 * u * t * t * y2 + t ** 3 * y3)


def _largos(pasos=2000):
    pts = [_bezier(i / pasos) for i in range(pasos + 1)]
    acum = [0.0]
    for a, b in zip(pts, pts[1:]):
        acum.append(acum[-1] + math.dist(a, b))
    return pts, acum


def arco(llega=4):
    """Las cinco estaciones a la misma distancia sobre la curva."""
    pts, acum = _largos()
    total = acum[-1]
    nodos = []
    for k in range(5):
        meta = total * k / 4
        i = min(range(len(acum)), key=lambda j: abs(acum[j] - meta))
        nodos.append((pts[i], k / 4))
    w, h = ARCO_VB
    d = 'M{} {}C{} {} {} {} {} {}'.format(*[v for p in ARCO for v in p])
    fin = (llega - 1) / 4
    rot = ''
    for n, (((x, y), f), (nombre, donde, fecha)) in enumerate(zip(nodos, ESTACIONES), 1):
        hecho = ' hecho' if f <= fin else ''
        bodega = ' bodega' if n == 4 else ''
        luz = (f'<span class="luz-est">{lampara("verde")}Prende, con garantía</span>' if n == 4 else '')
        rot += (f'<span class="nodo{bodega}{hecho}" data-f="{f:.4f}" '
                f'style="left:{x / w * 100:.2f}%;top:{y / h * 100:.2f}%"><i class="dato">{n}</i></span>'
                f'<span class="rot{bodega}{hecho}" data-f="{f:.4f}" '
                f'style="left:{x / w * 100:.2f}%;top:{y / h * 100:.2f}%"><b>{nombre}</b><span>{donde}</span>'
                f'<span class="fecha dato">{fecha or "Pendiente"}</span>{luz}</span>')
    # Sin el guion, el arco se ve en su final: el motor en la bodega.
    (xm, ym), _ = nodos[llega - 1]
    return (f'<div class="arco llego" data-arco data-fin="{fin}"><svg viewBox="0 0 {w} {h}" aria-hidden="true">'
            f'<path class="ruta-base" d="{d}"/><path class="ruta" d="{d}"/></svg>{rot}'
            f'<span class="motorcito" style="left:{xm / w * 100:.2f}%;top:{ym / h * 100:.2f}%">'
            f'{simbolo_svg(C["grafito"], 16)}</span></div>')


def sello_mini():
    return (f'<div class="sello-mini"><span>{simbolo_svg(C["aluminio"], 34)}</span><b>ALIADO<br>CERTIFICADO</b>'
            f'<small>por Motorigen</small><em>[Ciudad] · desde [año]</em></div>')


def origen(con_viaje=True, anima_viaje=False):
    vienen = ''.join(
        f'<article class="viene"><div class="foto">{luz_foto("apagada")}'
        f'<span class="texto-foto">Foto real del motor</span></div><div class="viene-cuerpo">'
        f'<h3>{v["modelo"]} <small>· {v["anio"]}</small></h3><p class="motor-quien">De Motorigen · Origen: EE. UU.</p>'
        f'<p class="va-en"><i></i>{v["estacion"]}</p><p class="llega dato">{v["llega"]}</p>'
        f'<span class="boton">Separar</span></div></article>' for v in VIENEN)
    return (f'<div class="sec-cab"><div><span class="et sobre">Desde su origen</span><h2>Lo traemos desde su origen.</h2>'
            f'<p>Los Cummins, desde EE. UU., donde tenemos bodega y gente, en Florida. Cada motor dice su origen y, en '
            f'su hoja de vida, el camión de donde salió y su VIN, cuando se saben.</p></div></div>'
            + (viaje(anima_viaje) if con_viaje else '')
            + f'<div class="vienen"><div class="vienen-cab"><h3>Los que vienen en camino ahora.</h3>'
              f'<span class="enlace">Ver los 8</span></div><div class="vienen-lista">{vienen}</div></div>')


def propios():
    ciudades = ''.join(f'<span class="chip-ciudad">{PIN}{c}</span>' for c in ('Cúcuta', 'Cali', 'Bogotá'))
    return (f'<div class="dos-col">'
            f'<div class="tarjeta-sec"><div class="foto grande"><span class="texto-foto">Foto real de la bodega de '
            f'Medellín</span></div><span class="chip-de">De Motorigen</span>'
            f'<h3>Motores propios, probados en nuestra bodega.</h3><ul class="lista">'
            f'<li>{VISTO}Comprados, traídos y probados por nosotros.</li>'
            f'<li>{VISTO}El video de la prueba, con el serial en el cuadro.</li>'
            f'<li>{VISTO}La bodega de Medellín se visita con cita.</li></ul></div>'
            f'<div class="tarjeta-sec aliados">{sello_mini()}<h3>Aliados certificados por Motorigen, con nuestras '
            f'mismas reglas.</h3><p>Bodegas que también importan. Sus motores salen cuando no tenemos el que usted '
            f'busca, cada uno con su ciudad y su sello.</p><div class="ciudades">{ciudades}</div>'
            f'<span class="boton contorno"><span>Hágase aliado</span></span></div></div>')


def compra():
    pasos = [('Busque su motor.', 'Por su referencia, por su serial o por la potencia de su planta.'),
             ('Escoja el suyo.', 'De los que hay o de los que vienen; si no lo tenemos, encárguelo.'),
             ('Sepárelo.', 'Con un solo pago queda a su nombre. Si es de los que prenden, lo ve encender por '
                           'videollamada antes de que salga.'),
             ('Pague el resto al recibirlo.', 'Sígalo hasta su taller y, antes de bajarlo, compare el serial con '
                                              'su hoja de vida.')]
    falla = ['Si se arrepiente antes de que salga, se le devuelve todo, también el envío.',
             'Si no llega en la fecha que le dimos, puede cancelar y se le devuelve todo lo que pagó.',
             'Si llega distinto de lo dicho, usted decide: se lo lleva con su precio nuevo, le buscamos otro o se '
             'le devuelve todo.']
    return (f'<div class="sec-cab"><div><span class="et sobre">Cómo se compra</span>'
            f'<h2>Sepárelo y pague el resto al recibirlo.</h2></div></div><ol class="pasos">'
            + ''.join(f'<li><span class="num dato">0{i}</span><b>{t}</b><p>{d}</p></li>'
                      for i, (t, d) in enumerate(pasos, 1))
            + '</ol><div class="falla"><span class="et">Si algo falla</span><ul>'
            + ''.join(f'<li>{f}</li>' for f in falla) + '</ul></div>')


def talleres():
    beneficios = [('El 5 % menos', 'en cada motor, debajo de cada precio.'),
                  ('El envío, el 20 % menos', 'a su ciudad, asegurado.'),
                  ('Lo que llega, 24 horas antes', 'que los demás, con «Avíseme cuando llegue».'),
                  ('Su enlace para sus clientes', 'lo que compren le deja el 5 %, y se le paga cada viernes.')]
    return (f'<div class="talleres"><div><span class="et sobre">Para talleres y mecánicos</span>'
            f'<h2>Para talleres y mecánicos, su precio.</h2><p class="bajada-sec">Sin documentos: su nombre, su ciudad '
            f'y las marcas que trabaja. También quien les hace mantenimiento a las plantas eléctricas.</p>'
            f'<span class="boton grande">Inscríbase</span></div><ul class="beneficios">'
            + ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in beneficios)
            + '</ul></div>')


def empresa():
    datos = [('[Razón social]', 'NIT [000.000.000-0] · Registrada en la Cámara de Comercio (RUES).'),
             ('La bodega de Medellín', 'Se visita con cita. De lunes a viernes, de 8 a 6, y el sábado, de 8 a 2.'),
             ('Pague solo a las cuentas que le muestra la página.', 'La separación, por la pasarela o a la cuenta del '
              'negocio; el resto, al vendedor, al recibir su motor.')]
    return (f'<div class="sec-cab"><div><span class="et sobre">La empresa</span>'
            f'<h2>Más de 10 años trayendo motores.</h2></div></div><div class="empresa">'
            + ''.join(f'<div><b>{t}</b><p>{d}</p></div>' for t, d in datos) + '</div>')


def pie():
    cols = [('Motores', ['Disponibles', 'En camino', 'Encargar', 'Consultar un serial']),
            ('Motorigen', ['Aliados certificados', 'Para talleres', 'La empresa', 'Hágase aliado']),
            ('Ayuda', ['Cómo se compra', 'Garantías', 'Quejas y reclamos', 'Escríbanos por WhatsApp'])]
    return (f'<footer class="pie"><div class="ancho"><div class="pie-arriba"><div class="pie-marca">'
            f'{logo("horizontal", C["aluminio"], ancho=250)}<p>Original desde su origen.</p></div>'
            + ''.join(f'<div class="pie-col"><span class="et">{t}</span>' + ''.join(f'<a>{e}</a>' for e in es) + '</div>'
                      for t, es in cols)
            + '</div><div class="pie-abajo"><span>[Razón social] · NIT [000.000.000-0] · Medellín, Colombia</span>'
              '<span>Términos · Datos personales</span></div></div></footer>')


def seccion(clase, contenido, anima=False):
    return f'<section class="sec {clase}"{" data-anima" if anima else ""}><div class="ancho">{contenido}</div></section>'


def comunes(op, vitrina_aqui=True, viaje_en_origen=True):
    """Lo que sigue a la entrada, igual en las tres; cambia el fondo de cada
    franja, que pone la hoja de cada opción."""
    partes = [seccion('s-modelos', modelos() + f'<div class="dos">{versiones()}{consulta(op == "c")}</div>')]
    if vitrina_aqui:
        partes.append(seccion('s-vitrina', vitrina(anima=op == 'a')))
    partes += [seccion('s-origen', origen(viaje_en_origen)), seccion('s-propios', propios()),
               seccion('s-compra', compra()), seccion('s-talleres', talleres()), seccion('s-empresa', empresa())]
    return ''.join(partes) + pie()


# ---------------------------------------------------------------- las tres opciones
def opcion_a():
    hero = (f'<section class="hero"><div class="ancho hero-a"><div class="hero-texto">'
            f'<span class="et sobre">Radar de motores diésel</span><h1>Original desde su origen.</h1>'
            f'<p class="bajada">Motores diésel, usados y remanufacturados, traídos desde su origen. Cada uno dice cómo '
            f'está, lo bueno y lo malo.</p>{buscador("a")}</div>'
            f'<div class="hero-radar">{radar("noche")}{leyenda_radar("noche")}</div></div>'
            f'<div class="ancho">{entradas("a")}</div></section>')
    return f'<div class="inicio op-a">{nav("a")}{hero}{comunes("a")}</div>'


def opcion_b():
    hero = (f'<section class="hero"><div class="ancho"><span class="et sobre">Motores diésel importados</span>'
            f'<h1>Original desde su origen.</h1><p class="bajada">Motores diésel, usados y remanufacturados, traídos '
            f'desde su origen. Cada uno dice cómo está, lo bueno y lo malo.</p>{buscador("b")}'
            f'<div class="viaje-hero"><p class="viaje-titulo"><span class="et">Así viene un motor</span>'
            f'<b>Cummins ISX15 · Serial 00000000</b></p>{arco()}{viaje(anima=True, titulo=False)}</div></div></section>')
    cerca = (f'<section class="sec s-cerca"><div class="ancho cerca"><div class="cerca-radar">{radar("claro")}'
             f'{leyenda_radar("claro")}</div><div class="cerca-texto"><div class="cerca-cabeza"><span class="et sobre">'
             f'Cerca de su ciudad</span><h2>Lo nuestro, primero.</h2><p class="bajada-sec">Si lo tenemos, sale el '
             f'nuestro, esté donde esté, con su transporte a su ciudad. Si no, los aliados certificados que lo tienen, '
             f'o se lo conseguimos.</p></div>{entradas("b")}</div></div></section>')
    return f'<div class="inicio op-b">{nav("b")}{hero}{cerca}{comunes("b", viaje_en_origen=False)}</div>'


def opcion_c():
    mini = (f'<div class="radar-mini">{radar("noche", km=False, rotulos=False)}<div><span class="et">Cerca de '
            f'{CIUDAD}</span><b>1 bodega y 3 aliados</b><span>De Medellín, de 1 a 3 días.</span>'
            f'<span class="enlace-noche">Abrir el radar</span></div></div>')
    vistas = (f'<div class="vista-motores" data-panel-vista="disponibles">{vitrina(anima=True, cabeza=False)}</div>'
              f'<div class="vista-motores" data-panel-vista="camino" hidden>{en_camino_tarjetas(anima=True)}</div>'
              f'<div class="vista-motores" data-panel-vista="encargar" hidden>{encargo()}</div>')
    hero = (f'<section class="hero"><div class="ancho"><div class="hero-c"><div><span class="et sobre">Radar de motores '
            f'diésel</span><h1>Original desde su origen.</h1><p class="bajada">Motores diésel, usados y '
            f'remanufacturados, traídos desde su origen. Cada uno dice cómo está, lo bueno y lo malo.</p></div>'
            f'{mini}</div>{buscador("c")}<div class="motores-c" data-pestanas="vista">{entradas("c", pestanas=True)}'
            f'{vistas}</div></div></section>')
    return f'<div class="inicio op-c">{nav("c")}{hero}{comunes("c", vitrina_aqui=False)}</div>'


OPCIONES = [
    ('a', 'A · El tablero', 'Tablero', opcion_a,
     'De noche, como el tablero de un camión: el radar gira y cada punto se enciende al pasar el haz; cada motor '
     'hace la prueba de luces al aparecer.'),
    ('b', 'B · El origen', 'Origen', opcion_b,
     'De día y con aire: el viaje de un motor se dibuja una vez, de Florida a Medellín, donde se prende su luz.'),
    ('c', 'C · La vitrina', 'Vitrina', opcion_c,
     'Blanca, los motores primero: cada uno prende su luz al aparecer, y el serial se escribe solo en la consulta.'),
]


# ---------------------------------------------------------------- las letras, dentro
LETRAS = os.path.join(AQUI, '..', 'letras')
USADAS = [('Barlow', 500, 'Barlow-Medium.ttf'), ('Barlow', 600, 'Barlow-SemiBold.ttf'),
          ('Barlow', 700, 'Barlow-Bold.ttf'), ('Barlow Semi Condensed', 600, 'BarlowSemiCondensed-SemiBold.ttf'),
          ('Barlow Semi Condensed', 700, 'BarlowSemiCondensed-Bold.ttf')]
LETRAS_USADAS = (list(range(0x20, 0x7F)) + list(range(0xA0, 0x100))
                 + [0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0x2190, 0x2192, 0x2212])


def letras():
    reglas = []
    for familia, peso, archivo in USADAS:
        f = TTFont(os.path.join(LETRAS, archivo))
        op = subset.Options()
        op.layout_features = ['*']
        op.name_IDs = []
        sub = subset.Subsetter(op)
        sub.populate(unicodes=LETRAS_USADAS)
        sub.subset(f)
        f.flavor = 'woff'
        b = io.BytesIO()
        f.save(b)
        datos = base64.b64encode(b.getvalue()).decode()
        reglas.append(f"@font-face{{font-family:'{familia}';font-weight:{peso};font-display:block;"
                      f"src:url(data:font/woff;base64,{datos}) format('woff')}}")
    return ''.join(reglas)


RAIZ = ':root{' + ''.join(f'--{k}:{v};' for k, v in C.items()) + '}'

# ---------------------------------------------------------------- la hoja
CSS = r'''
html{background:#D9D6CF;scroll-behavior:auto}
body{margin:0;font-family:'Barlow',sans-serif;color:var(--grafito);--alto-mando:92px}
button{font:inherit}
/* el mando: no es parte del inicio */
.mando{position:fixed;left:0;right:0;top:0;z-index:100;background:#0E1013;color:#fff}
.mando-fila{height:56px;display:flex;align-items:center;gap:16px;padding:0 18px}
.mando-titulo{font:700 16px 'Barlow Semi Condensed';white-space:nowrap;letter-spacing:.2px}
.mando-titulo small{font:600 12.5px 'Barlow';color:#9AA3AB;margin-left:8px;letter-spacing:0}
.grupo{display:flex;background:#22272D;border-radius:8px;padding:3px;gap:2px}
.grupo button{appearance:none;border:0;background:none;color:#C9CFD4;font:600 13.5px 'Barlow';padding:0 13px;height:34px;border-radius:6px;cursor:pointer;white-space:nowrap}
.grupo button[aria-pressed="true"]{background:#fff;color:var(--grafito)}
.grupo button:focus-visible,.otra-vez:focus-visible{outline:2px solid var(--petroleo-noche);outline-offset:2px}
.grupo .corto{display:none}
.mando .equipo{margin-left:auto}
.otra-vez{appearance:none;display:inline-flex;align-items:center;gap:7px;height:40px;padding:0 14px;border:0;border-radius:7px;background:var(--petroleo);color:#fff;font:600 13.5px 'Barlow';cursor:pointer;white-space:nowrap}
.otra-vez svg{width:17px;height:17px}
.explica{height:36px;display:flex;align-items:center;gap:10px;padding:0 18px;background:#1B1F24;font:500 13px 'Barlow';color:#C9CFD4;white-space:nowrap;overflow:hidden}
.explica b{color:#fff;font-weight:600}
.explica .muestra{margin-left:auto;color:#9AA3AB;flex:none}
.explica span{overflow:hidden;text-overflow:ellipsis}
.escenario{padding-top:var(--alto-mando)}
.marco{container-type:inline-size;container-name:pagina;--tope:var(--alto-mando)}
.escenario[data-equipo="celular"]{display:flex;justify-content:center;padding:calc(var(--alto-mando) + 28px) 0 28px;min-height:100vh;box-sizing:border-box}
.escenario[data-equipo="celular"] .marco{--tope:0px;width:390px;height:min(844px,calc(100vh - var(--alto-mando) - 56px));overflow-y:auto;border-radius:34px;box-shadow:0 0 0 10px #0E1013,0 24px 60px rgba(0,0,0,.4);scrollbar-width:none;background:#fff}
.escenario[data-equipo="celular"] .marco::-webkit-scrollbar{display:none}
@media (max-width:899px){
  body{--alto-mando:0px}
  .mando{top:auto;bottom:0;box-shadow:0 -1px 0 rgba(255,255,255,.08)}
  .mando-fila{height:62px;justify-content:center;gap:10px;padding:0 10px}
  .mando-titulo,.mando .equipo,.explica{display:none}
  .grupo .largo{display:none}.grupo .corto{display:inline}
  .grupo button{padding:0 12px;height:42px}
  .otra-vez{height:46px;width:46px;padding:0;justify-content:center}
  .otra-vez span{display:none}
  .escenario{padding-bottom:62px}
}

/* ------------------------------------------------ el inicio */
.inicio{background:#fff;color:var(--grafito);font-family:'Barlow',sans-serif;font-weight:500;font-variant-numeric:tabular-nums;-webkit-font-smoothing:antialiased;overflow-x:clip}
.inicio *,.inicio *::before,.inicio *::after{box-sizing:border-box}
/* los arreglos de todo el inicio pesan menos que cualquier clase (:where) */
:where(.inicio) :where(h1,h2,h3,h4){font-family:'Barlow Semi Condensed',sans-serif;font-weight:700;margin:0;letter-spacing:.2px;text-wrap:balance}
:where(.inicio) :where(p,ol,ul){margin:0;padding:0}
:where(.inicio) :where(ol,ul){list-style:none}
:where(.inicio) a{color:inherit;text-decoration:none;cursor:pointer}
:where(.inicio) button{appearance:none;border:0;background:none;color:inherit;cursor:pointer;padding:0}
.motor,.viene,.panel,.tarjeta-sec,.empresa>div,.buscador,.encargo{color:var(--grafito)}
.ancho{width:100%;max-width:1240px;margin:0 auto;padding:0 40px}
.dato{font-family:'Barlow Semi Condensed',sans-serif;font-variant-numeric:tabular-nums}
.et{display:block;font:600 11.5px 'Barlow';letter-spacing:1px;text-transform:uppercase;color:var(--texto2)}
.et.sobre{color:var(--petroleo);margin-bottom:10px}
.enlace{font:600 14.5px 'Barlow';color:var(--petroleo);text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1.5px;cursor:pointer;white-space:nowrap}
.enlace-noche{font:600 14px 'Barlow';color:var(--petroleo-noche);text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1.5px;cursor:pointer}
.boton{cursor:pointer;gap:8px;transition:background .15s}
.boton:hover{background:#094B58}
.boton svg{width:18px;height:18px;flex:none}
.boton.grande{height:52px;padding:0 24px;font-size:16px}
.boton.chico{height:40px;padding:0 15px;font-size:14.5px}
.boton.contorno{gap:0}
.boton.contorno:hover{background:var(--petroleo)}
.boton.contorno>span{gap:8px;white-space:nowrap}
.sec{padding:84px 0}
.sec-cab{display:flex;align-items:flex-end;justify-content:space-between;gap:32px;margin-bottom:30px}
.sec h2{font-size:40px;line-height:1.04}
.sec-cab p,.bajada-sec{font:500 17px/1.5 'Barlow';color:var(--texto2);max-width:640px;margin-top:12px;text-wrap:pretty}

/* la barra de arriba */
.nav{position:sticky;top:var(--tope,0px);z-index:30}
.nav .ancho{height:72px;display:flex;align-items:center;gap:34px}
.nav .logo{display:block;flex:none}
.nav nav{display:flex;align-items:center;gap:26px}
.nav nav a{font:600 14.5px 'Barlow';white-space:nowrap;opacity:.78;padding:8px 0}
.nav nav a.activo{opacity:1;box-shadow:inset 0 -2px 0 currentColor}
.nav nav a:hover{opacity:1}
.nav .der{margin-left:auto;display:flex;align-items:center;gap:20px}
.nav .entrar{font:600 14.5px 'Barlow';white-space:nowrap}
.nav .menu{display:none;width:44px;height:44px;align-items:center;justify-content:center;margin-right:-8px}
.nav .menu svg{width:24px;height:24px}

/* el buscador: el radar del 15 dic */
.buscador{min-width:0;background:#fff;color:var(--grafito);border-radius:10px;padding:0 18px 18px;clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px)}
.modos{display:flex;gap:26px;margin:0 -18px 16px;padding:0 24px;border-bottom:1px solid var(--linea);overflow-x:auto;scrollbar-width:none}
.modos::-webkit-scrollbar{display:none}
.modos button{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:12px 0 11px;font:600 15px 'Barlow';color:var(--texto2);white-space:nowrap}
.modos button svg{width:18px;height:18px}
.modos button.activo{color:var(--petroleo);box-shadow:inset 0 -2.5px 0 var(--petroleo)}
.modos .corto{display:none}
.sels{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.sels.tres{grid-template-columns:repeat(3,minmax(0,1fr))}
.sel{position:relative;display:flex;flex-direction:column;justify-content:center;min-height:60px;padding:8px 30px 8px 12px;background:#fff;border:1px solid #C9D0D6;border-radius:6px;cursor:pointer}
.sel:hover{border-color:var(--texto2)}
.sel .et{font-size:10.5px;letter-spacing:.7px}
.sel b{font:700 19px/1.15 'Barlow Semi Condensed';white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sel.vacio b{color:#8A9199;font-weight:600}
.sel small{font:500 12px 'Barlow';color:var(--texto2);white-space:nowrap}
.sel>svg:last-child{position:absolute;right:9px;top:50%;width:16px;height:16px;margin-top:-8px;color:var(--texto2)}
.fila-buscar{display:flex;gap:8px;margin-top:8px}
.fila-buscar .sel{flex:1;flex-direction:row;align-items:center;justify-content:flex-start;gap:10px}
.fila-buscar .sel>span{display:flex;flex-direction:column;min-width:0}
.fila-buscar .sel>svg:first-child{width:21px;height:21px;flex:none;color:var(--petroleo)}
.fila-buscar .boton{height:60px;padding:0 30px;font-size:16px}
.fila-serial{display:flex;gap:8px}
.campo{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:60px;padding:8px 14px;border:1.5px solid var(--petroleo);border-radius:6px;background:#fff;min-width:0}
.campo .et{font-size:10.5px;letter-spacing:.7px}
.campo b{font:700 21px/1.2 'Barlow Semi Condensed';letter-spacing:2px;white-space:nowrap}
.fila-serial .boton{height:60px}
.ayuda{font:500 13.5px/1.4 'Barlow';color:var(--texto2);margin-top:9px}
.panel-modo[hidden]{display:none}

/* las tres entradas */
.entradas{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.entrada{display:flex;align-items:flex-start;gap:14px;padding:18px 18px 18px 16px;border-radius:9px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px);transition:background .15s}
.entrada .ic{display:flex;align-items:center;justify-content:center;flex:none;width:44px;height:44px;border-radius:8px}
.entrada .ic svg{width:23px;height:23px}
.entrada .txt{display:flex;flex-direction:column;gap:2px;min-width:0}
.entrada b{font:700 21px/1.1 'Barlow Semi Condensed'}
.entrada small{font:600 15px 'Barlow Semi Condensed';letter-spacing:.2px}
.entrada .txt>span{font:500 14px/1.4 'Barlow';margin-top:4px;text-wrap:pretty}
.entrada .fl{margin-left:auto;align-self:center;flex:none;width:22px;height:22px}
.entrada .fl svg{width:22px;height:22px}

/* el radar */
.radar{position:relative;width:var(--lado,420px);aspect-ratio:1;border-radius:50%;flex:none}
.radar svg.fondo{position:absolute;inset:0;width:100%;height:100%}
.radar .anillo{fill:none;stroke-width:.6}
.radar .cruz{fill:none;stroke-width:.5}
.radar .km{font:600 6.2px 'Barlow'}
.radar .giro{position:absolute;inset:0;border-radius:50%;transform:rotate(52deg)}
.radar .giro i{position:absolute;inset:0;border-radius:50%}
.radar .giro svg{position:absolute;inset:0;width:100%;height:100%}
.radar .haz{stroke-width:.8}
.rad-punto{position:absolute;display:flex;align-items:center;transform:translate(-50%,-50%)}
.rad-bodega{display:flex;align-items:center;justify-content:center;flex:none;width:26px;height:26px;border-radius:50%}
.rad-rombo{display:block;flex:none;width:11px;height:11px;transform:rotate(45deg)}
.rad-rotulo{position:absolute;top:50%;left:calc(100% + 8px);transform:translateY(-50%);font:600 13px 'Barlow';white-space:nowrap;padding:2px 8px;border-radius:3px}
.rad-punto.izq .rad-rotulo{left:auto;right:calc(100% + 8px)}
.rad-centro{position:absolute;left:50%;top:50%;width:0;height:0}
.rad-centro svg{position:absolute;left:-11px;top:-20px;width:22px;height:22px;stroke-width:2.2}
.rad-centro b{position:absolute;left:0;top:6px;transform:translateX(-50%);font:700 14px 'Barlow Semi Condensed';letter-spacing:.3px;white-space:nowrap}
.radar.noche{background:radial-gradient(circle,#12343B 0,#0E1D22 58%,#0A1114 100%);box-shadow:inset 0 0 0 1px #24434A,0 0 0 9px rgba(124,196,208,.05),0 0 0 18px rgba(124,196,208,.025)}
.radar.noche .anillo{stroke:rgba(124,196,208,.32)}
.radar.noche .cruz{stroke:rgba(124,196,208,.13)}
.radar.noche .km{fill:rgba(124,196,208,.85)}
.radar.noche .giro i{background:conic-gradient(from -80deg,rgba(124,196,208,0) 0deg,rgba(124,196,208,.24) 79.4deg,rgba(124,196,208,0) 80deg)}
.radar.noche .haz{stroke:rgba(124,196,208,.85)}
.radar.noche .rad-bodega{background:#fff;box-shadow:0 0 0 3px rgba(255,255,255,.14)}
.radar.noche .rad-rombo{background:var(--petroleo-noche);box-shadow:0 0 0 2px rgba(124,196,208,.18),0 0 10px rgba(124,196,208,.6)}
.radar.noche .rad-rotulo{color:#EEF1F3;background:rgba(10,14,16,.86)}
.radar.noche .rad-centro svg{color:#fff;filter:drop-shadow(0 0 5px rgba(124,196,208,.9))}
.radar.noche .rad-centro b{color:#fff}
.radar.claro{background:radial-gradient(circle,#FFFFFF 0,#F1F6F7 64%,#E3EDEF 100%);box-shadow:inset 0 0 0 1px #C3D6DA,0 0 0 9px rgba(11,92,107,.04)}
.radar.claro .anillo{stroke:rgba(11,92,107,.26)}
.radar.claro .cruz{stroke:rgba(11,92,107,.11)}
.radar.claro .km{fill:var(--petroleo)}
.radar.claro .giro i{background:conic-gradient(from -80deg,rgba(11,92,107,0) 0deg,rgba(11,92,107,.1) 79.4deg,rgba(11,92,107,0) 80deg)}
.radar.claro .haz{stroke:rgba(11,92,107,.5)}
.radar.claro .rad-bodega{background:var(--grafito)}
.radar.claro .rad-rombo{background:var(--petroleo)}
.radar.claro .rad-rotulo{color:var(--grafito);background:#fff;box-shadow:0 0 0 1px var(--linea)}
.radar.claro .rad-centro svg{color:var(--grafito)}
.radar.claro .rad-centro b{color:var(--grafito)}
.rad-leyenda{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 20px;font:500 14px 'Barlow'}
.rad-leyenda>span{display:flex;align-items:center;gap:8px;white-space:nowrap}
.rad-leyenda .rad-bodega{width:20px;height:20px;box-shadow:none}
.rad-leyenda .rad-rombo{width:10px;height:10px;margin:0 3px}
.rad-nota{font:600 14px 'Barlow';text-align:center;margin-top:6px}

/* el viaje, en línea */
.viaje-titulo{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:18px}
.viaje-titulo .et{margin:0}
.viaje-titulo b{font:700 18px 'Barlow Semi Condensed'}
.pista{position:relative}
.pista ol{position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
.via{position:absolute;left:10%;right:10%;top:17px;height:3px;border-radius:2px;background:var(--linea)}
.via i{position:absolute;inset:0;border-radius:2px;background:var(--petroleo);transform-origin:left center;transform:scaleX(var(--avance))}
.estacion{display:flex;flex-direction:column;align-items:center;text-align:center;gap:3px}
.estacion .punto{position:relative;display:flex;align-items:center;justify-content:center;width:36px;height:36px;margin-bottom:8px;border-radius:50%;font:700 16px 'Barlow Semi Condensed';background:#fff;color:var(--texto2);box-shadow:inset 0 0 0 2px var(--linea)}
.estacion.hecha .punto{background:var(--petroleo);color:#fff;box-shadow:none}
.estacion b{font:700 18px/1.1 'Barlow Semi Condensed'}
.estacion .donde{font:500 13.5px/1.35 'Barlow';color:var(--texto2);max-width:200px;text-wrap:balance}
.estacion .fecha{font:600 14px 'Barlow Semi Condensed';color:var(--petroleo)}
.estacion.falta .fecha{color:var(--texto2)}
.luz-est{display:inline-flex;align-items:center;gap:7px;margin-top:6px;padding:4px 10px 4px 8px;font:600 12.5px 'Barlow';color:#fff;background:var(--grafito);border-radius:5px;clip-path:polygon(6px 0,100% 0,100% 100%,0 100%,0 6px);white-space:nowrap}
.luz-est .lampara{width:11px;height:11px}
.estacion.aqui .punto{background:#fff;box-shadow:0 0 0 3px var(--petroleo),0 3px 10px rgba(0,0,0,.18)}
.motorcito{display:flex;align-items:center;justify-content:center;border-radius:50%;background:#fff}
.viaje-nota{font:500 13.5px 'Barlow';color:var(--texto2);margin-top:30px;text-align:center}

/* los modelos, con su dibujo */
.marcas-tabs{display:flex;flex-wrap:wrap;gap:6px;align-items:center;justify-content:flex-end}
.marcas-tabs span{display:inline-flex;align-items:center;gap:6px;min-height:38px;font:600 14px 'Barlow';padding:0 13px;border-radius:6px;background:#fff;border:1px solid var(--linea);white-space:nowrap;cursor:pointer}
.marcas-tabs .activo{background:var(--grafito);color:#fff;border-color:var(--grafito)}
.marcas-tabs .gen svg{width:16px;height:16px;color:var(--petroleo)}
.rejilla-modelos{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:12px}
.modelo{position:relative;display:flex;flex-direction:column;background:#fff;border-radius:9px;padding:14px 14px 14px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px);cursor:pointer}
.modelo.activo{background:var(--petroleo-claro)}
.modelo .elegido{position:absolute;right:9px;top:9px;font:600 11px 'Barlow';color:#fff;background:var(--petroleo);padding:2px 7px;border-radius:3px}
.modelo .motor-dib{display:block;width:100%;height:auto;max-width:150px;margin:6px auto 10px}
.modelo b{font:700 21px/1.1 'Barlow Semi Condensed'}
.modelo .meta{font:500 13px 'Barlow';color:var(--texto2);margin-top:2px;white-space:nowrap}
.modelo .hay{display:inline-flex;align-items:center;gap:6px;margin-top:9px;font:600 13px 'Barlow';color:var(--petroleo);white-space:nowrap}
.modelo .hay i{width:7px;height:7px;border-radius:50%;background:var(--petroleo)}
.modelo .hay.camino i{background:none;box-shadow:inset 0 0 0 1.5px var(--petroleo)}
.modelo .hay.no{color:var(--texto2)}
.modelo .hay.no i{display:none}

/* las versiones y la consulta */
.dos{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:16px}
.panel{min-width:0;display:flex;flex-direction:column;background:#fff;border-radius:10px;padding:22px 22px 22px;clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px)}
.panel h3{font-size:25px;line-height:1.1}
.cab-panel{display:flex;align-items:center;justify-content:space-between;gap:12px}
.etq-fuente{font:600 12px 'Barlow';color:var(--petroleo);background:var(--petroleo-claro);padding:3px 8px;border-radius:4px;white-space:nowrap}
.anios{display:flex;gap:6px;margin:16px 0 12px;overflow-x:auto;scrollbar-width:none}
.anios span{flex:1;min-width:52px;text-align:center;font:600 14.5px 'Barlow';padding:9px 0;border-radius:5px;background:var(--aluminio);cursor:pointer}
.anios .activo{background:var(--grafito);color:#fff}
.ver-cabeza,.versiones li{display:grid;grid-template-columns:90px minmax(0,1fr) minmax(0,1.35fr);gap:10px;padding:0 10px}
.ver-cabeza .et{font-size:10.5px}
.versiones li{align-items:baseline;padding:8px 10px;border-top:1px solid #EDF0F2;font:600 14.5px 'Barlow'}
.versiones li:first-child{margin-top:6px}
.versiones li b{font:700 18px 'Barlow Semi Condensed'}
.versiones li small{display:block;font:500 12px 'Barlow';color:var(--texto2)}
.versiones li.activo{background:var(--petroleo-claro);border-radius:5px;border-top-color:transparent}
.versiones li.activo+li{border-top-color:transparent}
.mas{font:500 14px 'Barlow';color:var(--texto2);margin-top:10px;padding:0 10px}
.mas .enlace{font-size:14px;margin-left:4px}
.nota-ver{margin-top:auto;padding:12px 14px;font:500 14px/1.4 'Barlow';background:var(--aluminio);border-radius:6px}
.versiones+.mas+.nota-ver{margin-top:16px}
.sub-panel{font:500 15px/1.45 'Barlow';color:var(--texto2);margin-top:8px;text-wrap:pretty}
.consulta .fila-serial{margin-top:16px}
.consulta .fila-serial .boton{height:60px}
.reconocido{display:flex;align-items:flex-start;gap:10px;margin-top:10px;padding:10px 14px;background:var(--petroleo-claro);border-radius:6px;font:500 14.5px/1.4 'Barlow'}
.reconocido .ok{display:flex;align-items:center;justify-content:center;flex:none;width:20px;height:20px;margin-top:1px;border-radius:50%;background:var(--petroleo);color:#fff}
.reconocido b{font-weight:600}
.informe{display:flex;align-items:center;gap:14px;margin-top:14px;flex-wrap:wrap}
.informe p{font:500 13.5px/1.35 'Barlow';color:var(--texto2);flex:1;min-width:180px}
.con-marcas{margin-top:20px;padding-top:16px;border-top:1px solid var(--linea)}
.chips-marcas{display:flex;flex-wrap:wrap;gap:6px}
.chips-marcas span{font:600 13px 'Barlow';padding:5px 10px;border-radius:5px;background:#fff;border:1px solid #C9D0D6}
.chips-marcas .elegida{background:var(--grafito);border-color:var(--grafito);color:#fff}
.chips-marcas .gris{color:#A3AAB1;border:1px dashed #C9CFD4;background:#F6F7F8}
.leyenda-gris{display:flex;align-items:flex-start;gap:8px;margin-top:9px;font:500 13px/1.4 'Barlow';color:var(--texto2)}
.leyenda-gris i{flex:none;width:22px;height:14px;margin-top:2px;border:1px dashed #C3C9CE;border-radius:3px;background:#F6F7F8}
.aviso-datos{flex-basis:100%;font:500 12px/1.4 'Barlow';color:#8A9199}
.con-marcas .et{margin-bottom:8px}
.escribe{display:inline-block;overflow:hidden;white-space:nowrap;vertical-align:bottom;width:calc(8ch + 16px)}
.cursor{display:inline-block;width:2px;height:22px;margin-left:3px;background:var(--petroleo);vertical-align:-3px;opacity:0}

/* cada motor */
.rejilla-motores{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;align-items:stretch}
.rejilla-motores.tres{grid-template-columns:repeat(3,minmax(0,1fr))}
.motor{display:flex;flex-direction:column;background:#fff;border-radius:10px;padding:10px;clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px);box-shadow:inset 0 0 0 1px var(--linea)}
.motor .foto{height:176px;flex:none}
.motor-cuerpo{display:flex;flex-direction:column;flex:1;padding:10px 2px 2px}
.motor .tablero{margin-bottom:12px}
.motor-titulo{display:flex;align-items:flex-start;justify-content:space-between;gap:8px}
.motor-titulo h3{font-size:20px;line-height:1.12}
.motor-titulo h3 small{font:600 17px 'Barlow Semi Condensed';color:var(--texto2)}
.chip-estado{flex:none;display:inline-flex;align-items:center;height:24px;padding:0 9px;font:600 12px 'Barlow';color:#fff;background:var(--grafito);border-radius:4px;clip-path:polygon(6px 0,100% 0,100% 100%,0 100%,0 6px)}
.motor-dato{font:600 13.5px 'Barlow Semi Condensed';color:var(--texto2);margin-top:4px}
.motor-quien{font:600 13.5px 'Barlow';margin-top:2px}
.precios{margin-top:10px}
.pr{display:grid;grid-template-columns:1fr auto;align-items:baseline;gap:0 8px;padding:7px 8px;border-top:1px solid var(--linea);border-radius:5px}
.pr:first-child{border-top-color:transparent}
.pr>span{font:600 13px 'Barlow'}
.pr>b{font:700 18px 'Barlow Semi Condensed'}
.pr small{grid-column:1/-1;font:500 12px 'Barlow';color:var(--texto2)}
.pr small b{font:600 12.5px 'Barlow Semi Condensed';color:var(--grafito)}
.pr.elegido{background:var(--petroleo-claro);border-top-color:transparent}
.pr.elegido>span{color:var(--petroleo)}
.pie-motor{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:auto;padding-top:12px}
.pie-motor .enlace{font-size:13.5px}
.pie-motor .boton{height:42px;padding:0 20px}

/* lo que viene en camino */
.vienen{margin-top:48px}
.vienen-cab{display:flex;align-items:baseline;justify-content:space-between;gap:16px;margin-bottom:16px}
.vienen-cab h3{font-size:26px}
.vienen-lista{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.viene{display:grid;grid-template-columns:150px minmax(0,1fr);gap:14px;background:#fff;border-radius:10px;padding:10px;clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px);box-shadow:inset 0 0 0 1px var(--linea)}
.viene .foto{height:100%;min-height:150px}
.viene .foto .luz{left:8px;top:8px;padding:5px 9px 5px 7px}
.viene .foto .luz b{font-size:12px}
.viene .foto .texto-foto{font-size:12px;padding:30px 8px 0}
.viene-cuerpo{display:flex;flex-direction:column;align-items:flex-start;padding:4px 2px}
.viene h3{font-size:19px;line-height:1.12}
.viene h3 small{font:600 16px 'Barlow Semi Condensed';color:var(--texto2)}
.va-en{display:flex;align-items:center;gap:7px;margin-top:8px;font:600 13px 'Barlow';color:var(--petroleo)}
.va-en i{width:9px;height:9px;border-radius:50%;background:var(--petroleo);box-shadow:0 0 0 3px rgba(11,92,107,.15)}
.llega{font:700 16px 'Barlow Semi Condensed';margin:4px 0 14px}
.viene .boton{height:40px;padding:0 18px;margin-top:auto}

/* propios y aliados */
.dos-col{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.tarjeta-sec{display:flex;flex-direction:column;align-items:flex-start;background:#fff;border-radius:12px;padding:16px 16px 26px;clip-path:polygon(24px 0,100% 0,100% 100%,0 100%,0 24px)}
.tarjeta-sec .foto.grande{width:100%;height:230px;clip-path:polygon(20px 0,100% 0,100% 100%,0 100%,0 20px)}
.tarjeta-sec h3{font-size:27px;line-height:1.1;margin:12px 10px 0}
.tarjeta-sec>p{font:500 15.5px/1.5 'Barlow';color:#3C4147;margin:10px 10px 0;text-wrap:pretty}
.chip-de{display:inline-flex;align-items:center;height:26px;margin:16px 10px 0;padding:0 10px;font:600 12.5px 'Barlow';background:var(--petroleo-claro);color:var(--petroleo);border-radius:4px;clip-path:polygon(6px 0,100% 0,100% 100%,0 100%,0 6px)}
.lista{display:grid;gap:9px;margin:14px 10px 0}
.lista li{display:flex;align-items:flex-start;gap:10px;font:500 15.5px/1.4 'Barlow'}
.lista li svg{flex:none;width:20px;height:20px;padding:4px;margin-top:1px;border-radius:50%;background:var(--petroleo);color:#fff}
.tarjeta-sec.aliados{padding-top:26px}
.sello-mini{display:flex;flex-direction:column;align-items:flex-start;width:200px;padding:16px 18px 16px;margin:0 10px;background:var(--grafito);color:var(--aluminio);border-radius:8px;clip-path:polygon(18px 0,100% 0,100% 100%,0 100%,0 18px)}
.sello-mini b{font:700 22px/1.02 'Barlow Semi Condensed';margin-top:14px;letter-spacing:.3px}
.sello-mini small{font:600 13px 'Barlow';color:var(--petroleo-noche);margin-top:3px}
.sello-mini em{font:600 11.5px 'Barlow';font-style:normal;color:#9AA3AB;margin-top:16px}
.ciudades{display:flex;flex-wrap:wrap;gap:8px;margin:16px 10px 20px}
.chip-ciudad{display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 13px 0 10px;font:600 14.5px 'Barlow';background:var(--aluminio);border-radius:6px}
.chip-ciudad svg{width:17px;height:17px;color:var(--petroleo)}
.tarjeta-sec .boton{margin:0 10px;margin-top:auto}

/* cómo se compra */
.pasos{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;counter-reset:paso}
.pasos li{display:flex;flex-direction:column;gap:6px;padding:22px 20px 24px;border-radius:10px;clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px)}
.pasos .num{font:700 15px 'Barlow Semi Condensed';color:var(--petroleo);letter-spacing:.5px}
.pasos b{font:700 22px/1.12 'Barlow Semi Condensed';margin-top:6px}
.pasos p{font:500 15px/1.45 'Barlow';color:#3C4147;text-wrap:pretty}
.falla{display:grid;grid-template-columns:180px minmax(0,1fr);gap:20px;margin-top:20px;padding:20px 22px;border-radius:10px;clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px)}
.falla .et{margin-top:3px}
.falla ul{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.falla li{font:500 14.5px/1.45 'Barlow';padding-left:16px;position:relative;text-wrap:pretty}
.falla li::before{content:'';position:absolute;left:0;top:7px;width:7px;height:7px;background:var(--petroleo);clip-path:polygon(2px 0,100% 0,100% 100%,0 100%,0 2px)}

/* talleres y mecánicos */
.talleres{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:56px;align-items:center}
.talleres .boton{margin-top:26px}
.beneficios{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.beneficios li{display:flex;flex-direction:column;gap:6px;padding:20px 20px 22px;border-radius:10px;clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px)}
.beneficios b{font:700 22px/1.12 'Barlow Semi Condensed'}
.beneficios span{font:500 15px/1.45 'Barlow';text-wrap:pretty}

/* la empresa */
.empresa{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
/* la línea de la esquina cortada: el recorte se come el borde en la diagonal; esta la dibuja,
   1 px por dentro, como con_linea() del manual */
.motor,.viene,.empresa>div,.op-a .entrada,.op-a .beneficios li{position:relative}
.motor::after,.viene::after,.empresa>div::after,.op-a .entrada::after,.op-a .beneficios li::after{content:'';position:absolute;left:0;top:0;width:var(--corte,16px);height:var(--corte,16px);background:linear-gradient(135deg,transparent 50%,var(--borde,var(--linea)) 50%,var(--borde,var(--linea)) calc(50% + 1px),transparent calc(50% + 1px));pointer-events:none}
.op-a .entrada{--corte:14px}
.op-a .entrada,.op-a .beneficios li{--borde:#2B3036}
.empresa>div{padding:22px 22px 24px;border-radius:10px;clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px);box-shadow:inset 0 0 0 1px var(--linea);background:#fff}
.empresa b{display:block;font:700 22px/1.15 'Barlow Semi Condensed'}
.empresa p{font:500 15px/1.5 'Barlow';color:#3C4147;margin-top:8px;text-wrap:pretty}

/* el pie */
.pie{background:var(--grafito);color:#C9CFD4;padding:56px 0 28px}
.pie-arriba{display:grid;grid-template-columns:1.6fr repeat(3,minmax(0,1fr));gap:32px}
.pie-marca p{font:700 19px 'Barlow Semi Condensed';color:#fff;margin-top:16px}
.pie-col{display:flex;flex-direction:column;gap:2px}
.pie-col .et{color:#8A9199;margin-bottom:8px}
.pie-col a{font:500 14.5px 'Barlow';padding:6px 0}
.pie-col a:hover{color:#fff}
.pie-abajo{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-top:44px;padding-top:20px;border-top:1px solid #2B3036;font:500 13px 'Barlow';color:#8A9199}

/* ------------------------------------------------ A · El tablero (de noche) */
.op-a .nav{background:var(--grafito);color:#fff;box-shadow:0 1px 0 #24292F}
.op-a .hero{background:radial-gradient(52% 78% at 80% 40%,#163A41 0,rgba(21,24,28,0) 72%),var(--grafito);color:#fff;padding:56px 0 56px}
.hero-a{display:grid;grid-template-columns:minmax(0,1fr) 440px;gap:56px;align-items:center}
.op-a .hero .et.sobre{color:var(--petroleo-noche)}
.op-a .hero h1{font-size:clamp(44px,4.8cqi,64px);line-height:.98;margin:0 0 18px}
.op-a .hero .bajada{font:500 18px/1.5 'Barlow';color:#C9CFD4;max-width:560px;text-wrap:pretty}
.op-a .buscador{margin-top:30px}
.hero-radar{display:flex;flex-direction:column;align-items:center;gap:20px}
.op-a .radar{--lado:420px}
.op-a .rad-leyenda{color:#C9CFD4}
.op-a .rad-leyenda .rad-bodega{background:#fff}
.op-a .rad-leyenda .rad-rombo{background:var(--petroleo-noche);box-shadow:0 0 8px rgba(124,196,208,.6)}
.op-a .rad-nota{color:#fff}
.op-a .entradas{margin-top:52px}
.op-a .entrada{background:#1D2227;color:#fff;box-shadow:inset 0 0 0 1px #2B3036}
.op-a .entrada:hover{background:#232A30}
.op-a .entrada .ic{background:#0F2A30;color:var(--petroleo-noche)}
.op-a .entrada small{color:var(--petroleo-noche)}
.op-a .entrada .txt>span{color:#B4BCC3}
.op-a .entrada .fl{color:var(--petroleo-noche)}
.op-a .s-modelos{background:var(--aluminio)}
.op-a .s-vitrina{background:#fff}
.op-a .s-origen{background:var(--grafito);color:#fff}
.op-a .s-origen .et.sobre{color:var(--petroleo-noche)}
.op-a .s-origen .sec-cab p{color:#B4BCC3}
.op-a .s-origen .viaje-titulo .et{color:#9AA3AB}
.op-a .s-origen .via{background:#2E353C}
.op-a .s-origen .via i{background:var(--petroleo-noche)}
.op-a .s-origen .estacion .punto{background:var(--grafito);color:#9AA3AB;box-shadow:inset 0 0 0 2px #3A424A}
.op-a .s-origen .estacion.hecha .punto{background:var(--petroleo-noche);color:var(--grafito);box-shadow:none}
.op-a .s-origen .estacion .donde{color:#B4BCC3}
.op-a .s-origen .estacion .fecha{color:var(--petroleo-noche)}
.op-a .s-origen .estacion.falta .fecha{color:#8A9199}
.op-a .s-origen .luz-est{background:#0A0C0E;box-shadow:inset 0 0 0 1px #2B3036}
.op-a .s-origen .estacion.aqui .punto{background:#fff;box-shadow:0 0 0 3px var(--petroleo-noche),0 0 18px rgba(124,196,208,.35)}
.op-a .s-origen .viaje-nota{color:#9AA3AB}
.op-a .s-origen .enlace{color:var(--petroleo-noche)}
.op-a .s-origen .viene{box-shadow:none}
.op-a .s-propios{background:var(--aluminio)}
.op-a .s-compra{background:#fff}
.op-a .pasos li,.op-a .falla{background:var(--aluminio)}
.op-a .s-talleres{background:var(--grafito);color:#fff}
.op-a .s-talleres .et.sobre{color:var(--petroleo-noche)}
.op-a .s-talleres .bajada-sec{color:#B4BCC3}
.op-a .beneficios li{background:#1D2227;box-shadow:inset 0 0 0 1px #2B3036}
.op-a .beneficios b{color:var(--petroleo-noche)}
.op-a .beneficios span{color:#C9CFD4}
.op-a .s-empresa{background:var(--aluminio)}
.op-a .empresa>div{box-shadow:none}

/* ------------------------------------------------ B · El origen (de día) */
.op-b .nav{background:rgba(238,241,243,.94);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);box-shadow:0 1px 0 var(--linea)}
.op-b .hero{background:var(--aluminio);padding:60px 0 40px}
.op-b .hero h1{font-size:clamp(46px,6cqi,76px);line-height:.96;margin:0 0 18px;letter-spacing:0}
.op-b .hero .bajada{font:500 19px/1.5 'Barlow';color:#3C4147;max-width:620px;text-wrap:pretty}
.op-b .buscador{margin-top:34px;box-shadow:0 1px 0 var(--linea)}
.op-b .buscador .panel-modo{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,2.3fr);gap:8px;align-items:stretch}
.op-b .buscador .panel-modo[hidden]{display:none}
.op-b .buscador .fila-buscar{margin-top:0}
.op-b .buscador .ayuda{grid-column:1/-1;grid-row:2;margin-top:0}
.viaje-hero{margin-top:46px}
.arco{position:relative;width:100%;aspect-ratio:1200/230;margin-bottom:96px}
.arco>svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.ruta-base{fill:none;stroke:#B9C3CA;stroke-width:2;stroke-dasharray:1 8;stroke-linecap:round}
.ruta{fill:none;stroke:var(--petroleo);stroke-width:3.5;stroke-linecap:round}
.arco .nodo{position:absolute;z-index:1;display:flex;align-items:center;justify-content:center;width:34px;height:34px;transform:translate(-50%,-50%);border-radius:50%;background:#fff;box-shadow:inset 0 0 0 2px #B9C3CA;transition:background .25s,box-shadow .25s}
.arco .nodo i{font:700 15px 'Barlow Semi Condensed';font-style:normal;color:var(--texto2)}
.arco .nodo.hecho{background:var(--petroleo);box-shadow:0 0 0 5px rgba(11,92,107,.14)}
.arco .nodo.hecho i{color:#fff}
.arco .rot{position:absolute;z-index:1;display:flex;flex-direction:column;align-items:center;width:200px;margin-top:26px;transform:translateX(-50%);text-align:center;gap:2px}
.arco .rot b{font:700 19px/1.1 'Barlow Semi Condensed'}
.arco .rot>span:not(.luz-est){font:500 13.5px/1.35 'Barlow';color:var(--texto2);text-wrap:balance}
.arco .rot .fecha{font:600 14.5px 'Barlow Semi Condensed';color:var(--texto2)}
.arco .rot.hecho .fecha{color:var(--petroleo)}
.arco .motorcito{position:absolute;z-index:3;width:36px;height:36px;margin:0;transform:translate(-50%,-50%);box-shadow:0 0 0 2.5px var(--petroleo),0 4px 12px rgba(0,0,0,.18)}
.op-b .viaje-hero>.viaje{display:none}
.op-b .s-cerca{background:#fff}
.cerca{display:grid;grid-template-columns:auto minmax(0,1fr);gap:64px;align-items:center}
.cerca-radar{display:flex;flex-direction:column;align-items:center;gap:16px}
.op-b .radar{--lado:360px}
.op-b .rad-leyenda{color:var(--grafito)}
.op-b .rad-nota{color:var(--petroleo)}
.op-b .rad-leyenda .rad-bodega{background:var(--grafito)}
.op-b .rad-leyenda .rad-rombo{background:var(--petroleo)}
.op-b .entradas{grid-template-columns:1fr;gap:10px;margin-top:26px}
.op-b .entrada{background:var(--aluminio)}
.op-b .entrada:hover{background:#E4E8EB}
.op-b .entrada .ic{background:#fff;color:var(--petroleo)}
.op-b .entrada small{color:var(--petroleo)}
.op-b .entrada .txt>span{color:#3C4147}
.op-b .entrada .fl{color:var(--petroleo)}
.op-b .entrada .txt{display:grid;grid-template-columns:auto 1fr;align-items:baseline;gap:2px 12px}
.op-b .entrada .txt>span{grid-column:1/-1}
.op-b .s-modelos{background:var(--aluminio)}
.op-b .s-vitrina{background:#fff}
.op-b .s-origen{background:var(--aluminio)}
.op-b .s-origen .vienen{margin-top:0}
.op-b .s-origen .viene{box-shadow:none}
.op-b .s-propios{background:#fff}
.op-b .tarjeta-sec{background:var(--aluminio)}
.op-b .s-compra{background:var(--aluminio)}
.op-b .pasos li,.op-b .falla{background:#fff}
.op-b .s-talleres{background:#fff}
.op-b .beneficios li{background:var(--petroleo-claro)}
.op-b .beneficios b{color:var(--petroleo)}
.op-b .beneficios span{color:#2F3A3F}
.op-b .s-empresa{background:var(--aluminio)}
.op-b .empresa>div{box-shadow:none}

/* ------------------------------------------------ C · La vitrina (blanca) */
.op-c .nav{background:#fff;box-shadow:0 1px 0 var(--linea)}
.op-c .hero{background:#fff;padding:44px 0 72px}
.hero-c{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:40px;align-items:end}
.op-c .hero h1{font-size:40px;line-height:1.02;margin:0 0 12px}
.op-c .hero .bajada{font:500 17px/1.5 'Barlow';color:#3C4147;max-width:600px;text-wrap:pretty}
.radar-mini{display:flex;align-items:center;gap:16px;padding:14px 22px 14px 14px;background:var(--grafito);color:#fff;border-radius:10px;clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px)}
.radar-mini .radar{--lado:104px;box-shadow:inset 0 0 0 1px #24434A}
.radar-mini .rad-bodega{width:15px;height:15px;box-shadow:none}
.radar-mini .rad-bodega svg{width:8px;height:8px}
.radar-mini .rad-rombo{width:7px;height:7px}
.radar-mini .rad-centro svg{left:-7px;top:-13px;width:14px;height:14px}
.radar-mini>div:last-child{display:flex;flex-direction:column;gap:3px}
.radar-mini .et{color:#9AA3AB;font-size:10.5px}
.radar-mini b{font:700 19px 'Barlow Semi Condensed'}
.radar-mini span:not(.et):not(.enlace-noche){font:500 13.5px 'Barlow';color:#C9CFD4}
.op-c .buscador{margin-top:28px;box-shadow:inset 0 0 0 1px var(--linea);clip-path:none;border-radius:10px;background:var(--aluminio);padding-bottom:16px}
.op-c .buscador .modos{background:#fff;border-radius:9px 9px 0 0;margin:1px -17px 16px}
.op-c .buscador .panel-modo{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,2.3fr);gap:8px}
.op-c .buscador .panel-modo[hidden]{display:none}
.op-c .buscador .fila-buscar{margin-top:0}
.op-c .buscador .ayuda{grid-column:1/-1;grid-row:2;margin-top:0}
.motores-c{margin-top:42px}
.entradas-tabs{display:flex;align-items:flex-end;gap:30px;border-bottom:1px solid var(--linea);margin-bottom:22px}
.entradas-tabs button{display:inline-flex;align-items:center;gap:9px;min-height:52px;padding:0 0 12px;font:700 22px 'Barlow Semi Condensed';color:var(--texto2);white-space:nowrap}
.entradas-tabs button svg{width:21px;height:21px}
.entradas-tabs button small{font:600 13px 'Barlow';color:var(--texto2);background:var(--aluminio);padding:2px 8px;border-radius:4px}
.entradas-tabs button.activo{color:var(--grafito);box-shadow:inset 0 -3px 0 var(--petroleo)}
.entradas-tabs button.activo svg{color:var(--petroleo)}
.entradas-tabs button.activo small{background:var(--petroleo-claro);color:var(--petroleo)}
.entradas-tabs .enlace{margin-left:auto;padding-bottom:14px}
.vista-motores[hidden]{display:none}
.encargo{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr);gap:12px 28px;align-items:start;padding:26px;background:var(--aluminio);border-radius:12px;clip-path:polygon(24px 0,100% 0,100% 100%,0 100%,0 24px)}
.encargo h3{font-size:28px}
.encargo p{font:500 15.5px/1.5 'Barlow';color:#3C4147;margin-top:8px}
.encargo .fila-buscar{grid-column:2}
.op-c .s-modelos{background:var(--aluminio)}
.op-c .s-origen{background:#fff}
.op-c .s-origen .viene{background:var(--aluminio);box-shadow:none}
.op-c .s-propios{background:var(--aluminio)}
.op-c .s-compra{background:#fff}
.op-c .pasos li,.op-c .falla{background:var(--aluminio)}
.op-c .s-talleres{background:var(--aluminio)}
.op-c .beneficios li{background:#fff}
.op-c .beneficios b{color:var(--petroleo)}
.op-c .beneficios span{color:#3C4147}
.op-c .s-empresa{background:#fff}

/* ------------------------------------------------ lo que se mueve */
@keyframes girar{from{transform:rotate(0)}to{transform:rotate(360deg)}}
@keyframes ping{0%{box-shadow:0 0 0 0 rgba(124,196,208,.85)}18%,100%{box-shadow:0 0 0 20px rgba(124,196,208,0)}}
@keyframes prueba{0%{color:#5C646C;filter:none}22%,56%{color:#F4F7F8;filter:drop-shadow(0 0 4px rgba(255,255,255,.95))}}
@keyframes prende{0%{filter:grayscale(1) brightness(.42);box-shadow:none}}
@keyframes escribir{from{width:0}}
@keyframes parpadeo{0%,49%{opacity:1}50%,100%{opacity:0}}
@keyframes aparece{from{opacity:0;transform:translateY(6px)}}
/* A: el radar gira, un giro cada 9 segundos, y cada punto se enciende cuando
   el haz pasa por su rumbo (el retraso sale de su rumbo: --g). */
.op-a .hero-radar .radar .giro{animation:girar 9s linear infinite}
.op-a .hero-radar .rad-punto::after{content:'';position:absolute;left:50%;top:50%;width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;pointer-events:none;animation:ping 9s linear infinite;animation-delay:calc(var(--g) * 9s / 360 - 9s)}
/* A: la prueba de luces de cada motor: los cuatro testigos se encienden juntos
   y se apagan en su color; al final, la luz. */
.js .op-a .motor[data-anima]:not(.vista) .testigo svg{color:#5C646C;filter:none}
.js .op-a .motor[data-anima]:not(.vista) .luz .lampara:not(.apagada){filter:grayscale(1) brightness(.42);box-shadow:none}
.op-a .motor.vista .testigo svg{animation:prueba 1.5s ease-out both;animation-delay:calc(var(--i) * .2s)}
.op-a .motor.vista .luz .lampara:not(.apagada){animation:prende .5s ease-out both;animation-delay:calc(var(--i) * .2s + 1.3s)}
/* B: el arco lo mueve el guion; en el celular, la línea crece y las
   estaciones se marcan a su paso. */
.js .op-b .viaje[data-anima]:not(.vista) .estacion::after{transform:scaleY(0)}
.op-b .viaje.vista .estacion::after{transition:transform .6s linear;transition-delay:calc((var(--n) - 1) * .6s)}
.js .op-b .viaje[data-anima]:not(.vista) .estacion.hecha .punto{background:#fff;color:var(--texto2);box-shadow:inset 0 0 0 2px var(--linea)}
.op-b .viaje.vista .estacion.hecha .punto{transition:background .2s,color .2s,box-shadow .2s;transition-delay:calc((var(--n) - 1) * .6s)}
.js .op-b .viaje[data-anima]:not(.vista) .luz-est .lampara{filter:grayscale(1) brightness(.42);box-shadow:none}
.op-b .viaje.vista .luz-est .lampara{animation:prende .5s ease-out 2s both}
.js .op-b .arco:not(.llego) .bodega .lampara{filter:grayscale(1) brightness(.42);box-shadow:none}
.op-b .arco.llego .bodega .lampara{animation:prende .5s ease-out both}
/* C: cada motor sube un poco y prende su luz; el serial se escribe solo. */
.js .op-c .motor[data-anima]:not(.vista){opacity:0;transform:translateY(14px)}
.op-c .motor[data-anima]{transition:opacity .55s ease-out,transform .55s ease-out;transition-delay:calc(var(--i) * .12s)}
.js .op-c .motor[data-anima]:not(.vista) .luz .lampara:not(.apagada){filter:grayscale(1) brightness(.42);box-shadow:none}
.op-c .motor.vista .luz .lampara:not(.apagada){animation:prende .55s ease-out both;animation-delay:calc(var(--i) * .12s + .6s)}
.js .op-c .consulta[data-anima]:not(.vista) .escribe{width:0}
.op-c .consulta.vista .escribe{animation:escribir 1.1s steps(8,end) .35s both}
.op-c .consulta.vista .cursor{animation:parpadeo .9s step-end 0s 3}
.js .op-c .consulta[data-anima]:not(.vista) .reconocido{opacity:0}
.op-c .consulta.vista .reconocido{animation:aparece .4s ease-out 1.6s both}
@media (prefers-reduced-motion:reduce){
  .inicio *,.inicio *::before,.inicio *::after{animation:none!important;transition:none!important}
  .inicio .radar .giro{transform:rotate(52deg)!important}
}

/* ------------------------------------------------ en pantallas medianas */
@container pagina (max-width:1180px){
  .nav nav{display:none}
  .nav .menu{display:flex}
  .rejilla-modelos{grid-template-columns:repeat(3,minmax(0,1fr))}
  .rejilla-motores{grid-template-columns:repeat(2,minmax(0,1fr))}
  .vienen-lista{grid-template-columns:minmax(0,1fr)}
  .viene{grid-template-columns:180px minmax(0,1fr)}
  .hero-a{grid-template-columns:minmax(0,1fr) 360px;gap:36px}
  .op-a .radar{--lado:350px}
  .pasos{grid-template-columns:repeat(2,minmax(0,1fr))}
  .falla{grid-template-columns:minmax(0,1fr);gap:10px}
  .talleres{grid-template-columns:minmax(0,1fr);gap:32px}
  .arco .rot{width:150px}
  .cerca{gap:40px}
  .op-b .radar{--lado:300px}
}

/* ------------------------------------------------ en el celular */
@container pagina (max-width:760px){
  .ancho{padding:0 18px}
  .sec{padding:56px 0}
  .sec h2{font-size:30px}
  .sec-cab{flex-direction:column;align-items:flex-start;gap:14px;margin-bottom:22px}
  .sec-cab p,.bajada-sec{font-size:16px}
  .nav .ancho{height:62px;gap:10px}
  .nav .logo{width:124px;height:auto}
  .nav .entrar{display:none}
  .nav .der{gap:4px}
  .nav .boton.chico{width:44px;height:44px;padding:0}
  .nav .boton.chico span{display:none}
  .buscador{padding:0 12px 12px}
  .modos{gap:20px;margin:0 -12px 12px;padding:0 14px}
  .modos button{font-size:14.5px}
  .modos .largo{display:none}
  .modos .corto{display:inline}
  .sels,.sels.tres{grid-template-columns:repeat(2,minmax(0,1fr))}
  .sels.tres>.sel:last-child{grid-column:1/-1}
  .sel{min-height:58px}
  .sel b{font-size:18px}
  .fila-buscar{flex-direction:column}
  .fila-buscar .boton{height:54px}
  .fila-serial{flex-direction:column}
  .fila-serial .boton{height:52px}
  .entradas{grid-template-columns:minmax(0,1fr);gap:10px}
  .entrada{padding:14px}
  .rejilla-modelos{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:10px;margin:0 -18px;padding:0 18px 6px;scroll-padding-inline:18px;scrollbar-width:none}
  .rejilla-modelos::-webkit-scrollbar{display:none}
  .modelo{flex:none;width:168px;scroll-snap-align:start}
  .marcas-tabs{justify-content:flex-start;flex-wrap:nowrap;overflow-x:auto;width:calc(100% + 36px);margin:0 -18px;padding:0 18px;scrollbar-width:none}
  .marcas-tabs::-webkit-scrollbar{display:none}
  .dos{grid-template-columns:minmax(0,1fr)}
  .panel{padding:18px 16px}
  .panel h3{font-size:22px}
  .ver-cabeza,.versiones li{grid-template-columns:62px minmax(0,1fr) minmax(0,1.3fr);gap:8px;padding-left:6px;padding-right:6px}
  .versiones li{font-size:13.5px}
  .versiones li b{font-size:16px}
  .informe .boton{width:100%}
  .rejilla-motores,.rejilla-motores.tres{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;margin:0 -18px;padding:0 18px 8px;scroll-padding-inline:18px;scrollbar-width:none}
  .rejilla-motores::-webkit-scrollbar{display:none}
  .motor{flex:none;width:292px;scroll-snap-align:start}
  .pista ol{grid-template-columns:1fr;gap:22px}
  .via{display:none}
  .estacion{position:relative;display:grid;grid-template-columns:36px minmax(0,1fr);column-gap:14px;align-items:start;text-align:left}
  .estacion .punto{grid-row:1/span 4;margin:0}
  .estacion b,.estacion .donde,.estacion .fecha,.estacion .luz-est{grid-column:2}
  .estacion b{margin-top:7px}
  .estacion .donde{max-width:none}
  .estacion .luz-est{justify-self:start}
  .estacion:not(:last-child)::before,.estacion.hecha:has(+ .estacion.hecha)::after{content:'';position:absolute;left:16.5px;top:40px;bottom:-18px;width:3px;border-radius:2px;background:var(--linea)}
  .estacion.hecha:has(+ .estacion.hecha)::after{background:var(--petroleo);transform-origin:center top}
  .op-a .s-origen .estacion:not(:last-child)::before{background:#2E353C}
  .op-a .s-origen .estacion.hecha:has(+ .estacion.hecha)::after{background:var(--petroleo-noche)}
  .viaje-nota{text-align:left}
  .vienen{margin-top:36px}
  .viene{grid-template-columns:112px minmax(0,1fr);gap:12px}
  .viene .foto{min-height:168px}
  .viene .foto .luz{max-width:calc(100% - 12px)}
  .dos-col{grid-template-columns:minmax(0,1fr)}
  .tarjeta-sec{padding:12px 12px 22px}
  .tarjeta-sec .foto.grande{height:190px}
  .tarjeta-sec h3{font-size:24px;margin:12px 6px 0}
  .tarjeta-sec>p,.lista,.ciudades{margin-left:6px;margin-right:6px}
  .sello-mini{margin:0 6px}
  .tarjeta-sec .boton{margin:0 6px}
  .pasos{grid-template-columns:minmax(0,1fr);gap:10px}
  .pasos li{padding:18px 18px 20px}
  .falla ul{grid-template-columns:minmax(0,1fr);gap:12px}
  .beneficios{grid-template-columns:minmax(0,1fr);gap:10px}
  .empresa{grid-template-columns:minmax(0,1fr);gap:10px}
  .pie-arriba{grid-template-columns:1fr 1fr;gap:28px 20px}
  .pie-marca{grid-column:1/-1}
  .pie-abajo{flex-direction:column;gap:6px}
  /* A */
  .op-a .hero{padding:34px 0 40px}
  .hero-a{grid-template-columns:minmax(0,1fr);gap:34px}
  .op-a .hero h1{font-size:42px}
  .op-a .hero .bajada{font-size:16.5px}
  .op-a .buscador{margin-top:24px}
  .op-a .radar{--lado:300px}
  .op-a .rad-rotulo{font-size:12px}
  .op-a .entradas{margin-top:34px}
  /* B */
  .op-b .hero{padding:36px 0 34px}
  .op-b .hero h1{font-size:46px}
  .op-b .hero .bajada{font-size:17px}
  .op-b .buscador{margin-top:26px}
  .op-b .buscador .panel-modo,.op-c .buscador .panel-modo{display:block}
  .op-b .buscador .fila-buscar,.op-c .buscador .fila-buscar{margin-top:8px}
  .op-b .buscador .ayuda,.op-c .buscador .ayuda{margin-top:9px}
  .viaje-hero{margin-top:34px}
  .op-b .arco{display:none}
  .op-b .viaje-hero>.viaje{display:block}
  .cerca{grid-template-columns:minmax(0,1fr);gap:30px}
  .cerca-texto{display:contents}
  .cerca-cabeza{order:-1}
  .op-b .cerca .entradas{margin-top:0}
  .op-b .radar{--lado:300px}
  /* C */
  .op-c .hero{padding:28px 0 48px}
  .hero-c{grid-template-columns:minmax(0,1fr);gap:22px}
  .op-c .hero h1{font-size:34px}
  .op-c .hero .bajada{font-size:16px}
  .radar-mini{padding:12px 16px 12px 12px}
  .radar-mini .radar{--lado:92px}
  .op-c .buscador{margin-top:22px}
  .op-c .buscador .modos{margin:1px -11px 12px}
  .motores-c{margin-top:32px}
  .entradas-tabs{gap:20px;overflow-x:auto;scrollbar-width:none;margin:0 -18px 18px;padding:0 18px}
  .entradas-tabs::-webkit-scrollbar{display:none}
  .entradas-tabs button{font-size:19px;min-height:48px}
  .entradas-tabs .enlace{display:none}
  .encargo{grid-template-columns:minmax(0,1fr);padding:18px}
  .encargo .fila-buscar{grid-column:auto}
}
'''

JS = r'''
(function(){
  document.documentElement.classList.add('js');
  var captura = /quieto/.test(location.hash);
  var quieto = captura || window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var escenario = document.querySelector('.escenario');
  var marco = document.querySelector('.marco');
  var actual = (location.hash.replace('#', '') || 'a').charAt(0);
  if (!document.getElementById('op-' + actual)) actual = 'a';
  if (/celular/.test(location.hash)) escenario.dataset.equipo = 'celular';
  var observador = null;

  function suave(t){ /* la misma curva que cubic-bezier(.45,0,.25,1) */
    var a = 0, b = 1, x, m;
    for (var k = 0; k < 30; k++){ m = (a + b) / 2; x = 3*(1-m)*(1-m)*m*.45 + 3*(1-m)*m*m*.25 + m*m*m; if (x < t) a = m; else b = m; }
    m = (a + b) / 2; return 3*(1-m)*m*m*1 + m*m*m;
  }
  function alOrigen(arco){
    if (quieto) return;
    var ruta = arco.querySelector('.ruta'), largo = ruta.getTotalLength(), motor = arco.querySelector('.motorcito');
    var p0 = ruta.getPointAtLength(0);
    ruta.style.strokeDasharray = largo + ' ' + largo; ruta.style.strokeDashoffset = largo;
    motor.style.left = (p0.x / 1200 * 100) + '%'; motor.style.top = (p0.y / 230 * 100) + '%';
    arco.classList.remove('llego');
    arco.querySelectorAll('[data-f]').forEach(function(m){ m.classList.toggle('hecho', parseFloat(m.dataset.f) === 0); });
  }
  function moverArco(arco){
    var ruta = arco.querySelector('.ruta'), largo = ruta.getTotalLength();
    var fin = parseFloat(arco.dataset.fin), marcas = arco.querySelectorAll('[data-f]');
    var motor = arco.querySelector('.motorcito'), dur = 2600, t0 = null;
    ruta.style.strokeDasharray = largo + ' ' + largo;
    function pon(p){
      ruta.style.strokeDashoffset = largo * (1 - p);
      var pt = ruta.getPointAtLength(largo * p);
      motor.style.left = (pt.x / 1200 * 100) + '%'; motor.style.top = (pt.y / 230 * 100) + '%';
      for (var i = 0; i < marcas.length; i++) marcas[i].classList.toggle('hecho', parseFloat(marcas[i].dataset.f) <= p + 0.0005);
    }
    if (quieto){ pon(fin); arco.classList.add('llego'); return; }
    pon(0);
    function paso(ahora){
      if (t0 === null) t0 = ahora;
      var t = Math.min(1, (ahora - t0) / dur);
      pon(suave(t) * fin);
      if (t < 1) requestAnimationFrame(paso); else arco.classList.add('llego');
    }
    requestAnimationFrame(paso);
  }
  function verlo(el){
    el.classList.add('vista');
    if (el.hasAttribute('data-arco')) moverArco(el);
  }
  function activar(){
    if (observador) observador.disconnect();
    var todos = marco.querySelectorAll('[data-anima],[data-arco]');
    var arcos = marco.querySelectorAll('[data-arco]');
    for (var i = 0; i < arcos.length; i++) alOrigen(arcos[i]);
    if (captura || !('IntersectionObserver' in window)){ for (var j = 0; j < todos.length; j++) verlo(todos[j]); return; }
    observador = new IntersectionObserver(function(es){
      es.forEach(function(e){ if (e.isIntersecting){ observador.unobserve(e.target); verlo(e.target); } });
    }, {threshold: .3});
    for (var k = 0; k < todos.length; k++) observador.observe(todos[k]);
  }
  function pestanas(){
    marco.querySelectorAll('[data-pestanas]').forEach(function(grupo){
      var botones = grupo.querySelectorAll('[data-modo],[data-vista]');
      botones.forEach(function(b){
        b.addEventListener('click', function(){
          var clave = b.dataset.modo || b.dataset.vista, atrib = b.dataset.modo ? 'data-panel' : 'data-panel-vista';
          botones.forEach(function(o){ o.classList.toggle('activo', o === b); });
          grupo.querySelectorAll('[' + atrib + ']').forEach(function(p){
            var es = p.getAttribute(atrib) === clave; p.hidden = !es;
            if (es) p.querySelectorAll('[data-anima]').forEach(function(m){ m.classList.remove('vista'); void m.offsetWidth; m.classList.add('vista'); });
          });
        });
      });
    });
  }
  function montar(){
    var plantilla = document.getElementById('op-' + actual);
    marco.innerHTML = '';
    marco.appendChild(plantilla.content.cloneNode(true));
    marco.scrollTop = 0;
    if (escenario.dataset.equipo !== 'celular') window.scrollTo(0, 0);
    document.querySelectorAll('[data-op]').forEach(function(b){ b.setAttribute('aria-pressed', b.dataset.op === actual ? 'true' : 'false'); });
    document.querySelectorAll('[data-equipo-boton]').forEach(function(b){ b.setAttribute('aria-pressed', b.dataset.equipoBoton === (escenario.dataset.equipo || 'computador') ? 'true' : 'false'); });
    var texto = document.querySelector('[data-explica="' + actual + '"]');
    document.querySelector('.explica span').innerHTML = texto.innerHTML;
    pestanas();
    requestAnimationFrame(activar);
  }
  document.querySelectorAll('[data-op]').forEach(function(b){
    b.addEventListener('click', function(){ actual = b.dataset.op; marcarDireccion(); montar(); });
  });
  document.querySelectorAll('[data-equipo-boton]').forEach(function(b){
    b.addEventListener('click', function(){ escenario.dataset.equipo = b.dataset.equipoBoton; marcarDireccion(); montar(); });
  });
  function marcarDireccion(){
    try { history.replaceState(null, '', '#' + actual + (escenario.dataset.equipo === 'celular' ? '-celular' : '')); } catch (e) {}
  }
  document.querySelector('.otra-vez').addEventListener('click', montar);
  montar();
})();
'''


def armar():
    plantillas = ''.join(f'<template id="op-{k}">{f()}</template>' for k, _, _, f, _ in OPCIONES)
    explicas = ''.join(f'<template data-explica="{k}"><b>{t}.</b> {d}</template>' for k, t, _, _, d in OPCIONES)
    botones = ''.join(f'<button data-op="{k}" aria-pressed="false"><span class="largo">{t}</span>'
                      f'<span class="corto">{k.upper()} · {c}</span></button>' for k, t, c, _, _ in OPCIONES)
    mando = (f'<div class="mando"><div class="mando-fila"><span class="mando-titulo">El inicio de Motorigen'
             f'<small>Tres opciones</small></span><div class="grupo" role="group" aria-label="Opción">{botones}</div>'
             f'<div class="grupo equipo" role="group" aria-label="Pantalla">'
             f'<button data-equipo-boton="computador" aria-pressed="true">Computador</button>'
             f'<button data-equipo-boton="celular" aria-pressed="false">Celular</button></div>'
             f'<button class="otra-vez">{OTRA_VEZ}<span>Ver la animación otra vez</span></button></div>'
             f'<div class="explica"><span></span><em class="muestra">Datos de muestra</em></div></div>')
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<meta name="robots" content="noindex">'
            f'<title>Motorigen · el inicio, en tres opciones</title>'
            # Lo que leen la búsqueda de claude.ai y quien abra el enlace sin verlo
            f'<meta name="claude:search" content="Tres propuestas para la página de inicio de Motorigen, una tienda '
            f'de motores diésel importados, en una sola página. Se cambia entre la A, un tablero de noche con un '
            f'radar que gira; la B, de día, con el viaje de un motor dibujado; y la C, una vitrina blanca con los '
            f'motores primero, en el computador o en el celular. Es una maqueta de sitio web con datos de muestra.">'
            f'<style>{letras()}{RAIZ}{CSS_LUZ}{CSS}</style></head><body>{mando}'
            f'<main class="escenario" data-equipo="computador"><div class="marco"></div></main>'
            f'{plantillas}{explicas}<script>{JS}</script></body></html>')


if __name__ == '__main__':
    destino = sys.argv[1] if len(sys.argv) > 1 else DESTINO
    os.makedirs(os.path.dirname(os.path.abspath(destino)), exist_ok=True)
    html = armar()
    with open(destino, 'w', encoding='utf-8') as f:
        f.write(html)
    print(destino, f'{len(html) // 1024} KB')
