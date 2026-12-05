"""Fond raster de la couverture complète (plat 4, dos, plat 1) à 300 ppp, fonds perdus compris.
Le texte est posé ensuite en vectoriel par couverture.py."""
import sys
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance

PPP = 300
MM = PPP / 25.4
LARGEUR_PLAT, HAUTEUR, FONDS_PERDUS = 140, 210, 3


def construire(source, dos_mm, sortie):
    w_plat = round((LARGEUR_PLAT + FONDS_PERDUS) * MM)
    w_dos = round(dos_mm * MM)
    h = round((HAUTEUR + 2 * FONDS_PERDUS) * MM)
    photo = Image.open(source).convert("RGB")
    echelle = max(w_plat / photo.width, h / photo.height)
    photo = photo.resize((round(photo.width * echelle), round(photo.height * echelle)), Image.LANCZOS)
    x0 = (photo.width - w_plat) // 2
    photo = photo.crop((x0, photo.height - h, x0 + w_plat, photo.height))
    photo = photo.filter(ImageFilter.UnsharpMask(radius=3, percent=70, threshold=2))

    # Haut assombri pour le nom de l'auteur ; bas fondu vers un noir chaud pour le titre (piste « chemin »).
    px = np.asarray(photo).astype(np.float32)
    y = np.linspace(0, 1, h)[:, None, None]
    noir = np.array([11, 8, 5], np.float32)
    voile_haut = np.clip(1 - y / 0.24, 0, 1) ** 0.9 * 0.82
    px = px * (1 - voile_haut) + noir * voile_haut
    voile_bas = np.clip((y - 0.56) / 0.40, 0, 1) ** 1.25 * 0.94
    px = px * (1 - voile_bas) + noir * voile_bas
    rng = np.random.default_rng(7)
    px += rng.normal(0, 2.2, px.shape)
    face = Image.fromarray(np.clip(px, 0, 255).astype(np.uint8))

    # Plat 4 : la même scène, très floutée et assombrie (lueur dorée discrète en haut).
    dos_photo = face.transpose(Image.FLIP_LEFT_RIGHT).filter(ImageFilter.GaussianBlur(80))
    dos_photo = ImageEnhance.Brightness(dos_photo).enhance(0.36)
    p4 = np.asarray(dos_photo).astype(np.float32) * 0.8 + noir * 0.2
    p4 += rng.normal(0, 1.6, p4.shape)
    plat4 = Image.fromarray(np.clip(p4, 0, 255).astype(np.uint8))

    haut = np.array([24, 17, 10], np.float32)
    bas = np.array([10, 7, 4], np.float32)
    dos = (haut * (1 - y) + bas * y) * np.ones((h, w_dos, 1), np.float32)
    dos += rng.normal(0, 1.4, dos.shape)
    dos_img = Image.fromarray(np.clip(dos, 0, 255).astype(np.uint8))

    fond = Image.new("RGB", (w_plat * 2 + w_dos, h))
    fond.paste(plat4, (0, 0))
    fond.paste(dos_img, (w_plat, 0))
    fond.paste(face, (w_plat + w_dos, 0))
    fond.save(sortie, quality=94, dpi=(PPP, PPP))
    face.save(sortie.replace(".jpg", "-plat1.jpg"), quality=92, dpi=(PPP, PPP))
    return fond.size


if __name__ == "__main__":
    print(construire(sys.argv[1], float(sys.argv[2]), sys.argv[3]))
