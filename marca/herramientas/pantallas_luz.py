# Las pantallas de Motorigen con la luz de cada motor y sus cuatro testigos
# (segunda versión de la línea, 15 dic 2026; docs/estado.md). La primera, con las
# seis marquitas, es pantallas.py, y el dueño le dijo «No» el 12 dic.
# Genera una página con seis secciones: la luz, la vitrina, la hoja de vida, el
# buscador de seriales, los repuestos cerca y el celular. foto_usos.cjs la
# fotografía, una imagen por sección, desde el 11 (ver marca/LEEME.md).
# Uso: python3 pantallas_luz.py [ruta-del-html]   (por omisión, en la carpeta temporal)
#
# Todos los datos son de muestra: el serial 00000000, el VIN de 17 ceros, el
# precio $ XX.XXX.XXX, las lecturas XX, las fechas, el NIT 000.000.000-0, los
# negocios «de muestra», las ciudades y las distancias. Los modelos y sus estados
# son ejemplos para ver cómo se dice cada luz, no motores del inventario.
import os, sys, tempfile, pathlib, random
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from logo_svg import horizontal, compacto, simbolo, n

LETRAS_URL = pathlib.Path(os.path.join(AQUI, '..', 'letras')).resolve().as_uri() + '/'

# La línea: grafito y aluminio, como la placa; azul petróleo para lo que se hace.
# El color del estado vive solo en la luz y en los testigos, como en un tablero.
COLOR = {
    'grafito': '#15181C', 'aluminio': '#EEF1F3', 'linea': '#D5DADF', 'blanco': '#FFFFFF',
    'texto2': '#5A6169', 'petroleo': '#0B5C6B', 'petroleo-claro': '#DCEBEE',
    'petroleo-noche': '#7CC4D0',
    'luz-verde': '#3CCB7F', 'luz-amarilla': '#F5B82E', 'luz-roja': '#EF4B3F', 'luz-apagada': '#6B737B',
}
PAPEL = '#F3F1EC'
MESA = '#DCD9D2'   # el fondo sobre el que se ponen el navegador y los teléfonos


# ---------------------------------------------------------------- el logo
def logo_compacto(tinta, ancho):
    c, w, h = compacto(tinta)
    return (f'<svg class="logo" viewBox="0 -60 {n(w)} {n(h + 60)}" width="{n(ancho)}" '
            f'height="{n(ancho * (h + 60) / w)}" aria-hidden="true">{c}</svg>')


def logo_horizontal(tinta, ancho):
    c, w, h = horizontal(tinta)
    return (f'<svg class="logo" viewBox="0 0 {n(w)} {n(h)}" width="{n(ancho)}" '
            f'height="{n(ancho * h / w)}" aria-hidden="true">{c}</svg>')


def simbolo_svg(tinta, lado):
    pl, o = simbolo(0, 0, 1000)
    return (f'<svg viewBox="0 0 1000 1000" width="{n(lado)}" height="{n(lado)}" aria-hidden="true">'
            f'<path fill="{tinta}" fill-rule="evenodd" d="{pl}{o}"/></svg>')


def qr(lado, semilla=11):
    """Un QR de muestra, que no lleva a ninguna parte."""
    random.seed(semilla)
    m, t = 21, lado / 21
    partes = []
    for i in range(m):
        for j in range(m):
            esquina = (i < 7 and j < 7) or (i < 7 and j > m - 8) or (i > m - 8 and j < 7)
            if not esquina and random.random() < .47:
                partes.append(f'M{j * t:.2f} {i * t:.2f}h{t:.2f}v{t:.2f}h-{t:.2f}Z')
    ojos = ''
    for cx, cy in ((0, 0), (m - 7, 0), (0, m - 7)):
        ojos += (f'<rect x="{cx * t:.2f}" y="{cy * t:.2f}" width="{7 * t:.2f}" height="{7 * t:.2f}" fill="#15181C"/>'
                 f'<rect x="{(cx + 1) * t:.2f}" y="{(cy + 1) * t:.2f}" width="{5 * t:.2f}" height="{5 * t:.2f}" fill="#fff"/>'
                 f'<rect x="{(cx + 2) * t:.2f}" y="{(cy + 2) * t:.2f}" width="{3 * t:.2f}" height="{3 * t:.2f}" fill="#15181C"/>')
    return (f'<svg width="{lado}" height="{lado}" viewBox="0 0 {lado} {lado}" aria-hidden="true">{ojos}'
            f'<path fill="#15181C" d="{"".join(partes)}"/></svg>')


# ---------------------------------------------------------------- los íconos
def icono(trazo):
    return ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round">{trazo}</svg>')


# Los cuatro testigos: la llave (arranca), el escudo (garantía), la pieza (si está
# completo) y la hoja (los papeles).
LLAVE = icono('<circle cx="7.5" cy="12" r="3.8"/><path d="M11.3 12H21M17.6 12v3.2M20.4 12v2.6"/>')
ESCUDO = icono('<path d="M12 3.2 18.8 6v5.3c0 4.2-2.8 7.5-6.8 9.4-4-1.9-6.8-5.2-6.8-9.4V6z"/>'
               '<path d="m9 12.1 2.1 2.1 4-4.1"/>')
PIEZA = icono('<path transform="translate(.4 -1.2)" d="M4 8h4.2a2.3 2.3 0 1 1 4.6 0H17v4.2a2.3 2.3 0 1 1 0 4.6V21H4z"/>')
HOJA = icono('<path d="M6.5 3h7.5l4.5 4.5V21h-12z"/><path d="M14 3v4.5h4.5M9.5 12h6M9.5 15.5h6"/>')
ICONO = {'arranque': LLAVE, 'garantia': ESCUDO, 'completo': PIEZA, 'papeles': HOJA}
NOMBRE = {'arranque': 'Arranque', 'garantia': 'Garantía', 'completo': 'Completo', 'papeles': 'Papeles'}

LUPA = icono('<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/>')
VISTO = ('<svg width="12" height="12" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12.5 9.5 18 20 6.5" '
         'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')
PLAY = ('<svg width="12" height="12" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l13-7.5z" '
        'fill="currentColor"/></svg>')
ATRAS = ('<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5 8 12l7 7" fill="none" '
         'stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CAMARA = icono('<path d="M4 8h3.2l1.6-2.4h6.4L16.8 8H20v11H4z"/><circle cx="12" cy="13.2" r="3.4"/>')
PIN = icono('<path d="M12 21s-6.5-6.1-6.5-11a6.5 6.5 0 0 1 13 0c0 4.9-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>')
SELLO = icono('<path d="M12 3.5 14.2 5l2.6-.2.9 2.5 2.2 1.4-.8 2.5.8 2.5-2.2 1.4-.9 2.5-2.6-.2L12 19l-2.2-1.5-2.6.2-.9-2.5-2.2-1.4.8-2.5-.8-2.5 2.2-1.4.9-2.5 2.6.2z"/>'
              '<path d="m9.4 11.4 1.8 1.8 3.5-3.6"/>')


# ---------------------------------------------------------------- la luz y los testigos
# Lo que dice cada luz y cuándo (docs/estado.md §3).
LUCES = {
    'verde': ('Luz verde', 'Prende, con garantía',
              'Se vio encender en el video, está completo, tiene garantía y sus papeles alcanzan para registrarlo.'),
    'amarilla': ('Luz amarilla', 'Prende, con aviso',
                 'Prende y tiene garantía, pero hay algo que leer: le falta una pieza o un papel. El aviso va al lado de la luz.'),
    'roja': ('Luz roja', 'Así como está',
             'Sin garantía: gira y no encendió, no gira, o se vende para repuestos. Lo dice debajo.'),
    'apagada': ('Luz apagada', 'Por probar', 'Acaba de llegar. La luz se prende con la prueba.'),
}


def lampara(color, clase=''):
    return f'<i class="lampara {color} {clase}"></i>'


def luz_foto(color, detalle=None):
    """La luz sobre la foto: la lámpara y su palabra; debajo, el aviso o el porqué."""
    det = f'<small>{detalle}</small>' if detalle else ''
    return f'<span class="luz">{lampara(color)}<span><b>{LUCES[color][1]}</b>{det}</span></span>'


def semaforo(color):
    """Tres lámparas, la que toca encendida; con la luz apagada, ninguna."""
    return ('<span class="semaforo">' + ''.join(
        lampara(c, '' if c == color else 'tenue') for c in ('roja', 'amarilla', 'verde')) + '</span>')


def tablero(testigos, grande=False):
    celdas = ''.join(
        f'<div class="testigo {c}">{ICONO[k]}'
        + (f'<span class="et">{NOMBRE[k]}</span>' if grande else '')
        + f'<b>{p}</b></div>' for k, c, p in testigos)
    return f'<div class="tablero{" grande" if grande else ""}">{celdas}</div>'


def boton(texto, tipo='primario', ancho=None):
    estilo = f' style="width:{ancho}px"' if ancho else ''
    if tipo == 'contorno':
        return f'<span class="boton contorno"{estilo}><span>{texto}</span></span>'
    return f'<span class="boton {tipo}"{estilo}>{texto}</span>'


def foto(alto, texto='Foto real del motor', extra=''):
    letrero = f'<span class="texto-foto">{texto}</span>' if texto else ''
    return f'<div class="foto" style="height:{alto}px">{extra}{letrero}</div>'


def casilla(texto, color=None):
    return f'<li><b class="caja"></b>{lampara(color) if color else ""}<span>{texto}</span></li>'


# Motores de muestra, lo último que llegó primero: cada uno enseña una luz.
MOTORES = [
    {'modelo': 'Isuzu 4JJ1 · para NKR', 'anio': '2017', 'luz': 'apagada', 'detalle': 'La luz se prende con la prueba.',
     'nuevo': True, 'video': False, 'venta': 'Disponible',
     't': [('arranque', 'apagada', 'Por probar'), ('garantia', 'apagada', 'Al probarlo'),
           ('completo', 'verde', 'Completo'), ('papeles', 'verde', 'Al día')]},
    {'modelo': 'Cummins ISX15', 'anio': '2016', 'luz': 'verde', 'detalle': None,
     'nuevo': False, 'video': True, 'venta': 'Disponible',
     't': [('arranque', 'verde', 'Prende'), ('garantia', 'verde', '3 meses'),
           ('completo', 'verde', 'Completo'), ('papeles', 'verde', 'Al día')]},
    {'modelo': 'Cummins ISC 8.3', 'anio': '2009', 'luz': 'amarilla', 'detalle': 'Le falta el turbo.',
     'nuevo': False, 'video': True, 'venta': 'Disponible',
     't': [('arranque', 'verde', 'Prende'), ('garantia', 'verde', '2 meses'),
           ('completo', 'amarilla', 'Sin turbo'), ('papeles', 'verde', 'Al día')]},
    {'modelo': 'Isuzu 4HK1 · para NPR', 'anio': '2015', 'luz': 'verde', 'detalle': None,
     'nuevo': False, 'video': True, 'venta': 'Apartado',
     't': [('arranque', 'verde', 'Prende'), ('garantia', 'verde', '1 mes'),
           ('completo', 'verde', 'Completo'), ('papeles', 'verde', 'Al día')]},
    {'modelo': 'Cummins ISB 6.7', 'anio': '2013', 'luz': 'roja', 'detalle': 'Gira, pero no encendió.',
     'nuevo': False, 'video': False, 'venta': 'Disponible',
     't': [('arranque', 'amarilla', 'Gira'), ('garantia', 'roja', 'Sin garantía'),
           ('completo', 'verde', 'Completo'), ('papeles', 'verde', 'Al día')]},
    {'modelo': 'Cummins N14', 'anio': '2001', 'luz': 'roja', 'detalle': 'Para repuestos.',
     'nuevo': False, 'video': False, 'venta': 'Disponible',
     't': [('arranque', 'roja', 'No gira'), ('garantia', 'roja', 'Sin garantía'),
           ('completo', 'amarilla', 'Sin culata'), ('papeles', 'verde', 'Al día')]},
]
POR_MODELO = {m['modelo']: m for m in MOTORES}


def tarjeta(mt, precio=True, alto_foto=150, texto_foto='Foto real del motor'):
    extra = luz_foto(mt['luz'], mt['detalle'])
    if mt['nuevo']:
        extra += '<span class="etq-foto">Llegó esta semana</span>'
    if mt['video']:
        extra += f'<span class="video">{PLAY} Video de la prueba</span>'
    venta = f'<span class="venta {"apartado" if mt["venta"] == "Apartado" else ""}">{mt["venta"]}</span>'
    pie_precio = ('<div class="precio"><span>Precio taller</span><b>$ XX.XXX.XXX</b></div>' if precio else
                  '<div class="precio cerrado"><span>El precio lo ven los talleres registrados.</span>'
                  '<span class="enlace">Pedir precio</span></div>')
    return (f'<article class="motor">{foto(alto_foto, texto_foto, extra)}<div class="cuerpo">'
            f'<h3>{mt["modelo"]} <small>· {mt["anio"]}</small></h3>'
            f'<p class="serie">Serial 00000000 · Origen: EE. UU.</p>'
            f'{tablero(mt["t"])}{pie_precio}'
            f'<div class="pie">{venta}<span class="enlace">Ver la hoja de vida</span></div></div></article>')


def navegador(url, pestana, contenido):
    return (f'<div class="navegador"><div class="pestanas-nav"><div class="pestana">{simbolo_svg(COLOR["grafito"], 16)}'
            f'<span>{pestana}</span><b>×</b></div><span class="nueva">Nueva pestaña</span></div>'
            f'<div class="direccion"><span>{url}</span></div><div class="pagina">{contenido}</div></div>')


def barra_sitio(activo='Motores'):
    enlaces = ''.join(f'<span class="{"activo" if e == activo else ""}">{e}</span>'
                      for e in ['Motores', 'Repuestos', 'Buscador', 'Talleres aliados'])
    return (f'<div class="barra">{logo_compacto("#FFFFFF", 150)}<nav>{enlaces}</nav>'
            f'<span class="mi-taller"><b class="ok">{VISTO}</b>Taller verificado · Mi taller</span></div>')


def telefono(contenido, fondo=COLOR['aluminio'], oscuro=False):
    return (f'<div class="telefono{" oscuro" if oscuro else ""}"><div class="pantalla" style="background:{fondo}">'
            f'<div class="hora">8:30</div>{contenido}</div><div class="isla"></div></div>')


secciones = []


def seccion(num, titulo, contenido, nota='', fondo=PAPEL):
    secciones.append(f'<section data-pantalla="{num}"><header><span>{num}</span><h2>{titulo}</h2><p>{nota}</p></header>'
                     f'<div class="lienzo" style="background:{fondo}">{contenido}</div></section>')


# ---------------------------------------------------------------- 11 · La luz
def tarjeta_luz(color):
    nombre, dice, cuando = LUCES[color]
    return (f'<div class="luz-tarjeta"><div class="caja-luz">{lampara(color, "xl")}</div>'
            f'<span class="et">{nombre}</span><b>«{dice}»</b><p>{cuando}</p></div>')


ESTADOS_TESTIGO = [
    ('arranque', [('verde', 'Prende'), ('amarilla', 'Gira'), ('roja', 'No gira'), ('apagada', 'Por probar')]),
    ('garantia', [('verde', '3 meses'), ('roja', 'Sin garantía'), ('apagada', 'Al probarlo')]),
    ('completo', [('verde', 'Completo'), ('amarilla', 'Sin turbo')]),
    ('papeles', [('verde', 'Al día'), ('amarilla', 'Falta la declaración')]),
]
filas_testigos = ''.join(
    f'<div class="fila-testigo"><span class="nom">{NOMBRE[k]}</span><div class="chips">'
    + ''.join(f'<span class="chip-testigo testigo {c}">{ICONO[k]}<b>{p}</b></span>' for c, p in estados)
    + '</div></div>' for k, estados in ESTADOS_TESTIGO)


def muestra(nombre, fondo, uso, borde=False, dentro=''):
    clase = 'bloque luces' if dentro else 'bloque'
    bloque = f'<div class="{clase}" style="background:{fondo}">{dentro}</div>'
    if borde:
        bloque = f'<div class="bloque-borde">{bloque}</div>'
    return f'<div class="muestra">{bloque}<b>{nombre}</b><span class="uso">{uso}</span></div>'


luz = f'''
<div class="luces4">{''.join(tarjeta_luz(c) for c in ('verde', 'amarilla', 'roja', 'apagada'))}</div>
<p class="regla-luz"><b>La luz no la escoge nadie.</b> Sale de la prueba y de los papeles, siempre con la misma regla: por eso se le puede creer.</p>
<div class="fila-sistema">
  <div class="testigos-expl">
    <h3>Debajo, cuatro testigos, como los del tablero.</h3>
    <p class="sub">Verde, bien; amarillo, ojo; rojo, no; apagado, todavía no se sabe. Cada uno con una palabra.</p>
    {filas_testigos}
  </div>
  <div class="ejemplo"><h3>Así se lee un motor.</h3>{tarjeta(POR_MODELO['Cummins ISC 8.3'])}
    <p class="lectura">La luz amarilla dice que tiene algo que leer, y el testigo encendido dice qué: le falta el turbo.</p></div>
</div>
<div class="colores">
  {muestra('Grafito', COLOR['grafito'], 'El logo, los títulos y el tablero.')}
  {muestra('Aluminio', COLOR['aluminio'], 'Los fondos, como la placa.', borde=True)}
  {muestra('Azul petróleo', COLOR['petroleo'], 'Lo que se hace: apartar, buscar, escribir.')}
  {muestra('La luz', COLOR['grafito'], 'Verde, amarilla, roja o apagada: solo en la luz y en los testigos.',
           dentro=''.join(lampara(c) for c in ('verde', 'amarilla', 'roja', 'apagada')))}
</div>
<p class="fuera">El color del estado vive solo en la luz y en los testigos, siempre sobre el grafito del tablero: los textos van en grafito o en blanco, nunca de colores, y la marca no lleva rojo.</p>'''
seccion('11', 'La luz de cada motor.', luz,
        nota='Como en las subastas de EE. UU.: un color dice cuánto se promete. Debajo, cuatro testigos, como los del tablero del camión.')

# ---------------------------------------------------------------- 12 · La vitrina
filtros = f'''<aside class="filtros">
  <h4>La luz</h4><ul>{casilla('Prende, con garantía', 'verde')}{casilla('Prende, con aviso', 'amarilla')}{casilla('Así como está', 'roja')}{casilla('Por probar', 'apagada')}</ul>
  <h4>Marca</h4><ul>{casilla('Cummins')}{casilla('Isuzu')}</ul>
  <h4>Para</h4><ul>{casilla('Instalar')}{casilla('Repuestos')}</ul>
  <h4>Dónde está</h4><ul>{casilla('En Colombia')}{casilla('En EE. UU.')}</ul>
</aside>'''
vitrina = f'''{barra_sitio()}
<div class="vit-cabeza">
  <div class="titulo-vit"><h1>Motores diésel importados.</h1><p>Cada uno con su luz: verde, prende con garantía; amarilla, con un aviso; roja, así como está.</p></div>
  <div class="buscar"><div class="campo">{LUPA}<span>Escriba el serial, el VIN o la referencia: ISX, N14, 4HK1…</span></div>{boton('Buscar', 'oscuro')}</div>
</div>
<div class="vit-cuerpo">{filtros}<div><div class="orden"><b>6 motores</b><span>Primero, lo último que llegó</span></div>
<div class="rejilla">{''.join(tarjeta(m) for m in MOTORES)}</div></div></div>
<div class="avisame"><div><b>¿No está el que busca?</b><span>Le avisamos por WhatsApp apenas llegue, antes que a nadie.</span></div>{boton('Avíseme cuando llegue', 'contorno')}</div>'''
seccion('12', 'La vitrina, con la luz.', navegador('motorigen.com/motores', 'Motores diésel importados · Motorigen', vitrina),
        nota='Cada motor con su luz sobre la foto y su tablero debajo. El precio taller lo ve solo el taller registrado.',
        fondo=MESA)

# ---------------------------------------------------------------- 13 · La hoja de vida
isx = POR_MODELO['Cummins ISX15']
pasos = ''.join(f'<li><b>{i}</b><span>{t}</span></li>' for i, t in enumerate([
    'Paga el anticipo y queda apartado con su nombre.',
    'Lo ve encender, por videollamada, con el serial en pantalla.',
    'Paga el saldo, siempre con recibo.',
    'Lo sigue en el viaje, paso a paso.',
    'Lo instala su taller y se activa la garantía.'], 1))
video_grande = (f'{luz_foto("verde")}<span class="play-grande">{PLAY}</span><span class="pie-video"><b>Video de la prueba.</b> '
                f'Grabado en nuestra bodega, sin cortes y con el serial en el cuadro.</span>')
nombre_v, dice_v, cuando_v = LUCES['verde']
hoja = f'''{barra_sitio()}
<div class="miga">Motores diésel importados <span>›</span> Cummins ISX15 · 2016</div>
<div class="hoja">
  <div class="hoja-izq">
    {foto(320, '', video_grande)}
    <div class="miniaturas">{foto(84, 'Placa de fábrica')}{foto(84, 'Etiqueta de emisiones')}{foto(84, 'Número del bloque')}</div>
    <div class="informe"><h4>El informe del motor</h4>
      <div class="lecturas"><div class="lect"><span>Compresión</span><b>XX psi</b></div><div class="lect"><span>Presión de aceite</span><b>XX psi</b></div>
      <div class="lect"><span>Temperatura</span><b>XX °C</b></div><div class="lect"><span>Fugas</span><b>XX</b></div></div>
      <p class="fecha-prueba">Probado el 10 dic 2026, en nuestra bodega.</p>
    </div>
    <div class="camion"><h4>El camión de donde salió</h4>
      <p class="camion-dato">Kenworth T800 · VIN <b>00000000000000000</b></p>
      <p>Según el sistema nacional de títulos de EE. UU. (NMVTIS): sin marcas de chatarra, salvamento ni inundación. Última lectura del odómetro: XXX.XXX millas.</p>
      <span class="enlace">Ver el informe del camión</span>
    </div>
  </div>
  <div class="hoja-der">
    <span class="venta grande">Disponible</span>
    <h1>Cummins ISX15 <small>· 2016</small></h1>
    <p class="serial">Serial <b>00000000</b> <span class="verificar">{VISTO} Verificar el serial</span></p>
    <p class="origen">Origen: EE. UU. · salió de un Kenworth T800</p>
    <div class="banda-luz">{semaforo('verde')}<div><span class="et">{nombre_v}</span><b>{dice_v}.</b><p>{cuando_v}</p></div></div>
    {tablero(isx['t'], grande=True)}
    <div class="caja-precio"><div><span>Precio taller</span><b>$ XX.XXX.XXX</b></div><em>Solo lo ve su taller registrado.</em></div>
    <div class="acciones">{boton('Apartarlo con anticipo', ancho=394)}{boton('Verlo encender por videollamada', 'contorno', ancho=394)}<span class="enlace whatsapp">Hablar por WhatsApp</span></div>
  </div>
</div>
<div class="hoja-abajo">
  <div class="bloque-info"><h4>Cómo se compra</h4><ol class="pasos">{pasos}</ol></div>
  <div class="bloque-info"><h4>La garantía</h4><p><b>3 meses</b>, desde que su taller lo instala. Se reclama desde la cuenta del taller.</p><span class="enlace">Ver qué cubre</span></div>
  <div class="bloque-info"><h4>Los papeles</h4><p>La factura y el contrato de compraventa. La declaración de importación es del 12 nov 2026, y su copia se le entrega al comprador.</p><p class="chico">Para registrar el cambio de motor, el tránsito pide además la certificación de la DIJIN (Resolución 12379 de 2012, art. 20).</p></div>
</div>
<div class="confianza"><b>Pague solo a cuentas de la empresa.</b><span>NIT 000.000.000-0</span><span class="enlace-noche">Verifíquenos en el RUES</span><span>Factura electrónica de la DIAN</span></div>'''
seccion('13', 'La hoja de vida, con la luz.', navegador('motorigen.com/motor/00000000', 'Cummins ISX15 · Motorigen', hoja),
        nota='La luz arriba, en su semáforo; los cuatro testigos debajo; y el informe del motor y del camión de donde salió.',
        fondo=MESA)

# ---------------------------------------------------------------- 14 · El buscador
def fila_dato(dato, valor, fuente):
    return f'<div class="fila-dato"><span class="et">{dato}</span><b>{valor}</b><span class="fuente">{fuente}</span></div>'


buscador = f'''{barra_sitio('Buscador')}
<div class="miga">Motores diésel importados <span>›</span> Buscador de seriales</div>
<div class="bus-cabeza">
  <h1>Sepa de dónde viene su motor.</h1>
  <p>Escriba el serial del motor o el VIN del camión, o tómele una foto a la placa. Gratis y sin registrarse.</p>
  <div class="bus-pestanas"><span>Serial del motor</span><span>VIN del camión</span><span class="activo">{CAMARA} Foto de la placa</span></div>
  <div class="bus-fila"><div class="campo ancho">{CAMARA}<span>foto-de-la-placa.jpg</span></div>{boton('Mirar mi motor')}</div>
</div>
<div class="bus-resultados">
  <div class="res">
    <div class="res-cabeza">{foto(84, 'La foto que subió')}<div><span class="et">Lo que dice su motor</span><h3>Cummins ISX15</h3><p>Serial 00000000</p></div></div>
    {fila_dato('Modelo', 'ISX15', 'La placa')}
    {fila_dato('Lista de partes (CPL)', '0000', 'La placa')}
    {fila_dato('Potencia', 'XXX hp a X.XXX rpm', 'La placa')}
    {fila_dato('Familia del motor', 'XXXXXX.XXX', 'La etiqueta de emisiones')}
    {fila_dato('Fecha de fabricación', 'XX / XXXX', 'La etiqueta de emisiones')}
    {fila_dato('Cilindrada y torque', 'XX,X litros · X.XXX lb-pie', 'La EPA, por su familia')}
  </div>
  <div class="res">
    <div class="res-cabeza sin-foto"><div><span class="et">Con el VIN del camión</span><h3>Kenworth T800 · 2016</h3><p>VIN 00000000000000000</p></div></div>
    {fila_dato('Año del camión', '2016', 'El VIN')}
    {fila_dato('Salió de fábrica con', 'Cummins ISX15', 'La base del gobierno de EE. UU.')}
    {fila_dato('Su historial', 'Sin marcas de chatarra, salvamento ni inundación', 'NMVTIS')}
    <p class="nota-res">NMVTIS es el sistema nacional de títulos de vehículos de EE. UU. El historial es del camión, no del motor: ninguna base pública guarda la historia de un motor por su número.</p>
  </div>
  <div class="res-bodega">
    <span class="et">En nuestra bodega</span><h3>Tenemos uno como este.</h3>
    {tarjeta(isx, alto_foto=120)}
    <span class="enlace">Ver repuestos para el ISX15</span>
  </div>
</div>
<p class="nota-fuentes"><b>Cada dato dice de dónde sale.</b> Lo que no se sabe, se dice: el buscador nunca adivina un año.</p>'''
seccion('14', 'El buscador de seriales.', navegador('motorigen.com/buscador', 'Sepa de dónde viene su motor · Motorigen', buscador),
        nota='Gratis, para ganarse al gremio: por la placa, el serial o el VIN, cada dato con su fuente, y los nuestros que se le parecen.',
        fondo=MESA)

# ---------------------------------------------------------------- 15 · Los repuestos
def vendedor(nombre, tipo, ciudad, distancia, color, aviso, foto_txt='Foto real del repuesto'):
    sello = (f'<span class="certificado">{SELLO} Certificado</span>' if tipo == 'certificado'
             else f'<span class="nuestro">{simbolo_svg(COLOR["petroleo"], 13)} Motorigen</span>')
    det = f'<small>{aviso}</small>' if aviso else ''
    return (f'<div class="vendedor">{foto(86, foto_txt)}'
            f'<div class="v-centro"><div class="v-nombre"><b>{nombre}</b>{sello}</div>'
            f'<div class="v-luz">{lampara(color)}<span><b>{REPUESTO_LUZ[color]}</b>{det}</span></div>'
            f'<p class="v-donde">{PIN}{ciudad}{" · " + distancia if distancia else ""}</p></div>'
            f'<div class="v-der"><div class="precio"><span>Precio taller</span><b>$ X.XXX.XXX</b></div>'
            f'{boton("Escribirle por WhatsApp", ancho=200)}</div></div>')


REPUESTO_LUZ = {'verde': 'Probado, con garantía', 'amarilla': 'Con aviso', 'roja': 'Así como está'}
piezas = ''.join(f'<span class="{"activo" if p == "Turbo" else ""}">{p}</span>' for p in
                 ['Culata', 'Turbo', 'Inyectores', 'Cigüeñal', 'Bomba de agua', 'Árbol de levas', 'Cárter', 'Computadora (ECM)'])
repuestos = f'''{barra_sitio('Repuestos')}
<div class="miga">Motores diésel importados <span>›</span> Repuestos</div>
<div class="rep-cabeza">
  <h1>Repuestos para su motor.</h1>
  <p>Elija el motor y la pieza: le mostramos quién la tiene, del más cerca al más lejos.</p>
  <div class="rep-elegir">
    <div class="selector"><span class="et">Su motor</span><b>Cummins ISX15</b><span class="cambiar">o escriba el serial</span></div>
    <div class="selector"><span class="et">Su ciudad</span><b>Bogotá</b><span class="cambiar">Cambiar</span></div>
  </div>
  <div class="piezas">{piezas}</div>
</div>
<div class="rep-cuerpo">
  <div>
    <div class="orden"><b>4 tienen un turbo para el ISX15</b><span>Del más cerca al más lejos</span></div>
    {vendedor('Negocio de muestra 1', 'certificado', 'Bogotá', 'a 6 km', 'verde', None)}
    {vendedor('Negocio de muestra 2', 'certificado', 'Bogotá', 'a 14 km', 'amarilla', 'Sin el actuador.')}
    {vendedor('Negocio de muestra 3', 'certificado', 'Tunja', 'a 140 km', 'roja', 'Para reparar.')}
    {vendedor('Nuestra bodega', 'nuestro', 'Envío a Bogotá', None, 'verde', None)}
  </div>
  <aside class="rep-lado">
    <div class="sello-caja"><div class="sello">{simbolo_svg('#FFFFFF', 30)}<b>Vendedor certificado</b><span>Motorigen</span>{qr(74)}</div>
      <h4>Qué es un vendedor certificado.</h4>
      <p>Un negocio que verificamos: su NIT, su registro en la Cámara de Comercio y su local. Usa la misma luz y fotos reales.</p>
      <p>Lleva este sello en su puerta: su QR abre su página en motorigen.com. Si rompe las reglas, lo pierde.</p>
      {boton('Certificar mi negocio', 'contorno', ancho=236)}
    </div>
    <div class="sin-cerca"><b>¿En su ciudad no hay?</b><span>Se lo decimos así: «Todavía no hay uno en su zona», y le llega desde nuestra bodega.</span></div>
  </aside>
</div>'''
seccion('15', 'Los repuestos, y quién los tiene cerca.', navegador('motorigen.com/repuestos', 'Repuestos para su motor · Motorigen', repuestos),
        nota='Así se vería con la opción A: los motores, solo nosotros; los repuestos, también los vendedores certificados.',
        fondo=MESA)

# ---------------------------------------------------------------- 16 · El celular
cel_vitrina = f'''<div class="cel-barra">{logo_compacto(COLOR['grafito'], 124)}<span class="hamb"><i></i><i></i><i></i></span></div>
<p class="cel-desc">Motores diésel importados</p>
<div class="cel-buscar">{LUPA}<span>Serial, VIN o referencia</span></div>
<div class="cel-chips"><span>{lampara('verde')}Con garantía</span><span>{lampara('amarilla')}Con aviso</span><span>{lampara('roja')}Así como está</span><span>{lampara('apagada')}Por probar</span></div>
<div class="cel-scroll">{tarjeta(POR_MODELO['Cummins ISC 8.3'], precio=False, alto_foto=96, texto_foto='')}</div>
<div class="cel-fijo">{boton('Registrar mi taller por WhatsApp', ancho=248)}</div>'''

cel_hoja = f'''<div class="cel-video">{foto(196, '', f'<span class="atras">{ATRAS}</span>{luz_foto("verde")}<span class="play-grande chico">{PLAY}</span><span class="video">{PLAY} Video de la prueba</span>')}</div>
<div class="cel-hoja">
  <span class="venta">Disponible</span>
  <h3>Cummins ISX15 <small>· 2016</small></h3>
  <p class="serial">Serial <b>00000000</b> <span class="verificar">{VISTO} Verificar</span></p>
  <div class="banda-luz chica">{semaforo('verde')}<div><span class="et">{nombre_v}</span><b>{dice_v}.</b></div></div>
  {tablero(isx['t'], grande=True)}
  <span class="enlace cel-informe">Ver el informe del motor</span>
</div>
<div class="cel-fijo con-precio"><div class="cel-precio"><span>Precio taller</span><b>$ XX.XXX.XXX</b></div>{boton('Apartarlo con anticipo', ancho=248)}</div>'''


def cel_vendedor(nombre, distancia, color, aviso=None, nuestro=False):
    marca_v = (f'<span class="nuestro">{simbolo_svg(COLOR["petroleo"], 11)} Motorigen</span>' if nuestro
               else f'<span class="certificado">{SELLO} Certificado</span>')
    det = f' · {aviso}' if aviso else ''
    return (f'<div class="cel-vendedor">{foto(58, "Foto")}<div><div class="cv-nombre"><b>{nombre}</b>{marca_v}</div>'
            f'<div class="cv-luz">{lampara(color)}<span>{REPUESTO_LUZ[color]}{det}</span></div>'
            f'<p class="cv-donde">{PIN}{distancia}</p></div></div>')


cel_repuestos = f'''<div class="cel-barra">{logo_compacto(COLOR['grafito'], 124)}<span class="hamb"><i></i><i></i><i></i></span></div>
<p class="cel-desc">Motores diésel importados</p>
<h3 class="cel-titulo">Turbo para el ISX15.</h3>
<p class="cel-zona">{PIN}Cerca de Bogotá · <span class="enlace">Cambiar</span></p>
<div class="cel-lista">
  {cel_vendedor('Negocio de muestra 1', 'a 6 km', 'verde')}
  {cel_vendedor('Negocio de muestra 2', 'a 14 km', 'amarilla', 'sin el actuador')}
  {cel_vendedor('Negocio de muestra 3', 'Tunja · a 140 km', 'roja')}
  {cel_vendedor('Nuestra bodega', 'Envío a Bogotá', 'verde', nuestro=True)}
</div>'''

celular = (f'<div class="telefonos">{telefono(cel_vitrina)}{telefono(cel_hoja, COLOR["blanco"], oscuro=True)}'
           f'{telefono(cel_repuestos)}</div>'
           '<div class="leyendas"><span>Quien no se ha registrado ve la luz y el tablero, y no el precio.</span>'
           '<span>La hoja de vida, con su semáforo, en la mano del mecánico.</span>'
           '<span>El repuesto para su motor, del más cerca al más lejos.</span></div>')
seccion('16', 'En el celular.', celular,
        nota='La vitrina para quien todavía no se registra, la hoja de vida y los repuestos cerca.', fondo=MESA)

# ---------------------------------------------------------------- la hoja de estilos
RAIZ = ':root{' + ''.join(f'--{k}:{v};' for k, v in COLOR.items()) + '}'
FUENTES = ''.join(
    f"@font-face{{font-family:'{fam}';font-weight:{peso};src:url({LETRAS_URL}{arch})}}"
    for fam, peso, arch in [
        ('Barlow Semi Condensed', 500, 'BarlowSemiCondensed-Medium.ttf'),
        ('Barlow Semi Condensed', 600, 'BarlowSemiCondensed-SemiBold.ttf'),
        ('Barlow Semi Condensed', 700, 'BarlowSemiCondensed-Bold.ttf'),
        ('Barlow', 400, 'Barlow-Regular.ttf'), ('Barlow', 500, 'Barlow-Medium.ttf'),
        ('Barlow', 600, 'Barlow-SemiBold.ttf'), ('Barlow', 700, 'Barlow-Bold.ttf')])

CSS = '''
*{box-sizing:border-box}
body{margin:0;background:#cfccc5;font-family:'Barlow',sans-serif;color:var(--grafito);font-variant-numeric:tabular-nums}
section{width:1200px;padding:34px 40px 40px;background:#F3F1EC;margin:0 0 24px}
section>header{display:flex;align-items:baseline;gap:14px;margin:0 0 18px}
section>header span{font:700 15px 'Barlow Semi Condensed';background:var(--grafito);color:#F3F1EC;padding:3px 9px 2px;clip-path:polygon(7px 0,100% 0,100% 100%,0 100%,0 7px)}
section>header h2{font:700 30px 'Barlow Semi Condensed';margin:0;letter-spacing:.2px;white-space:nowrap}
section>header p{margin:0 0 0 auto;font:500 14px 'Barlow';color:#55585c;max-width:560px;text-align:right;text-wrap:balance}
.lienzo{width:1120px;padding:36px 40px}
h1,h2,h3,h4{font-family:'Barlow Semi Condensed';margin:0}
ul,ol{list-style:none;margin:0;padding:0}
p{margin:0}
.logo{display:block}
.et{font:600 11px 'Barlow';letter-spacing:.9px;text-transform:uppercase;color:var(--texto2)}
/* la lámpara: la luz de cada motor */
.lampara{display:inline-block;flex:none;width:14px;height:14px;border-radius:50%}
.lampara.verde{background:radial-gradient(circle at 38% 34%,#D2F8E1 0,#3CCB7F 46%,#22915A 100%);box-shadow:0 0 0 2px rgba(60,203,127,.2),0 0 11px 1px rgba(60,203,127,.65)}
.lampara.amarilla{background:radial-gradient(circle at 38% 34%,#FFF1C9 0,#F5B82E 46%,#C48A0E 100%);box-shadow:0 0 0 2px rgba(245,184,46,.2),0 0 11px 1px rgba(245,184,46,.65)}
.lampara.roja{background:radial-gradient(circle at 38% 34%,#FFD3CE 0,#EF4B3F 46%,#B3291F 100%);box-shadow:0 0 0 2px rgba(239,75,63,.2),0 0 11px 1px rgba(239,75,63,.65)}
.lampara.apagada{background:radial-gradient(circle at 38% 34%,#4B535A 0,#2B3035 64%);box-shadow:inset 0 0 0 1.5px #6B737B}
.lampara.tenue{box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
.lampara.verde.tenue{background:#1C3B2A}
.lampara.amarilla.tenue{background:#46391A}
.lampara.roja.tenue{background:#47211E}
.lampara.xl{width:34px;height:34px}
.lampara.xl.verde{box-shadow:0 0 0 4px rgba(60,203,127,.18),0 0 26px 4px rgba(60,203,127,.6)}
.lampara.xl.amarilla{box-shadow:0 0 0 4px rgba(245,184,46,.18),0 0 26px 4px rgba(245,184,46,.6)}
.lampara.xl.roja{box-shadow:0 0 0 4px rgba(239,75,63,.18),0 0 26px 4px rgba(239,75,63,.6)}
.lampara.xl.apagada{box-shadow:inset 0 0 0 2.5px #6B737B}
/* la luz, sobre la foto */
.luz{position:absolute;left:10px;top:10px;z-index:1;display:flex;align-items:flex-start;gap:9px;max-width:calc(100% - 20px);padding:7px 12px 7px 9px;background:rgba(12,14,16,.9);border-radius:6px;clip-path:polygon(8px 0,100% 0,100% 100%,0 100%,0 8px)}
.luz .lampara{margin-top:2px}
.luz b{display:block;font:600 13.5px/1.2 'Barlow';color:#fff;white-space:nowrap}
.luz small{display:block;font:500 12px/1.25 'Barlow';color:#C9CFD4;margin-top:1px}
/* el tablero: los cuatro testigos */
.tablero{display:grid;grid-template-columns:repeat(4,1fr);background:var(--grafito);border-radius:7px;padding:8px 2px 7px;clip-path:polygon(8px 0,100% 0,100% 100%,0 100%,0 8px)}
.testigo{display:flex;flex-direction:column;align-items:center;text-align:center;gap:3px;padding:0 3px}
.testigo+.testigo{border-left:1px solid #2B3036}
.testigo svg{width:21px;height:21px;flex:none}
.testigo b{font:600 11.5px/1.15 'Barlow';color:#EEF1F3}
.testigo.verde svg{color:var(--luz-verde);filter:drop-shadow(0 0 3px rgba(60,203,127,.7))}
.testigo.amarilla svg{color:var(--luz-amarilla);filter:drop-shadow(0 0 3px rgba(245,184,46,.7))}
.testigo.roja svg{color:var(--luz-roja);filter:drop-shadow(0 0 3px rgba(239,75,63,.7))}
.testigo.apagada svg{color:#5C646C}
.testigo.apagada b{color:#A9B1B8}
.tablero.grande{padding:12px 6px 11px;margin-top:10px}
.tablero.grande svg{width:27px;height:27px}
.tablero.grande .et{color:#9AA3AB;font-size:10px;margin-top:3px}
.tablero.grande b{font-size:14.5px}
/* el semáforo de la hoja de vida */
.semaforo{display:flex;gap:7px;flex:none;padding:8px 10px;background:#0A0C0E;border-radius:22px;box-shadow:inset 0 0 0 1px #2B3036}
.semaforo .lampara{width:22px;height:22px}
.banda-luz{display:flex;align-items:center;gap:16px;margin-top:14px;padding:14px 16px;background:var(--grafito);border-radius:8px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px)}
.banda-luz .et{color:#9AA3AB}
.banda-luz b{display:block;font:700 23px/1.1 'Barlow Semi Condensed';color:#fff;margin-top:2px}
.banda-luz p{font:500 13px/1.35 'Barlow';color:#C9CFD4;margin-top:3px}
/* botones con la esquina cortada */
.boton{display:inline-flex;align-items:center;justify-content:center;height:44px;padding:0 20px;font:600 15px 'Barlow';color:#fff;background:var(--petroleo);border-radius:6px;clip-path:polygon(10px 0,100% 0,100% 100%,0 100%,0 10px);white-space:nowrap}
.boton.oscuro{background:var(--grafito)}
.boton.contorno{background:var(--petroleo);padding:1.5px}
.boton.contorno>span{display:flex;align-items:center;justify-content:center;width:100%;height:100%;padding:0 18px;background:#fff;color:var(--petroleo);border-radius:5px;clip-path:polygon(9.4px 0,100% 0,100% 100%,0 100%,0 9.4px)}
.enlace{font:600 14px 'Barlow';color:var(--petroleo);text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1.5px}
/* la foto del motor (aquí, su lugar) */
.foto{position:relative;display:flex;align-items:center;justify-content:center;background:linear-gradient(140deg,#30363c,#1a1e22);border-radius:8px;clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px);overflow:hidden}
.foto .texto-foto{font:500 13px 'Barlow';color:#aeb6bd;text-align:center;padding:0 12px}
.foto .video{position:absolute;left:10px;bottom:10px;display:flex;align-items:center;gap:6px;font:600 12px 'Barlow';color:#fff;background:var(--petroleo);padding:5px 9px;border-radius:4px}
.foto .etq-foto{position:absolute;left:10px;bottom:10px;font:600 12px 'Barlow';color:var(--grafito);background:#fff;padding:4px 8px;border-radius:4px}
.play-grande{position:absolute;left:50%;top:46%;transform:translate(-50%,-50%);width:64px;height:64px;border-radius:50%;background:var(--petroleo);color:#fff;display:flex;align-items:center;justify-content:center}
.play-grande svg{width:26px;height:26px;margin-left:4px}
.play-grande.chico{width:48px;height:48px;top:60%}
.play-grande.chico svg{width:20px;height:20px;margin-left:3px}
.foto .pie-video{position:absolute;left:0;right:0;bottom:0;padding:26px 18px 14px;font:500 13.5px 'Barlow';color:#e6e9eb;background:linear-gradient(transparent,rgba(0,0,0,.6))}
.foto .pie-video b{color:#fff;font-weight:600}
/* 11 · la luz */
.luces4{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.luz-tarjeta{display:flex;flex-direction:column;background:#fff;border-radius:9px;padding:16px 16px 18px;clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px)}
.caja-luz{display:flex;align-items:center;justify-content:center;height:92px;background:var(--grafito);border-radius:7px;margin-bottom:14px;clip-path:polygon(12px 0,100% 0,100% 100%,0 100%,0 12px)}
.luz-tarjeta b{font:700 21px/1.15 'Barlow Semi Condensed';margin:3px 0 6px}
.luz-tarjeta p{font:500 13.5px/1.35 'Barlow';color:#3c4147}
.regla-luz{margin-top:16px;font:500 15px/1.4 'Barlow';padding:12px 16px;background:var(--petroleo-claro);border-radius:7px}
.fila-sistema{display:grid;grid-template-columns:1fr 300px;gap:36px;margin-top:30px}
.fila-sistema h3{font-size:21px}
.sub{font:500 14px 'Barlow';color:var(--texto2);margin:4px 0 12px}
.fila-testigo{display:grid;grid-template-columns:86px 1fr;align-items:center;padding:9px 0;border-top:1px solid var(--linea)}
.fila-testigo .nom{font:700 16px 'Barlow Semi Condensed'}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip-testigo{flex-direction:row!important;gap:7px!important;background:var(--grafito);border-radius:6px;padding:6px 11px 6px 8px!important;clip-path:polygon(6px 0,100% 0,100% 100%,0 100%,0 6px)}
.chip-testigo+.chip-testigo{border-left:0!important}
.chip-testigo svg{width:19px;height:19px}
.chip-testigo b{font-size:13px;white-space:nowrap}
.ejemplo h3{margin-bottom:12px}
.lectura{font:500 13.5px/1.4 'Barlow';color:#3c4147;margin-top:10px}
.colores{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:30px;padding-top:24px;border-top:1px solid var(--linea)}
.muestra{display:flex;flex-direction:column}
.muestra .bloque{display:flex;align-items:center;justify-content:center;height:78px;border-radius:7px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px)}
.muestra .bloque-borde{background:var(--linea);padding:1px;border-radius:8px;clip-path:polygon(14.4px 0,100% 0,100% 100%,0 100%,0 14.4px)}
.muestra .bloque-borde .bloque{height:76px;clip-path:polygon(13.6px 0,100% 0,100% 100%,0 100%,0 13.6px)}
.muestra .luces{gap:16px}
.muestra .luces .lampara{width:22px;height:22px}
.muestra b{font:700 16px 'Barlow Semi Condensed';margin:10px 0 2px}
.muestra .uso{font:500 13px/1.3 'Barlow';color:#3c4147}
.fuera{margin-top:22px;font:500 14px/1.4 'Barlow';color:#4a4d52}
/* el navegador */
.navegador{background:#e9e7e3;border-radius:16px;overflow:hidden;box-shadow:0 18px 40px rgba(0,0,0,.18)}
.pestanas-nav{display:flex;align-items:flex-end;gap:24px;height:46px;padding:0 20px}
.pestana{display:flex;align-items:center;gap:10px;background:#fff;height:38px;padding:0 16px;border-radius:12px 12px 0 0;font:500 13.5px 'Barlow'}
.pestana b{font-weight:500;color:#888;margin-left:14px}
.nueva{font:500 13.5px 'Barlow';color:#888;padding-bottom:11px}
.direccion{background:#fff;padding:8px 20px 10px}
.direccion span{display:block;background:#efede9;border-radius:16px;padding:6px 18px;font:500 13.5px 'Barlow';color:#333}
.pagina{background:var(--aluminio);display:flow-root}
.barra{display:flex;align-items:center;gap:26px;background:var(--grafito);padding:16px 26px}
.barra nav{display:flex;gap:24px;margin-left:auto;font:500 15px 'Barlow';color:#cfd4d8}
.barra nav .activo{color:#fff;box-shadow:inset 0 -2px 0 var(--petroleo-noche);padding-bottom:3px}
.mi-taller{display:flex;align-items:center;gap:8px;font:600 14px 'Barlow';color:#fff;border:1px solid #3a4046;border-radius:6px;padding:8px 12px}
.ok{display:inline-flex;align-items:center;justify-content:center;width:18px;height:18px;border-radius:50%;background:var(--petroleo-noche);color:var(--grafito)}
.miga{font:500 13.5px 'Barlow';color:var(--texto2);padding:16px 26px 0}
.miga span{margin:0 6px}
/* 12 · la vitrina */
.vit-cabeza{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;padding:22px 26px 18px;border-bottom:1px solid var(--linea)}
.titulo-vit h1{font-size:34px;line-height:1}
.titulo-vit p{font:500 14.5px 'Barlow';color:var(--texto2);margin-top:8px;max-width:420px;text-wrap:balance}
.buscar{display:flex;gap:10px}
.campo{display:flex;align-items:center;gap:10px;width:430px;height:44px;padding:0 14px;background:#fff;border:1px solid var(--linea);border-radius:6px;font:500 14px 'Barlow';color:#7a8188}
.campo svg{width:18px;height:18px;color:var(--texto2);flex:none}
.vit-cuerpo{display:grid;grid-template-columns:186px 1fr;gap:22px;padding:18px 26px 22px}
.filtros{padding-top:4px}
.filtros h4{font-size:14.5px;margin:0 0 6px}
.filtros ul{margin-bottom:16px}
.filtros li{display:flex;align-items:center;font:500 13px 'Barlow';padding:3px 0}
.filtros li .lampara{width:11px;height:11px;margin-right:7px;box-shadow:none}
.filtros li .lampara.apagada{box-shadow:inset 0 0 0 1.5px #6B737B}
.caja{display:inline-flex;flex:none;width:16px;height:16px;margin-right:8px;background:#fff;border:1.5px solid #a9b0b6;border-radius:3px}
.orden{display:flex;align-items:baseline;justify-content:space-between;margin-bottom:12px;font:500 13.5px 'Barlow';color:var(--texto2)}
.orden b{font:700 16px 'Barlow Semi Condensed';color:var(--grafito)}
.rejilla{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.motor{display:flex;flex-direction:column;background:#fff;border-radius:9px;overflow:hidden;box-shadow:0 1px 0 var(--linea),0 4px 12px rgba(0,0,0,.05);clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px)}
.motor .foto{flex:none;border-radius:0;clip-path:none}
.motor .cuerpo{flex:1;display:flex;flex-direction:column;padding:12px 14px 12px}
.motor h3{font-size:18.5px;line-height:1.1}
.motor h3 small{font-weight:500;color:var(--texto2)}
.motor .serie{font:500 12.5px 'Barlow';color:var(--texto2);margin:3px 0 9px}
.motor .tablero{margin-bottom:10px}
.precio{display:flex;align-items:baseline;justify-content:space-between;margin-top:auto}
.precio span{font:600 12px 'Barlow';color:var(--texto2);text-transform:uppercase;letter-spacing:.8px}
.precio b{font:700 19px 'Barlow Semi Condensed'}
.precio.cerrado{display:block}
.precio.cerrado span{display:block;text-transform:none;letter-spacing:0;font:500 13px 'Barlow';color:var(--texto2)}
.precio.cerrado .enlace{display:inline-block;margin-top:3px;font:600 13.5px 'Barlow';color:var(--petroleo)}
.pie{display:flex;align-items:center;justify-content:space-between;margin-top:8px}
.venta{font:600 12px 'Barlow';color:var(--petroleo);background:var(--petroleo-claro);padding:3px 8px;border-radius:4px}
.venta.apartado{color:#fff;background:var(--grafito)}
.pie .enlace{font-size:13px}
.avisame{display:flex;align-items:center;justify-content:space-between;margin:0 26px 26px;padding:16px 20px;background:var(--petroleo-claro);border-radius:8px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px)}
.avisame b{display:block;font:700 18px 'Barlow Semi Condensed'}
.avisame span{font:500 14px 'Barlow'}
/* 13 · la hoja de vida */
.hoja{display:grid;grid-template-columns:1fr 394px;gap:28px;padding:14px 26px 0}
.miniaturas{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:10px}
.informe{margin-top:16px}
.informe h4,.camion h4{font-size:16px;margin-bottom:8px}
.lecturas{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.lect{background:#fff;border-radius:6px;padding:10px 12px}
.lect span{display:block;font:500 12.5px 'Barlow';color:var(--texto2)}
.lect b{font:700 19px 'Barlow Semi Condensed'}
.fecha-prueba{font:500 13px 'Barlow';color:var(--texto2);margin-top:8px}
.camion{margin-top:14px;background:#fff;border-radius:8px;padding:14px 16px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px)}
.camion p{font:500 14px/1.4 'Barlow';margin-bottom:6px}
.camion .camion-dato{font-weight:600}
.camion .camion-dato b{letter-spacing:.6px}
.hoja-der h1{font-size:34px;line-height:1.05;margin-top:10px}
.hoja-der h1 small{font-weight:500;color:var(--texto2)}
.venta.grande{font-size:13px;padding:4px 10px}
.serial{display:flex;align-items:center;gap:8px;font:500 15px 'Barlow';margin-top:6px}
.serial b{letter-spacing:1px}
.verificar{display:inline-flex;align-items:center;gap:5px;font:600 13.5px 'Barlow';color:var(--petroleo);margin-left:6px}
.origen{font:500 14px 'Barlow';color:var(--texto2);margin-top:4px}
.caja-precio{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:14px;padding:12px 16px;border:1px solid var(--linea);border-radius:8px;background:#fff}
.caja-precio span{display:block;font:600 12px 'Barlow';color:var(--texto2);text-transform:uppercase;letter-spacing:.8px}
.caja-precio b{font:700 26px 'Barlow Semi Condensed'}
.caja-precio em{font:500 13px 'Barlow';font-style:normal;color:var(--texto2);max-width:150px;text-align:right}
.acciones{display:flex;flex-direction:column;gap:10px;margin-top:14px}
.acciones .whatsapp{text-align:center;margin-top:2px}
.hoja-abajo{display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:16px;padding:20px 26px 0}
.bloque-info{background:#fff;border-radius:8px;padding:14px 16px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px)}
.bloque-info h4{font-size:16.5px;margin-bottom:8px}
.bloque-info p{font:500 14px/1.4 'Barlow';margin-bottom:8px}
.bloque-info p.chico{font-size:12.5px;color:var(--texto2)}
.pasos li{display:flex;gap:10px;align-items:flex-start;font:500 13.5px/1.3 'Barlow';padding:4px 0}
.pasos b{flex:none;display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:4px;background:var(--petroleo-claro);color:var(--petroleo);font:700 12px 'Barlow'}
.confianza{display:flex;align-items:center;gap:22px;margin:20px 0 0;padding:14px 26px;background:var(--grafito);color:#d9dde0;font:500 14px 'Barlow'}
.confianza b{color:#fff;font-weight:600}
.enlace-noche{color:var(--petroleo-noche);text-decoration:underline;text-underline-offset:3px;font-weight:600}
/* 14 · el buscador */
.bus-cabeza{padding:10px 26px 22px;border-bottom:1px solid var(--linea)}
.bus-cabeza h1{font-size:36px;line-height:1.05}
.bus-cabeza>p{font:500 15px 'Barlow';color:var(--texto2);margin-top:8px}
.bus-pestanas{display:flex;gap:6px;margin-top:16px}
.bus-pestanas span{display:inline-flex;align-items:center;gap:7px;font:600 13.5px 'Barlow';padding:8px 13px;border-radius:5px;color:var(--texto2);background:#fff;border:1px solid var(--linea)}
.bus-pestanas span svg{width:16px;height:16px}
.bus-pestanas .activo{background:var(--petroleo-claro);color:var(--petroleo);border-color:#b9d5db}
.bus-fila{display:flex;gap:10px;margin-top:10px}
.campo.ancho{width:560px}
.bus-resultados{display:grid;grid-template-columns:1fr 1fr 250px;gap:16px;padding:20px 26px 0}
.res{background:#fff;border-radius:9px;padding:14px 16px 12px;clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px)}
.res-cabeza{display:grid;grid-template-columns:84px 1fr;gap:12px;align-items:center;padding-bottom:10px}
.res-cabeza.sin-foto{grid-template-columns:1fr;min-height:94px;align-content:center}
.res-cabeza .foto{clip-path:none;border-radius:6px}
.res-cabeza .foto .texto-foto{font-size:11px}
.res-cabeza h3{font-size:22px;margin-top:2px}
.res-cabeza p{font:500 13.5px 'Barlow';color:var(--texto2);letter-spacing:.3px}
.fila-dato{display:grid;grid-template-columns:1fr auto;grid-template-rows:auto auto;column-gap:10px;padding:7px 0;border-top:1px solid #edf0f2}
.fila-dato .et{grid-column:1/3;font-size:10.5px}
.fila-dato b{font:600 14.5px/1.3 'Barlow'}
.fila-dato .fuente{align-self:end;font:500 12px 'Barlow';color:var(--petroleo);background:var(--petroleo-claro);padding:2px 7px;border-radius:4px;white-space:nowrap}
.nota-res{font:500 12.5px/1.35 'Barlow';color:var(--texto2);margin-top:8px;padding-top:8px;border-top:1px solid #edf0f2}
.res-bodega h3{font-size:20px;margin:2px 0 10px}
.res-bodega .enlace{display:inline-block;margin-top:10px;font-size:13.5px}
.nota-fuentes{margin:16px 26px 24px;font:500 14px 'Barlow';color:var(--texto2)}
.nota-fuentes b{color:var(--grafito);font-weight:600}
/* 15 · los repuestos */
.rep-cabeza{padding:10px 26px 18px;border-bottom:1px solid var(--linea)}
.rep-cabeza h1{font-size:36px;line-height:1.05}
.rep-cabeza>p{font:500 15px 'Barlow';color:var(--texto2);margin-top:8px}
.rep-elegir{display:flex;gap:12px;margin-top:16px}
.selector{display:flex;flex-direction:column;width:280px;padding:9px 14px;background:#fff;border:1px solid var(--linea);border-radius:6px}
.selector b{font:700 18px 'Barlow Semi Condensed';margin-top:1px}
.selector .cambiar{font:600 12.5px 'Barlow';color:var(--petroleo)}
.piezas{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}
.piezas span{font:600 13.5px 'Barlow';padding:7px 12px;border-radius:5px;color:var(--texto2);background:#fff;border:1px solid var(--linea)}
.piezas .activo{background:var(--petroleo-claro);color:var(--petroleo);border-color:#b9d5db}
.rep-cuerpo{display:grid;grid-template-columns:1fr 280px;gap:22px;padding:18px 26px 26px}
.vendedor{display:grid;grid-template-columns:120px 1fr 210px;gap:16px;align-items:center;background:#fff;border-radius:9px;padding:10px 14px 10px 10px;margin-bottom:10px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px)}
.vendedor .foto{border-radius:6px;clip-path:none}
.vendedor .foto .texto-foto{font-size:11px}
.v-nombre{display:flex;align-items:center;gap:10px}
.v-nombre b{font:700 18px 'Barlow Semi Condensed';white-space:nowrap}
.certificado,.nuestro{display:inline-flex;align-items:center;gap:4px;font:600 12px 'Barlow';padding:3px 8px 3px 6px;border-radius:4px}
.certificado{color:var(--petroleo);background:var(--petroleo-claro)}
.certificado svg{width:15px;height:15px}
.nuestro{color:var(--petroleo);border:1px solid #b9d5db;background:#fff}
.v-luz{display:inline-flex;align-items:flex-start;gap:8px;margin-top:7px;padding:5px 11px 5px 8px;background:var(--grafito);border-radius:5px}
.v-luz .lampara{width:12px;height:12px;margin-top:2px}
.v-luz b{font:600 13px 'Barlow';color:#fff}
.v-luz small{font:500 12.5px 'Barlow';color:#C9CFD4;margin-left:6px}
.v-luz span{display:flex;align-items:baseline}
.v-donde{display:flex;align-items:center;gap:5px;font:500 13.5px 'Barlow';color:var(--texto2);margin-top:6px}
.v-donde svg{width:15px;height:15px}
.v-der{display:flex;flex-direction:column;gap:8px;align-items:stretch}
.v-der .precio{margin:0}
.rep-lado{display:flex;flex-direction:column;gap:12px}
.sello-caja{background:#fff;border-radius:9px;padding:16px;clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px)}
.sello{display:grid;grid-template-columns:30px 1fr 74px;grid-template-rows:auto auto;column-gap:10px;align-items:center;background:var(--grafito);border-radius:7px;padding:12px;margin-bottom:12px;clip-path:polygon(12px 0,100% 0,100% 100%,0 100%,0 12px)}
.sello>svg:first-child{grid-row:1/3}
.sello b{font:700 15px/1.1 'Barlow Semi Condensed';color:#fff;align-self:end}
.sello span{font:500 12px 'Barlow';color:#9AA3AB;align-self:start}
.sello>svg:last-child{grid-row:1/3;grid-column:3;background:#fff;padding:4px;border-radius:4px;width:74px;height:74px}
.sello-caja h4{font-size:17px;margin-bottom:6px}
.sello-caja p{font:500 13.5px/1.4 'Barlow';margin-bottom:8px}
.sin-cerca{background:var(--petroleo-claro);border-radius:9px;padding:14px 16px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px)}
.sin-cerca b{display:block;font:700 16px 'Barlow Semi Condensed'}
.sin-cerca span{font:500 13.5px/1.4 'Barlow'}
/* 16 · el celular */
.telefonos{display:flex;justify-content:center;gap:44px}
.telefono{position:relative;width:300px;height:620px;border-radius:46px;background:#0e1012;padding:10px;box-shadow:0 18px 40px rgba(0,0,0,.22)}
.pantalla{position:relative;width:280px;height:600px;border-radius:37px;overflow:hidden}
.isla{position:absolute;left:110px;top:20px;width:80px;height:22px;border-radius:11px;background:#0e1012}
.hora{position:absolute;left:28px;top:16px;font:600 13px 'Barlow';color:var(--grafito);z-index:2}
.telefono.oscuro .hora{color:#fff}
.cel-barra{display:flex;align-items:center;justify-content:space-between;padding:46px 18px 0}
.hamb{display:flex;flex-direction:column;gap:4px}
.hamb i{display:block;width:20px;height:2.4px;background:var(--grafito);border-radius:2px}
.cel-desc{font:600 11.5px 'Barlow';color:var(--texto2);padding:5px 18px 0}
.cel-buscar{display:flex;align-items:center;gap:8px;margin:10px 16px 0;height:40px;padding:0 12px;background:#fff;border:1px solid var(--linea);border-radius:6px;font:500 13px 'Barlow';color:#7a8188}
.cel-buscar svg{width:16px;height:16px;color:var(--texto2)}
.cel-chips{display:flex;gap:6px;padding:8px 16px 0;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,#000 80%,transparent);mask-image:linear-gradient(90deg,#000 80%,transparent)}
.cel-chips span{display:inline-flex;align-items:center;gap:6px;flex:none;font:600 11.5px 'Barlow';background:#fff;border:1px solid var(--linea);border-radius:5px;padding:5px 8px}
.cel-chips .lampara{width:9px;height:9px;box-shadow:none}
.cel-chips .lampara.apagada{box-shadow:inset 0 0 0 1.5px #6B737B}
.cel-scroll{padding:8px 16px 0}
.cel-scroll .motor{box-shadow:0 1px 0 var(--linea)}
.cel-scroll .motor h3{font-size:17px}
.cel-fijo{position:absolute;left:0;right:0;bottom:0;display:flex;flex-direction:column;align-items:center;padding:12px 0 22px;background:#fff;border-top:1px solid var(--linea);box-shadow:0 -10px 20px rgba(21,24,28,.06)}
.cel-fijo::before{content:'';position:absolute;left:0;right:0;top:-17px;height:16px;background:linear-gradient(rgba(238,241,243,0),#EEF1F3)}
.telefono.oscuro .cel-fijo::before{background:linear-gradient(rgba(255,255,255,0),#fff)}
.cel-precio{display:flex;align-items:baseline;justify-content:space-between;width:248px;margin-bottom:8px}
.cel-precio span{font:600 10.5px 'Barlow';color:var(--texto2);text-transform:uppercase;letter-spacing:.8px}
.cel-precio b{font:700 20px 'Barlow Semi Condensed'}
.cel-video .foto{border-radius:0;clip-path:none}
.cel-video .luz{top:45px;left:56px}
.atras{position:absolute;left:14px;top:44px;width:32px;height:32px;border-radius:50%;background:rgba(255,255,255,.16);color:#fff;display:flex;align-items:center;justify-content:center}
.cel-hoja{padding:12px 16px 0}
.cel-hoja h3{font-size:22px;margin-top:8px}
.cel-hoja h3 small{font-weight:500;color:var(--texto2)}
.cel-hoja .serial{font-size:13px;margin-top:3px}
.cel-hoja .verificar{font-size:12.5px}
.banda-luz.chica{gap:12px;margin-top:10px;padding:10px 12px}
.banda-luz.chica .semaforo{padding:6px 8px;gap:5px}
.banda-luz.chica .semaforo .lampara{width:15px;height:15px}
.banda-luz.chica b{font-size:18px}
.banda-luz.chica p{font-size:12px}
.cel-hoja .tablero.grande{margin-top:8px;padding:9px 2px 8px}
.cel-hoja .tablero.grande svg{width:22px;height:22px}
.cel-hoja .tablero.grande b{font-size:12.5px}
.cel-hoja .tablero.grande .et{font-size:8.5px;letter-spacing:.6px}
.cel-informe{display:inline-block;margin-top:10px;font-size:13px}
.cel-titulo{font-size:24px;padding:14px 18px 0}
.cel-zona{display:flex;align-items:center;gap:5px;padding:4px 18px 0;font:500 13px 'Barlow';color:var(--texto2)}
.cel-zona svg{width:15px;height:15px}
.cel-zona .enlace{font-size:13px}
.cel-lista{padding:10px 14px 0}
.cel-vendedor{display:grid;grid-template-columns:58px 1fr;gap:10px;align-items:center;background:#fff;border-radius:8px;padding:8px;margin-bottom:8px;clip-path:polygon(10px 0,100% 0,100% 100%,0 100%,0 10px)}
.cel-vendedor .foto{border-radius:5px;clip-path:none}
.cel-vendedor .foto .texto-foto{font-size:10px}
.cv-nombre{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.cv-nombre b{font:700 14.5px 'Barlow Semi Condensed'}
.cv-nombre .certificado,.cv-nombre .nuestro{font-size:10.5px;padding:2px 6px 2px 4px}
.cv-nombre .certificado svg{width:12px;height:12px}
.cv-luz{display:inline-flex;align-items:center;gap:6px;margin-top:4px;padding:3px 8px 3px 6px;background:var(--grafito);border-radius:4px;font:600 11.5px 'Barlow';color:#fff}
.cv-luz .lampara{width:9px;height:9px}
.cv-donde{display:flex;align-items:center;gap:4px;font:500 12px 'Barlow';color:var(--texto2);margin-top:4px}
.cv-donde svg{width:13px;height:13px}
.leyendas{display:flex;justify-content:center;gap:44px;margin-top:18px}
.leyendas span{width:300px;text-align:center;font:500 14px 'Barlow';color:#4a4d52;text-wrap:balance}
'''

# pantallas_radar.py usa estas piezas y esta hoja: importarlo no escribe nada.
if __name__ == '__main__':
    html = (f'<!doctype html><html lang="es"><meta charset="utf-8"><title>Motorigen · la luz de cada motor</title>'
            f'<style>{FUENTES}{RAIZ}{CSS}</style>{"".join(secciones)}</html>')
    destino = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tempfile.gettempdir(), 'motorigen-pantallas-luz.html')
    open(destino, 'w', encoding='utf-8').write(html)
    print(destino)
    print('ok', len(secciones))
