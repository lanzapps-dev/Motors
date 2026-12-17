"""Una imagen por opción del inicio: su nombre, lo que la distingue y su
primera pantalla en el computador y en el celular, lado a lado. Lee las fotos
que saca inicio_imagenes.cjs y deja opcion-a.png, opcion-b.png y opcion-c.png
en marca/propuesta/inicio/.

Uso: python3 inicio_imagenes.py [carpeta de las fotos]
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
LETRAS = os.path.join(AQUI, '..', 'letras')
SALIDA = os.path.join(AQUI, '..', 'propuesta', 'inicio')
FOTOS = sys.argv[1] if len(sys.argv) > 1 else '/tmp/motorigen-inicio'

F_TITULO = ImageFont.truetype(os.path.join(LETRAS, 'BarlowSemiCondensed-Bold.ttf'), 60)
F_TEXTO = ImageFont.truetype(os.path.join(LETRAS, 'Barlow-Medium.ttf'), 29)
F_NOTA = ImageFont.truetype(os.path.join(LETRAS, 'Barlow-SemiBold.ttf'), 24)
GRAFITO, TEXTO2, MESA, MARCO = (21, 24, 28), (90, 97, 105), (217, 214, 207), (14, 16, 19)

# Lo mismo que dice el mando de la página (OPCIONES, en inicio_opciones.py).
OPCIONES = [
    ('a', 'A · El tablero.', 'De noche, como el tablero de un camión: el radar gira y cada punto se enciende '
     'al pasar el haz; cada motor hace la prueba de luces al aparecer.'),
    ('b', 'B · El origen.', 'De día y con aire: el viaje de un motor se dibuja una vez, de Florida a Medellín, '
     'donde se prende su luz.'),
    ('c', 'C · La vitrina.', 'Blanca, los motores primero: cada uno prende su luz al aparecer, y el serial se '
     'escribe solo en la consulta.'),
]
MARGEN, ENTRE, ALTO = 72, 64, 1000


def redondear(im, radio):
    mascara = Image.new('L', im.size, 0)
    ImageDraw.Draw(mascara).rounded_rectangle((0, 0, im.size[0] - 1, im.size[1] - 1), radio, fill=255)
    out = Image.new('RGBA', im.size, (0, 0, 0, 0))
    out.paste(im, (0, 0), mascara)
    return out


def sombra(lienzo, caja, radio):
    x0, y0, x1, y1 = caja
    s = Image.new('L', lienzo.size, 0)
    ImageDraw.Draw(s).rounded_rectangle((x0, y0 + 14, x1, y1 + 14), radio, fill=70)
    lienzo.paste(Image.new('RGBA', lienzo.size, (0, 0, 0, 255)), (0, 0), s.filter(ImageFilter.GaussianBlur(26)))


def partir(texto, fuente, ancho):
    d, lineas, linea = ImageDraw.Draw(Image.new('RGB', (10, 10))), [], ''
    for palabra in texto.split():
        prueba = (linea + ' ' + palabra).strip()
        if d.textlength(prueba, font=fuente) <= ancho:
            linea = prueba
        else:
            lineas.append(linea)
            linea = palabra
    return lineas + [linea]


def imagen(op, titulo, explica):
    comp = Image.open(os.path.join(FOTOS, f'{op}-computador.png')).convert('RGBA')
    cel = Image.open(os.path.join(FOTOS, f'{op}-celular.png')).convert('RGBA')
    ancho_comp = round(ALTO * comp.size[0] / comp.size[1])
    comp = comp.resize((ancho_comp, ALTO), Image.LANCZOS)
    borde = 12
    alto_cel = ALTO - 2 * borde
    ancho_cel = round(alto_cel * cel.size[0] / cel.size[1])
    cel = cel.resize((ancho_cel, alto_cel), Image.LANCZOS)
    ancho = MARGEN + ancho_comp + ENTRE + ancho_cel + 2 * borde + MARGEN
    lineas = partir(explica, F_TEXTO, ancho - 2 * MARGEN)
    cabeza = MARGEN + 80 + len(lineas) * 40 + 44
    lienzo = Image.new('RGBA', (ancho, cabeza + ALTO + MARGEN), MESA + (255,))
    d = ImageDraw.Draw(lienzo)
    d.text((MARGEN, MARGEN - 6), titulo, font=F_TITULO, fill=GRAFITO)
    nota = 'Computador y celular · datos de muestra'
    d.text((ancho - MARGEN - d.textlength(nota, font=F_NOTA), MARGEN + 22), nota, font=F_NOTA, fill=TEXTO2)
    for i, linea in enumerate(lineas):
        d.text((MARGEN, MARGEN + 80 + 40 * i), linea, font=F_TEXTO, fill=TEXTO2)
    sombra(lienzo, (MARGEN, cabeza, MARGEN + ancho_comp, cabeza + ALTO), 18)
    lienzo.alpha_composite(redondear(comp, 18), (MARGEN, cabeza))
    x = MARGEN + ancho_comp + ENTRE
    sombra(lienzo, (x, cabeza, x + ancho_cel + 2 * borde, cabeza + ALTO), 52)
    marco = Image.new('RGBA', (ancho_cel + 2 * borde, ALTO), (0, 0, 0, 0))
    ImageDraw.Draw(marco).rounded_rectangle((0, 0, ancho_cel + 2 * borde - 1, ALTO - 1), 52, fill=MARCO + (255,))
    lienzo.alpha_composite(marco, (x, cabeza))
    lienzo.alpha_composite(redondear(cel, 40), (x + borde, cabeza + borde))
    destino = os.path.join(SALIDA, f'opcion-{op}.png')
    lienzo.convert('RGB').save(destino, optimize=True)
    print(destino, lienzo.size)


if __name__ == '__main__':
    for opcion in OPCIONES:
        imagen(*opcion)
