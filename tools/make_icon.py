#!/usr/bin/env python3
"""Programmsymbol von Help2Text: links ein Hilfebuch mit Fragezeichen, rechts
ein beschriebenes Blatt mit Stift, dazwischen ein Pfeil - in den 16
GEOS-Farben auf durchsichtigem Grund. Erzeugt Help2Text/h2icon.goh (64x40,
48x30, 32x20, 15x15), icon/help2text-64x40.pcx zum Nachbearbeiten im
Icon-Editor und icon/vorschau.png.   Aufruf: python3 tools/make_icon.py"""
import os
from PIL import Image, ImageDraw

here = os.path.dirname(os.path.abspath(__file__))
GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,255),(255,255,85),(255,255,255)]
T = 16                                      # durchsichtig
BLACK, BLUE, GREEN, BROWN, GRAY, DGRAY, LBLUE, LRED, YELLOW, WHITE = 0, 1, 2, 6, 7, 8, 9, 12, 14, 15

FRAGE = [".####.", "##..##", "....##", "...##.", "..##..", "..##..", "......", "..##..", "..##.."]
FRAGE_K = [".##.", "#..#", "..#.", "..#.", "....", "..#."]


def muster(d, m, x, y, f, k=1):
    """Pixelmuster zeichnen, k-fach vergroessert"""
    for j, z in enumerate(m):
        for i, c in enumerate(z):
            if c == '#':
                d.rectangle([x + i * k, y + j * k, x + i * k + k - 1, y + j * k + k - 1], fill=f)


def buch(d, x, y, w, h):
    """Hilfebuch: blauer Einband, Ruecken links, Seiten unten"""
    d.rectangle([x, y, x + w, y + h], fill=LBLUE, outline=BLACK)
    d.rectangle([x + 1, y + h - 3, x + w - 1, y + h - 1], fill=WHITE)
    d.line([x + 1, y + h - 4, x + w, y + h - 4], fill=BLACK)
    d.rectangle([x + 1, y + 1, x + max(1, w // 9), y + h - 5], fill=BLUE)


def blatt(d, x, y, w, h, e, schritt):
    """Blatt mit Eselsohr der Groesse e und Textzeilen"""
    d.polygon([(x, y), (x + w - e, y), (x + w, y + e), (x + w, y + h), (x, y + h)], fill=WHITE, outline=BLACK)
    d.polygon([(x + w - e, y), (x + w - e, y + e), (x + w, y + e)], fill=GRAY, outline=BLACK)
    for n, j in enumerate(range(y + e + 2, y + h - 1, schritt)):
        d.line([x + 3, j, x + w - 3 - (n % 3 == 2) * (w // 3), j], fill=LRED if n == 0 else DGRAY)


def pfeil(d, x, y, l, r):
    d.rectangle([x, y - r // 3, x + l - r, y + r // 3], fill=GREEN)
    d.polygon([(x + l - r, y - r), (x + l, y), (x + l - r, y + r)], fill=GREEN)


def stift(d, x, y, l, b):
    """Stift von rechts oben nach links unten, Spitze bei x, y"""
    for i in range(b):
        d.line([x + 2 + i, y - 2, x + l + i, y - l], fill=YELLOW)
    d.line([x + 1, y - 2, x + l - 1, y - l], fill=BLACK)
    d.line([x + 2 + b, y - 2, x + l + b, y - l], fill=BLACK)
    d.line([x + l, y - l - 1, x + l + b, y - l - 1], fill=LRED)
    d.line([x, y, x + 2, y - 2], fill=BLACK)
    d.line([x, y, x + 1 + b, y - 1], fill=BLACK)


def bild(W, H):
    im = Image.new('P', (W, H), T)
    d = ImageDraw.Draw(im)
    if W == 64:
        buch(d, 1, 4, 22, 31); muster(d, FRAGE, 7, 7, WHITE, 2)
        pfeil(d, 25, 19, 10, 5)
        blatt(d, 37, 2, 22, 35, 6, 4); stift(d, 47, 32, 13, 3)
    elif W == 48:
        buch(d, 0, 3, 17, 23); muster(d, FRAGE, 6, 7, WHITE)
        pfeil(d, 19, 14, 8, 4)
        blatt(d, 28, 1, 17, 27, 5, 4); stift(d, 36, 24, 9, 2)
    elif W == 32:
        buch(d, 0, 2, 12, 16); muster(d, FRAGE_K, 5, 5, WHITE)
        pfeil(d, 13, 9, 6, 3)
        blatt(d, 19, 1, 12, 17, 3, 3)
    else:
        blatt(d, 5, 0, 9, 13, 3, 3)
        buch(d, 0, 4, 8, 10); muster(d, FRAGE_K[:4] + FRAGE_K[5:], 3, 5, WHITE)
    return im


def data(im):
    """je Zeile: Maske (1 Bit), dann Farben (4 Bit)"""
    W, H = im.size
    out = []
    for y in range(H):
        row = [im.getpixel((x, y)) for x in range(W)]
        for x in range(0, W, 8):
            out.append(sum(0x80 >> k for k in range(8) if x + k < W and row[x + k] != T))
        row = [0 if v == T else v for v in row] + [0]
        out += [(row[x] << 4) | row[x + 1] for x in range(0, W, 2)]
    return out


SIZES = [('H2TLargeIconMoniker', 'large', 'icon', bild(64, 40)),
         ('H2TSmallIconMoniker', 'standard', 'icon', bild(48, 30)),
         ('H2TTinyIconMoniker', 'tiny', 'icon', bild(32, 20)),
         ('H2TMiniIconMoniker', 'tiny', 'tool', bild(15, 15))]
txt = '/* Erzeugt von tools/make_icon.py - Hilfebuch wird zum Textblatt */\n\n'
for name, size, style, im in SIZES:
    dat, (W, H) = data(im), im.size
    txt += ('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n'
            '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
            '\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
            % (name, size, style, W, H, len(dat) + 6, W, H))
    txt += ',\n'.join('\t' + ', '.join('0x%02x' % v for v in dat[i:i + 16]) for i in range(0, len(dat), 16))
    txt += ',\n\tGSEndString()\n    }\n}\n\n'
open(os.path.join(here, '..', 'Help2Text', 'h2icon.goh'), 'w').write(txt)


def rgb(im, bg, z):
    o = Image.new('RGB', im.size, bg)
    for y in range(im.height):
        for x in range(im.width):
            if im.getpixel((x, y)) != T:
                o.putpixel((x, y), GEOS[im.getpixel((x, y))])
    return o.resize((im.width * z, im.height * z), Image.NEAREST)


big = SIZES[0][3]
pcx = Image.new('P', big.size)
pcx.putpalette(sum(map(list, GEOS), []) + [0] * 720)
pcx.putdata([15 if v == T else v for v in big.getdata()])
pcx.save(os.path.join(here, '..', 'icon', 'help2text-64x40.pcx'))
prev = Image.new('RGB', (680, 180), (170, 170, 170))
x = 10
for _, _, _, im in SIZES:
    prev.paste(rgb(im, (170, 170, 170), 4), (x, 10)); x += im.width * 4 + 15
prev.save(os.path.join(here, '..', 'icon', 'vorschau.png'))
