"""Assemble le dossier de projet en un seul Markdown, prêt pour pandoc."""
import re, sys, glob, os, csv, io
R = '/home/user/FORLIFE'
IMG = sys.argv[1]  # dossier des images

def lire(p): return open(os.path.join(R, p), encoding='utf-8').read()

NOMS = [
 (r"\bde Caporal\b", "du responsable sécurité"), (r"\bà Caporal\b", "au responsable sécurité"),
 (r"\bCaporal \(sécurité\)", "le responsable sécurité"), (r"\bCaporal\b", "le responsable sécurité"),
 (r"\bde Zana\b", "de l'architecte"), (r"\bZana \(architecte\)", "l'architecte"), (r"\bZana\b", "l'architecte"),
 (r"\bde Samuel\b", "du contrôle de gestion"), (r"\bSamuel \(contrôleur\)", "le contrôle de gestion"), (r"\bSamuel\b", "le contrôle de gestion"),
 (r"\bHouphouet \(planificateur\)", "la planification"), (r"\bHouphouet\b", "la planification"),
 (r"\bAundjuè \(analyste\)", "l'analyste"), (r"\bAundjuè\b", "l'analyste"),
 (r"\bAya \(UI/UX\)", "la conception UX"), (r"\bAya\b", "la conception UX"),
 (r"\bBérénice\b", "la cheffe de projet"),
 (r"\bpar le responsable", "par le responsable"),
 (r"\bavec le contrôle", "avec le contrôle"),
]
CHEMINS = [
 (r"`?\.projet/charte\.md`?", "la charte du projet (partie 1)"),
 (r"`?\.projet/etat-des-lieux\.md`?", "l'état des lieux (partie 1)"),
 (r"`?\.projet/contexte\.md`?", "les hypothèses de départ (partie 1)"),
 (r"`?\.projet/planning\.md`?", "le planning (partie 5)"),
 (r"`?\.projet/risques\.md`?", "le registre des risques (partie 6)"),
 (r"`?\.projet/budget\.md`?", "le budget (partie 6)"),
 (r"`?\.equipe/architecture\.md`?", "l'architecture (partie 3)"),
 (r"`?(\.equipe/securite/)?menaces\.md`?", "le modèle de menaces (annexe A)"),
 (r"`?(\.equipe/securite/)?dispositif\.md`?", "le dispositif de sécurité (partie 4)"),
 (r"`decisions/(D0\d)-[a-z0-9-]+\.md`", r"fiche \1 (annexe B)"),
 (r"`?\.equipe/design/parcours\.md`?", "les parcours utilisateurs (partie 2)"),
 (r"`?\.equipe/design/fiche-urgence\.md`?", "la fiche d'urgence (partie 2)"),
 (r"`?\.equipe/design/maquette-[a-z-]+\.html`?", "les maquettes (partie 2)"),
 (r"`?\.equipe/decisions/?`?", "les fiches de décision (annexe B)"),
 (r"`?\.projet/indicateurs\.md`?", "les indicateurs (partie 6)"),
 (r"`?\.claude/prds/[a-z0-9.-]*`?", "le PRD"),
 (r"`?ecc-edition/[a-z0-9-]+\.md`?", "la présente partie"),
]
def nettoyer(t):
    # retire la ligne d'attribution interne (« Rédigé par ... », « Auteur : ... »)
    t = re.sub(r"^(Rédigée? par|Auteur :)[^\n]*\n", "", t, flags=re.M)
    for a, b in CHEMINS: t = re.sub(a, b, t)
    for a, b in NOMS: t = re.sub(a, b, t)
    t = re.sub(r"\btâche T0\d\b,? ?", "", t)
    t = t.replace("de le modèle", "du modèle").replace("à le modèle", "au modèle").replace("dans `.projet/`", "dans le dossier de projet").replace("la cheffe de projet (cheffe de projet)", "la cheffe de projet")
    return t

def decaler(t, n=1):
    out = []; dans_code = False
    for l in t.split('\n'):
        if l.startswith('```'): dans_code = not dans_code
        if not dans_code and re.match(r'#{1,5} ', l): l = '#'*n + l
        out.append(l)
    return '\n'.join(out)

def retirer_section(t, titre_regex):
    """Retire une section de niveau 2 (## ...) jusqu'à la suivante de même niveau."""
    return re.sub(r"^## " + titre_regex + r"[^\n]*\n.*?(?=^## |\Z)", "", t, flags=re.M | re.S)

def image(nom, legende, largeur="16.5cm"):
    return f"\n![{legende}]({IMG}/{nom}){{width={largeur}}}\n"

MERMAID_ARCHI = iter([
  image('archi.png', "Architecture fonctionnelle simplifiée") + image('flux.png', "Schéma détaillé des flux entre canaux, services, données et partenaires"),
  image('sequence-urgence.png', "Séquence technique d'une consultation de fiche d'urgence"),
  image('modele-donnees.png', "Modèle entité-relation (vue simplifiée)"),
  image('vigie.png', "Fonctionnement de la Vigie : détection, réponse, incident, rapport"),
])
def remplacer_mermaid(t, it):
    return re.sub(r"```mermaid\n.*?```\n", lambda m: next(it), t, flags=re.S)

doc = []
doc.append(lire('.projet/dossier/00-introduction.md'))

# Partie 1
ch = lire('.projet/charte.md')
ch = re.sub(r"^# [^\n]*\n", "", ch)
ch = retirer_section(ch, r"1\. Demande d'origine")
ch = retirer_section(ch, r"13\. Questions")
ch = retirer_section(ch, r"Sources")
ctx = lire('.projet/contexte.md')
hyp = re.search(r"## Hypothèses de travail[^\n]*\n(.*?)(?=^## |\Z)", ctx, re.S | re.M).group(1)
p1 = "# Partie 1. Le projet\n\n## Charte du projet\n\n" + decaler(nettoyer(ch), 1)
p1 += "\n\n## Hypothèses de départ\n\nLes hypothèses H1 à H11 ont été posées au lancement des travaux et servent de référence aux autres parties du dossier.\n\n" + re.sub(r"^(H\d+\.)", r"- \1", nettoyer(hyp), flags=re.M)
el = lire('.projet/etat-des-lieux.md')
p1 += "\n\n" + decaler(nettoyer(el), 1)
doc.append(p1)

# Partie 2
p2 = "# Partie 2. Les utilisateurs et la fiche d'urgence\n\n"
p2 += "Les deux écrans ci-dessous sont des maquettes de démonstration, avec un patient fictif. Ils montrent ce que voit un secouriste après la saisie d'un numéro CMU, et ce que voit un médecin hospitalier.\n"
p2 += image('maquette-mobile-urgence.png', "Maquette mobile : fiche d'urgence vue par un secouriste (données fictives)", "6.5cm")
p2 += image('maquette-web-dossier.png', "Maquette web : dossier patient vu par un médecin des urgences (données fictives)")
p2 += "\n" + decaler(nettoyer(lire('.equipe/design/fiche-urgence.md')), 1)
p2 += "\n\n" + decaler(nettoyer(lire('.equipe/design/parcours.md')), 1)
doc.append(p2)

# Partie 3
ar = nettoyer(lire('.equipe/architecture.md'))
ar = remplacer_mermaid(ar, MERMAID_ARCHI)
ar = ar.replace("## 2. Parcours technique", image('parcours.png', "Parcours d'urgence : étapes et temps cibles") + "\n## 2. Parcours technique", 1) if False else ar
ar = re.sub(r"(## 2\. Parcours technique[^\n]*\n)", r"\1" + image('parcours.png', "Parcours d'urgence : étapes et temps cibles").replace('\\', '\\\\'), ar, count=1)
doc.append("# Partie 3. Parcours technique, architecture et gestion des données\n\n" + decaler(ar, 1))

# Partie 4
doc.append("# Partie 4. Sécurité et protection des données\n\n" + decaler(nettoyer(lire('.equipe/securite/dispositif.md')), 1))

# Partie 5
pl = lire('.projet/planning.md')
m = re.search(r"```csv\n(.*?)```", pl, re.S)
lignes = list(csv.reader(io.StringIO(m.group(1)), delimiter=';'))
tab = "| " + " | ".join(lignes[0]) + " |\n|" + "---|"*len(lignes[0]) + "\n" + "\n".join("| " + " | ".join(c.replace('|','/') for c in l) + " |" for l in lignes[1:] if l)
pl = retirer_section(pl, r"Tableau des tâches")
pl = retirer_section(pl, r"Questions ouvertes")
pl = remplacer_mermaid(pl, iter([image('gantt.png', "Diagramme de Gantt des phases (A01-01 = M1, mois de l'accord de principe)")]))
doc.append("# Partie 5. Étapes de réalisation\n\n" + decaler(nettoyer(pl), 1))

# Partie 6
p6 = "# Partie 6. Budget, risques et indicateurs\n\n"
for f in ['.projet/budget.md', '.projet/risques.md', '.projet/indicateurs.md']:
    p6 += decaler(nettoyer(lire(f)), 1) + "\n\n"
doc.append(p6)

doc.append(lire('.projet/dossier/70-decisions.md'))

# Partie 8 : revue indépendante ECC
p8 = lire('.projet/dossier/80-ecc-introduction.md')
titres = {'01-prd.md': "Exigences produit (méthode /plan-prd)", '02-architecture-adr.md': "Revue d'architecture et décisions (agent architect)",
          '03-revue-clinique.md': "Revue de sécurité clinique (agent healthcare-reviewer)", '04-revue-securite.md': "Revue de sécurité informatique (agent security-reviewer)",
          '05-plan-realisation.md': "Plan de réalisation du produit minimum (agent planner)"}
for f, titre in titres.items():
    e = nettoyer(lire('ecc-edition/' + f))
    e = re.sub(r"^# [^\n]*\n", "", e, count=1)
    e = re.sub(r"```mermaid\n.*?```\n", "", e, flags=re.S)
    p8 += "\n\n## " + titre + "\n\n" + decaler(e, 1)
doc.append(p8)

# Annexes
ann = "# Annexe A. Modèle de menaces\n\n" + decaler(nettoyer(re.sub(r"^# [^\n]*\n", "", lire('.equipe/securite/menaces.md'))), 0)
ann = ann.replace('\n## ', '\n## ')
ann += "\n\n# Annexe B. Fiches de décision d'architecture\n\n"
for f in sorted(glob.glob(R + '/.equipe/decisions/D0*.md')):
    ann += decaler(nettoyer(open(f, encoding='utf-8').read()), 1) + "\n\n"
ann += "# Annexe C. Tableau des tâches\n\nLes durées sont en mois. M1 est le mois de l'accord de principe.\n\n" + tab + "\n"
doc.append(ann)

out = "\n\n".join(doc)
out = re.sub(r"\n{3,}", "\n\n", out)
open(sys.argv[2], 'w', encoding='utf-8').write(out)
print(len(out), "caractères")
