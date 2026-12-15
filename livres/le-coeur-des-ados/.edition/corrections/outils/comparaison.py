"""Page HTML de comparaison mot à mot entre chaque original et sa copie corrigée."""
import difflib, glob, html, os, sys

M, SORTIE = sys.argv[1], sys.argv[2]

def mots_lisibles(texte):
    # espaces fines, insécables et apostrophes sont corrigées partout : on les neutralise pour ne montrer que les mots changés
    texte = texte.replace("’", "'").replace(" ", " ").replace(" ", " ")
    return texte.split(" ")

sections, nb_modifs = [], 0
for chemin in sorted(glob.glob(os.path.join(M, "*.md"))):
    if chemin.endswith("-corrige.md"):
        continue
    nom = os.path.basename(chemin)
    avant = open(chemin, encoding="utf-8").read().split("\n")
    apres = open(chemin[:-3] + "-corrige.md", encoding="utf-8").read().split("\n")
    blocs = []
    for n, (a, b) in enumerate(zip(avant, apres), 1):
        ma, mb = mots_lisibles(a), mots_lisibles(b)
        if ma == mb:
            continue
        rendu = []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ma, mb).get_opcodes():
            if op == "equal":
                morceau = ma[i1:i2]
                if len(morceau) > 16:
                    morceau = morceau[:6] + ["…"] + morceau[-6:]
                rendu.append(html.escape(" ".join(morceau)))
            else:
                if i2 > i1:
                    rendu.append(f'<del>{html.escape(" ".join(ma[i1:i2]))}</del>')
                if j2 > j1:
                    rendu.append(f'<ins>{html.escape(" ".join(mb[j1:j2]))}</ins>')
        blocs.append(f'<p><span class="ligne">ligne {n}</span> {" ".join(rendu)}</p>')
        nb_modifs += 1
    corps = "\n".join(blocs) if blocs else '<p class="rien">Aucun mot modifié ; seules les espaces et apostrophes ont été mises aux normes.</p>'
    sections.append(f"<section><h2>{html.escape(nom)}</h2>\n{corps}\n</section>")

page = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<title>Le cœur des ados : comparaison des corrections</title>
<style>
body {{ font-family: Georgia, "EB Garamond", serif; max-width: 52rem; margin: 2rem auto; padding: 0 1rem; color: #2b2118; background: #fbf7ef; line-height: 1.55; }}
h1 {{ color: #6e1f2a; font-size: 1.6rem; }}
h2 {{ color: #6e1f2a; font-size: 1.1rem; border-bottom: 1px solid #d9c9a8; padding-bottom: .2rem; margin-top: 2rem; }}
del {{ background: #f4d4d4; color: #7a1010; }}
ins {{ background: #d6ecd2; color: #14531c; text-decoration: none; font-weight: bold; }}
.ligne {{ display: inline-block; min-width: 5.5rem; color: #8a6d3b; font-size: .85rem; }}
.rien {{ color: #7d7466; font-style: italic; }}
.note {{ background: #f1e8d6; padding: .8rem 1rem; border-left: 4px solid #b8862b; }}
</style></head><body>
<h1>Le cœur des ados : ce qui a changé dans le texte</h1>
<p class="note">Comparaison mot à mot entre chaque fichier de l'auteur et sa copie corrigée (Amenan, 15/12/2026). En rouge barré : le texte d'origine ; en vert : le texte corrigé. Les corrections d'espaces (fines insécables avant ; ! ? et autour des guillemets, insécable avant les deux-points) et d'apostrophes ’ portent sur tout le livre et ne sont pas affichées ici pour garder la page lisible. Le détail et la règle de chaque correction sont dans <code>releve.md</code> ; les points à trancher sont dans <code>questions.md</code>. {nb_modifs} lignes modifiées au total.</p>
{"".join(sections)}
</body></html>
"""
open(SORTIE, "w", encoding="utf-8").write(page)
print(nb_modifs, "lignes")
