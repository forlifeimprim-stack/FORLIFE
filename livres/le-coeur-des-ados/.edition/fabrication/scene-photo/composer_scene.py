"""Compose la scène photo de la piste B (photos réelles Freepik) : porte entrouverte,
main du parent, ado de dos, lettre au cœur. Sortie : PNG 300 ppp pour 140 x 120 mm."""
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
Image.MAX_IMAGE_PIXELS = None

LARGEUR, HAUTEUR = 1654, 1417
TEINTES = [(0.0, (22, 7, 6)), (0.30, (74, 26, 23)), (0.62, (190, 120, 40)), (0.85, (236, 190, 110)), (1.0, (255, 245, 225))]

def virage(rgb):
    """Ramène chaque photo à la palette bordeaux, ocre, crème du livre, pour fondre les sources."""
    lum = (rgb[..., 0] * 0.299 + rgb[..., 1] * 0.587 + rgb[..., 2] * 0.114) / 255.0
    out = np.zeros(rgb.shape[:2] + (3,), float)
    for (p0, c0), (p1, c1) in zip(TEINTES, TEINTES[1:]):
        m = (lum >= p0) & (lum <= p1)
        t = ((lum - p0) / (p1 - p0))[m][:, None]
        out[m] = np.array(c0) * (1 - t) + np.array(c1) * t
    return out

def calque(png, gain=1.0):
    im = np.asarray(Image.open(png).convert("RGBA")).astype(float)
    rgb = np.clip(im[..., :3] * gain, 0, 255)
    return virage(rgb), im[..., 3] / 255.0

def poser(fond, rgb, alpha, x, y):
    h, w = alpha.shape
    x0, y0 = max(x, 0), max(y, 0)
    x1, y1 = min(x + w, fond.shape[1]), min(y + h, fond.shape[0])
    a = alpha[y0 - y:y1 - y, x0 - x:x1 - x][..., None]
    fond[y0:y1, x0:x1] = fond[y0:y1, x0:x1] * (1 - a) + rgb[y0 - y:y1 - y, x0 - x:x1 - x] * a

def redim(png, largeur, sortie, ecrase=1.0, boite=None):
    im = Image.open(png).convert("RGBA")
    if boite: im = im.crop(boite)
    h = int(im.height * largeur / im.width * ecrase)
    im.resize((largeur, h), Image.LANCZOS).save(sortie)
    return sortie

# fond : porte entrouverte, rai de lumière
porte = Image.open("/tmp/stock/porte.jpg").convert("RGB")
lf = int(porte.height * LARGEUR / HAUTEUR)
x0 = 5142 - int(0.66 * lf)
porte = porte.crop((x0, 0, x0 + lf, porte.height)).resize((LARGEUR, HAUTEUR), Image.LANCZOS)
p = np.asarray(porte).astype(float)
# la lumière d'origine est bleue : on prend le maximum des canaux pour garder son intensité
lum = p.max(axis=2, keepdims=True).repeat(3, axis=2)
fond = virage(np.clip(lum * 1.25 + 10, 0, 255))

# main du parent posée sur le chant de la porte, venue du côté éclairé
redim("/tmp/compo/main.png", 430, "/tmp/compo/m.png", boite=(0, 100, 1100, 800))
brut = np.asarray(Image.open("/tmp/compo/m.png").convert("RGBA")).astype(float)
rgb, a = calque("/tmp/compo/m.png", 0.95)
# on retire la poignée noire que tient la main dans la photo d'origine
noir = brut[..., :3].max(axis=2) < 70
a = a * ~ndimage.binary_dilation(noir, iterations=2)
etiquettes, n = ndimage.label(a > 0.1)
tailles = ndimage.sum(np.ones_like(a), etiquettes, range(1, n + 1))
a = a * (etiquettes == 1 + int(np.argmax(tailles)))
a[:int(0.371 * a.shape[0]), :int(0.145 * a.shape[1])] = 0  # reflet du bord de la poignée, collé au pouce
xm, ym = int(0.5435 * LARGEUR), int(0.29 * HAUTEUR)
# le bras repart dans l'entrebâillement : il disparaît derrière le chambranle
bord = int(0.680 * LARGEUR) - xm
fondu = np.clip((bord - np.arange(a.shape[1])) / 25.0, 0, 1)[None, :]
poser(fond, rgb, a * fondu, xm, ym)

# lettre au cœur dans la lumière, au sol
carte = np.asarray(Image.open("/tmp/compo/carte.png").convert("RGBA")).copy()
plein = ndimage.binary_fill_holes(carte[..., 3] > 40)
carte[..., 3] = np.where(plein, 255, 0)
Image.fromarray(carte).filter(ImageFilter.SMOOTH).save("/tmp/compo/carte-pleine.png")
redim("/tmp/compo/carte-pleine.png", 560, "/tmp/compo/c.png", ecrase=0.55)
c = np.asarray(Image.open("/tmp/compo/c.png").convert("RGBA")).astype(float)
rgb = virage(np.clip(c[..., :3] * 1.05, 0, 255))
rouge = ((c[..., 0] - c[..., 1]) > 45)[..., None]
rgb = np.where(rouge, np.array([168, 50, 45]) * (c[..., :3].mean(axis=2, keepdims=True) / 200) + 20, rgb)
poser(fond, rgb, c[..., 3] / 255.0, int(0.47 * LARGEUR), int(0.80 * HAUTEUR))

# ado de dos, au premier plan, en contre-jour
redim("/tmp/compo/ado.png", 900, "/tmp/compo/a.png", boite=(250, 0, 1550, 1800))
im = np.asarray(Image.open("/tmp/compo/a.png").convert("RGBA")).astype(float)
h, w = im.shape[:2]
# éclairage : sombre à gauche, lumière chaude qui vient de la porte, à droite
rampe = np.linspace(0.32, 0.75, w)[None, :, None]
rgb = virage(np.clip(im[..., :3] * rampe, 0, 255))
poser(fond, rgb, im[..., 3] / 255.0, int(0.03 * LARGEUR), HAUTEUR - int(h * 0.78))

# fondu vers le bordeaux du plat en haut, pour que le titre respire
haut = int(0.22 * HAUTEUR)
t = np.linspace(1, 0, haut)[:, None, None]
fond[:haut] = fond[:haut] * (1 - t) + np.array([74, 26, 23]) * t
Image.fromarray(np.clip(fond, 0, 255).astype(np.uint8)).save(sys.argv[1], dpi=(300, 300))
