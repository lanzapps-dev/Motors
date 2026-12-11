# El logo de Motorigen, «la placa de origen», en trazos SVG (sin depender de la letra).
# Unidades: las de la letra (1000 por eme). Todo sale en coordenadas absolutas.
import os, sys, math
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from kern import tabla_kern, kern

LETRAS = os.path.join(AQUI, '..', 'letras', '')

class Fuente:
    def __init__(self, archivo):
        self.f = TTFont(LETRAS + archivo)
        self.gs = self.f.getGlyphSet()
        self.cm = self.f.getBestCmap()
        self.kt = tabla_kern(self.f)
        self.cap = self.f['OS/2'].sCapHeight

    def glifo(self, letra):
        return self.cm[ord(letra)]

    def trazo(self, letra, x, base, s):
        pen = SVGPathPen(self.gs, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
        tp = TransformPen(pen, (s, 0, 0, -s, x, base))
        self.gs[self.glifo(letra)].draw(tp)
        return pen.getCommands()

    def avance(self, letra):
        return self.gs[self.glifo(letra)].width

    def linea(self, texto, x=0, base=0, s=1.0, track=0, propios=None):
        """Devuelve (d, ancho). propios: {índice: función(x, base, s) -> (d, avance)}."""
        partes, pos = [], x
        for i, letra in enumerate(texto):
            if propios and i in propios:
                d, av = propios[i](pos, base, s)
            elif letra == ' ':
                d, av = '', self.avance(' ')
            else:
                d, av = self.trazo(letra, pos, base, s), self.avance(letra)
            partes.append(d)
            pos += av * s
            if i < len(texto) - 1:
                sig = texto[i + 1]
                if letra != ' ' and sig != ' ':
                    pos += kern(self.f, self.kt, self.glifo(letra), self.glifo(sig)) * s
                pos += track * s
        return ' '.join(p for p in partes if p), pos - x

    def ancho(self, texto, s=1.0, track=0):
        return self.linea(texto, 0, 0, s, track)[1]

NOMBRE = Fuente('BarlowSemiCondensed-Bold.ttf')
DESCRIPTOR = Fuente('BarlowSemiCondensed-SemiBold.ttf')

def n(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')

# La O del origen: la O de Barlow Semi Condensed Bold, rehecha con arcos (r 210 y 80
# calcan la de la letra) y la esquina de arriba a la izquierda cortada a 45 grados.
O_AVANCE = 547
def o_del_origen(x, base, s, corte=220, r=210, ri=80):
    top = base - 708 * s
    X0, X1, Y0, Y1 = x + 41 * s, x + 506 * s, top, top + 717 * s
    x0, x1, y0, y1 = x + 182 * s, x + 365 * s, top + 121 * s, top + 596 * s
    c, ci, R, Ri = corte * s, (corte - 77) * s, r * s, ri * s
    ext = (f"M{n(X0+c)} {n(Y0)}L{n(X1-R)} {n(Y0)}A{n(R)} {n(R)} 0 0 1 {n(X1)} {n(Y0+R)}"
           f"L{n(X1)} {n(Y1-R)}A{n(R)} {n(R)} 0 0 1 {n(X1-R)} {n(Y1)}L{n(X0+R)} {n(Y1)}"
           f"A{n(R)} {n(R)} 0 0 1 {n(X0)} {n(Y1-R)}L{n(X0)} {n(Y0+c)}Z")
    # El corte de adentro va paralelo al de afuera (x + y = K). Como la O es
    # angosta, ese corte no alcanza el tramo recto de arriba del hueco: se
    # cruza con la curva de arriba a la derecha. Si el trazo siguiera hasta
    # el borde de arriba, quedaba una astilla clara entre la recta y la curva
    # (se veía en la captura ampliada, 11 dic 2026). Por eso el hueco se
    # cierra en el punto P donde el corte toca la curva.
    K = x0 + ci + y0
    cx, cy = x1 - Ri, y0 + Ri
    if x0 + ci <= cx:
        arriba = f"M{n(x0+ci)} {n(y0)}"
        cierre = f"A{n(Ri)} {n(Ri)} 0 0 0 {n(cx)} {n(y0)}L{n(x0+ci)} {n(y0)}Z"
    else:
        d = K - cx - cy
        a = (d + math.sqrt(2 * Ri * Ri - d * d)) / 2
        px, py = cx + a, K - (cx + a)
        arriba = f"M{n(px)} {n(py)}"
        cierre = f"A{n(Ri)} {n(Ri)} 0 0 0 {n(px)} {n(py)}Z"
    inte = (f"{arriba}L{n(x0)} {n(y0+ci)}L{n(x0)} {n(y1-Ri)}A{n(Ri)} {n(Ri)} 0 0 0 {n(x0+Ri)} {n(y1)}"
            f"L{n(x1-Ri)} {n(y1)}A{n(Ri)} {n(Ri)} 0 0 0 {n(x1)} {n(y1-Ri)}L{n(x1)} {n(y0+Ri)}"
            f"{cierre}")
    return ext + inte, O_AVANCE

TRACK_NOMBRE = 40
def nombre(x=0, base=700, s=1.0):
    """MOTORIGEN con la segunda O (índice 3) cortada. Devuelve (d, ancho)."""
    return NOMBRE.linea('MOTORIGEN', x, base, s, TRACK_NOMBRE, {3: o_del_origen})

ANCHO_NOMBRE = nombre()[1]

def descriptor(texto='MOTORES DIÉSEL IMPORTADOS', x=0, base=0, ancho=None, s=0.25):
    """El descriptor, justificado al ancho pedido repartiendo el espacio entre letras."""
    natural = DESCRIPTOR.ancho(texto, s, 0)
    huecos = len(texto) - 1
    track = ((ancho - natural) / huecos) / s if ancho else 120
    return DESCRIPTOR.linea(texto, x, base, s, track)

def placa(x, y, w, h, corte, r):
    """La placa: un rectángulo con la esquina de arriba a la izquierda cortada."""
    return (f"M{n(x+corte)} {n(y)}L{n(x+w-r)} {n(y)}A{n(r)} {n(r)} 0 0 1 {n(x+w)} {n(y+r)}"
            f"L{n(x+w)} {n(y+h-r)}A{n(r)} {n(r)} 0 0 1 {n(x+w-r)} {n(y+h)}L{n(x+r)} {n(y+h)}"
            f"A{n(r)} {n(r)} 0 0 1 {n(x)} {n(y+h-r)}L{n(x)} {n(y+corte)}Z")

def simbolo(x=0, y=0, lado=1000):
    """El símbolo: la placa cuadrada con la O del origen calada. Devuelve (placa, o)."""
    k = lado / 1000
    d_placa = placa(x, y, lado, lado, 245 * k, 100 * k)
    s = 1.06 * k
    ox = x + (lado - 465 * s) / 2 - 41 * s
    base = y + (lado - 717 * s) / 2 + 708 * s
    d_o, _ = o_del_origen(ox, base, s)
    return d_placa, d_o

def svg(contenido, vb, ancho=None, alto=None, titulo='Motorigen'):
    tam = (f' width="{n(ancho)}"' if ancho else '') + (f' height="{n(alto)}"' if alto else '')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{tam} role="img" aria-label="{titulo}">'
            f'<title>{titulo}</title>{contenido}</svg>')

from fontTools.pens.boundsPen import BoundsPen

def lados(fuente, letra):
    """Lo que sobra a la izquierda y a la derecha de la tinta de una letra."""
    bp = BoundsPen(fuente.gs); fuente.gs[fuente.glifo(letra)].draw(bp)
    x0, _, x1, _ = bp.bounds
    return x0, fuente.avance(letra) - x1

TEXTO_DESC = 'MOTORES DIÉSEL IMPORTADOS'
S_DESC = 0.25

def bloque(x0, base_nombre, base_desc):
    """El nombre y, debajo, el descriptor con su tinta del mismo ancho que la del nombre."""
    d_nom, w = nombre(x0, base_nombre, 1.0)
    iz_n, de_n = lados(NOMBRE, 'M')[0], lados(NOMBRE, 'N')[1]
    iz_d, de_d = lados(DESCRIPTOR, 'M')[0] * S_DESC, lados(DESCRIPTOR, 'S')[1] * S_DESC
    tinta = w - iz_n - de_n
    d_desc, _ = descriptor(TEXTO_DESC, x0 + iz_n - iz_d, base_desc, ancho=tinta + iz_d + de_d, s=S_DESC)
    return d_nom, d_desc, w

def horizontal(tinta='#15181C'):
    """Símbolo a la izquierda; el nombre y, debajo, «MOTORES DIÉSEL IMPORTADOS»."""
    lado = 1000
    pl, o = simbolo(0, 0, lado)
    x0 = lado + 0.30 * lado
    d_nom, d_desc, w = bloque(x0, 700, 1000)
    cont = (f'<path fill="{tinta}" fill-rule="evenodd" d="{pl}{o}"/>'
            f'<path fill="{tinta}" fill-rule="evenodd" d="{d_nom}"/><path fill="{tinta}" d="{d_desc}"/>')
    return cont, x0 + w, 1000

def compacto(tinta='#15181C'):
    """Sin el descriptor, solo para tamaños chicos: ahí lo dice el texto de al lado."""
    lado = 820
    pl, o = simbolo(0, -60, lado)
    x0 = lado + 0.28 * lado
    d_nom, w = nombre(x0, 700, 1.0)
    cont = (f'<path fill="{tinta}" fill-rule="evenodd" d="{pl}{o}"/>'
            f'<path fill="{tinta}" fill-rule="evenodd" d="{d_nom}"/>')
    return cont, x0 + w, 700

def vertical(tinta='#15181C'):
    lado = 1100
    _, w = nombre(0, 0, 1.0)
    pl, o = simbolo((w - lado) / 2, 0, lado)
    base_nom = lado + 260 + 700
    d_nom, d_desc, w = bloque(0, base_nom, base_nom + 330)
    cont = (f'<path fill="{tinta}" fill-rule="evenodd" d="{pl}{o}"/>'
            f'<path fill="{tinta}" fill-rule="evenodd" d="{d_nom}"/><path fill="{tinta}" d="{d_desc}"/>')
    return cont, w, base_nom + 330

if __name__ == '__main__':
    salida = os.path.join(AQUI, '..', 'propuesta', '')
    os.makedirs(salida, exist_ok=True)
    c, w, h = horizontal()
    m = 120
    open(salida + 'motorigen-horizontal.svg', 'w').write(svg(c, f'{-m} {-m} {n(w+2*m)} {n(h+2*m)}'))
    c, w, h = compacto()
    open(salida + 'motorigen-compacto.svg', 'w').write(svg(c, f'{-m} {-m-60} {n(w+2*m)} {n(h+2*m+60)}'))
    c, w, h = vertical()
    open(salida + 'motorigen-vertical.svg', 'w').write(svg(c, f'{-m} {-m} {n(w+2*m)} {n(h+2*m)}'))
    pl, o = simbolo(0, 0, 1000)
    open(salida + 'motorigen-simbolo.svg', 'w').write(svg(f'<path fill="#15181C" fill-rule="evenodd" d="{pl}{o}"/>', '-40 -40 1080 1080'))
    d_nom, w = nombre(0, 700, 1.0)
    open(salida + 'motorigen-nombre.svg', 'w').write(svg(f'<path fill="#15181C" fill-rule="evenodd" d="{d_nom}"/>', f'-60 -60 {n(w+120)} 840'))
    print('ok', round(ANCHO_NOMBRE))
