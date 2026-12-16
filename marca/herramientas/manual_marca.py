# La primera parte del manual de marca de Motorigen: la marca, para quien
# diseña o imprime (docs/manual.md §2). Cada función es una página y devuelve
# (título, parte, cuerpo, clase); manual.py las numera y las junta.
from manual_piezas import (FUENTE, C, LUZ, VERSION, rgb, cmyk, contraste, logo, minimos,
                           reglas, lampara, semaforo, tablero, luz_foto, qr, CAP, n, con_linea)
from logo_svg import nombre, descriptor, o_del_origen, placa, simbolo

PARTE = 'La marca'


def portada():
    cuerpo = (f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center">'
              f'{logo("horizontal", C["aluminio"], ancho=560)}'
              f'<h1 style="font:700 56px/1 \'Barlow Semi Condensed\';margin:22mm 0 0;color:#fff">Manual de marca.</h1>'
              f'<p style="font:500 22px \'Barlow\';color:#C9CFD4;margin-top:10px">{FUENTE["frase"]}</p>'
              f'<p class="nota" style="color:#9AA3AB;margin-top:16mm">{VERSION}. '
              f'Uso interno hasta que el abogado de marcas confirme el nombre.</p></div>')
    return ('', '', cuerpo, 'oscura sin-pie')


def como_se_usa(indice_html):
    cuerpo = (f'<div class="col2" style="grid-template-columns:1fr 1.15fr">'
              f'<div><p class="lead">Para que la marca se vea igual la haga quien la haga. Tiene dos partes:</p>'
              f'<div class="recuadro" style="margin-top:7mm"><h3>La marca.</h3><p class="texto">Para quien diseña o '
              f'imprime: el logo, el color, la letra, la esquina cortada, la luz de cada motor, la placa y el sello '
              f'del aliado.</p></div>'
              f'<div class="recuadro" style="margin-top:4mm"><h3>El día a día.</h3><p class="texto">Para el equipo '
              f'—en Medellín y en Florida— y para los aliados: cómo se fotografía y se graba cada motor, cómo se '
              f'escribe y las plantillas listas para usar.</p></div>'
              f'<p class="texto" style="margin-top:6mm">Cada regla dice cómo se hace, con su ejemplo al lado. Los '
              f'datos de los ejemplos son de muestra: el serial 00000000, los precios en X, los nombres entre '
              f'corchetes.</p>'
              f'<p class="nota" style="margin-top:4mm">Los colores, las letras y las medidas salen de un solo '
              f'archivo, <span class="dato">marca/tokens/motorigen.json</span>, del que leen también la página, '
              f'el CRM y la app.</p></div>'
              f'<div><span class="etiqueta">Lo que tiene</span>{indice_html}</div></div>')
    return ('Cómo se usa este manual.', '', cuerpo, '')


def quienes_somos():
    lineas = [
        ('Lo que vendemos', 'Motores diésel de camión y de generador, usados y remanufacturados, traídos '
                            'desde su origen, con sus cajas, diferenciales y partes.'),
        ('Para quién', 'Los talleres y los mecánicos, que son el foco; y también el dueño del camión o de '
                       'la planta.'),
        ('La promesa', 'Que el mecánico piense «con ellos no quedo mal».'),
        ('Lo que siempre decimos', 'El origen de cada motor; que tenemos motores propios y aliados '
                                   'certificados; y lo bueno y lo malo de cada uno, con la misma luz.'),
        ('Cómo lo probamos', 'Nada se dice sin enseñarlo: el video de la prueba con el serial en el '
                             'cuadro, la hoja de vida y la placa con su QR.'),
    ]
    filas = ''.join(f'<div style="display:grid;grid-template-columns:52mm 1fr;gap:6mm;padding:9px 0;'
                    f'border-top:1px solid var(--linea)"><h4 style="margin:0">{t}</h4>'
                    f'<p class="texto" style="font-size:14px">{d}</p></div>' for t, d in lineas)
    frases = ''.join(f'<p style="font:700 21px/1.2 \'Barlow Semi Condensed\';margin:0 0 10px">{f}</p>'
                     for f in ('Lo traemos desde su origen.', 'Motores propios, probados en nuestra bodega.',
                               'Aliados certificados por Motorigen, con nuestras mismas reglas.',
                               'Sepárelo y pague el resto al recibirlo.'))
    cuerpo = (f'<p style="font:700 46px/1.05 \'Barlow Semi Condensed\';margin:0 0 8mm">{FUENTE["frase"]}</p>'
              f'<div class="col2" style="grid-template-columns:1.5fr 1fr;align-items:start">'
              f'<div>{filas}</div>'
              f'<div class="recuadro grafito"><span class="etiqueta" style="color:#9AA3AB">Lo que dice la '
              f'página</span>{frases}<p class="nota" style="color:#9AA3AB">Los titulares de la estrategia '
              f'(docs/estrategia.md §3).</p></div></div>')
    return ('Quiénes somos.', PARTE, cuerpo, '')


def _pieza(num, titulo, dibujo, texto):
    return (f'<div><div class="cuadro-logo" style="height:34mm;background:var(--aluminio)">{dibujo}</div>'
            f'<p class="pie-cuadro"><b>{num} · {titulo}</b>{texto}</p></div>')


def logo_piezas():
    d_nom, w_nom = nombre(0, 700, 1.0)
    d_desc, w_desc = descriptor(x=0, base=700, ancho=w_nom)
    d_o, _ = o_del_origen(0, 700, 1.0)
    pl = placa(0, 0, 1000, 1000, 240, 70)
    pl_s, o_s = simbolo(0, 0, 1000)
    g = C['grafito']
    piezas = [
        ('1', 'El nombre', f'<svg viewBox="-40 -40 {n(w_nom + 80)} 780" width="190"><path fill="{g}" '
                           f'fill-rule="evenodd" d="{d_nom}"/></svg>',
         'MOTORIGEN, en mayúsculas, con Barlow: como se marcan las placas.'),
        ('2', 'El descriptor', f'<svg viewBox="-40 470 {n(w_nom + 80)} 270" width="190"><path fill="{g}" '
                               f'd="{d_desc}"/></svg>',
         'MOTORES DIÉSEL IMPORTADOS, siempre al lado del nombre: dice que somos de motores, no de motos.'),
        ('3', 'La O del origen', f'<svg viewBox="-40 -40 627 780" width="62"><path fill="{g}" '
                                 f'fill-rule="evenodd" d="{d_o}"/></svg>',
         'La segunda O, donde empieza «origen», con su esquina cortada a 45 grados.'),
        ('4', 'La placa', f'<svg viewBox="-40 -40 1080 1080" width="78"><path fill="none" stroke="{g}" '
                          f'stroke-width="44" d="{pl}"/></svg>',
         'La lámina de cada motor, con la misma esquina cortada.'),
        ('5', 'El símbolo', f'<svg viewBox="-40 -40 1080 1080" width="78"><path fill="{g}" fill-rule="evenodd" '
                            f'd="{pl_s}{o_s}"/></svg>',
         'La placa con la O del origen calada: el ícono, la foto de perfil, el sello.'),
    ]
    cuerpo = (f'<div class="cuadro-logo" style="height:62mm;background:var(--aluminio);margin-bottom:6mm">'
              f'{logo("horizontal", ancho=520)}</div>'
              f'<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:5mm">'
              + ''.join(_pieza(*p) for p in piezas) +
              f'</div><p class="texto" style="margin-top:6mm;max-width:760px">Una sola señal lo recorre entero: '
              f'<b>la esquina cortada</b>. Va en la O, en la placa, en el símbolo y en todo lo que se diseñe: las '
              f'fotos, las tarjetas, los botones y las camisas. Así se reconoce la marca aunque el nombre no se '
              f'vea (docs/logo.md).</p>')
    return ('El logo: sus piezas.', PARTE, cuerpo, '')


def logo_versiones():
    versiones = [
        ('horizontal', 'La horizontal', 'La de siempre: la página, los papeles, la camisa y el camión.', 250),
        ('vertical', 'La vertical', 'Donde hay más alto que ancho: la caja de madera, el aviso, una portada.', 150),
        ('nombre', 'El nombre', 'Con su descriptor y sin el símbolo, en una franja larga y baja.', 210),
        ('compacta', 'La compacta', 'Sin el descriptor, para los tamaños chicos, donde el texto de al '
                                    'lado ya dice qué hacemos: la barra de la página y de la app.', 200),
        ('simbolo', 'El símbolo', 'El ícono de la app y de la página, la foto de perfil y el sello grabado en '
                                  'metal.', 92),
    ]
    celdas = ''.join(
        f'<div><div class="cuadro-logo" style="height:52mm;background:var(--aluminio)">'
        f'{logo(t, ancho=a)}</div><p class="pie-cuadro"><b>{nom}</b>{uso}</p></div>'
        for t, nom, uso, a in versiones[:3])
    celdas2 = ''.join(
        f'<div><div class="cuadro-logo" style="height:40mm;background:var(--aluminio)">'
        f'{logo(t, ancho=a)}</div><p class="pie-cuadro"><b>{nom}</b>{uso}</p></div>'
        for t, nom, uso, a in versiones[3:])
    cuerpo = (f'<div class="col3">{celdas}</div>'
              f'<div class="col3" style="margin-top:6mm;grid-template-columns:1fr 1fr 1fr">{celdas2}'
              f'<div class="recuadro"><h4>Cuál se usa.</h4>'
              + reglas('La horizontal, siempre que quepa.',
                       'La vertical o el nombre, según la forma del espacio.',
                       'La compacta y el símbolo, cuando el logo tiene que ir chico: el descriptor deja de '
                       'leerse antes.') + '</div></div>')
    return ('El logo: sus versiones.', PARTE, cuerpo, '')


def logo_aire():
    m = minimos()
    # El aire alrededor es la altura de las mayúsculas del nombre: 700 de las
    # 1000 unidades de alto del logo horizontal.
    ancho = 380
    alto = ancho * 1000 / 6274
    aire = alto * CAP / 1000
    caja = (f'<div style="position:relative;width:{n(ancho + 2 * aire)}px;height:{n(alto + 2 * aire)}px;'
            f'outline:1.5px dashed var(--petroleo);background:repeating-linear-gradient(45deg,#fff 0 6px,'
            f'var(--petroleo-claro) 6px 7px)"><div style="position:absolute;left:{n(aire)}px;top:{n(aire)}px;'
            f'background:#fff;outline:1px solid var(--linea)">{logo("horizontal", ancho=ancho)}</div>'
            f'<span class="dato" style="position:absolute;left:{n(aire / 2 - 6)}px;top:{n(aire + alto / 2 - 9)}px;'
            f'font:700 14px \'Barlow Semi Condensed\';color:var(--petroleo)">x</span>'
            f'<span class="dato" style="position:absolute;left:{n(aire + ancho / 2 - 4)}px;top:{n(aire / 2 - 9)}px;'
            f'font:700 14px \'Barlow Semi Condensed\';color:var(--petroleo)">x</span></div>')
    filas = ''.join(
        f'<tr><td>{nom}</td><td class="dato">{m[t][0]} px</td><td class="dato">{m[t][1]} mm</td></tr>'
        for t, nom in (('horizontal', 'La horizontal'), ('vertical', 'La vertical'), ('nombre', 'El nombre'),
                       ('compacta', 'La compacta'), ('simbolo', 'El símbolo')))
    tabla = ('<table style="width:100%;border-collapse:collapse;font:500 13px \'Barlow\'">'
             '<tr style="text-align:left;color:var(--texto2);font-size:11px;letter-spacing:.8px;'
             'text-transform:uppercase"><th style="padding:4px 0">Versión</th><th>En pantalla, de ancho</th>'
             f'<th>En papel, de ancho</th></tr>{filas}</table>')
    tabla = tabla.replace('<td>', '<td style="padding:6px 0;border-top:1px solid var(--linea)">').replace(
        '<td class="dato">', '<td class="dato" style="padding:6px 0;border-top:1px solid var(--linea);'
                             'font-size:15px;font-weight:600">')
    lg = FUENTE['logo']
    cuerpo = (f'<div class="col2" style="grid-template-columns:1.15fr 1fr;align-items:start">'
              f'<div>' + con_linea('display:flex;justify-content:center;align-items:center;padding:8mm 0;background:#fff', 14, 8,
                                   caja) +
              f'<p class="texto" style="margin-top:5mm"><b>El aire.</b> Alrededor del logo queda libre, como '
              f'mínimo, la altura de las mayúsculas del nombre —la x del dibujo—, de cada lado. Ahí no entra '
              f'ningún texto, foto ni borde.</p>'
              f'<div style="display:flex;align-items:end;gap:18px;margin-top:6mm">'
              + ''.join(f'<div style="text-align:center">{logo("simbolo", ancho=s)}'
                        f'<p class="nota dato">{s} px</p></div>' for s in (64, 32, 16)) +
              f'<p class="nota" style="max-width:250px">El símbolo se lee hasta los 16 px: la pestaña del '
              f'navegador.</p></div></div>'
              f'<div><h3>El tamaño más pequeño.</h3>{tabla}'
              f'<p class="texto" style="margin-top:5mm">Sale de una regla: las letras del descriptor tienen que '
              f'medir al menos {lg["descriptor_minimo_px"]} px de alto en una pantalla y '
              f'{str(lg["descriptor_minimo_mm"]).replace(".", ",")} mm en papel. Más chico, ya no se lee: se usa '
              f'la compacta, que no lo lleva, o el símbolo.</p></div></div>')
    return ('El logo: el aire y el tamaño.', PARTE, cuerpo, '')


def logo_fondos():
    foto_fondo = 'linear-gradient(135deg,#55606a 0%,#2a3036 55%,#14171a 100%)'
    fondos = [
        (C['grafito'], C['aluminio'], 'Sobre grafito', 'El logo en aluminio o en blanco.'),
        (C['aluminio'], C['grafito'], 'Sobre aluminio', 'El logo en grafito.'),
        ('#fff', C['grafito'], 'Sobre blanco', 'El logo en grafito, con su aire.'),
        (foto_fondo, '#fff', 'Sobre una foto', 'En blanco, en su parte oscura o sobre un degradado.'),
    ]
    def cuadro(f, t):
        if f == '#fff':
            return con_linea('display:flex;align-items:center;justify-content:center;background:#fff', 14, 8,
                             logo('horizontal', t, ancho=230), alto='40mm')
        return (f'<div class="cuadro-logo" style="height:40mm;background:{f}">'
                f'{logo("horizontal", t, ancho=230)}</div>')
    celdas = ''.join(f'<div>{cuadro(f, t)}<p class="pie-cuadro"><b>{nom}</b>{d}</p></div>'
                     for f, t, nom, d in fondos)
    metal = ('linear-gradient(100deg,#c9ced2 0%,#eef1f3 18%,#b9bfc4 34%,#e4e8eb 52%,#aeb5bb 70%,#dde1e4 86%,'
             '#c3c9ce 100%)')
    un_color = [
        (metal, '#5d646b', 'Grabado con láser', 'En la placa de cada motor y en el sello.'),
        ('#20262d', '#EEF1F3', 'Bordado', 'En la camisa: el pecho y, el símbolo solo, la manga.'),
        ('#c79a63', '#15181C', 'Pintado con plantilla', 'En la caja de madera de cada motor.'),
    ]
    celdas2 = ''.join(
        f'<div><div class="cuadro-logo" style="height:34mm;background:{f}">{logo("horizontal", t, ancho=210)}'
        f'</div><p class="pie-cuadro"><b>{nom}</b>{d}</p></div>' for f, t, nom, d in un_color)
    cuerpo = (f'<div class="col4">{celdas}</div>'
              f'<div style="display:grid;grid-template-columns:repeat(3,1fr) 1.1fr;gap:5mm;margin-top:6mm">'
              f'{celdas2}<div class="recuadro"><h4>Así se usa.</h4>'
              + reglas('<b>Sobre lo claro, en grafito; sobre lo oscuro, en blanco o en aluminio.</b>',
                       'Tal cual: con sus proporciones, su color y su descriptor. Se agranda y se achica entero.',
                       'En un solo color cuando se graba, se borda o se pinta.') + '</div></div>')
    return ('El logo: los fondos y un solo color.', PARTE, cuerpo, '')


def color_marca():
    def muestra(clave):
        d = FUENTE['color'][clave]
        h = d['hex']
        r, g, b = rgb(h)
        c, m_, y, k = cmyk(h)
        if clave in ('blanco', 'aluminio'):
            caja = con_linea(f'background:{h}', 12, 7, alto='24mm')
        else:
            caja = (f'<div style="height:24mm;background:{h};border-radius:7px;'
                    f'clip-path:polygon(12px 0,100% 0,100% 100%,0 100%,0 12px)"></div>')
        return (f'<div>{caja}'
                f'<p class="pie-cuadro"><b>{d["nombre"]}</b><span class="dato" style="font-size:12.5px;'
                f'font-weight:600">{h}</span> · <span class="dato">RGB {r} {g} {b}</span><br>'
                f'<span class="dato">CMYK {c} {m_} {y} {k}</span><br>{d["uso"]}</p></div>')
    claves = list(FUENTE['color'])
    cuerpo = (f'<div class="col4">{"".join(muestra(k) for k in claves[:4])}</div>'
              f'<div class="col4" style="margin-top:5mm">{"".join(muestra(k) for k in claves[4:])}</div>'
              f'<p class="nota" style="margin-top:6mm;max-width:900px">Para la pantalla mandan el código (HEX) y '
              f'el RGB. El CMYK es el de partida, sin perfil de color: la imprenta lo ajusta con una prueba impresa, '
              f'y con esa muestra en la mano se escoge el Pantone más cercano para la camisa, el aviso y la '
              f'placa. El grafito, el aluminio y el azul petróleo los aprobó el dueño el 16 dic 2026; los demás '
              f'son los que los acompañaron en las pantallas que aprobó ese día.</p>')
    return ('El color de la marca.', PARTE, cuerpo, '')


def color_luz():
    lamparas = ''.join(
        f'<div style="display:grid;grid-template-columns:40px 1fr;align-items:center;gap:12px;padding:9px 0;'
        f'border-top:1px solid #2B3036">{lampara(k, "xl")}<div><b style="font:700 16px \'Barlow Semi '
        f'Condensed\';color:#fff">{v["dice"]}</b><p class="dato" style="font-size:12.5px;color:#9AA3AB">'
        f'{v["hex"]} · RGB {" ".join(map(str, rgb(v["hex"])))}</p></div></div>' for k, v in LUZ.items())
    estados = [('Disponible', 'claro'), ('En camino', 'contorno'), ('Pago por revisar', 'contorno'),
               ('Separado', 'lleno'), ('Vendido', 'vendido')]
    chips = ''.join(
        f'<span class="chip {c}" style="{"background:var(--texto2);color:#fff" if c == "vendido" else ""}">'
        + (f'<span>{e}</span>' if c == 'contorno' else e) + '</span>' for e, c in estados)
    pares = [('Grafito sobre blanco', C['grafito'], '#fff'), ('Grafito sobre aluminio', C['grafito'], C['aluminio']),
             ('Blanco sobre azul petróleo', '#fff', C['petroleo']),
             ('Azul petróleo sobre petróleo claro', C['petroleo'], C['petroleo-claro']),
             ('Texto segundo sobre blanco', C['texto2'], '#fff'),
             ('Petróleo de noche sobre grafito', C['petroleo-noche'], C['grafito'])]
    filas = ''.join(f'<div style="display:flex;justify-content:space-between;padding:5px 0;border-top:1px solid '
                    f'var(--linea);font:500 12.5px \'Barlow\'"><span><i style="display:inline-block;width:11px;'
                    f'height:11px;background:{b};outline:1px solid var(--linea);vertical-align:-1px;margin-right:2px">'
                    f'</i><i style="display:inline-block;width:11px;height:11px;background:{a};outline:1px solid var(--linea);vertical-align:-1px;'
                    f'margin-right:7px"></i>{nom}</span><b class="dato">{contraste(a, b)}</b></div>'
                    for nom, a, b in pares)
    cuerpo = (f'<div class="col3" style="grid-template-columns:1fr 1.05fr 1fr;align-items:start">'
              f'<div class="recuadro grafito" style="padding:10px 16px 6px"><span class="etiqueta" '
              f'style="color:#9AA3AB;margin:4px 0 8px">La luz de cada motor</span>{lamparas}</div>'
              f'<div><h3>El verde, el amarillo y el rojo son de la luz, y de nada más.</h3>'
              + reglas('Así se leen sin pensar, como un semáforo: la luz de cada motor y sus testigos.',
                       'Siempre encendidos sobre el grafito del tablero.',
                       'Los textos van en grafito o en blanco; la marca, en grafito, aluminio y azul petróleo.') +
              f'<h3 style="margin-top:7mm">Los estados de la venta, en grafito y en petróleo.</h3>'
              f'<p class="texto">Para que nadie confunda cómo está el motor con cómo va su venta.</p>'
              f'<div style="display:flex;flex-wrap:wrap;gap:7px;margin-top:9px">{chips}</div></div>'
              f'<div><h3>Las combinaciones que se leen.</h3><p class="texto" style="margin-bottom:6px">El contraste '
              f'de cada una, contado como lo pide la norma de accesibilidad: 4,5 a 1 o más.</p>{filas}</div></div>')
    return ('El color de la luz.', PARTE, cuerpo, '')


def letra():
    t, d = FUENTE['letra']['texto'], FUENTE['letra']['titulos_y_datos']
    pesos_t = ''.join(f'<p style="font:{p} 19px \'Barlow\';margin:3px 0">Barlow {nom} · Motor diésel importado</p>'
                      for p, nom in (('400', 'Regular'), ('500', 'Medium'), ('600', 'SemiBold'), ('700', 'Bold')))
    pesos_d = ''.join(f'<p style="font:{p} 19px \'Barlow Semi Condensed\';margin:3px 0">Semi Condensed {nom} · '
                      f'Cummins ISX15</p>' for p, nom in (('500', 'Medium'), ('600', 'SemiBold'), ('700', 'Bold')))
    cuerpo = (f'<div class="col2" style="align-items:start">'
              f'<div><span class="etiqueta">Para el texto</span><p style="font:600 74px/1 \'Barlow\';'
              f'margin:0 0 4px">Aa Ññ</p>{pesos_t}<p class="texto" style="margin-top:4mm">Barlow: lo que se lee. '
              f'Comparte rasgos con las placas de los carros y las señales de carretera, y tiene licencia libre '
              f'(OFL): se usa y se modifica sin pagar.</p></div>'
              f'<div><span class="etiqueta">Para los títulos, los precios y los datos</span>'
              f'<p style="font:700 74px/1 \'Barlow Semi Condensed\';margin:0 0 4px">Aa 0123</p>{pesos_d}'
              f'<div class="recuadro" style="margin-top:4mm"><p class="dato" style="font:600 22px/1.3 \'Barlow '
              f'Semi Condensed\';font-variant-numeric:tabular-nums">Serial 00000000<br>Serial 11111111<br>'
              f'16 dic 2026</p><p class="nota" style="margin-top:4px">Los números van del mismo ancho, para que '
              f'los seriales y los precios no bailen de una línea a otra.</p></div></div></div>'
              f'<div style="margin-top:6mm">' + reglas(
                  '<b>Los titulares, con punto final: dicen algo.</b> «Lo tenemos.» «Lo traemos desde su origen.»',
                  'Las mayúsculas, solo en el logo, en el descriptor y en las etiquetas cortas.',
                  'Las dos letras están en <span class="dato">marca/letras/</span>, con su licencia.') + '</div>')
    return ('La letra.', PARTE, cuerpo, '')


def letra_tamanos():
    px, pt = FUENTE['escala']['pantalla_px'], FUENTE['escala']['papel_pt']
    usos = [('titulo', 'Título', 'Barlow Semi Condensed', 700, 'Lo tenemos.'),
            ('subtitulo', 'Subtítulo', 'Barlow Semi Condensed', 700, 'Cummins ISX15 · Medellín.'),
            ('seccion', 'Sección', 'Barlow Semi Condensed', 700, 'Cómo se compra.'),
            ('texto', 'Texto', 'Barlow', 500, 'Lo separa, lo ve encender y paga el resto al recibirlo.'),
            ('nota', 'Nota', 'Barlow', 500, 'Los datos de la prueba, con su fecha.'),
            ('minimo', 'Lo más pequeño', 'Barlow', 600, 'Serial 00000000')]
    filas = ''.join(
        f'<div style="display:grid;grid-template-columns:34mm 30mm 26mm 1fr;align-items:baseline;gap:4mm;'
        f'padding:7px 0;border-top:1px solid var(--linea)"><b style="font:700 13px \'Barlow Semi Condensed\'">'
        f'{nom}</b><span class="dato" style="font-size:13px">{px[k]} px</span><span class="dato" '
        f'style="font-size:13px">{pt[k]} pt</span><span style="font:{peso} {px[k]}px/1.15 \'{fam}\';'
        f'white-space:nowrap;overflow:hidden">{ej}</span></div>' for k, nom, fam, peso, ej in usos)
    cuerpo = (f'<div style="display:grid;grid-template-columns:34mm 30mm 26mm 1fr;gap:4mm;font:600 11px \'Barlow\';'
              f'letter-spacing:.8px;text-transform:uppercase;color:var(--texto2);padding-bottom:4px">'
              f'<span>Para qué</span><span>En pantalla</span><span>En papel</span><span>Así se ve</span></div>'
              f'{filas}<p class="texto" style="margin-top:6mm;max-width:820px">Los títulos, en Barlow Semi '
              f'Condensed Bold; el texto, en Barlow Medium; los datos —seriales, lecturas, fechas y precios—, en '
              f'Semi Condensed, con los números del mismo ancho. En papel, nada por debajo de {pt["minimo"]} pt; en '
              f'pantalla, de {px["minimo"]} px.</p>')
    return ('La letra: los tamaños.', PARTE, cuerpo, '')


def esquina():
    e = FUENTE['esquina']
    ejemplos = [
        (f'<span class="chip lleno">Separado</span>', 'Etiquetas y la luz', f'{e["etiqueta_px"]} px'),
        (f'<span class="boton">Separar</span>', 'Botones', f'{e["boton_px"]} px'),
        (f'<div style="width:150px;height:96px;background:var(--aluminio);border-radius:8px;'
         f'clip-path:polygon({e["tarjeta_px"]}px 0,100% 0,100% 100%,0 100%,0 {e["tarjeta_px"]}px)"></div>',
         'Tarjetas y fotos', f'{e["tarjeta_px"]} px'),
        (f'<div style="width:190px;height:120px;background:linear-gradient(140deg,#30363c,#1a1e22);'
         f'border-radius:8px;clip-path:polygon({e["foto_grande_px"]}px 0,100% 0,100% 100%,0 100%,0 '
         f'{e["foto_grande_px"]}px)"></div>', 'Fotos grandes y avisos', f'{e["foto_grande_px"]} px'),
        (f'<div style="width:120px;height:72px;background:linear-gradient(100deg,#c9ced2,#eef1f3 30%,#b9bfc4 '
         f'60%,#dde1e4);border-radius:4px;clip-path:polygon(15px 0,100% 0,100% 100%,0 100%,0 15px)"></div>',
         'La placa y el sello, en metal', f'{e["placa_mm"]} mm'),
    ]
    celdas = ''.join(f'<div><div style="height:38mm;display:flex;align-items:center;justify-content:center;'
                     f'background:#fff;outline:1px solid var(--linea);border-radius:6px">{ej}</div>'
                     f'<p class="pie-cuadro"><b>{nom}</b><span class="dato">Se corta a {med}</span></p></div>'
                     for ej, nom, med in ejemplos)
    cuerpo = (f'<p class="lead" style="margin-bottom:7mm">La esquina de arriba a la izquierda, cortada a 45 '
              f'grados, como la O del origen. Es la firma de la marca: se reconoce aunque el nombre no se vea.</p>'
              f'<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:5mm">{celdas}</div>'
              f'<div style="margin-top:7mm;max-width:860px">' + reglas(
                  '<b>Siempre arriba a la izquierda, y una sola por pieza.</b> Las otras tres esquinas, '
                  'apenas redondeadas.',
                  'Cuánto se corta depende del tamaño de la pieza: así se ve igual en un botón y en un aviso.',
                  'En las fotos de los motores, la esquina la pone la página o la plantilla: la foto se toma '
                  'entera.') + '</div>')
    return ('La esquina cortada.', PARTE, cuerpo, '')


def luz_de_cada_motor():
    tarjetas = ''.join(
        f'<div class="recuadro blanco" style="outline:1px solid var(--linea)"><div style="display:flex;'
        f'align-items:center;gap:10px;margin-bottom:8px"><span style="display:inline-flex;padding:8px;'
        f'background:var(--grafito);border-radius:8px">{lampara(k, "xl")}</span><b style="font:700 19px/1.1 '
        f'\'Barlow Semi Condensed\'">{v["dice"]}</b></div><p class="texto">{v["cuando"]}</p></div>'
        for k, v in LUZ.items())
    cuerpo = (f'<p class="lead" style="margin-bottom:6mm">Cada motor lleva una luz, grande, sobre su foto, con su '
              f'palabra: como en las subastas de carros de EE. UU., se entiende de un vistazo.</p>'
              f'<div class="col4">{tarjetas}</div>'
              f'<div class="col2" style="margin-top:7mm;align-items:start">'
              f'<div class="recuadro grafito"><h3 style="color:#fff">La luz no la escoge nadie.</h3><p class="texto" '
              f'style="color:#C9CFD4">Sale de la prueba y de los papeles, siempre con la misma regla. Por eso se le '
              f'puede creer. Lo malo se dice igual de claro que lo bueno.</p></div>'
              f'<div>' + reglas('Va sobre la foto, arriba a la izquierda, en una pastilla oscura, con su palabra.',
                               'La amarilla y la roja llevan debajo su aviso corto: «Le falta el turbo.», '
                               '«Gira, pero no encendió.», «Para repuestos.».',
                               'La apagada se prende con la prueba, en Medellín o en Florida.') + '</div></div>')
    return ('La luz de cada motor.', PARTE, cuerpo, '')


def testigos():
    filas_t = [
        [('arranque', 'verde', 'Prende'), ('garantia', 'verde', '3 meses'), ('completo', 'verde', 'Completo'),
         ('papeles', 'verde', 'Al día')],
        [('arranque', 'verde', 'Prende'), ('garantia', 'verde', '2 meses'), ('completo', 'amarilla', 'Sin turbo'),
         ('papeles', 'verde', 'Al día')],
        [('arranque', 'apagada', 'Por probar'), ('garantia', 'apagada', 'Al probarlo'),
         ('completo', 'verde', 'Completo'), ('papeles', 'verde', 'Al día')],
    ]
    pies = ['Luz verde: todo en verde.', 'Luz amarilla: le falta el turbo.', 'Luz apagada: por probar.']
    tableros = ''.join(f'<div>{tablero(t, grande=True)}<p class="nota" style="margin-top:5px">{p}</p></div>'
                       for t, p in zip(filas_t, pies))
    palabras = ''.join(
        f'<div style="display:grid;grid-template-columns:30mm 1fr;gap:4mm;padding:7px 0;border-top:1px solid '
        f'var(--linea)"><b style="font:700 14px \'Barlow Semi Condensed\'">{v["nombre"]}</b>'
        f'<span class="texto">{" · ".join(v["dice"])}</span></div>' for v in FUENTE['testigos'].values())
    cuerpo = (f'<div class="col2" style="grid-template-columns:1fr 1fr;align-items:start">'
              f'<div><p class="lead">Debajo de la luz, cuatro testigos, como las luces del tablero del camión: '
              f'una palabra cada uno, siempre en el mismo orden.</p><div style="margin-top:6mm">{palabras}</div>'
              f'<p class="nota" style="margin-top:4mm">«Completo» y «Papeles» dicen lo que falte: «Sin turbo», '
              f'«Sin culata», «Falta la declaración». La ficha dice si es usado o remanufacturado.</p></div>'
              f'<div style="display:grid;gap:5mm">{tableros}'
              f'<div style="display:flex;align-items:center;gap:12px"><span style="display:inline-flex">'
              f'{semaforo("verde")}</span><p class="nota">En la hoja de vida, la luz es un semáforo: la que toca, '
              f'encendida; las otras dos, tenues.</p></div></div></div>')
    return ('Los cuatro testigos.', PARTE, cuerpo, '')


def _precios(filas, elegido=None):
    out = ''
    for i, (nom, aviso) in enumerate(filas):
        sel = i == elegido
        out += (f'<div style="display:grid;grid-template-columns:1fr auto;align-items:baseline;padding:6px 8px;'
                f'border-radius:5px;{"background:var(--petroleo-claro);" if sel else ""}border-top:1px solid '
                f'{"transparent" if sel or i == 0 else "var(--linea)"}"><span style="font:600 12.5px \'Barlow\''
                f'{";color:var(--petroleo)" if sel else ""}">{nom}</span><b class="dato" style="font:700 17px '
                f'\'Barlow Semi Condensed\'">$ XX.XXX.XXX</b><span class="nota" style="grid-column:1/-1">'
                f'{aviso}</span></div>')
    return out


def vitrina():
    def ficha(modelo, anio, luz, detalle, t, precios, quien, estado=None, elegido=None):
        foto = (f'<div class="foto" style="height:130px">{luz_foto(luz, detalle)}<span class="texto-foto">Foto real '
                f'del motor</span></div>')
        chip = f'<span class="chip lleno" style="height:22px;font-size:11.5px">{estado}</span>' if estado else ''
        return (f'<article style="background:#fff;border-radius:10px;padding:10px;outline:1px solid var(--linea);'
                f'clip-path:polygon(16px 0,100% 0,100% 100%,0 100%,0 16px)">{foto}'
                f'<div style="display:flex;justify-content:space-between;align-items:center;margin:9px 2px 2px">'
                f'<h3 style="margin:0;font-size:18px">{modelo} <small style="color:var(--texto2);font-weight:600">'
                f'· {anio}</small></h3>{chip}</div><p class="nota dato" style="margin:0 2px 7px">Serial 00000000 · '
                f'{quien}</p>{tablero(t)}<div style="margin-top:7px">{_precios(precios, elegido)}</div>'
                + ('' if estado else '<div style="display:flex;justify-content:flex-end;margin-top:8px">'
                   '<span class="boton" style="height:38px">Separar</span></div>') + '</article>')
    a = ficha('Isuzu 4JJ1 · para NKR', '2017', 'apagada', 'La luz se prende con la prueba.',
              [('arranque', 'apagada', 'Por probar'), ('garantia', 'apagada', 'Al probarlo'),
               ('completo', 'verde', 'Completo'), ('papeles', 'verde', 'Al día')],
              [('Sin probar', 'Mecánicos y talleres: $ XX.XXX.XXX'), ('Prendido', 'Mecánicos y talleres: $ XX.XXX.XXX'),
               ('Con garantía', 'Mecánicos y talleres: $ XX.XXX.XXX')], 'De Motorigen · Medellín', elegido=1)
    b = ficha('Cummins ISX15', '2016', 'verde', None,
              [('arranque', 'verde', 'Prende'), ('garantia', 'verde', '3 meses'), ('completo', 'verde', 'Completo'),
               ('papeles', 'verde', 'Al día')],
              [('Con garantía', 'Mecánicos y talleres: $ XX.XXX.XXX')], 'Aliado certificado · Cali',
              estado='Separado')
    cuerpo = (f'<div class="col3" style="grid-template-columns:1fr 1fr 1.05fr;align-items:start">{a}{b}'
              f'<div><h3>Hasta tres precios, y el de mecánicos y talleres debajo.</h3>' + reglas(
                  '<b>Sin probar, prendido y con garantía</b>: el cliente escoge, y la luz dice cómo está hoy. '
                  'Lo que escoge se marca en petróleo claro.',
                  'Debajo de cada precio, el de mecánicos y talleres, el 5 % menos. Los precios los ve todo el '
                  'mundo.',
                  'Arriba, de quién es: «De Motorigen» o «Aliado certificado», con su ciudad.',
                  'En un encargo, un solo precio: el 20 % menos, para todos.',
                  'Un solo botón, siempre el mismo: «Separar». El que ya está separado lo dice en su etiqueta.')
              + '</div></div>')
    return ('La luz y los precios, en la vitrina.', PARTE, cuerpo, '')


def placa_motor():
    # La placa de cada motor, a escala: 100 x 60 mm (propuesta, se confirma al cotizar).
    k = 2.6  # px por mm, para dibujarla
    w, h, corte = 100 * k, 60 * k, FUENTE['esquina']['placa_mm'] * k
    d = placa(0, 0, w, h, corte, 2.5 * k)
    metal = 'url(#metal)'
    agujeros = ''.join(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(2 * k)}" fill="#8f979e"/>'
                       for x, y in ((w - 6 * k, 6 * k), (6 * k, h - 6 * k), (w - 6 * k, h - 6 * k), (14 * k, 6 * k)))
    pl_s, o_s = simbolo(0, 0, 1000)
    s = 15 * k / 1000
    textos = [('SERIAL', '00000000', 30), ('MODELO', 'ISX15', 39), ('ORIGEN', 'EE. UU.', 48)]
    filas = ''.join(f'<text x="{n(8 * k)}" y="{n(y * k)}" font-family="Barlow Semi Condensed" font-weight="600" '
                    f'font-size="{n(3 * k)}" fill="#4a5157" letter-spacing="1">{a}</text><text x="{n(27 * k)}" '
                    f'y="{n(y * k)}" font-family="Barlow Semi Condensed" font-weight="700" font-size="{n(4.4 * k)}" '
                    f'fill="#2b3035">{b}</text>' for a, b, y in textos)
    cota = (f'<g stroke="#0B5C6B" stroke-width="1" fill="#0B5C6B" font-family="Barlow" font-size="12">'
            f'<line x1="0" y1="{n(h + 16)}" x2="{n(w)}" y2="{n(h + 16)}"/><text x="{n(w / 2 - 22)}" y="{n(h + 32)}" '
            f'stroke="none">100 mm</text><line x1="{n(w + 16)}" y1="0" x2="{n(w + 16)}" y2="{n(h)}"/>'
            f'<text x="{n(w + 22)}" y="{n(h / 2 + 4)}" stroke="none">60 mm</text></g>')
    codigo = qr(24 * k, 7)
    svg = (f'<svg viewBox="-10 -10 {n(w + 90)} {n(h + 50)}" width="{n(w + 100)}">'
           f'<defs><linearGradient id="metal" x1="0" y1="0" x2="1" y2=".3"><stop offset="0" stop-color="#c9ced2"/>'
           f'<stop offset=".25" stop-color="#eef1f3"/><stop offset=".5" stop-color="#bfc5ca"/><stop offset=".75" '
           f'stop-color="#e4e8eb"/><stop offset="1" stop-color="#b3bac0"/></linearGradient></defs>'
           f'<path d="{d}" fill="{metal}" stroke="#9aa2a8" stroke-width="1"/>{agujeros}'
           f'<g transform="translate({n(8 * k)} {n(8 * k)}) scale({s})"><path fill="#3b4147" fill-rule="evenodd" '
           f'd="{pl_s}{o_s}"/></g>'
           f'<text x="{n(26 * k)}" y="{n(15.5 * k)}" font-family="Barlow Semi Condensed" font-weight="700" '
           f'font-size="{n(6.4 * k)}" fill="#2b3035" letter-spacing="1">MOTORIGEN</text>'
           f'<text x="{n(26 * k)}" y="{n(20.5 * k)}" font-family="Barlow Semi Condensed" font-weight="600" '
           f'font-size="{n(2.5 * k)}" fill="#4a5157" letter-spacing="1.6">MOTORES DIÉSEL IMPORTADOS</text>'
           f'{filas}<g transform="translate({n(70 * k)} {n(27 * k)})">{codigo}</g>{cota}</svg>')
    cuerpo = (f'<div class="col2" style="grid-template-columns:1.25fr 1fr;align-items:start">'
              f'<div class="recuadro" style="display:flex;justify-content:center;padding:10mm 0">{svg}</div>'
              f'<div><p class="lead">La pieza que lleva cada motor nuestro: la marca y la prueba en una sola pieza. '
              f'El QR abre su hoja de vida.</p><div style="margin-top:6mm">' + reglas(
                  '<b>Lleva</b>: el símbolo, el nombre con su descriptor, el serial, el modelo, el origen y el QR.',
                  '<b>De aluminio, grabada con láser</b>, en un solo color, con la esquina cortada a '
                  f'{FUENTE["esquina"]["placa_mm"]} mm.',
                  '<b>De 100 por 60 mm</b>, con cuatro huecos para remaches; se fija donde se vea sin quitar '
                  'nada del motor.',
                  'La luz no va en la placa: cambia con la prueba, y la placa es para siempre. La luz de hoy la '
                  'dice el QR.') +
              f'</div><p class="nota" style="margin-top:5mm">Las medidas y el material son la propuesta: se '
              f'confirman al cotizarla con quien la haga.</p></div></div>')
    return ('La placa de cada motor.', PARTE, cuerpo, '')


def sello_aliado():
    k = 0.92
    w = h = 300 * k
    corte = 24 * k
    d = placa(0, 0, w, h, corte, 6 * k)
    pl_s, o_s = simbolo(0, 0, 1000)
    s = 70 * k / 1000
    svg = (f'<svg viewBox="-6 -6 {n(w + 12)} {n(h + 12)}" width="{n(w + 12)}">'
           f'<path d="{d}" fill="#15181C"/>'
           f'<g transform="translate({n(26 * k)} {n(26 * k)}) scale({s})"><path fill="#EEF1F3" fill-rule="evenodd" '
           f'd="{pl_s}{o_s}"/></g>'
           f'<text x="{n(26 * k)}" y="{n(140 * k)}" font-family="Barlow Semi Condensed" font-weight="700" '
           f'font-size="{n(30 * k)}" fill="#EEF1F3">ALIADO</text>'
           f'<text x="{n(26 * k)}" y="{n(172 * k)}" font-family="Barlow Semi Condensed" font-weight="700" '
           f'font-size="{n(30 * k)}" fill="#EEF1F3">CERTIFICADO</text>'
           f'<text x="{n(26 * k)}" y="{n(198 * k)}" font-family="Barlow" font-weight="600" font-size="{n(15 * k)}" '
           f'fill="#7CC4D0">por Motorigen</text>'
           f'<text x="{n(26 * k)}" y="{n(262 * k)}" font-family="Barlow" font-weight="600" font-size="{n(13 * k)}" '
           f'fill="#C9CFD4">[Ciudad] · desde [año]</text>'
           f'<g transform="translate({n(196 * k)} {n(196 * k)})"><rect x="-6" y="-6" width="{n(86 * k)}" '
           f'height="{n(86 * k)}" fill="#fff" rx="3"/>{qr(74 * k, 5)}</g></svg>')
    cuerpo = (f'<div class="col2" style="grid-template-columns:1fr 1.2fr;align-items:start">'
              f'<div class="recuadro" style="display:flex;justify-content:center;padding:8mm 0">{svg}</div>'
              f'<div><p class="lead">El aviso para la puerta de la bodega de cada aliado certificado. El QR abre su '
              f'página dentro de la de Motorigen, para que nadie se haga pasar por él.</p><div style="margin-top:6mm">'
              + reglas('<b>Solo lo recibe quien se certificó</b>: su NIT, su registro en la Cámara de Comercio, '
                       'una visita a su bodega y su compromiso con las reglas (docs/estrategia.md §8).',
                       '<b>Lleva</b>: el símbolo, «Aliado certificado», «por Motorigen», su ciudad, el año en que '
                       'entró y el QR.',
                       '<b>De 30 por 30 cm</b>, en grafito, con la esquina cortada; el texto, en aluminio.',
                       'Si pierde el sello, el aviso se retira y su QR lo dice.') +
              f'</div><p class="nota" style="margin-top:5mm">Las medidas y el material son la propuesta: se '
              f'confirman al cotizarlo. Hoy hay aliados en Cúcuta, Cali y Bogotá.</p></div></div>')
    return ('El sello del aliado certificado.', PARTE, cuerpo, '')


PAGINAS = [quienes_somos, logo_piezas, logo_versiones, logo_aire, logo_fondos, color_marca, color_luz, letra,
           letra_tamanos, esquina, luz_de_cada_motor, testigos, vitrina, placa_motor, sello_aliado]
