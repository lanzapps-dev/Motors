# Los usos reales del logo de Motorigen (propuesta, 11 dic 2026). Genera la página
# con los siete usos; foto_usos.cjs la fotografía (ver marca/LEEME.md).
# Uso: python3 usos.py [ruta-del-html]   (por omisión, en la carpeta temporal)
import os, sys, random, tempfile, pathlib
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
LETRAS = os.path.join(AQUI, '..', 'letras')
LETRAS_URL = pathlib.Path(LETRAS).resolve().as_uri() + '/'
from logo_svg import horizontal, vertical, compacto, simbolo, nombre, descriptor, n, placa
from fontTools.ttLib import TTFont

_medidas = {}
def medir(t, archivo='Barlow-Medium.ttf', tam=10.5, track=0):
    if archivo not in _medidas:
        f = TTFont(os.path.join(LETRAS, archivo))
        _medidas[archivo] = (f.getGlyphSet(), f.getBestCmap())
    gs, cm = _medidas[archivo]
    return sum(gs[cm[ord(c)]].width for c in t) * tam / 1000 + track * (len(t) - 1)

_rec = [0]
def recortado(d, contenido):
    _rec[0] += 1
    i = f'rec{_rec[0]}'
    return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{contenido}</g>'

def compacto_g(tinta, x, y, ancho):
    c, w, h = compacto(tinta)
    s = ancho / w
    return f'<g transform="translate({n(x)} {n(y + 60*s)}) scale({s:.5f})">{c}</g>', (h + 60) * s

TINTA, PAPEL = '#15181C', '#F3F1EC'

def logo_h(tinta=TINTA, ancho=300, extra=''):
    c, w, h = horizontal(tinta)
    return f'<svg viewBox="0 0 {n(w)} {n(h)}" width="{ancho}" {extra}>{c}</svg>', w, h

def logo_h_g(tinta, x, y, ancho, sombra=None):
    """El logo horizontal como grupo dentro de otro SVG (x, y arriba a la izquierda)."""
    c, w, h = horizontal(tinta)
    s = ancho / w
    g = f'<g transform="translate({n(x)} {n(y)}) scale({s:.5f})">{c}</g>'
    if sombra:
        g = f'<g transform="translate({n(x)} {n(y+0.9)}) scale({s:.5f})" opacity=".45">{horizontal(sombra)[0]}</g>' + g
    return g, h * s

def simbolo_g(tinta, x, y, lado):
    pl, o = simbolo(0, 0, 1000)
    return f'<g transform="translate({n(x)} {n(y)}) scale({lado/1000:.5f})"><path fill="{tinta}" fill-rule="evenodd" d="{pl}{o}"/></g>'

def nombre_g(tinta, x, y, ancho):
    d, w = nombre(0, 700, 1.0)
    return f'<g transform="translate({n(x)} {n(y)}) scale({ancho/w:.5f})"><path fill="{tinta}" fill-rule="evenodd" d="{d}"/></g>', 700 * ancho / w

def desc_g(tinta, x, y, ancho, texto='MOTORES DIÉSEL IMPORTADOS'):
    d, w = descriptor(texto, 0, 0, ancho=4974, s=0.25)
    s = ancho / 4974
    return f'<g transform="translate({n(x)} {n(y)}) scale({s:.5f})"><path fill="{tinta}" d="{d}"/></g>'

def qr(x, y, lado, tinta='#1d2024', semilla=7):
    random.seed(semilla); m = 25; t = lado / m; cel = []
    def finder(cx, cy):
        return (f'<rect x="{n(x+cx*t)}" y="{n(y+cy*t)}" width="{n(7*t)}" height="{n(7*t)}" fill="{tinta}"/>'
                f'<rect x="{n(x+(cx+1)*t)}" y="{n(y+(cy+1)*t)}" width="{n(5*t)}" height="{n(5*t)}" fill="#e3e6e8"/>'
                f'<rect x="{n(x+(cx+2)*t)}" y="{n(y+(cy+2)*t)}" width="{n(3*t)}" height="{n(3*t)}" fill="{tinta}"/>')
    for i in range(m):
        for j in range(m):
            if (i < 8 and j < 8) or (i < 8 and j > m - 9) or (i > m - 9 and j < 8):
                continue
            if random.random() < 0.47:
                cel.append(f'M{n(x+j*t)} {n(y+i*t)}h{n(t)}v{n(t)}h-{n(t)}Z')
    return finder(0, 0) + finder(m - 7, 0) + finder(0, m - 7) + f'<path fill="{tinta}" d="{"".join(cel)}"/>'

DEFS = '''
<filter id="ruido" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" seed="4"/>
<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0"/></filter>
<filter id="vetas" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".003 .9" numOctaves="2" seed="9"/>
<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .5 0"/></filter>
<filter id="madera" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".004 .12" numOctaves="3" seed="2"/>
<feColorMatrix values="0 0 0 0 .35  0 0 0 0 .22  0 0 0 0 .1  0 0 0 .55 0"/></filter>
<filter id="sombra" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#000" flood-opacity=".45"/></filter>
<filter id="sombra-suave" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="8" stdDeviation="14" flood-color="#000" flood-opacity=".22"/></filter>
<filter id="pintura" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="5" result="t"/>
<feDisplacementMap in="SourceGraphic" in2="t" scale="2.2"/></filter>
<filter id="bordado" x="-5%" y="-5%" width="110%" height="120%"><feTurbulence type="turbulence" baseFrequency=".9 .25" numOctaves="1" seed="3" result="t"/>
<feDisplacementMap in="SourceGraphic" in2="t" scale="1.2" result="d"/><feDropShadow in="d" dx="0" dy="1.2" stdDeviation=".8" flood-color="#000" flood-opacity=".55"/></filter>
<filter id="hilo" x="-5%" y="-10%" width="110%" height="130%"><feDropShadow dx="0" dy=".9" stdDeviation=".5" flood-color="#000" flood-opacity=".7"/></filter>
<linearGradient id="aluminio" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef0f1"/><stop offset=".35" stop-color="#c9ced3"/>
<stop offset=".55" stop-color="#e2e5e7"/><stop offset=".8" stop-color="#bcc2c7"/><stop offset="1" stop-color="#d8dbde"/></linearGradient>
<radialGradient id="remache" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#f7f8f9"/><stop offset=".5" stop-color="#b8bec4"/><stop offset="1" stop-color="#6f767d"/></radialGradient>
<radialGradient id="luz" cx=".3" cy=".2" r="1"><stop offset="0" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></radialGradient>
<linearGradient id="perno" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8b9299"/><stop offset="1" stop-color="#2c3136"/></linearGradient>
'''

def remache(x, y, r=8):
    return (f'<circle cx="{n(x)}" cy="{n(y+1.5)}" r="{r}" fill="#000" opacity=".35"/>'
            f'<circle cx="{n(x)}" cy="{n(y)}" r="{r}" fill="url(#remache)" stroke="#5b6168" stroke-width=".8"/>')

def perno(x, y, r=26):
    pts = ' '.join(f'{n(x + r*__import__("math").cos(a*3.14159/3 + .2))},{n(y + r*__import__("math").sin(a*3.14159/3 + .2))}' for a in range(6))
    return (f'<circle cx="{x}" cy="{y+5}" r="{r+4}" fill="#000" opacity=".35"/><polygon points="{pts}" fill="url(#perno)" stroke="#1a1d20" stroke-width="2"/>'
            f'<circle cx="{x}" cy="{y}" r="{r*.55}" fill="none" stroke="#1a1d20" stroke-opacity=".5" stroke-width="2"/>')

def texto(x, y, t, tam, peso=600, color=TINTA, track=0, fam='Barlow Semi Condensed', anchor='start', extra=''):
    return (f'<text x="{n(x)}" y="{n(y)}" font-family="{fam}" font-weight="{peso}" font-size="{tam}" '
            f'letter-spacing="{track}" fill="{color}" text-anchor="{anchor}" {extra}>{t}</text>')

secciones = []

def seccion(num, titulo, svg_interno, fondo='#E9E7E2', nota=''):
    secciones.append(f'''<section data-uso="{num}"><header><span>{num}</span><h2>{titulo}</h2><p>{nota}</p></header>
<svg viewBox="0 0 1120 620" width="1120" height="620"><defs>{DEFS}</defs><rect width="1120" height="620" fill="{fondo}"/>{svg_interno}</svg></section>''')

# 0 · El logo ---------------------------------------------------------------
g, h = logo_h_g(TINTA, 90, 70, 640)
partes = [g]
partes.append(f'<rect x="80" y="300" width="460" height="250" fill="{TINTA}"/>')
g, h = logo_h_g(PAPEL, 125, 385, 370); partes.append(g)
partes.append(f'<rect x="570" y="300" width="460" height="250" fill="url(#aluminio)"/><rect x="570" y="300" width="460" height="250" filter="url(#vetas)" opacity=".5"/>')
g, h = logo_h_g('#23272c', 615, 385, 370, sombra='#ffffff'); partes.append(g)
c, w, hh = vertical(TINTA)
partes.append(f'<g transform="translate(830 34) scale({170/w:.5f})">{c}</g>')
for i, lado in enumerate([64, 32, 16]):
    x = 846 + [0, 84, 132][i]
    partes.append(simbolo_g(TINTA, x, 198 - lado, lado))
    partes.append(texto(x + lado/2, 214, f'{lado} px', 11, 500, '#6b6e72', 0.5, anchor='middle'))
g, h = compacto_g(TINTA, 846, 228, 180); partes.append(g)
partes.append(texto(846, 268, 'En tamaños chicos, sin el descriptor:', 11, 500, '#6b6e72', 0.3, fam='Barlow'))
partes.append(texto(846, 282, 'ahí lo dice el texto de al lado.', 11, 500, '#6b6e72', 0.3, fam='Barlow'))
partes.append(texto(80, 585, 'Oscuro sobre claro, claro sobre oscuro, y grabado en metal: la misma pieza, en un solo color.', 15, 500, '#4a4d52'))
seccion('0', 'El logo.', ''.join(partes), fondo=PAPEL, nota='El nombre con «Motores diésel importados» siempre al lado, para que nadie lo lea como una marca de motos.')

# 1 · La placa, sobre el motor ----------------------------------------------
p = ['<rect width="1120" height="620" fill="#2c3035"/>', '<rect width="1120" height="620" filter="url(#ruido)" opacity=".9"/>',
     '<rect width="1120" height="620" fill="url(#luz)"/>']
# un nervio fundido arriba y el borde del bloque a la derecha
p.append('<rect x="-20" y="40" width="1160" height="58" rx="18" fill="#353a40"/><rect x="-20" y="40" width="1160" height="58" rx="18" filter="url(#ruido)" opacity=".7"/>'
         '<rect x="-20" y="92" width="1160" height="10" fill="#000" opacity=".25"/>')
p.append('<rect x="1010" y="0" width="140" height="620" fill="#24282c"/><rect x="1004" y="0" width="8" height="620" fill="#000" opacity=".3"/>')
p += [perno(150, 69), perno(560, 69), perno(970, 69)]
px, py, pw, ph = 250, 170, 620, 360
p.append(f'<g filter="url(#sombra)"><path d="{placa(px, py, pw, ph, 58, 12)}" fill="url(#aluminio)"/></g>')
p.append(recortado(placa(px, py, pw, ph, 58, 12), f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" filter="url(#vetas)" opacity=".55"/>'))
p.append(f'<path d="{placa(px, py, pw, ph, 58, 12)}" fill="none" stroke="#7d848b" stroke-width="1.2"/>')
p.append(f'<path d="{placa(px+10, py+10, pw-20, ph-20, 52, 6)}" fill="none" stroke="#5d646b" stroke-opacity=".55" stroke-width="1"/>')
p += [remache(px + 40, py + 78), remache(px + pw - 26, py + 26), remache(px + pw - 26, py + ph - 26), remache(px + 26, py + ph - 26)]
g, h = logo_h_g('#202428', px + 74, py + 40, 300, sombra='#ffffff'); p.append(g)
p.append(f'<line x1="{px+40}" y1="{py+132}" x2="{px+pw-40}" y2="{py+132}" stroke="#4e555c" stroke-width="1.2"/>')
campos = [('N.º DE SERIE', '00000000'), ('MODELO', 'ISX15'), ('ORIGEN', 'EE. UU.')]
for i, (et, val) in enumerate(campos):
    y = py + 172 + i * 54
    p.append(texto(px + 48, y, et, 11.5, 600, '#3b4147', 2))
    p.append(texto(px + 48, y + 26, val, 23, 700, '#1c2024', 1.2))
p.append(f'<line x1="{px+390}" y1="{py+150}" x2="{px+390}" y2="{py+ph-40}" stroke="#4e555c" stroke-width="1.2"/>')
p.append(f'<rect x="{px+420}" y="{py+156}" width="150" height="150" fill="#e3e6e8" stroke="#3b4147" stroke-width="1"/>')
p.append(qr(px + 427, py + 163, 136))
p.append(texto(px + 495, py + 328, 'HOJA DE VIDA · ESCANEE', 11, 600, '#3b4147', 1.6, anchor='middle'))
p.append(texto(px + 48, py + ph - 22, 'motorigen.com', 13, 600, '#3b4147', 1))
seccion('1', 'La placa, sobre el motor.', ''.join(p), nota='La pieza que lleva cada motor: el logo grabado, el serial, de dónde viene y el QR de su hoja de vida.')

# 2 · El celular -------------------------------------------------------------
def telefono(x, y, contenido, fondo='#F6F5F2'):
    return (f'<g filter="url(#sombra-suave)"><rect x="{x}" y="{y}" width="290" height="590" rx="46" fill="#0e1012"/></g>'
            f'<rect x="{x+10}" y="{y+10}" width="270" height="570" rx="38" fill="{fondo}"/>'
            f'<svg x="{x+10}" y="{y+10}" width="270" height="570" viewBox="0 0 270 570"><defs><clipPath id="c{x}"><rect width="270" height="570" rx="38"/></clipPath></defs>'
            f'<g clip-path="url(#c{x})">{contenido}</g></svg>'
            f'<rect x="{x+105}" y="{y+20}" width="80" height="22" rx="11" fill="#0e1012"/>')

def icono_app(x, y, lado):
    return (f'<rect x="{x}" y="{y}" width="{lado}" height="{lado}" rx="{lado*.23}" fill="{TINTA}"/>'
            + simbolo_g(PAPEL, x + lado*.2, y + lado*.2, lado*.6))

# A: la pantalla de inicio
inicio = ['<defs><linearGradient id="fondo-inicio" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d6a76"/><stop offset="1" stop-color="#23292f"/></linearGradient></defs>',
          '<rect width="270" height="570" fill="url(#fondo-inicio)"/>', texto(30, 40, '8:30', 14, 600, '#fff', 0, fam='Barlow')]
tonos = ['#9aa3ab', '#7f8a93', '#b3b9be', '#6c767f', '#8d969e', '#a7aeb4', '#77818a', '#c0c5c9']
k = 0
for fila in range(4):
    for col in range(4):
        xx, yy = 22 + col * 60, 78 + fila * 82
        if fila == 1 and col == 1:
            inicio.append(icono_app(xx, yy, 50))
            inicio.append(texto(xx + 25, yy + 66, 'Motorigen', 10.5, 500, '#fff', 0, fam='Barlow', anchor='middle'))
        else:
            inicio.append(f'<rect x="{xx}" y="{yy}" width="50" height="50" rx="11.5" fill="{tonos[k % 8]}" opacity=".85"/>'
                          f'<rect x="{xx+9}" y="{yy+60}" width="32" height="6" rx="3" fill="#fff" opacity=".45"/>')
            k += 1
inicio.append('<rect x="14" y="478" width="242" height="74" rx="26" fill="#fff" opacity=".18"/>')
for col in range(4):
    inicio.append(f'<rect x="{30 + col*58}" y="490" width="50" height="50" rx="11.5" fill="{tonos[(col+3) % 8]}" opacity=".9"/>')
p = [telefono(150, 15, ''.join(inicio))]

# B: la app
app = ['<rect width="270" height="570" fill="#F6F5F2"/>', texto(30, 40, '8:30', 14, 600, TINTA, 0, fam='Barlow')]
g, h = compacto_g(TINTA, 18, 60, 132); app.append(g)
app.append(texto(18, 96, 'Motores diésel importados', 10.5, 600, '#55585c', 0.8))
app.append('<rect x="232" y="66" width="20" height="2.4" fill="#15181C"/><rect x="232" y="73" width="20" height="2.4" fill="#15181C"/><rect x="232" y="80" width="14" height="2.4" fill="#15181C"/>')
app.append(f'<path d="{placa(18, 110, 234, 40, 10, 6)}" fill="#fff" stroke="#cfcdc6"/>')
app.append('<circle cx="38" cy="130" r="6.5" fill="none" stroke="#6b6e72" stroke-width="1.8"/><line x1="43" y1="135" x2="47" y2="139" stroke="#6b6e72" stroke-width="1.8"/>')
app.append(texto(56, 134.5, 'Escriba el serial o el VIN', 12.5, 400, '#77797c', 0, fam='Barlow'))
app.append(texto(18, 174, 'LLEGARON ESTA SEMANA', 10, 700, '#55585c', 1.4))
app.append(f'<path d="{placa(18, 182, 234, 128, 16, 8)}" fill="#2b3035"/>')
app.append(recortado(placa(18, 182, 234, 128, 16, 8), '<rect x="18" y="182" width="234" height="128" filter="url(#ruido)" opacity=".6"/>'))
app.append(texto(135, 242, 'Foto real del motor,', 11, 500, '#c9ccd0', 0, fam='Barlow', anchor='middle'))
app.append(texto(135, 257, 'con su serial a la vista', 11, 500, '#c9ccd0', 0, fam='Barlow', anchor='middle'))
app.append(texto(18, 334, 'ISX15 · 2016', 19, 700, TINTA, 0.3))
app.append(texto(18, 352, 'Origen: EE. UU. · Serial 00000000', 11, 500, '#5b5e62', 0, fam='Barlow'))
xx, yy = 18, 364
for et in ['Encendido, con video', 'Usado', 'Completo', 'Garantía: 3 meses', 'Para instalar', 'Con declaración de importación']:
    w = medir(et) + 16
    if xx + w > 252:
        xx, yy = 18, yy + 26
    app.append(f'<rect x="{n(xx)}" y="{yy}" width="{n(w)}" height="20" rx="4" fill="#fff" stroke="#bdbab2"/>')
    app.append(texto(xx + 8, yy + 14, et, 10.5, 500, '#2e3135', 0, fam='Barlow'))
    xx += w + 6
app.append(f'<path d="{placa(18, 450, 234, 40, 10, 6)}" fill="{TINTA}"/>')
app.append(texto(135, 475, 'Ver la hoja de vida', 13.5, 600, PAPEL, 0.3, anchor='middle'))
app.append('<rect x="0" y="512" width="270" height="58" fill="#fff"/><line x1="0" y1="512" x2="270" y2="512" stroke="#dcdad3"/>')
for i, t in enumerate(['Inicio', 'Buscar', 'Motores', 'Mi taller']):
    app.append(texto(34 + i * 67, 545, t, 10.5, 600 if i == 2 else 500, TINTA if i == 2 else '#7a7d80', 0, fam='Barlow', anchor='middle'))
p.append(telefono(500, 15, ''.join(app)))
p.append(icono_app(878, 70, 112))
p.append(texto(934, 214, 'Motorigen', 21, 700, TINTA, 0.2, anchor='middle'))
p.append(texto(934, 235, 'Motores diésel importados', 13.5, 500, '#55585c', 0, fam='Barlow', anchor='middle'))
p.append(texto(934, 256, 'el ícono de la app', 11.5, 500, '#8a8d90', 0.4, fam='Barlow', anchor='middle'))
p.append(f'<circle cx="934" cy="372" r="58" fill="{TINTA}"/>' + simbolo_g(PAPEL, 934 - 32, 372 - 32, 64))
p.append(texto(934, 456, 'Motorigen', 21, 700, TINTA, 0.2, anchor='middle'))
p.append(texto(934, 477, 'Motores diésel importados', 13.5, 500, '#55585c', 0, fam='Barlow', anchor='middle'))
p.append(texto(934, 498, 'la foto de perfil, redonda', 11.5, 500, '#8a8d90', 0.4, fam='Barlow', anchor='middle'))
seccion('2', 'En el celular.', ''.join(p), nota='El ícono entre las demás apps, y la app por dentro: la esquina cortada en las fotos, el buscador y los botones.')

# 3 · La camisa ---------------------------------------------------------------
cam = ('M410 120 L510 92 C530 120 590 132 610 132 C630 132 690 120 710 92 L810 120 L930 210 L880 300 L800 262 '
       'L800 590 L420 590 L420 262 L340 300 L290 210 Z')
p = ['<defs><linearGradient id="tela" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#191c20"/><stop offset=".5" stop-color="#262a30"/><stop offset="1" stop-color="#191c20"/></linearGradient></defs>',
     f'<g filter="url(#sombra-suave)"><path d="{cam}" fill="url(#tela)"/></g>',
     recortado(cam, '<rect x="280" y="80" width="660" height="520" filter="url(#ruido)" opacity=".35"/>'
              '<path d="M455 270 C470 400 450 500 470 590" stroke="#000" stroke-opacity=".09" stroke-width="7" fill="none"/>'
              '<path d="M765 270 C750 400 770 500 750 590" stroke="#000" stroke-opacity=".09" stroke-width="7" fill="none"/>'
              '<rect x="420" y="572" width="380" height="18" fill="#000" opacity=".2"/>'),
     '<path d="M510 92 C530 120 590 132 610 132 C630 132 690 120 710 92 L690 82 C660 104 560 104 530 82 Z" fill="#2b3036"/>',
     '<path d="M530 82 L610 132 L585 175 L520 112 Z" fill="#2a2f35" stroke="#15181c" stroke-width="1.5"/>'
     '<path d="M690 82 L610 132 L635 175 L700 112 Z" fill="#2a2f35" stroke="#15181c" stroke-width="1.5"/>',
     '<rect x="598" y="132" width="24" height="120" fill="#262a30" stroke="#15181c" stroke-width="1.2"/>',
     '<circle cx="610" cy="160" r="4" fill="#3a4047"/><circle cx="610" cy="195" r="4" fill="#3a4047"/><circle cx="610" cy="230" r="4" fill="#3a4047"/>',
     '<path d="M340 300 L290 210 L300 205 L348 293 Z" fill="#191c20"/><path d="M880 300 L930 210 L920 205 L872 293 Z" fill="#191c20"/>']
g, h = logo_h_g('#E7E5DF', 646, 196, 138)
p.append(f'<g filter="url(#hilo)">{g}</g>')
p.append(f'<g filter="url(#hilo)">{simbolo_g("#E7E5DF", 846, 236, 28)}</g>')
seccion('3', 'En la camisa.', ''.join(p), fondo='#E3E0D9', nota='Bordado en el pecho, y el símbolo solo en la manga: formas grandes, sin detalles chicos.')

# 4 · El aviso del taller aliado ---------------------------------------------
p = ['<rect width="1120" height="620" fill="#cdc9c0"/>', '<rect width="1120" height="620" filter="url(#ruido)" opacity=".35"/>',
     '<rect x="0" y="560" width="1120" height="60" fill="#9e9a92"/><rect x="0" y="560" width="1120" height="60" filter="url(#ruido)" opacity=".5"/>']
p.append('<rect x="40" y="70" width="430" height="490" fill="#8a9096"/>')
for i in range(24):
    p.append(f'<rect x="40" y="{70 + i*20.4}" width="430" height="3" fill="#000" opacity=".18"/><rect x="40" y="{73 + i*20.4}" width="430" height="2" fill="#fff" opacity=".12"/>')
p.append('<rect x="28" y="56" width="454" height="22" fill="#6d7378"/>')
sx, sy, sw, sh = 560, 150, 470, 290
p.append(f'<g filter="url(#sombra)"><path d="{placa(sx, sy, sw, sh, 44, 8)}" fill="{TINTA}"/></g>')
for (xx, yy) in [(sx + 34, sy + 60), (sx + sw - 22, sy + 22), (sx + sw - 22, sy + sh - 22), (sx + 22, sy + sh - 22)]:
    p.append(f'<circle cx="{xx}" cy="{yy}" r="6" fill="url(#remache)"/>')
g, h = logo_h_g(PAPEL, sx + 62, sy + 56, 346); p.append(g)
p.append(f'<line x1="{sx+62}" y1="{sy+150}" x2="{sx+sw-62}" y2="{sy+150}" stroke="#585d63" stroke-width="1.5"/>')
p.append(texto(sx + sw/2, sy + 204, 'TALLER ALIADO', 38, 700, PAPEL, 7, anchor='middle'))
p.append(texto(sx + sw/2, sy + 238, 'Motores con hoja de vida · motorigen.com', 14, 500, '#b9bcbf', 0.6, fam='Barlow', anchor='middle'))
seccion('4', 'En la puerta del taller aliado.', ''.join(p), nota='La placa que recibe cada taller verificado: la misma esquina, el mismo logo.')

# 5 · La página y la pestaña -------------------------------------------------
bx, by, bw, bh = 70, 40, 980, 545
p = [f'<g filter="url(#sombra-suave)"><rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="12" fill="#e7e5e0"/></g>',
     f'<path d="M{bx+14} {by+52} L{bx+20} {by+14} Q{bx+22} {by+8} {bx+30} {by+8} L{bx+300} {by+8} Q{bx+308} {by+8} {bx+310} {by+14} L{bx+316} {by+52} Z" fill="#fff"/>',
     simbolo_g(TINTA, bx + 34, by + 22, 16), texto(bx + 60, by + 35, 'Motorigen · Motores diésel importados', 13, 500, '#2b2e32', 0, fam='Barlow'),
     texto(bx + 296, by + 35, '×', 15, 500, '#7a7d80', 0, fam='Barlow'),
     texto(bx + 340, by + 35, 'Nueva pestaña', 13, 400, '#7a7d80', 0, fam='Barlow'),
     f'<rect x="{bx}" y="{by+52}" width="{bw}" height="44" fill="#fff"/>',
     f'<rect x="{bx+90}" y="{by+60}" width="{bw-180}" height="28" rx="14" fill="#efede8"/>',
     texto(bx + 112, by + 79, 'motorigen.com', 13.5, 500, '#2b2e32', 0, fam='Barlow'),
     f'<rect x="{bx}" y="{by+96}" width="{bw}" height="{bh-96}" fill="{TINTA}"/>',
     f'<rect x="{bx}" y="{by+96}" width="{bw}" height="{bh-96}" filter="url(#ruido)" opacity=".25"/>']
g, h = compacto_g(PAPEL, bx + 40, by + 126, 170); p.append(g)
xx = bx + 418
for et in ['Motores', 'Repuestos', 'Buscador', 'Talleres aliados']:
    p.append(texto(xx, by + 146, et, 13.5, 500, '#d6d8da', 0, fam='Barlow'))
    xx += medir(et, 'Barlow-Medium.ttf', 13.5) + 30
p.append(f'<path d="{placa(bx+bw-170, by+124, 130, 34, 9, 4)}" fill="none" stroke="{PAPEL}" stroke-width="1.4"/>')
p.append(texto(bx + bw - 105, by + 146, 'Registrar mi taller', 12.5, 600, PAPEL, 0, fam='Barlow', anchor='middle'))
p.append(texto(bx + 60, by + 268, 'Original desde su origen.', 52, 700, PAPEL, 0.5))
p.append(texto(bx + 62, by + 306, 'Motores diésel importados, cada uno con su hoja de vida:', 17, 400, '#c7cacd', 0, fam='Barlow'))
p.append(texto(bx + 62, by + 330, 'de dónde viene, cómo arranca y qué papeles lleva.', 17, 400, '#c7cacd', 0, fam='Barlow'))
p.append(f'<path d="{placa(bx+60, by+362, 400, 52, 12, 6)}" fill="#fff"/>')
p.append(texto(bx + 84, by + 394, 'Escriba el serial o el VIN', 15, 400, '#77797c', 0, fam='Barlow'))
p.append(f'<path d="{placa(bx+470, by+362, 110, 52, 12, 6)}" fill="{PAPEL}"/>')
p.append(texto(bx + 525, by + 394, 'Buscar', 15, 700, TINTA, 0.3, anchor='middle'))
# la placa en miniatura, a la derecha
mx, my, mw, mh = bx + 640, by + 220, 290, 168
p.append(f'<g filter="url(#sombra)"><path d="{placa(mx, my, mw, mh, 28, 6)}" fill="url(#aluminio)"/></g>')
p.append(recortado(placa(mx, my, mw, mh, 28, 6), f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" filter="url(#vetas)" opacity=".5"/>'))
g, h = logo_h_g('#202428', mx + 32, my + 22, 150, sombra='#ffffff'); p.append(g)
p.append(f'<line x1="{mx+20}" y1="{my+66}" x2="{mx+mw-20}" y2="{my+66}" stroke="#4e555c"/>')
p.append(texto(mx + 24, my + 92, 'N.º DE SERIE', 7.5, 600, '#3b4147', 1.2))
p.append(texto(mx + 24, my + 110, '00000000', 13, 700, '#1c2024', 0.6))
p.append(texto(mx + 24, my + 134, 'ORIGEN', 7.5, 600, '#3b4147', 1.2))
p.append(texto(mx + 24, my + 152, 'EE. UU.', 13, 700, '#1c2024', 0.6))
p.append(f'<rect x="{mx+190}" y="{my+80}" width="74" height="74" fill="#e3e6e8"/>' + qr(mx + 194, my + 84, 66))
seccion('5', 'En la página y en la pestaña.', ''.join(p), fondo='#DCD9D2', nota='El símbolo en la pestaña del navegador, y la frase con el buscador en la portada.')

# 6 · La estiba ---------------------------------------------------------------
p = ['<rect width="1120" height="620" fill="#b9b4aa"/>', '<rect width="1120" height="620" filter="url(#ruido)" opacity=".3"/>',
     '<rect x="0" y="530" width="1120" height="90" fill="#8f8a81"/>']
cx, cy, cw, ch = 210, 90, 700, 440
p.append(f'<g filter="url(#sombra)"><rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" fill="#c8a675"/></g>')
for i in range(5):
    y = cy + i * ch / 5
    p.append(f'<rect x="{cx}" y="{n(y)}" width="{cw}" height="{n(ch/5)}" fill="{["#c9a877","#c19f6c","#cdae7f","#c4a372","#c7a674"][i]}"/>')
    p.append(f'<rect x="{cx}" y="{n(y)}" width="{cw}" height="{n(ch/5)}" filter="url(#madera)" opacity=".8"/>')
    p.append(f'<rect x="{cx}" y="{n(y + ch/5 - 2)}" width="{cw}" height="2.5" fill="#5e4528" opacity=".45"/>')
for xx in (cx, cx + cw - 46):
    p.append(f'<rect x="{xx}" y="{cy}" width="46" height="{ch}" fill="#b8955f"/><rect x="{xx}" y="{cy}" width="46" height="{ch}" filter="url(#madera)" opacity=".9"/>')
g, h = logo_h_g('#1a1b1c', cx + 110, cy + 110, 480)
p.append(f'<g filter="url(#pintura)" opacity=".9">{g}')
p.append(texto(cx + 110, cy + 300, 'ORIGEN: EE. UU.', 30, 700, '#1a1b1c', 3))
p.append(texto(cx + 110, cy + 345, 'N.º DE SERIE 00000000 · ESTE LADO ARRIBA', 20, 600, '#1a1b1c', 2) + '</g>')
seccion('6', 'En la estiba, al llegar.', ''.join(p), nota='Pintado con plantilla en la caja de cada motor: la importación también lleva la marca.')

html = f'''<!doctype html><html lang="es"><meta charset="utf-8"><title>Motorigen · el logo en sus usos</title>
<style>
@font-face{{font-family:'Barlow Semi Condensed';font-weight:500;src:url({LETRAS_URL}BarlowSemiCondensed-Medium.ttf)}}
@font-face{{font-family:'Barlow Semi Condensed';font-weight:600;src:url({LETRAS_URL}BarlowSemiCondensed-SemiBold.ttf)}}
@font-face{{font-family:'Barlow Semi Condensed';font-weight:700;src:url({LETRAS_URL}BarlowSemiCondensed-Bold.ttf)}}
@font-face{{font-family:'Barlow';font-weight:400;src:url({LETRAS_URL}Barlow-Regular.ttf)}}
@font-face{{font-family:'Barlow';font-weight:500;src:url({LETRAS_URL}Barlow-Medium.ttf)}}
@font-face{{font-family:'Barlow';font-weight:600;src:url({LETRAS_URL}Barlow-SemiBold.ttf)}}
@font-face{{font-family:'Barlow';font-weight:700;src:url({LETRAS_URL}Barlow-Bold.ttf)}}
body{{margin:0;background:#cfccc5;font-family:'Barlow',sans-serif;color:{TINTA}}}
section{{width:1200px;padding:34px 40px 40px;box-sizing:border-box;background:#F3F1EC;margin:0 0 24px}}
header{{display:flex;align-items:baseline;gap:14px;margin:0 0 18px}}
header span{{font:700 15px 'Barlow Semi Condensed';background:{TINTA};color:{PAPEL};padding:3px 9px 2px;clip-path:polygon(7px 0,100% 0,100% 100%,0 100%,0 7px)}}
header h2{{font:700 30px 'Barlow Semi Condensed';margin:0;letter-spacing:.2px}}
header p{{margin:0 0 0 auto;font:500 14px 'Barlow';color:#55585c;max-width:520px;text-align:right}}
svg{{display:block}}
</style>{''.join(secciones)}</html>'''
# Solo escribe la página cuando se corre directo: conceptos.py la importa para
# usar sus piezas (los filtros, los remaches, el texto) sin repetirlas.
if __name__ == '__main__':
    destino = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tempfile.gettempdir(), 'motorigen-usos.html')
    open(destino, 'w', encoding='utf-8').write(html)
    print(destino)
    print('ok', len(secciones))
