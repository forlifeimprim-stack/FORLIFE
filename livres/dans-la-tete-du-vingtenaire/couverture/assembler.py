#!/usr/bin/env python3
"""Assemble la couverture retenue (piste B « La fenêtre ») :
- plat4.html : 4e de couverture seule, 148 x 210 mm (pour relecture)
- couverture-complete.html : plat 4 + dos + plat 1, avec 3 mm de fond perdu

Le dos (DOS_MM) est provisoire : à recalculer avec l'imprimeur selon le papier
et le nombre de pages définitif (164 p. en lecture ; environ 0,055 mm par page
sur un 80 g bouffant donne environ 9 mm).
"""
from pathlib import Path

ICI = Path(__file__).resolve().parent
PHOTO = "/tmp/cv/src/fenetre.jpg"  # Freepik 29973180, non versionnée (voir images.md)
DOS_MM = 9
FP = 3  # fond perdu

ACCROCHE = ("« Le jour, ça va. Je ris, je réponds aux messages, je mets des statuts. "
            "La nuit, à trois heures, ma tête est un marché d’Adjamé : tout le monde "
            "parle en même temps, et personne n’écoute. »")

RESUME = [
    "Tu as entre vingt et trente ans. On te dit que ce sont les plus belles années de ta vie. "
    "Toi, tu as plutôt l’impression d’être dans une salle d’attente : le diplôme en poche et "
    "l’emploi qui ne vient pas, la famille qui compte sur toi, l’amour qui se complique, les "
    "autres qui avancent, et cette question qui revient la nuit : qui suis-je, au juste ?",
    "Ce livre te laisse d’abord parler. Il dit tout haut ce qui se passe dans ta tête : la peur "
    "de l’adulte que tu deviens, l’ado que tu n’as pas laissé derrière toi, l’argent, la solitude, "
    "le corps qu’on oublie, la foi qui vacille. Puis Kouadio Koffi Elisée te répond, comme un grand "
    "frère qui est passé par là : avec des conseils, des corrections quand il le faut, et beaucoup "
    "d’encouragement. Esprit, âme, corps, relations, travail, argent : c’est ta vie entière qui se "
    "construit maintenant.",
]

PROMESSE = "Tu n’es pas seul. Tu n’es pas en retard.<br>Et ce n’est pas fini."

BIO = ("Kouadio Koffi Elisée est moniteur d’école du dimanche à l’église CMA, entrepreneur et "
       "co-fondateur de Forlife Com, agence de communication intégrée à Bingerville (imprimerie "
       "et services de communication pour entreprises, solutions digitales, studio photo). "
       "Il est marié à Mme Kouadio, née Koffi Assena Grâce.")

CSS = """
@font-face { font-family: Fraunces; font-weight: 800; src: url('../fabrication/polices/fraunces-800.ttf'); }
@font-face { font-family: Fraunces; font-weight: 600; src: url('../fabrication/polices/fraunces-600.ttf'); }
@font-face { font-family: Fraunces; font-style: italic; src: url('../fabrication/polices/fraunces-400-italique.ttf'); }
@font-face { font-family: Garamond; src: url('../fabrication/polices/garamond-400.ttf'); }
@font-face { font-family: Garamond; font-weight: 600; src: url('../fabrication/polices/garamond-600.ttf'); }
html, body { margin: 0; padding: 0; }
.abs { position: absolute; }
/* ---- plat 1 ---- */
.p1-photo { overflow: hidden; background: #1c1412; }
.p1-photo img { width: 100%; height: 100%; object-fit: cover; object-position: 52% 50%; filter: saturate(0.8); display: block; }
.p1-voile { background: linear-gradient(180deg, rgba(251,246,236,0.92) 0%, rgba(251,246,236,0.85) 26%,
  rgba(251,246,236,0) 44%, rgba(0,0,0,0) 80%, rgba(20,10,10,0.7) 100%); }
.t { position: absolute; left: 0; right: 0; text-align: center; }
.sur { font-family: Garamond; font-weight: 600; letter-spacing: 0.22em; text-transform: uppercase; font-size: 7.5pt; }
.titre { font-family: Fraunces; font-weight: 800; line-height: 0.95; }
.ss { font-family: Fraunces; font-style: italic; font-size: 11pt; }
.aut { font-family: Garamond; font-weight: 600; letter-spacing: 0.3em; text-transform: uppercase; font-size: 9pt; }
/* ---- plat 4 ---- */
.p4-fond { background: #fbf6ec; }
.p4 { color: #2a1d18; font-family: Garamond; }
.p4 .etiq { font-weight: 600; font-size: 7.5pt; letter-spacing: 0.22em; color: #b07a1f; text-transform: uppercase; }
.p4 .accroche { font-family: Fraunces; font-style: italic; font-size: 12.6pt; line-height: 1.32; color: #7a1f2b; margin: 0; }
.p4 .resume p { margin: 0 0 2.6mm 0; font-size: 9.7pt; line-height: 1.42; text-align: justify; hyphens: auto; }
.p4 .filet { height: 0.4mm; background: #b07a1f; }
.p4 .promesse { font-family: Fraunces; font-weight: 600; font-size: 11.5pt; line-height: 1.3; color: #7a1f2b; text-align: center; margin: 0; }

.bandeau { background: #1c1412; color: #fbf3e4; }
.p4 .photo { width: 26mm; height: 26mm; border-radius: 50%; border: 1.2mm solid #e2a948; overflow: hidden; }
.p4 .photo img { width: 100%; height: 100%; display: block; }
.p4 .bio .etiq { color: #e2a948; margin: 0 0 1.6mm 0; }
.p4 .bio p { margin: 0; color: #fbf3e4; font-size: 8.4pt; line-height: 1.38; text-align: justify; hyphens: auto; }
.p4 .isbn { background: #fff; color: #555; font-size: 6.5pt; text-align: center; display: flex; align-items: center; justify-content: center; line-height: 1.3; }
.p4 .mentions { font-size: 6.4pt; line-height: 1.35; color: #cdbfa9; }
/* ---- dos ---- */
.dos { background: #7a1f2b; color: #fbf3e4; }
.dos .vert { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(90deg);
  white-space: nowrap; display: flex; align-items: baseline; gap: 7mm; }
.dos .d-titre { font-family: Fraunces; font-weight: 800; font-size: 13pt; }
.dos .d-aut { font-family: Garamond; font-weight: 600; letter-spacing: 0.25em; text-transform: uppercase; font-size: 7pt; color: #e2a948; }
"""


def mm(v):
    return f"{v}mm"


def plat1(x, y):
    """Textes du plat 1 dans un cadre 148 x 210 placé en (x, y)."""
    return f"""
<div class="abs" style="left:{mm(x)};top:{mm(y)};width:148mm;height:210mm">
  <div class="t sur" style="top:10mm;color:#b07a1f">Pour toi qui as entre vingt et trente ans</div>
  <div class="t titre" style="top:15mm;color:#7a1f2b;font-size:36pt">Dans la tête<br>du vingtenaire</div>
  <div class="t ss" style="top:45mm;color:#3a2a24">Un refuge et un miroir quand tout va mal</div>
  <div class="t aut" style="top:195mm;color:#fbf3e4">Kouadio Koffi Elisée</div>
</div>"""


def plat4(x, y):
    """Contenu du plat 4 dans un cadre 148 x 210 placé en (x, y)."""
    resume = "".join(f"<p>{p}</p>" for p in RESUME)
    return f"""
<div class="abs p4" style="left:{mm(x)};top:{mm(y)};width:148mm;height:210mm">
  <div class="abs etiq" style="left:16mm;top:15mm">À propos du livre</div>
  <p class="abs accroche" style="left:16mm;top:21mm;width:116mm">{ACCROCHE}</p>
  <div class="abs resume" style="left:16mm;top:50mm;width:116mm">{resume}</div>
  <div class="abs filet" style="left:64mm;top:108mm;width:20mm"></div>
  <p class="abs promesse" style="left:16mm;top:113mm;width:116mm">{PROMESSE}</p>
  <div class="abs photo" style="left:16mm;top:149mm"><img src="auteur-photo.png" alt="Kouadio Koffi Elisée"></div>
  <div class="abs bio" style="left:48mm;top:148mm;width:84mm"><p class="etiq">L’auteur</p><p>{BIO}</p></div>
  <div class="abs mentions" style="left:16mm;top:191mm;width:70mm">Photo de couverture : Freepik<br>Citations bibliques : Nouvelle Français courant</div>
  <div class="abs isbn" style="left:100mm;top:185mm;width:32mm;height:18mm">ISBN<br>et code-barres<br>(à venir)</div>
</div>"""


def page(largeur, hauteur, corps):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
@page {{ size: {largeur}mm {hauteur}mm; margin: 0; }}
.feuille {{ position: relative; width: {largeur}mm; height: {hauteur}mm; overflow: hidden; }}
</style></head><body><div class="feuille">{corps}</div></body></html>"""


def main():
    # 4e seule (sans fond perdu), pour relecture
    corps = ('<div class="abs p4-fond" style="left:0;top:0;width:148mm;height:210mm"></div>'
             '<div class="abs p4 bandeau" style="left:0;top:136mm;width:148mm;height:74mm"></div>'
             + plat4(0, 0))
    (ICI / "plat4.html").write_text(page(148, 210, corps), encoding="utf-8")

    # couverture complète avec fond perdu
    L = FP + 148 + DOS_MM + 148 + FP
    H = FP + 210 + FP
    x_dos = FP + 148
    x_p1 = x_dos + DOS_MM
    corps = (
        f'<div class="abs p4-fond" style="left:0;top:0;width:{mm(x_dos)};height:{mm(H)}"></div>'
        f'<div class="abs p4 bandeau" style="left:0;top:{mm(FP + 136)};width:{mm(x_dos)};height:{mm(74 + FP)}"></div>'
        + plat4(FP, FP)
        + f'<div class="abs dos" style="left:{mm(x_dos)};top:0;width:{mm(DOS_MM)};height:{mm(H)}">'
          '<div class="vert"><span class="d-titre">Dans la tête du vingtenaire</span>'
          '<span class="d-aut">Kouadio Koffi Elisée</span></div></div>'
        + f'<div class="abs p1-photo" style="left:{mm(x_p1)};top:0;width:{mm(148 + FP)};height:{mm(H)}">'
          f'<img src="{PHOTO}"></div>'
        + f'<div class="abs p1-voile" style="left:{mm(x_p1)};top:0;width:{mm(148 + FP)};height:{mm(H)}"></div>'
        + plat1(x_p1, FP)
    )
    (ICI / "couverture-complete.html").write_text(page(L, H, corps), encoding="utf-8")
    print(f"couverture complète : {L} x {H} mm (dos {DOS_MM} mm, fond perdu {FP} mm)")


if __name__ == "__main__":
    main()
