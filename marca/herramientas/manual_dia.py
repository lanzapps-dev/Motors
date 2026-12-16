# La segunda parte del manual de marca de Motorigen: el día a día, para el
# equipo —en Medellín y en Florida— y para los aliados (docs/manual.md §3):
# las fotos y el video de cada motor, la voz y las palabras, y las plantillas.
# Cada plantilla de imagen se dibuja una vez, a su tamaño real: el manual la
# enseña en chico (zoom) y plantillas.html la tiene entera para sacar su PNG.
# Los textos de WhatsApp viven en TEXTOS: los lee el manual y los escribe
# plantillas/whatsapp.md, para copiarlos tal cual.
from manual_piezas import (FUENTE, C, LUZ, VERSION, logo, reglas, hueco, lampara, tablero, luz_foto, qr, n)
from logo_svg import simbolo
import re

PARTE = 'El día a día'

CSS = '''
.marco{display:flex;align-items:center;justify-content:center;background:linear-gradient(140deg,#3a4148,#1b1f23);border-radius:7px;clip-path:polygon(12px 0,100% 0,100% 100%,0 100%,0 12px);color:#C9CFD4;font:600 11.5px/1.3 'Barlow';text-align:center;padding:8px;position:relative}
.marco .n{position:absolute;left:8px;top:7px;font:700 12px 'Barlow Semi Condensed';color:#fff;background:var(--petroleo);padding:1px 6px;border-radius:3px}
.marco svg{width:44px;height:44px;opacity:.55;display:block;margin:0 auto 5px}
.cuadros{display:grid;gap:4mm}
.pie-foto{font:500 11.5px/1.35 'Barlow';color:#30353a;margin-top:5px;text-wrap:pretty}
.pie-foto b{font:700 12.5px 'Barlow Semi Condensed';color:var(--grafito)}
.glosario{width:100%;border-collapse:collapse}
.glosario td{padding:5px 0;border-top:1px solid var(--linea);vertical-align:top;font:500 12px/1.35 'Barlow';color:#30353a}
.glosario td:first-child{width:44mm;font:700 13px 'Barlow Semi Condensed';color:var(--grafito)}
.zoom{transform-origin:0 0}
.envoltura{overflow:hidden;border-radius:6px;box-shadow:0 1px 5px rgba(0,0,0,.18)}
/* las plantillas, a su tamaño real */
.pl{position:relative;overflow:hidden;font-family:'Barlow';color:var(--grafito);background:#fff}
.pl .foto .luz{left:34px;top:34px;padding:18px 30px 18px 22px;gap:20px;border-radius:12px;clip-path:polygon(18px 0,100% 0,100% 100%,0 100%,0 18px)}
.pl .foto .luz .lampara{width:38px;height:38px;margin-top:4px}
.pl .foto .luz b{font-size:40px}
.pl .foto .luz small{font-size:30px}
.pl .foto .texto-foto{font-size:34px}
.pl .tablero{border-radius:16px;padding:22px 6px 20px;clip-path:polygon(20px 0,100% 0,100% 100%,0 100%,0 20px)}
.pl .tablero svg{width:58px;height:58px}
.pl .tablero b{font-size:32px}
.pl .tablero .et{font-size:22px;margin-top:6px}
.pl-banda{display:flex;align-items:center;justify-content:space-between;background:var(--grafito);color:#fff;padding:34px 48px}
.pl-banda span{font:600 26px 'Barlow';color:#9AA3AB;letter-spacing:1px}
.pl-titulo{font:700 66px/1.05 'Barlow Semi Condensed';margin:0}
.pl-sub{font:600 30px 'Barlow Semi Condensed';color:var(--texto2);margin-top:8px}
.pl-precio{display:grid;grid-template-columns:1fr auto;align-items:baseline;padding:16px 0;border-top:2px solid var(--linea)}
.pl-precio span{font:600 30px 'Barlow'}
.pl-precio b{font:700 46px 'Barlow Semi Condensed'}
.pl-precio small{grid-column:1/-1;font:500 26px 'Barlow';color:var(--texto2)}
.pl-pie{font:600 28px 'Barlow';color:var(--petroleo)}
.recibo td{padding:13px 0;border-top:2px solid var(--linea);font:500 28px 'Barlow';color:#30353a;vertical-align:top}
.recibo td:last-child{text-align:right;font:700 32px 'Barlow Semi Condensed';color:var(--grafito)}
.recibo tr.total td{font-weight:700;color:var(--grafito)}
.recibo tr.total td:last-child{font-size:40px;color:var(--petroleo)}
'''

# Los íconos de los cuadros de las fotos: líneas simples, del mismo trazo.
def _icono(d):
    return (f'<svg viewBox="0 0 48 48" fill="none" stroke="#C9CFD4" stroke-width="2.2" stroke-linejoin="round" '
            f'stroke-linecap="round">{d}</svg>')


MOTOR = _icono('<path d="M8 18h6l3-4h12l3 4h6v14h-6l-3 4H17l-3-4H8z"/><path d="M4 22v6M44 22v6"/>')
PLACA = _icono('<path d="M11 13h30v22H7V17z"/><path d="M13 22h14M13 27h10"/><circle cx="35" cy="20" r="1.6"/>')
NUMERO = _icono('<path d="M6 16h36v16H6z"/><path d="M12 28l3-8M19 28l3-8M27 28h6M28 24h5"/>')
TURBO = _icono('<circle cx="22" cy="25" r="10"/><circle cx="22" cy="25" r="3"/><path d="M32 22h10v6H32"/>')
AVISO = _icono('<path d="M24 8 42 38H6z"/><path d="M24 20v8M24 33v.5"/>')
VIDEO = _icono('<path d="M6 14h26v20H6z"/><path d="M32 21l10-6v18l-10-6"/>')
LECTURA = _icono('<path d="M10 32a14 14 0 1 1 28 0"/><path d="M24 32l7-9"/>')
CORTE = _icono('<path d="M6 12h36v24H6z"/><path d="M6 24h36" stroke-dasharray="3 4"/>')


def _cuadro(num, icono, texto, alto=34):
    return f'<div class="marco" style="height:{alto}mm"><span class="n">{num}</span><div>{icono}{texto}</div></div>'


def fotos():
    tomas = [
        (MOTOR, 'El motor entero, por un lado', 'De tres cuartos, que se vea completo.'),
        (MOTOR, 'El motor entero, por el otro', 'El mismo encuadre, desde el lado contrario.'),
        (PLACA, 'La placa de fábrica', 'De frente y de cerca: el serial se tiene que leer.'),
        (NUMERO, 'El número del bloque', 'El grabado en el bloque, con luz de lado.'),
        (TURBO, 'La parte de arriba', 'El turbo y lo que lleva encima.'),
        (AVISO, 'Lo que le falta o lo que tiene', 'Lo malo, tan claro como lo bueno: de cerca.'),
        (PLACA, 'Con su placa puesta', 'En los nuestros, la placa de Motorigen con su QR.'),
    ]
    celdas = ''.join(f'<div>{_cuadro(i, ic, t, 30)}<p class="pie-foto"><b>{t}.</b> {d}</p></div>'
                     for i, (ic, t, d) in enumerate(tomas, 1))
    cuerpo = (f'<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:5mm 5mm">{celdas}'
              f'<div class="recuadro"><h4>Cómo se toman.</h4>' + reglas(
                  'Sobre un fondo claro y parejo, con el piso limpio.',
                  'De día o con dos luces, sin sombras duras.',
                  'Con el celular acostado y sin filtros.') + '</div></div>'
              f'<div class="recuadro grafito" style="margin-top:6mm"><p class="texto" style="color:#fff;'
              f'font-size:14px"><b>Siempre el motor de verdad.</b> Las mismas fotos, en el mismo orden, en '
              f'Medellín, en Florida y en la bodega de cada aliado: así cada motor se compara con otro de un '
              f'vistazo. La esquina cortada la pone la página: la foto se toma entera.</p></div>')
    return ('Las fotos de cada motor.', PARTE, cuerpo, '')


def video():
    pasos = [
        (PLACA, 'El serial en el cuadro', 'Lo primero: la placa de fábrica, que se lea.'),
        (MOTOR, 'El motor entero', 'Una vuelta despacio, sin cortar.'),
        (VIDEO, 'El arranque, con su sonido', 'Desde que se da arranque hasta que se estabiliza.'),
        (LECTURA, 'Las lecturas', 'Lo que marcan los relojes, con la fecha de la prueba.'),
        (CORTE, 'Una sola toma', 'Sin cortes ni música: así se le puede creer.'),
    ]
    celdas = ''.join(f'<div>{_cuadro(i, ic, t, 36)}<p class="pie-foto">{d}</p></div>'
                     for i, (ic, t, d) in enumerate(pasos, 1))
    cuerpo = (f'<p class="lead" style="margin-bottom:6mm">La prueba se graba en un solo video, con el serial en el '
              f'cuadro: de ella sale la luz de cada motor. Se graba igual en Medellín, en Florida y en la bodega de '
              f'cada aliado, que lo sube desde su panel y Motorigen lo revisa antes de publicarlo.</p>'
              f'<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:5mm">{celdas}</div>'
              f'<div class="col2" style="margin-top:7mm">' + reglas(
                  '<b>Con el celular acostado</b>, firme, y con el motor bien iluminado.',
                  '<b>Se dice en voz alta</b> el serial y la fecha al empezar.') + reglas(
                  '<b>Si no prende, también se graba</b>: se ve que gira, o que no gira. La luz lo dice.',
                  'El mismo video va en la hoja de vida y se manda por WhatsApp.') + '</div>')
    return ('El video de la prueba.', PARTE, cuerpo, '')


def voz():
    ejemplos = ['Le falta el turbo. Por eso tiene luz amarilla y cuesta menos.',
                'Lo vimos encender: aquí está el video, con el serial en el cuadro.',
                'Llega a más tardar el 20 de enero.',
                'Si se arrepiente antes de que salga, le devolvemos todo, también el envío.',
                'No lo tenemos, pero se lo conseguimos: en 48 horas hábiles le decimos.']
    frases = ''.join(f'<p style="font:600 17px/1.3 \'Barlow\';padding:8px 0;border-top:1px solid var(--linea)">'
                     f'«{e}»</p>' for e in ejemplos)
    cuerpo = (f'<div class="col2" style="grid-template-columns:1fr 1.1fr;align-items:start">'
              f'<div><p style="font:700 40px/1.05 \'Barlow Semi Condensed\';margin:0 0 6mm">De usted, corta, '
              f'concreta y sincera.</p>' + reglas(
                  '<b>De usted</b>: en el gremio es respeto. Lo escogió el dueño el 16 dic.',
                  '<b>Corta</b>: una idea por frase, y la frase con su punto.',
                  '<b>Concreta</b>: el motor, su luz, su precio, su fecha. Con números, no con adjetivos.',
                  '<b>Sincera</b>: lo malo, tan claro como lo bueno, y nada que no se pueda enseñar.') +
              f'<div class="recuadro grafito" style="margin-top:6mm"><span class="etiqueta" style="color:#9AA3AB">'
              f'Lo que da confianza, dicho siempre igual</span><p style="font:700 19px/1.3 \'Barlow Semi '
              f'Condensed\';color:#fff">«La separación es un solo pago; el resto, al recibirlo.»</p>'
              f'<p style="font:700 19px/1.3 \'Barlow Semi Condensed\';color:#fff;margin-top:6px">«Pague solo a las '
              f'cuentas que le muestra la página.»</p></div></div>'
              f'<div><span class="etiqueta">Así suena</span>{frases}</div></div>')
    return ('La voz.', PARTE, cuerpo, '')


def palabras():
    filas = [
        ('Separar', 'Pagar la separación para que el motor quede a su nombre. Siempre «separar».'),
        ('Separado', 'El motor ya tiene dueño: lo dice su etiqueta, en grafito.'),
        ('El resto', 'Lo que falta: se le paga al vendedor al recibir el motor.'),
        ('Pago por revisar', 'Llegó un comprobante de transferencia y el equipo lo confirma.'),
        ('Prende, con garantía', 'La luz verde. «Prende, con aviso», la amarilla.'),
        ('Así como está', 'La luz roja: sin garantía, y debajo, por qué.'),
        ('Por probar', 'La luz apagada: acaba de llegar.'),
        ('De Motorigen', 'Un motor nuestro. «Aliado certificado», uno de un aliado.'),
        ('Encárguelo', 'Se lo conseguimos en EE. UU., si no lo tenemos.'),
        ('En camino', 'Viene de su origen, con su fecha: «a más tardar el …».'),
        ('Mecánicos y talleres', 'Su precio, el 5 % menos, debajo del de todos.'),
    ]
    tabla = '<table class="glosario">' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in filas) + '</table>'
    cuerpo = (f'<div class="col2" style="grid-template-columns:1.2fr 1fr;align-items:start">'
              f'<div><span class="etiqueta">Decimos, y quiere decir</span>{tabla}</div>'
              f'<div><div class="recuadro"><h4>Las marcas ajenas.</h4><p class="texto">Cummins, Isuzu, Caterpillar '
              f'o Detroit Diesel se nombran solo para decir qué motor es o a qué camión le sirve: «motor Cummins '
              f'ISX15», «para NKR». Nunca en nuestro nombre ni como si fuéramos su distribuidor.</p></div>'
              f'<div class="recuadro" style="margin-top:4mm"><h4>Los números.</h4>' + reglas(
                  'Los precios, en pesos y con sus puntos: <span class="dato">$ XX.XXX.XXX</span>.',
                  'Las fechas, con el mes en letras: «20 de enero»; en una ficha, '
                  '<span class="dato">20 ene 2027</span>.',
                  'El serial, completo y en la letra de los datos: <span class="dato">00000000</span>.') +
              f'</div><div class="recuadro" style="margin-top:4mm"><h4>El nombre.</h4><p class="texto">Motorigen, '
              f'con mayúscula inicial en el texto; en mayúsculas, solo en el logo. Con su frase: «Original desde su '
              f'origen.»</p></div></div></div>')
    return ('Las palabras de la casa.', PARTE, cuerpo, '')


# ---------------------------------------------------------------- las plantillas, a su tamaño real
T_VERDE = [('arranque', 'verde', 'Prende'), ('garantia', 'verde', '3 meses'), ('completo', 'verde', 'Completo'),
           ('papeles', 'verde', 'Al día')]


def _foto(alto, luz=None, detalle=None, texto='Foto real del motor', extra=''):
    lz = luz_foto(luz, detalle) if luz else ''
    return (f'<div class="foto" style="height:{alto}px;border-radius:18px;clip-path:polygon(40px 0,100% 0,100% 100%,'
            f'0 100%,0 40px)">{lz}{extra}<span class="texto-foto">{texto}</span></div>')


def pl_tarjeta():
    return (f'<div class="pl" data-plantilla="tarjeta-de-un-motor" style="width:1080px;height:1350px;'
            f'background:var(--aluminio)"><div class="pl-banda">{logo("compacta", C["aluminio"], ancho=330)}'
            f'<span>MOTORES DIÉSEL IMPORTADOS</span></div><div style="padding:40px 48px 0">'
            f'{_foto(560, "verde")}<h1 class="pl-titulo" style="margin-top:34px">Cummins ISX15 · 2016</h1>'
            f'<p class="pl-sub">Serial 00000000 · Origen: EE. UU. · De Motorigen · Medellín</p>'
            f'<div style="margin-top:26px">{tablero(T_VERDE, grande=True)}</div>'
            f'<div class="pl-precio" style="margin-top:22px"><span>Con garantía</span><b>$ XX.XXX.XXX</b>'
            f'<small>Mecánicos y talleres: $ XX.XXX.XXX</small></div>'
            f'<p class="pl-pie" style="margin-top:14px">Véalo encender y sepárelo: la separación es un solo pago; '
            f'el resto, al recibirlo.</p></div></div>')


def pl_separado():
    etiqueta = ('<div style="position:absolute;left:48px;right:48px;bottom:48px;background:#fff;border-radius:18px;'
                'padding:34px 40px;clip-path:polygon(30px 0,100% 0,100% 100%,0 100%,0 30px)">'
                '<span class="chip lleno" style="height:58px;font-size:32px;padding:0 22px;clip-path:polygon(12px 0,'
                '100% 0,100% 100%,0 100%,0 12px)">Separado</span>'
                '<p class="pl-titulo" style="margin-top:22px">Para [Nombre del cliente]</p>'
                '<p class="pl-sub" style="font-size:34px">[Ciudad] · [fecha]</p>'
                '<p class="pl-sub">Cummins ISX15 · Serial 00000000</p></div>')
    return (f'<div class="pl" data-plantilla="foto-separado" style="width:1080px;height:1350px;'
            f'background:var(--grafito)"><div class="pl-banda">{logo("compacta", C["aluminio"], ancho=330)}'
            f'<span>MOTORES DIÉSEL IMPORTADOS</span></div><div style="position:relative;padding:40px 48px 0;'
            f'height:1180px">{_foto(1100)}{etiqueta}</div></div>')


def pl_recibo():
    filas = [('Precio escogido: prendido', '$ XX.XXX.XXX'), ('Separación, el 15 %', '$ X.XXX.XXX'),
             ('Envío a [ciudad], asegurado', '$ XXX.XXX'), ('Pagó hoy, por [PSE]', '$ X.XXX.XXX'),
             ('Falta: se le paga al vendedor al recibirlo', '$ XX.XXX.XXX')]
    tabla = ('<table class="recibo" style="width:100%;border-collapse:collapse;margin-top:26px">'
             + ''.join(f'<tr{" class=total" if i in (3, 4) else ""}><td>{a}</td><td>{b}</td></tr>'
                       for i, (a, b) in enumerate(filas)) + '</table>')
    datos = [('Cliente', '[Nombre del cliente] · [Ciudad]'), ('Motor', 'Cummins ISX15 · Serial 00000000'),
             ('Lo vende', 'De Motorigen · lo factura [la importadora], NIT 000.000.000-0'),
             ('Llega a más tardar', '[20 de enero de 2027]')]
    dl = ''.join(f'<p style="font:500 27px/1.35 \'Barlow\';color:var(--texto2);margin-top:12px">{a}<br>'
                 f'<b style="font:700 33px \'Barlow Semi Condensed\';color:var(--grafito)">{b}</b></p>' for a, b in datos)
    return (f'<div class="pl" data-plantilla="recibo-de-la-separacion" style="width:1080px;height:1350px;'
            f'padding:56px 60px">{logo("horizontal", ancho=520)}'
            f'<div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:46px">'
            f'<h1 class="pl-titulo">Recibo de la separación.</h1><span class="dato" style="font:600 30px \'Barlow '
            f'Semi Condensed\';color:var(--texto2)">N.º 0000 · [fecha]</span></div>{dl}{tabla}'
            f'<div style="margin-top:30px;background:var(--aluminio);border-radius:14px;padding:26px 30px;'
            f'clip-path:polygon(24px 0,100% 0,100% 100%,0 100%,0 24px)">'
            f'<p style="font:700 31px/1.3 \'Barlow Semi Condensed\'">La separación es un solo pago; el resto, al '
            f'recibirlo. Pague solo a las cuentas que le muestra la página.</p>'
            f'<p style="font:500 26px/1.4 \'Barlow\';color:#30353a;margin-top:10px">Si se arrepiente antes de que '
            f'salga, se le devuelve todo, también el envío. Quejas y reclamos: en la página, con su número de '
            f'radicado.</p></div></div>')


def pl_marketplace():
    banda = ('<div style="position:absolute;left:0;right:0;bottom:0;display:flex;align-items:flex-end;'
             'justify-content:space-between;padding:120px 48px 40px;background:linear-gradient(transparent,'
             'rgba(10,12,14,.88))"><div><p style="font:700 64px/1.05 \'Barlow Semi Condensed\';color:#fff">Cummins '
             'ISX15</p><p style="font:600 34px \'Barlow\';color:#C9CFD4;margin-top:8px">Medellín · De Motorigen</p>'
             f'</div>{logo("simbolo", C["aluminio"], ancho=96)}</div>')
    return (f'<div class="pl" data-plantilla="publicacion-marketplace" style="width:1080px;height:1080px">'
            f'<div class="foto" style="position:absolute;inset:0;border-radius:0;clip-path:none">{luz_foto("verde")}<span class="texto-foto">Foto real del motor</span>'
            f'{banda}</div></div>')


def pl_perfil():
    return (f'<div class="pl" data-plantilla="foto-de-perfil" style="width:1080px;height:1080px;display:flex;'
            f'align-items:center;justify-content:center;background:var(--grafito)">'
            f'{logo("simbolo", C["aluminio"], ancho=560)}</div>')


def pl_certificado():
    campos = [('Motor', 'Cummins ISX15 · Serial 00000000'), ('Lo compró', '[Nombre del cliente] · [Ciudad]'),
              ('Lo vende y responde', 'De Motorigen [o el aliado certificado], con Motorigen de mediador'),
              ('Desde', '[la fecha en que lo recibió y pagó el resto]'), ('Por', '[1, 2 o 3] meses')]
    filas = ''.join(f'<p style="font:500 15px/1.35 \'Barlow\';color:var(--texto2);padding:9px 0;border-top:1px '
                    f'solid var(--linea)">{a}<br><b style="font:700 19px \'Barlow Semi Condensed\';'
                    f'color:var(--grafito)">{b}</b></p>' for a, b in campos)
    return (f'<div class="pl" data-plantilla="certificado-de-garantia" style="width:794px;height:1123px;'
            f'padding:60px 64px">{logo("horizontal", ancho=330)}'
            f'<h1 class="pl-titulo" style="font-size:44px;margin-top:44px">Certificado de garantía.</h1>'
            f'<p style="font:500 16px/1.45 \'Barlow\';color:#30353a;margin:12px 0 18px">Este motor se vio encender en '
            f'el video de su prueba, con el serial en el cuadro, y tiene garantía por escrito.</p>{filas}'
            f'<div style="margin-top:22px;background:var(--aluminio);border-radius:10px;padding:16px 20px;'
            f'clip-path:polygon(14px 0,100% 0,100% 100%,0 100%,0 14px)"><b style="font:700 18px \'Barlow Semi '
            f'Condensed\'">Lo que cubre</b><p style="font:500 15px/1.45 \'Barlow\';color:#30353a;margin-top:4px">'
            f'[Lo que cubre esta garantía, por escrito, como se acordó en la venta.]</p>'
            f'<b style="font:700 18px \'Barlow Semi Condensed\';display:block;margin-top:12px">Cómo se reclama</b>'
            f'<p style="font:500 15px/1.45 \'Barlow\';color:#30353a;margin-top:4px">En «Mis garantías», en la página, '
            f'o por WhatsApp, con el serial del motor.</p></div>'
            f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:70px">'
            f'<p style="border-top:1.5px solid var(--grafito);padding-top:6px;font:600 14px \'Barlow\'">Quien lo '
            f'vende</p><p style="border-top:1.5px solid var(--grafito);padding-top:6px;font:600 14px \'Barlow\'">'
            f'Quien lo compró</p></div></div>')


PLANTILLAS = [pl_tarjeta, pl_separado, pl_recibo, pl_marketplace, pl_perfil, pl_certificado]


def plantillas_reales():
    return ''.join(f() for f in PLANTILLAS)


def _chica(html, ancho_real, alto_real, ancho):
    z = ancho / ancho_real
    return (f'<div class="envoltura" style="width:{n(ancho)}px;height:{n(alto_real * z)}px">'
            f'<div class="zoom" style="transform:scale({z:.4f})">{html}</div></div>')


# ---------------------------------------------------------------- los textos de WhatsApp
TEXTOS = [
    ('La primera respuesta', 'Cuando alguien pregunta por un motor.',
     'Buenos días, le habla [nombre], de Motorigen. ¿Qué motor busca? Si me manda la foto de la placa o el '
     'serial, le digo si lo tenemos, cómo está y cuánto cuesta.'),
    ('Un motor, con su tarjeta', 'Con la tarjeta del motor y el video de su prueba.',
     'Le comparto el [Cummins ISX15] que tenemos en [Medellín]. Luz verde: prende, con garantía de [3 meses]. '
     'Precio: $ [XX.XXX.XXX]; para mecánicos y talleres, $ [XX.XXX.XXX]. Aquí está el video de la prueba, con el '
     'serial en el cuadro: [enlace]. ¿Se lo separo?'),
    ('Pago por revisar', 'Cuando manda el comprobante de una transferencia.',
     'Recibimos su comprobante, [nombre]. Su motor queda «Pago por revisar» mientras confirmamos el pago, en '
     'horario de atención: de lunes a viernes de 8 a 6 y el sábado de 8 a 2. Apenas se confirme, le llega el '
     'recibo.'),
    ('Separado', 'Con la foto «Separado» y el recibo. La videollamada va en los que prenden.',
     'Listo, [nombre]: su [Cummins ISX15] quedó separado a su nombre. Le mando la foto y el recibo. Pagó '
     '$ [X.XXX.XXX], con el envío; el resto, $ [XX.XXX.XXX], lo paga al recibirlo. Antes de que salga, lo verá '
     'encender por videollamada.'),
    ('Cada estación del viaje', 'Comprado, embarcado, en aduana, en bodega, en camino a su ciudad.',
     'Su [Cummins ISX15] ya está [en aduana, en Buenaventura]. Sigue a tiempo: llega a más tardar el '
     '[20 de enero]. Lo sigue en «Mis motores»: [enlace].'),
    ('La llegada', 'Cuando el camión llega a su taller.',
     'Su motor llegó a [ciudad]. Antes de bajarlo, compare el serial de la placa con el de su hoja de vida: '
     '[00000000]. Si coincide, pague el resto —$ [XX.XXX.XXX]— a [quien lo vende] y confírmelo en la página: el '
     'conductor espera esa confirmación para bajarlo.'),
    ('El seguimiento del día siguiente', 'A quien preguntó y no separó.',
     'Buenos días, [nombre]. Ayer me preguntó por el [Cummins ISX15]. Sigue disponible, con luz [verde]. '
     '¿Se lo separo?'),
    ('El seguimiento de la semana', 'El segundo y el último.',
     '[Nombre], ¿sigue buscando el [Cummins ISX15]? Esto es lo que hay hoy: [enlace]. Si ya lo consiguió o no '
     'le interesa, me dice y no le volvemos a escribir.'),
    ('La respuesta de un encargo', 'En las 48 horas hábiles.',
     '[Nombre], le conseguimos [2] opciones para su encargo del [Cummins ISX15], cada una con lo que sabemos y '
     'su precio puesto en [ciudad]: [enlace]. Escoja la que prefiera y se separa con el 30 %. Antes de pagar: si '
     'se arrepiente después de que lo compremos, ese 30 % no se devuelve, porque cubre la compra y el viaje.'),
    ('Si el encargo no se consigue', 'También en las 48 horas hábiles.',
     '[Nombre], por ahora no conseguimos el [Cummins ISX15] que encargó. ¿Le avisamos si aparece?'),
]


def _mensaje(texto):
    return re.sub(r'\[([^\]]+)\]', lambda m: hueco(m.group(1)), texto)


def _textos(idx):
    return ''.join(f'<div><p class="quien">{TEXTOS[i][0]} · {TEXTOS[i][1]}</p><div class="mensaje">'
                   f'{_mensaje(TEXTOS[i][2])}</div></div>' for i in idx)


def textos_whatsapp():
    s = ['# Los textos de WhatsApp de Motorigen.', '',
         'Del manual de marca (marca/manual/), para copiarlos tal cual. Lo que va entre',
         'corchetes se cambia por el dato de ese cliente y ese motor. De usted, siempre.', '']
    for titulo, cuando, texto in TEXTOS:
        s += [f'## {titulo}.', '', f'{cuando}', '', texto, '']
    return '\n'.join(s)


def whatsapp_1():
    cuerpo = (f'<div class="col3" style="grid-template-columns:auto 1fr;gap:8mm;align-items:start">'
              f'<div>{_chica(pl_tarjeta(), 1080, 1350, 250)}<p class="pie-foto"><b>La tarjeta de un motor.</b> '
              f'1080 por 1350 px: se manda con su video.</p></div>'
              f'<div><div class="chat">{_textos([0, 1, 2])}</div>'
              f'<p class="nota" style="margin-top:4mm">Lo marcado se cambia por el dato de ese cliente y ese motor. '
              f'Todos los textos, para copiarlos, en <span class="dato">marca/manual/plantillas/whatsapp.md</span>.'
              f'</p></div></div>')
    return ('WhatsApp: la consulta.', PARTE, cuerpo, '')


def whatsapp_2():
    cuerpo = (f'<div style="display:grid;grid-template-columns:200px 200px minmax(0,1fr);gap:7mm;'
              f'align-items:start"><div>{_chica(pl_separado(), 1080, 1350, 200)}<p class="pie-foto"><b>La foto «Separado».</b> '
              f'Con su nombre y su ciudad.</p></div>'
              f'<div>{_chica(pl_recibo(), 1080, 1350, 200)}<p class="pie-foto"><b>El recibo de la separación.</b> '
              f'Lo hace el CRM. Es también el aviso de recibo que la ley pide a más tardar al día siguiente.'
              f'</p></div>'
              f'<div class="chat">{_textos([3, 4, 5])}</div></div>')
    return ('WhatsApp: separado y en camino.', PARTE, cuerpo, '')


def whatsapp_3():
    cuerpo = (f'<div class="col2" style="align-items:start"><div class="chat">{_textos([6, 7])}</div>'
              f'<div class="chat">{_textos([8, 9])}</div></div>'
              f'<div style="margin-top:6mm">' + reglas(
                  '<b>Los seguimientos son dos</b>: al día siguiente y a la semana, con lo que preguntó y lo que hay. '
                  'Si dice que no, ahí terminan.',
                  'Se escribe en el horario de atención: de lunes a viernes de 8 a 6, y el sábado de 8 a 2.') +
              '</div>')
    return ('WhatsApp: los seguimientos y el encargo.', PARTE, cuerpo, '')


def marketplace():
    titulo = 'Motor Cummins ISX15 · Prende, con garantía · Medellín'
    descripcion = ('Luz verde: prende, con garantía de [3 meses].\n'
                   'Arranque: Prende · Garantía: [3 meses] · Completo · Papeles: Al día.\n'
                   'Origen: EE. UU. Serial [00000000].\n'
                   'Precio: $ [XX.XXX.XXX]. Mecánicos y talleres: $ [XX.XXX.XXX].\n'
                   'Pídanos por WhatsApp el video de su prueba. La separación es un solo pago; el resto, al '
                   'recibirlo.\n'
                   'Motorigen · Motores diésel importados · Original desde su origen.')
    cuerpo = (f'<div style="display:grid;grid-template-columns:230px 120px minmax(0,1fr);gap:7mm;'
              f'align-items:start"><div>{_chica(pl_marketplace(), 1080, 1080, 230)}<p class="pie-foto"><b>La foto de la publicación.</b> '
              f'1080 por 1080 px, con su luz.</p></div>'
              f'<div>{_chica(pl_perfil(), 1080, 1080, 120)}<p class="pie-foto"><b>La foto de perfil.</b><br>El '
              f'símbolo.</p></div>'
              f'<div><span class="etiqueta">El título, siempre en el mismo orden</span>'
              f'<p style="font:700 19px/1.25 \'Barlow Semi Condensed\'">{titulo}</p>'
              f'<p class="nota" style="margin:3px 0 4mm">El motor, su luz en palabras y la ciudad.</p>'
              f'<span class="etiqueta">La descripción</span><div class="mensaje">{_mensaje(descripcion)}</div>'
              f'</div></div><div style="margin-top:5mm">' + reglas(
                  'La foto, del motor de verdad; la luz, la que tiene hoy. Si cambia, se cambia la publicación.',
                  'Por aquí y por el voz a voz llegan hoy los clientes: cada publicación dice lo mismo que la '
                  'página.') + '</div>')
    return ('Facebook y Marketplace.', PARTE, cuerpo, '')


def papeles():
    cuerpo = (f'<div style="display:grid;grid-template-columns:auto 1fr;gap:9mm;align-items:start">'
              f'<div>{_chica(pl_certificado(), 794, 1123, 300)}<p class="pie-foto"><b>El certificado de garantía.</b>'
              f' Tamaño carta o A4.</p></div>'
              f'<div><p class="lead">La garantía va por escrito, solo en los motores que se vieron encender, de 1 a 3 '
              f'meses, como dice su luz. La da quien lo vende —Motorigen o el aliado— y Motorigen media.</p>'
              f'<div style="margin-top:6mm">' + reglas(
                  '<b>Lleva</b>: el motor y su serial, quién lo compró, quién lo vende y responde, desde cuándo y '
                  'por cuántos meses, lo que cubre y cómo se reclama.',
                  'Arranca cuando el cliente lo recibe y paga el resto, y los dos lo confirman en la página.',
                  'La factura la hace la importadora con su programa, y el CRM la guarda.') +
              f'</div><p class="nota" style="margin-top:5mm">Lo que cubre se escribe en cada venta. El texto del '
              f'certificado lo revisa el abogado antes de usarse (docs/estrategia.md §9).</p></div></div>')
    return ('Los papeles.', PARTE, cuerpo, '')


def _camisa():
    cuerpo = ('M70 20 L110 8 Q130 26 150 8 L190 20 L232 62 L206 92 L190 80 L190 250 L70 250 L70 80 L54 92 '
              'L28 62 Z')
    pl_s, o_s = simbolo(0, 0, 1000)
    return (f'<svg viewBox="0 0 260 260" style="width:100%;max-width:230px"><path d="{cuerpo}" fill="#20262d"/>'
            f'<g transform="translate(140 50)">{logo("horizontal", C["aluminio"], ancho=40)}</g>'
            f'<g transform="translate(206 56) rotate(45) scale(.016)"><path fill="#EEF1F3" fill-rule="evenodd" '
            f'd="{pl_s}{o_s}"/></g></svg>')


def _caja():
    return (f'<svg viewBox="0 0 300 200" style="width:100%;max-width:270px"><rect x="10" y="20" width="280" height="170" fill="#c79a63"/>'
            + ''.join(f'<line x1="10" y1="{y}" x2="290" y2="{y}" stroke="#a97f4d" stroke-width="2"/>'
                      for y in (62, 104, 146)) +
            f'<g transform="translate(96 38)">{logo("vertical", "#15181C", ancho=110)}</g>'
            f'<text x="150" y="178" text-anchor="middle" font-family="Barlow Semi Condensed" font-weight="700" '
            f'font-size="11" letter-spacing="1.5" fill="#15181C">ORIGEN: EE. UU. · SERIAL 00000000</text></svg>')


def _camion():
    return (f'<svg viewBox="0 0 420 200" style="width:100%;max-width:380px"><rect x="10" y="30" width="270" height="130" fill="#EEF1F3" '
            f'stroke="#C3C9CE" stroke-width="2"/><path d="M280 72 H350 L392 112 V160 H280 Z" fill="#15181C"/>'
            f'<path d="M300 84 H342 L370 112 H300 Z" fill="#7d8790"/>'
            + ''.join(f'<circle cx="{x}" cy="164" r="20" fill="#2b3035"/><circle cx="{x}" cy="164" r="8" '
                      f'fill="#9aa2a8"/>' for x in (64, 220, 340)) +
            f'<g transform="translate(32 60)">{logo("horizontal", "#15181C", ancho=226)}</g>'
            f'<text x="32" y="128" font-family="Barlow" font-weight="600" font-size="15" fill="#5A6169">'
            f'Original desde su origen.</text>'
            f'<g transform="translate(316 122)">{logo("simbolo", "#EEF1F3", ancho=26)}</g></svg>')


def calle():
    piezas = [(_camisa(), 'La camisa', 'El logo bordado en el pecho, en aluminio sobre grafito; el símbolo solo, en '
                                       'la manga.'),
              (_caja(), 'La caja de madera', 'El logo vertical pintado con plantilla, con el origen y el serial del '
                                             'motor que lleva.'),
              (_camion(), 'El camión, si se rotula', 'El logo horizontal y la frase a los lados; el símbolo, en la '
                                                     'puerta.')]
    celdas = ''.join(f'<div><div class="recuadro" style="height:66mm;display:flex;align-items:center;'
                     f'justify-content:center">{s}</div><p class="pie-cuadro"><b>{t}</b>{d}</p></div>'
                     for s, t, d in piezas)
    cuerpo = (f'<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr) minmax(0,1.35fr);gap:6mm">{celdas}</div>'
              f'<div style="margin-top:6mm">' + reglas(
                  'Lo que se pinta, se borda o se graba va en un solo color, con el aire del logo alrededor.',
                  'El color de cada material se escoge con su muestra, contra el CMYK de la página del color.') +
              '</div>')
    return ('En la calle.', PARTE, cuerpo, '')


def contraportada():
    cuerpo = (f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;'
              f'justify-content:center;text-align:center">{logo("vertical", C["aluminio"], ancho=230)}'
              f'<p style="font:500 20px \'Barlow\';color:#C9CFD4;margin-top:12mm">{FUENTE["frase"]}</p>'
              f'<p class="nota" style="color:#9AA3AB;margin-top:10mm;max-width:520px">Manual de marca · {VERSION}. '
              f'Los archivos del logo, las letras y los programas que dibujan este manual están en la carpeta '
              f'marca/ del repositorio.</p></div>')
    return ('', '', cuerpo, 'oscura sin-pie')


PAGINAS = [fotos, video, voz, palabras, whatsapp_1, whatsapp_2, whatsapp_3, marketplace, papeles, calle]
