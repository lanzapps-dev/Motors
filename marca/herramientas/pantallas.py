# Las pantallas de Motorigen con la línea de color (propuesta, 12 dic 2026): la
# línea, la vitrina para el taller, la hoja de vida de un motor y el celular.
# Genera una página con cuatro secciones; foto_usos.cjs la fotografía, una imagen
# por sección (ver marca/LEEME.md).
# Uso: python3 pantallas.py [ruta-del-html]   (por omisión, en la carpeta temporal)
#
# Todos los datos son de muestra: el serial 00000000, el precio $ XX.XXX.XXX, las
# lecturas XX, las fechas y el NIT 000.000.000-0. Los modelos y sus estados son
# ejemplos para ver cómo se dice cada marquita, no motores del inventario.
import os, sys, tempfile, pathlib
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from logo_svg import horizontal, compacto, simbolo, n

LETRAS_URL = pathlib.Path(os.path.join(AQUI, '..', 'letras')).resolve().as_uri() + '/'

# La línea (propuesta): grafito y aluminio, como la placa; azul petróleo para lo
# que se hace; y cuatro marcas para decir cómo está cada motor.
COLOR = {
    'grafito': '#15181C', 'aluminio': '#EEF1F3', 'linea': '#D5DADF', 'blanco': '#FFFFFF',
    'texto2': '#5A6169', 'petroleo': '#0B5C6B', 'petroleo-claro': '#DCEBEE',
    'petroleo-noche': '#7CC4D0', 'verde': '#2E7D4F', 'ambar': '#A86A12', 'gris': '#5F6670',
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


def icono_app(lado, fondo, tinta):
    return (f'<div class="app" style="width:{lado}px;height:{lado}px;border-radius:{lado * .23:.0f}px;'
            f'background:{fondo}">{simbolo_svg(tinta, lado * .6)}</div>')


# ---------------------------------------------------------------- piezas
LUPA = ('<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" '
        'fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5 21 21" stroke="currentColor" '
        'stroke-width="2.2" stroke-linecap="round"/></svg>')
VISTO = ('<svg width="12" height="12" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12.5 9.5 18 20 6.5" '
         'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')
PLAY = ('<svg width="12" height="12" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l13-7.5z" '
        'fill="currentColor"/></svg>')
ATRAS = ('<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5 8 12l7 7" fill="none" '
         'stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def marca(tono):
    """La marquita de color: una placa chiquita con su esquina cortada."""
    return f'<i class="m {tono}"></i>'


def marquitas(lista, clase='marquitas'):
    return f'<ul class="{clase}">' + ''.join(f'<li>{marca(t)}<span>{x}</span></li>' for t, x in lista) + '</ul>'


def boton(texto, tipo='primario', ancho=None):
    estilo = f' style="width:{ancho}px"' if ancho else ''
    if tipo == 'contorno':
        return f'<span class="boton contorno"{estilo}><span>{texto}</span></span>'
    return f'<span class="boton {tipo}"{estilo}>{texto}</span>'


def casilla(texto, tono=None):
    return (f'<li><b class="caja"></b>{marca(tono) if tono else ""}<span>{texto}</span></li>')


def foto(alto, texto='Foto real del motor', extra=''):
    letrero = f'<span class="texto-foto">{texto}</span>' if texto else ''
    return f'<div class="foto" style="height:{alto}px">{extra}{letrero}</div>'


# Los seis datos, siempre en el mismo orden y con las mismas palabras (docs/plan.md §1).
DATOS = ['Cómo arranca', 'Cómo viene', 'Si está completo', 'Garantía', 'Para qué sirve', 'Papeles']
PAPELES = 'Factura, declaración de importación y contrato de compraventa'

# Motores de muestra: cada uno enseña una combinación de marquitas.
MOTORES = [
    {'modelo': 'Isuzu 4JJ1 · para NKR', 'anio': '2017', 'estado': 'Llegó esta semana',
     'video': False, 'venta': 'Disponible',
     'm': [('ambar', 'Por probar'), ('grafito', 'Usado'), ('grafito', 'Completo'),
           ('ambar', 'Garantía: se define al probarlo'), ('grafito', 'Para instalar'),
           ('grafito', PAPELES)]},
    {'modelo': 'Cummins ISX15', 'anio': '2016', 'estado': None, 'video': True, 'venta': 'Disponible',
     'm': [('verde', 'Encendido, con video'), ('grafito', 'Usado'), ('grafito', 'Completo'),
           ('verde', 'Con garantía, 3 meses'), ('grafito', 'Para instalar'), ('grafito', PAPELES)]},
    {'modelo': 'Isuzu 4HK1 · para NPR', 'anio': '2015', 'estado': None, 'video': True, 'venta': 'Apartado',
     'm': [('verde', 'Encendido, con video'), ('grafito', 'Usado'), ('grafito', 'Completo'),
           ('verde', 'Con garantía, 1 mes'), ('grafito', 'Para instalar'), ('grafito', PAPELES)]},
    {'modelo': 'Cummins ISB 6.7', 'anio': '2013', 'estado': None, 'video': False, 'venta': 'Disponible',
     'm': [('ambar', 'Gira, sin encender'), ('grafito', 'Usado'), ('grafito', 'Completo'),
           ('gris', 'Sin garantía'), ('grafito', 'Para instalar'), ('grafito', PAPELES)]},
    {'modelo': 'Cummins ISC 8.3', 'anio': '2009', 'estado': None, 'video': True, 'venta': 'Disponible',
     'm': [('verde', 'Encendido, con video'), ('grafito', 'Usado'), ('ambar', 'Incompleto: sin el turbo'),
           ('verde', 'Con garantía, 2 meses'), ('grafito', 'Para instalar'), ('grafito', PAPELES)]},
    {'modelo': 'Cummins N14', 'anio': '2001', 'estado': None, 'video': False, 'venta': 'Disponible',
     'm': [('gris', 'No gira'), ('grafito', 'Usado'), ('ambar', 'Incompleto: sin la culata'),
           ('gris', 'Sin garantía'), ('gris', 'Para repuestos'), ('grafito', 'Factura')]},
]


def tarjeta(mt, precio=True):
    extra = ''
    if mt['estado']:
        extra += f'<span class="etq-foto">{mt["estado"]}</span>'
    if mt['video']:
        extra += f'<span class="video">{PLAY} Video de la prueba</span>'
    venta = f'<span class="venta {"apartado" if mt["venta"] == "Apartado" else ""}">{mt["venta"]}</span>'
    pie_precio = ('<div class="precio"><span>Precio taller</span><b>$ XX.XXX.XXX</b></div>' if precio else
                  '<div class="precio cerrado"><span>El precio lo ven los talleres registrados.</span>'
                  '<span class="enlace">Pedir precio</span></div>')
    return (f'<article class="motor">{foto(148, extra=extra)}<div class="cuerpo">'
            f'<h3>{mt["modelo"]} <small>· {mt["anio"]}</small></h3>'
            f'<p class="serie">Serial 00000000 · Origen: EE. UU.</p>'
            f'{marquitas(mt["m"])}{pie_precio}'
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


# ---------------------------------------------------------------- 7 · La línea
def muestra(nombre, hexa, uso, borde=False):
    bloque = f'<div class="bloque" style="background:{hexa}"></div>'
    if borde:
        bloque = f'<div class="bloque-borde">{bloque}</div>'
    return (f'<div class="muestra">{bloque}<b>{nombre}</b><span class="hexa">{hexa}</span>'
            f'<span class="uso">{uso}</span></div>')


def estado(tono, nombre, quiere, ejemplos):
    return (f'<div class="estado">{marca(tono)}<div><b>{nombre}</b><span>{quiere}</span>'
            f'<em>{ejemplos}</em></div></div>')


linea = f'''
<div class="muestras">
  {muestra('Grafito', COLOR['grafito'], 'El logo, los títulos y el texto.')}
  {muestra('Aluminio', COLOR['aluminio'], 'Los fondos, como la placa.', borde=True)}
  {muestra('Blanco', COLOR['blanco'], 'La ficha de cada motor.', borde=True)}
  {muestra('Azul petróleo', COLOR['petroleo'], 'Lo que se hace: apartar, registrarse, buscar.')}
  {muestra('Petróleo claro', COLOR['petroleo-claro'], 'Lo elegido y los avisos de la marca.')}
</div>
<div class="fila-linea">
  <div class="estados">
    <h3>Cómo está cada motor: cuatro marcas.</h3>
    {estado('verde', 'Verde', 'Lo que se probó y se respalda.', 'Encendido, con video · Con garantía')}
    {estado('ambar', 'Ámbar', 'Lo que tiene una reserva, dicha.', 'Gira, sin encender · Incompleto · Por probar')}
    {estado('gris', 'Gris', 'Lo que se vende sin promesa.', 'No gira · Sin garantía · Para repuestos')}
    {estado('grafito', 'Grafito', 'El dato, sin juicio.', 'Usado · Completo · Para instalar · Papeles')}
    <p class="regla">El verde solo lo gana lo que se vio encender. Lo malo va en el mismo lugar y del mismo tamaño que lo bueno.</p>
  </div>
  <div class="aplicado">
    <div class="botones">{boton('Apartarlo con anticipo')}{boton('Verlo encender', 'contorno')}</div>
    <div class="ficha-mini"><h4>Cummins ISX15 <small>· 2016</small></h4>{marquitas(MOTORES[1]['m'])}</div>
    <div class="logo-petroleo">{logo_horizontal('#FFFFFF', 300)}</div>
    <div class="iconos">{icono_app(92, COLOR['petroleo'], '#FFFFFF')}<span>El ícono de la app,<br>en azul petróleo.</span></div>
  </div>
</div>
<p class="fuera">Lo que la línea deja fuera: el rojo de Cummins y de Isuzu, el amarillo de Caterpillar, el naranja de
Lanzapps, el azul de Migrando, y el cromo y los colores cálidos que usa casi todo el gremio.</p>'''
seccion('7', 'La línea, con color.', linea,
        nota='Grafito y aluminio, como la placa; azul petróleo para lo que se hace; y cuatro marcas para decir cómo está cada motor.')

# ---------------------------------------------------------------- 8 · La vitrina
filtros = f'''<aside class="filtros">
  <h4>Cómo arranca</h4><ul>{casilla('Encendido, con video', 'verde')}{casilla('Gira, sin encender', 'ambar')}{casilla('No gira', 'gris')}{casilla('Por probar', 'ambar')}</ul>
  <h4>Garantía</h4><ul>{casilla('Con garantía', 'verde')}{casilla('Sin garantía', 'gris')}</ul>
  <h4>Para qué sirve</h4><ul>{casilla('Para instalar')}{casilla('Para repuestos', 'gris')}</ul>
  <h4>Marca</h4><ul>{casilla('Cummins')}{casilla('Isuzu')}</ul>
  <h4>Dónde está</h4><ul>{casilla('En Colombia')}{casilla('En EE. UU.')}</ul>
</aside>'''
vitrina = f'''{barra_sitio()}
<div class="vit-cabeza">
  <div class="titulo-vit"><h1>Motores diésel importados.</h1><p>Cada uno con su hoja de vida: cómo arranca, si tiene garantía y qué papeles lleva.</p></div>
  <div class="buscar"><div class="campo">{LUPA}<span>Escriba el serial, el VIN o la referencia: ISX, N14, 4HK1…</span></div>{boton('Buscar', 'oscuro')}</div>
</div>
<div class="vit-cuerpo">{filtros}<div><div class="orden"><b>6 motores</b><span>Primero, lo último que llegó</span></div>
<div class="rejilla">{''.join(tarjeta(m) for m in MOTORES)}</div></div></div>
<div class="avisame"><div><b>¿No está el que busca?</b><span>Le avisamos por WhatsApp apenas llegue, antes que a nadie.</span></div>{boton('Avíseme cuando llegue', 'contorno')}</div>'''
seccion('8', 'La vitrina, para el taller.', navegador('motorigen.com/motores', 'Motores diésel importados · Motorigen', vitrina),
        nota='Cada motor con sus seis marquitas, en el mismo orden, y el precio taller, que solo ve el taller registrado.',
        fondo=MESA)

# ---------------------------------------------------------------- 9 · La hoja de vida
isx = MOTORES[1]
filas = ''.join(f'<div class="fila-m"><span class="et">{d}</span><span class="val">{marca(t)}{x}</span></div>'
                for d, (t, x) in zip(DATOS, isx['m']))
pasos = ''.join(f'<li><b>{i}</b><span>{t}</span></li>' for i, t in enumerate([
    'Paga el anticipo y queda apartado con su nombre.',
    'Lo ve encender, por videollamada, con el serial en pantalla.',
    'Paga el saldo, siempre con recibo.',
    'Lo sigue en el viaje, paso a paso.',
    'Lo instala su taller y se activa la garantía.'], 1))
video_grande = (f'<span class="play-grande">{PLAY}</span><span class="pie-video"><b>Video de la prueba.</b> '
                f'Grabado en nuestra bodega, sin cortes y con el serial en el cuadro.</span>')
hoja = f'''{barra_sitio()}
<div class="miga">Motores diésel importados <span>›</span> Cummins ISX15 · 2016</div>
<div class="hoja">
  <div class="hoja-izq">
    {foto(330, '', video_grande)}
    <div class="miniaturas">{foto(86, 'Placa de fábrica')}{foto(86, 'Número del bloque')}{foto(86, 'El motor')}</div>
    <div class="lecturas"><h4>La prueba</h4>
      <div class="lect"><span>Compresión</span><b>XX psi</b></div><div class="lect"><span>Presión de aceite</span><b>XX psi</b></div>
      <div class="lect"><span>Temperatura</span><b>XX °C</b></div><div class="lect"><span>Fugas</span><b>XX</b></div>
      <p class="fecha-prueba">Probado el 10 dic 2026, en nuestra bodega.</p>
    </div>
  </div>
  <div class="hoja-der">
    <span class="venta grande">Disponible</span>
    <h1>Cummins ISX15 <small>· 2016</small></h1>
    <p class="serial">Serial <b>00000000</b> <span class="verificar">{VISTO} Verificar el serial</span></p>
    <p class="origen">Origen: EE. UU. · salió de un Kenworth T800</p>
    <div class="caja-marquitas"><h4>Las marquitas</h4>{filas}</div>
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
seccion('9', 'La hoja de vida de cada motor.', navegador('motorigen.com/motor/00000000', 'Cummins ISX15 · Motorigen', hoja),
        nota='Todo lo que se sabe del motor, atado a su serial: las seis marquitas, la prueba, el precio taller y cómo se compra.',
        fondo=MESA)

# ---------------------------------------------------------------- 10 · El celular
cel_vitrina = f'''<div class="cel-barra">{logo_compacto(COLOR['grafito'], 124)}<span class="hamb"><i></i><i></i><i></i></span></div>
<p class="cel-desc">Motores diésel importados</p>
<div class="cel-buscar">{LUPA}<span>Serial, VIN o referencia</span></div>
<div class="cel-chips"><span>{marca('verde')}Encendido</span><span>{marca('verde')}Con garantía</span><span>{marca('gris')}Para repuestos</span><span>Cummins</span></div>
<div class="cel-scroll">{tarjeta(MOTORES[3], precio=False)}</div>
<div class="cel-fijo">{boton('Registrar mi taller por WhatsApp', ancho=248)}</div>'''

filas_apiladas = ''.join(f'<div class="fila-a"><span class="et">{d}</span><span class="val">{marca(t)}{x}</span></div>'
                         for d, (t, x) in zip(DATOS, isx['m']))
cel_hoja = f'''<div class="cel-video">{foto(168, '', f'<span class="atras">{ATRAS}</span><span class="play-grande chico">{PLAY}</span><span class="video">{PLAY} Video de la prueba</span>')}</div>
<div class="cel-hoja">
  <span class="venta">Disponible</span>
  <h3>Cummins ISX15 <small>· 2016</small></h3>
  <p class="serial">Serial <b>00000000</b> <span class="verificar">{VISTO} Verificar</span></p>
  <div class="cel-marquitas">{filas_apiladas}</div>
</div>
<div class="cel-fijo con-precio"><div class="cel-precio"><span>Precio taller</span><b>$ XX.XXX.XXX</b></div>{boton('Apartarlo con anticipo', ancho=248)}</div>'''

cel_compra = f'''<div class="cel-barra">{logo_compacto(COLOR['grafito'], 124)}<span class="hamb"><i></i><i></i><i></i></span></div>
<p class="cel-desc">Motores diésel importados</p>
<h3 class="cel-titulo">Su motor.</h3>
<div class="cel-apartado">{foto(64, 'Su motor')}<div><b>Cummins ISX15 · 2016</b><span>Apartado con su nombre.</span></div></div>
<ol class="cel-pasos">
  <li class="hecho"><b>{VISTO}</b><div><strong>Anticipo pagado</strong><span>Con su recibo.</span></div></li>
  <li class="ahora"><b>2</b><div><strong>Véalo encender</strong><span>Por videollamada, con el serial en pantalla.</span>{boton('Agendar la videollamada', ancho=190)}</div></li>
  <li><b>3</b><div><strong>El saldo</strong><span>Después de verlo encender.</span></div></li>
  <li><b>4</b><div><strong>El viaje</strong><span>Cada paso, con su ubicación.</span></div></li>
  <li><b>5</b><div><strong>La instalación</strong><span>Ahí se activa su garantía de 3 meses.</span></div></li>
</ol>'''

celular = (f'<div class="telefonos">{telefono(cel_vitrina)}{telefono(cel_hoja, COLOR["blanco"], oscuro=True)}'
           f'{telefono(cel_compra)}</div>'
           '<div class="leyendas"><span>Quien no se ha registrado ve las marquitas, y no el precio.</span>'
           '<span>La hoja de vida, en la mano del mecánico.</span><span>Después del anticipo, cada paso de la compra.</span></div>')
seccion('10', 'En el celular.', celular,
        nota='La vitrina para quien todavía no se registra, la hoja de vida y la compra paso a paso.', fondo=MESA)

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
/* la marquita: una placa chiquita */
.m{display:inline-block;flex:none;width:10px;height:10px;margin:0 8px 0 0;clip-path:polygon(3px 0,100% 0,100% 100%,0 100%,0 3px);border-radius:1.5px}
.m.verde{background:var(--verde)} .m.ambar{background:var(--ambar)} .m.gris{background:var(--gris)} .m.grafito{background:var(--grafito)}
.marquitas li{display:flex;align-items:baseline;font:500 13px/1.25 'Barlow';padding:2.5px 0}
.marquitas li .m{position:relative;top:0}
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
.foto .etq-foto{position:absolute;left:14px;top:12px;font:600 12px 'Barlow';color:var(--grafito);background:#fff;padding:4px 8px;border-radius:4px}
.play-grande{position:absolute;left:50%;top:44%;transform:translate(-50%,-50%);width:64px;height:64px;border-radius:50%;background:var(--petroleo);color:#fff;display:flex;align-items:center;justify-content:center}
.play-grande svg{width:26px;height:26px;margin-left:4px}
.play-grande.chico{width:48px;height:48px;top:50%}
.play-grande.chico svg{width:20px;height:20px;margin-left:3px}
.foto .pie-video{position:absolute;left:0;right:0;bottom:0;padding:26px 18px 14px;font:500 13.5px 'Barlow';color:#e6e9eb;background:linear-gradient(transparent,rgba(0,0,0,.6))}
.foto .pie-video b{color:#fff;font-weight:600}
/* 7 · la línea */
.muestras{display:grid;grid-template-columns:repeat(5,1fr);gap:20px}
.muestra{display:flex;flex-direction:column}
.muestra .bloque{height:104px;border-radius:8px;clip-path:polygon(18px 0,100% 0,100% 100%,0 100%,0 18px)}
.muestra .bloque-borde{background:var(--linea);padding:1px;border-radius:9px;clip-path:polygon(18.4px 0,100% 0,100% 100%,0 100%,0 18.4px)}
.muestra .bloque-borde .bloque{height:102px;border-radius:8px;clip-path:polygon(17.6px 0,100% 0,100% 100%,0 100%,0 17.6px)}
.muestra b{font:700 18px 'Barlow Semi Condensed';margin:12px 0 2px}
.muestra .hexa{font:500 13px 'Barlow';color:var(--texto2);letter-spacing:.4px}
.muestra .uso{font:500 13.5px/1.3 'Barlow';margin-top:6px}
.fila-linea{display:grid;grid-template-columns:470px 1fr;gap:40px;margin-top:34px}
.estados h3{font-size:21px;margin-bottom:14px}
.estado{display:flex;align-items:flex-start;padding:10px 0;border-top:1px solid var(--linea)}
.estado .m{width:16px;height:16px;margin:2px 14px 0 0;clip-path:polygon(5px 0,100% 0,100% 100%,0 100%,0 5px)}
.estado b{display:block;font:700 16px 'Barlow Semi Condensed'}
.estado span{display:block;font:500 14px 'Barlow'}
.estado em{display:block;font:500 13px 'Barlow';font-style:normal;color:var(--texto2);margin-top:2px}
.regla{font:500 13.5px/1.35 'Barlow';color:var(--texto2);border-top:1px solid var(--linea);padding-top:10px}
.aplicado{display:grid;grid-template-columns:1fr 1fr;gap:18px;align-content:start}
.botones{grid-column:1/3;display:flex;gap:14px}
.ficha-mini{background:#fff;border-radius:8px;padding:16px 18px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px)}
.ficha-mini h4{font-size:18px;margin-bottom:8px} .ficha-mini small{font-weight:500;color:var(--texto2)}
.logo-petroleo{background:var(--petroleo);border-radius:8px;display:flex;align-items:center;justify-content:center;padding:20px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px)}
.logo-petroleo .logo{width:100%;height:auto}
.iconos{grid-column:1/3;display:flex;align-items:center;gap:16px;font:500 14px/1.3 'Barlow';color:var(--texto2)}
.app{display:flex;align-items:center;justify-content:center;box-shadow:0 6px 16px rgba(0,0,0,.18)}
.fuera{margin-top:26px;font:500 14px/1.4 'Barlow';color:#4a4d52;border-top:1px solid var(--linea);padding-top:14px}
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
/* 8 · la vitrina */
.vit-cabeza{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;padding:22px 26px 18px;border-bottom:1px solid var(--linea)}
.titulo-vit h1{font-size:34px;line-height:1}
.titulo-vit p{font:500 14.5px 'Barlow';color:var(--texto2);margin-top:8px;text-wrap:balance}
.tabs{display:flex;gap:6px;margin-top:12px}
.tabs span{font:600 13.5px 'Barlow';padding:7px 12px;border-radius:5px;color:var(--texto2);background:#fff;border:1px solid var(--linea)}
.tabs .activo{background:var(--petroleo-claro);color:var(--petroleo);border-color:#b9d5db}
.buscar{display:flex;gap:10px}
.campo{display:flex;align-items:center;gap:10px;width:430px;height:44px;padding:0 14px;background:#fff;border:1px solid var(--linea);border-radius:6px;font:500 14px 'Barlow';color:#7a8188}
.campo svg{color:var(--texto2);flex:none}
.vit-cuerpo{display:grid;grid-template-columns:186px 1fr;gap:22px;padding:18px 26px 22px}
.filtros{padding-top:4px}
.filtros h4{font-size:14.5px;margin:0 0 6px}
.filtros ul{margin-bottom:16px}
.filtros li{display:flex;align-items:center;font:500 13px 'Barlow';padding:3px 0}
.caja{display:inline-flex;flex:none;width:16px;height:16px;margin-right:8px;background:#fff;border:1.5px solid #a9b0b6;border-radius:3px}
.orden{display:flex;align-items:baseline;justify-content:space-between;margin-bottom:12px;font:500 13.5px 'Barlow';color:var(--texto2)}
.orden b{font:700 16px 'Barlow Semi Condensed';color:var(--grafito)}
.rejilla{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.motor{display:flex;flex-direction:column;background:#fff;border-radius:9px;overflow:hidden;box-shadow:0 1px 0 var(--linea),0 4px 12px rgba(0,0,0,.05);clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px)}
.motor .foto{flex:none;border-radius:0;clip-path:none}
.motor .cuerpo{flex:1;display:flex;flex-direction:column;padding:12px 14px 12px}
.motor h3{font-size:18.5px;line-height:1.1}
.motor h3 small{font-weight:500;color:var(--texto2)}
.motor .serie{font:500 12.5px 'Barlow';color:var(--texto2);margin:3px 0 8px}
.motor .marquitas{border-top:1px solid #e6e9ec;border-bottom:1px solid #e6e9ec;padding:6px 0;margin-bottom:9px}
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
/* 9 · la hoja de vida */
.miga{font:500 13.5px 'Barlow';color:var(--texto2);padding:16px 26px 0}
.miga span{margin:0 6px}
.hoja{display:grid;grid-template-columns:1fr 394px;gap:28px;padding:14px 26px 0}
.miniaturas{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:10px}
.lecturas{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:16px}
.lecturas h4{grid-column:1/5;font-size:16px}
.lect{background:#fff;border-radius:6px;padding:10px 12px}
.lect span{display:block;font:500 12.5px 'Barlow';color:var(--texto2)}
.lect b{font:700 19px 'Barlow Semi Condensed'}
.fecha-prueba{grid-column:1/5;font:500 13px 'Barlow';color:var(--texto2)}
.hoja-der h1{font-size:34px;line-height:1.05;margin-top:10px}
.hoja-der h1 small{font-weight:500;color:var(--texto2)}
.venta.grande{font-size:13px;padding:4px 10px}
.serial{display:flex;align-items:center;gap:8px;font:500 15px 'Barlow';margin-top:6px}
.serial b{letter-spacing:1px}
.verificar{display:inline-flex;align-items:center;gap:5px;font:600 13.5px 'Barlow';color:var(--petroleo);margin-left:6px}
.origen{font:500 14px 'Barlow';color:var(--texto2);margin-top:4px}
.caja-marquitas{background:#fff;border-radius:8px;padding:12px 16px;margin-top:14px;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px)}
.caja-marquitas h4{font-size:16px;margin-bottom:4px}
.fila-m{display:grid;grid-template-columns:128px 1fr;align-items:baseline;padding:6px 0;border-top:1px solid #edf0f2}
.fila-m .et{font:600 11.5px 'Barlow';text-transform:uppercase;letter-spacing:.8px;color:var(--texto2)}
.fila-m .val{display:flex;align-items:baseline;font:600 14.5px/1.3 'Barlow'}
.caja-precio{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:12px;padding:12px 16px;border:1px solid var(--linea);border-radius:8px;background:#fff}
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
/* 10 · el celular */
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
.cel-chips{display:flex;gap:6px;padding:8px 16px 0;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,#000 80%,transparent);mask-image:linear-gradient(90deg,#000 80%,transparent)}
.cel-chips span{display:inline-flex;align-items:center;flex:none;font:600 11.5px 'Barlow';background:#fff;border:1px solid var(--linea);border-radius:5px;padding:5px 8px}
.cel-chips span .m{width:8px;height:8px;margin-right:6px}
.cel-scroll{padding:8px 16px 0}
.cel-scroll .motor{box-shadow:0 1px 0 var(--linea)}
.cel-scroll .motor .foto{height:70px!important}
.cel-scroll .motor h3{font-size:17px}
.cel-scroll .motor .marquitas li{font-size:12.5px;padding:2px 0}
.cel-fijo{position:absolute;left:0;right:0;bottom:0;display:flex;flex-direction:column;align-items:center;padding:12px 0 22px;background:#fff;border-top:1px solid var(--linea);box-shadow:0 -10px 20px rgba(21,24,28,.06)}
.cel-fijo::before{content:'';position:absolute;left:0;right:0;top:-17px;height:16px;background:linear-gradient(rgba(238,241,243,0),#EEF1F3)}
.telefono.oscuro .cel-fijo::before{background:linear-gradient(rgba(255,255,255,0),#fff)}
.cel-precio{display:flex;align-items:baseline;justify-content:space-between;width:248px;margin-bottom:8px}
.cel-precio span{font:600 10.5px 'Barlow';color:var(--texto2);text-transform:uppercase;letter-spacing:.8px}
.cel-precio b{font:700 20px 'Barlow Semi Condensed'}
.cel-video .foto{border-radius:0;clip-path:none}
.atras{position:absolute;left:14px;top:44px;width:32px;height:32px;border-radius:50%;background:rgba(255,255,255,.16);color:#fff;display:flex;align-items:center;justify-content:center}
.cel-hoja{padding:12px 16px 0}
.cel-hoja h3{font-size:22px;margin-top:8px}
.cel-hoja h3 small{font-weight:500;color:var(--texto2)}
.cel-hoja .serial{font-size:13px;margin-top:3px}
.cel-hoja .verificar{font-size:12.5px}
.cel-marquitas{margin-top:10px;border:1px solid #e6e9ec;border-radius:8px;padding:2px 12px}
.fila-a{display:flex;flex-direction:column;padding:5px 0 6px;border-top:1px solid #edf0f2}
.fila-a:first-child{border-top:0}
.fila-a .et{font:600 9.5px 'Barlow';text-transform:uppercase;letter-spacing:.8px;color:var(--texto2)}
.fila-a .val{display:flex;align-items:baseline;font:600 13px/1.25 'Barlow';margin-top:1px}
.cel-titulo{font-size:26px;padding:14px 18px 0}
.cel-apartado{display:grid;grid-template-columns:64px 1fr;gap:12px;align-items:center;margin:10px 16px 0;background:#fff;border-radius:8px;padding:10px;clip-path:polygon(12px 0,100% 0,100% 100%,0 100%,0 12px)}
.cel-apartado .foto{border-radius:6px;clip-path:none}
.cel-apartado .foto .texto-foto{font-size:10.5px}
.cel-apartado b{display:block;font:700 15px 'Barlow Semi Condensed';white-space:nowrap}
.cel-apartado div>span{display:block;font:600 12.5px 'Barlow';color:var(--petroleo);margin-top:2px}
.cel-pasos{padding:10px 16px 0}
.cel-pasos li{display:flex;gap:10px;padding:7px 0;border-top:1px solid var(--linea)}
.cel-pasos li:first-child{border-top:0}
.cel-pasos li>b{flex:none;display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;border-radius:5px;background:#fff;border:1px solid var(--linea);font:700 12px 'Barlow';color:var(--texto2)}
.cel-pasos li.hecho>b{background:var(--petroleo);border-color:var(--petroleo);color:#fff}
.cel-pasos li.ahora>b{background:var(--petroleo-claro);border-color:var(--petroleo);color:var(--petroleo)}
.cel-pasos strong{display:block;font:700 14.5px 'Barlow Semi Condensed'}
.cel-pasos li div>span:not(.boton){display:block;font:500 12.5px/1.3 'Barlow';color:var(--texto2)}
.cel-pasos .boton{height:36px;font-size:13px;padding:0 14px;margin-top:7px}
.leyendas{display:flex;justify-content:center;gap:44px;margin-top:18px}
.leyendas span{width:300px;text-align:center;font:500 14px 'Barlow';color:#4a4d52;text-wrap:balance}
'''

html = (f'<!doctype html><html lang="es"><meta charset="utf-8"><title>Motorigen · la línea y sus pantallas</title>'
        f'<style>{FUENTES}{RAIZ}{CSS}</style>{"".join(secciones)}</html>')
destino = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tempfile.gettempdir(), 'motorigen-pantallas.html')
open(destino, 'w', encoding='utf-8').write(html)
print(destino)
print('ok', len(secciones))
