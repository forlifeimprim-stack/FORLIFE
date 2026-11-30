"""Construit la présentation PowerPoint du projet Carnet Vital CI."""
import sys
from pptx import Presentation
from pptx.util import Cm, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from PIL import Image

IMG, SORTIE = sys.argv[1], sys.argv[2]
VERT = RGBColor(0x0B, 0x5E, 0x36); VERT_CLAIR = RGBColor(0xE8, 0xF2, 0xEC); ORANGE = RGBColor(0xD9, 0x73, 0x1A)
ROUGE = RGBColor(0xA8, 0x19, 0x1F); ENCRE = RGBColor(0x1F, 0x29, 0x33); GRIS = RGBColor(0x52, 0x60, 0x6D); BLANC = RGBColor(0xFF, 0xFF, 0xFF)
FOND_ORANGE = RGBColor(0xFD, 0xF3, 0xEA)
p = Presentation(); p.slide_width, p.slide_height = Cm(33.867), Cm(19.05)
W, H = p.slide_width, p.slide_height
VIDE = p.slide_layouts[6]
num = [0]

def texte(sl, x, y, w, h, contenu, taille=16, couleur=ENCRE, gras=False, align=PP_ALIGN.LEFT, ancre=MSO_ANCHOR.TOP, interligne=1.1):
    tb = sl.shapes.add_textbox(x, y, w, h); tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Cm(0.1); tf.vertical_anchor = ancre
    lignes = contenu if isinstance(contenu, list) else [contenu]
    for i, l in enumerate(lignes):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align; para.line_spacing = interligne; para.space_after = Pt(taille * 0.45)
        if isinstance(l, tuple): l, opts = l
        else: opts = {}
        r = para.add_run(); r.text = l
        r.font.size = Pt(opts.get('taille', taille)); r.font.bold = opts.get('gras', gras)
        r.font.color.rgb = opts.get('couleur', couleur); r.font.name = 'Calibri'
    return tb

def puces(sl, x, y, w, h, items, taille=16, couleur=ENCRE, puce_couleur=ORANGE):
    tb = sl.shapes.add_textbox(x, y, w, h); tf = tb.text_frame; tf.word_wrap = True
    for i, it in enumerate(items):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); para.space_after = Pt(taille * 0.55); para.line_spacing = 1.08
        r0 = para.add_run(); r0.text = "■  "; r0.font.size = Pt(taille * 0.6); r0.font.color.rgb = puce_couleur
        if isinstance(it, tuple):
            r1 = para.add_run(); r1.text = it[0]; r1.font.bold = True; r1.font.size = Pt(taille); r1.font.color.rgb = couleur; r1.font.name = 'Calibri'
            r2 = para.add_run(); r2.text = it[1]; r2.font.size = Pt(taille); r2.font.color.rgb = couleur; r2.font.name = 'Calibri'
        else:
            r = para.add_run(); r.text = it; r.font.size = Pt(taille); r.font.color.rgb = couleur; r.font.name = 'Calibri'
    return tb

def boite(sl, x, y, w, h, fond, bord=None, forme=MSO_SHAPE.ROUNDED_RECTANGLE):
    s = sl.shapes.add_shape(forme, x, y, w, h); s.fill.solid(); s.fill.fore_color.rgb = fond
    if bord: s.line.color.rgb = bord; s.line.width = Pt(1.5)
    else: s.line.fill.background()
    if forme == MSO_SHAPE.ROUNDED_RECTANGLE: s.adjustments[0] = 0.08
    s.shadow.inherit = False
    return s

def image(sl, nom, x, y, w=None, h=None):
    chemin = f"{IMG}/{nom}"; iw, ih = Image.open(chemin).size
    if w and h:
        if iw / ih > w / h: h2 = int(w * ih / iw); y = y + (h - h2) // 2; h = h2
        else: w2 = int(h * iw / ih); x = x + (w - w2) // 2; w = w2
    return sl.shapes.add_picture(chemin, x, y, w, h)

def diapo(titre, sous_titre=None):
    sl = p.slides.add_slide(VIDE); num[0] += 1
    boite(sl, 0, 0, W, Cm(0.35), VERT, forme=MSO_SHAPE.RECTANGLE)
    texte(sl, Cm(1.5), Cm(0.9), Cm(30), Cm(1.6), titre, 28, VERT, True)
    if sous_titre: texte(sl, Cm(1.5), Cm(2.45), Cm(30.5), Cm(1.2), sous_titre, 15, GRIS)
    boite(sl, Cm(1.5), Cm(3.55) if sous_titre else Cm(2.55), Cm(2.2), Cm(0.12), ORANGE, forme=MSO_SHAPE.RECTANGLE)
    texte(sl, Cm(1.5), H - Cm(1.1), Cm(24), Cm(0.8), "Carnet Vital CI (nom provisoire)  ·  FOR LIFE  ·  proposition au MSHPCMU  ·  30 novembre 2026", 9, GRIS)
    texte(sl, W - Cm(3), H - Cm(1.1), Cm(1.5), Cm(0.8), str(num[0]), 9, GRIS, align=PP_ALIGN.RIGHT)
    return sl

def notes(sl, t): sl.notes_slide.notes_text_frame.text = t

# 1. Titre
sl = p.slides.add_slide(VIDE); num[0] += 1
boite(sl, 0, 0, Cm(12.5), H, VERT, forme=MSO_SHAPE.RECTANGLE)
boite(sl, Cm(12.5), 0, Cm(0.35), H, ORANGE, forme=MSO_SHAPE.RECTANGLE)
texte(sl, Cm(1.3), Cm(1.4), Cm(10.5), Cm(2), "PROPOSITION AU MINISTÈRE DE LA SANTÉ, DE L'HYGIÈNE PUBLIQUE ET DE LA COUVERTURE MALADIE UNIVERSELLE", 11, BLANC, True)
texte(sl, Cm(1.3), Cm(7.2), Cm(10.8), Cm(3), ["Carnet", "Vital CI"], 46, BLANC, True, interligne=0.9)
texte(sl, Cm(1.3), Cm(13.2), Cm(10.5), Cm(1), "Nom provisoire", 12, RGBColor(0xC9, 0xE3, 0xD3))
texte(sl, Cm(14.3), Cm(4.0), Cm(18), Cm(4.5), "Le dossier médical d'urgence national, relié au numéro CMU, au NNI et à la banque de sang", 30, ENCRE, True, interligne=1.0)
texte(sl, Cm(14.3), Cm(9.4), Cm(18), Cm(3), "Les informations vitales d'un patient, en quelques secondes, entre les mains du secouriste et du soignant, de façon tracée et sécurisée.", 17, GRIS)
texte(sl, Cm(14.3), Cm(15.2), Cm(18), Cm(1), "Présenté par FOR LIFE, Bingerville", 15, VERT, True)
texte(sl, Cm(14.3), Cm(16.1), Cm(18), Cm(1), "30 novembre 2026", 13, GRIS)
notes(sl, "Présenter le porteur, l'objet de la rencontre et la demande finale : un accord de principe pour lancer l'étude de cadrage.")

# 2. Constat
sl = diapo("Le constat de départ", "Un cas réel rapporté par le porteur du projet")
boite(sl, Cm(1.5), Cm(4.4), Cm(15.3), Cm(11.8), FOND_ORANGE)
texte(sl, Cm(2.3), Cm(5.0), Cm(13.8), Cm(11), [
  ("Sur la route", {'gras': True, 'couleur': ORANGE, 'taille': 18}),
  "Un blessé grave est pris en charge par les sapeurs-pompiers. Il faut une perfusion, tout de suite.",
  "Personne ne connaît ses antécédents, ses traitements, ses allergies. Les produits administrés de bonne foi contribuent à son décès.",
  ("Les secouristes ont bien agi. Il leur manquait l'information.", {'gras': True}),
], 17)
boite(sl, Cm(17.6), Cm(4.4), Cm(14.8), Cm(11.8), VERT_CLAIR)
texte(sl, Cm(18.4), Cm(5.0), Cm(13.4), Cm(11), [
  ("À l'hôpital", {'gras': True, 'couleur': VERT, 'taille': 18}),
  "Il faut refaire les examens, dont le groupe sanguin, avant de traiter ou de transfuser.",
  "Pendant l'attente des résultats, l'état du patient s'aggrave.",
  ("L'information existe souvent quelque part. Elle n'est pas là où l'on soigne.", {'gras': True}),
], 17)
texte(sl, Cm(1.5), Cm(16.5), Cm(31), Cm(1), "Contexte : environ 1 300 décès sur les routes en 2024 ; 298 134 poches de sang collectées par le CNTS en 2024 (sources dans le dossier). Aucune étude nationale ne mesure encore les décès liés au manque d'information médicale : une mesure est prévue en phase 1.", 11, GRIS)

# 3. Existant
sl = diapo("Ce qui existe déjà, et ce qui manque", "Le projet s'appuie sur les acquis du ministère au lieu de les concurrencer")
cols = [
  ("Numéro CMU", "Identifiant de santé de référence dans les établissements publics et privés depuis le décret de juillet 2024. 22,7 millions d'enrôlés fin 2025.", VERT),
  ("Dossier patient informatisé", "Déployé par la DISD dans plus de 200 établissements. Les dossiers restent attachés à chaque établissement.", VERT),
  ("CNTS", "Groupages des donneurs et des patients transfusés, application professionnelle CNTSCI Mobile. Pas de partage avec les urgences.", VERT),
  ("Ce qui manque", "Une fiche d'urgence nationale, consultable sur le terrain par un secouriste, avec un groupe sanguin validé et partagé, et une trace de chaque accès.", ORANGE),
]
for i, (t, d, c) in enumerate(cols):
    x = Cm(1.5 + i * 7.9)
    b = boite(sl, x, Cm(4.6), Cm(7.4), Cm(10.5), FOND_ORANGE if c == ORANGE else VERT_CLAIR, c)
    texte(sl, x + Cm(0.5), Cm(5.1), Cm(6.4), Cm(1.6), t, 19, c, True)
    texte(sl, x + Cm(0.5), Cm(7.0), Cm(6.4), Cm(8), d, 15)
texte(sl, Cm(1.5), Cm(15.7), Cm(31), Cm(1.5), "Positionnement : Carnet Vital CI est une couche nationale de fiche d'urgence et de synthèse, alimentée par le dossier patient de la DISD, la CNAM, l'ONECI, le CNTS, les laboratoires et les pharmacies.", 15, VERT, True)

# 4. Solution
sl = diapo("La solution : Carnet Vital CI", "Une recherche par numéro CMU ou NNI, une réponse en moins de 3 secondes")
boite(sl, Cm(1.5), Cm(4.5), Cm(15.2), Cm(11.8), VERT_CLAIR, VERT)
texte(sl, Cm(2.2), Cm(5.0), Cm(14), Cm(1.4), "1. La fiche d'urgence", 21, VERT, True)
puces(sl, Cm(2.2), Cm(6.6), Cm(14), Cm(9.5), ["Alertes vitales : quoi faire, quoi éviter", "Allergies, traitements en cours (anticoagulants, insuline)", "Groupe sanguin avec sa source (CNTS ou laboratoire) et sa date", "Maladies chroniques : drépanocytose, diabète, insuffisance rénale", "Implants, grossesse, personnes à prévenir", "Lisible sans réseau grâce à un QR signé et chiffré"], 15)
boite(sl, Cm(17.4), Cm(4.5), Cm(15), Cm(11.8), FOND_ORANGE, ORANGE)
texte(sl, Cm(18.1), Cm(5.0), Cm(14), Cm(1.4), "2. Le dossier de santé partagé", 21, ORANGE, True)
puces(sl, Cm(18.1), Cm(6.6), Cm(13.8), Cm(9.5), ["Historique des soins et hospitalisations", "Prescriptions et médicaments délivrés", "Résultats d'analyses validés", "Documents déposés par les structures", "Espace patient : son dossier et qui l'a consulté", "Statistiques anonymisées pour le ministère (DHIS2)"], 15)
texte(sl, Cm(1.5), Cm(16.6), Cm(31), Cm(1), "Utilisateurs : sapeurs-pompiers (GSPM), SAMU, urgentistes, médecins, pharmaciens, laboratoires, CNTS, patients.", 14, GRIS)

# 5. Maquette mobile
sl = diapo("Ce que voit le secouriste", "Maquette de démonstration, patient fictif")
image(sl, 'maquette-mobile-urgence.png', Cm(1.5), Cm(4.2), Cm(9.5), Cm(13.6))
puces(sl, Cm(12.5), Cm(4.6), Cm(19.5), Cm(12.5), [
  ("Un seul écran, lu en moins de 10 secondes : ", "alertes en tête, texte large, contraste fort, utilisable en plein soleil et avec des gants."),
  ("Accès d'urgence tracé : ", "le motif (« patient inconscient ») et l'heure sont enregistrés avant l'affichage."),
  ("Le rouge est réservé aux alertes vitales : ", "allergie grave, anticoagulant, insuline, insuffisance rénale."),
  ("Chaque ligne indique sa source et sa date, ", "et précise si la donnée est validée par un professionnel ou seulement déclarée par le patient."),
  ("Après l'intervention : ", "gestes et produits administrés sont saisis et envoyés à l'hôpital d'accueil."),
], 16)

# 6. Maquette web
sl = diapo("Ce que voit le médecin aux urgences", "Maquette de démonstration, patient fictif")
image(sl, 'maquette-web-dossier.png', Cm(1.5), Cm(4.2), Cm(20.5), Cm(13.3))
puces(sl, Cm(22.8), Cm(4.4), Cm(9.8), Cm(13), [
  "Bandeau d'alertes vitales",
  "Groupe sanguin O Rh+ validé par le CNTS, avec rappel : groupage de contrôle obligatoire avant transfusion",
  "Chronologie : l'intervention du GSPM apparaît en tête",
  "Onglets prescriptions, analyses, documents",
  "Onglet « Qui a consulté » : chaque accès est visible",
], 14)

# 7. Parcours
sl = diapo("Le parcours technique d'une urgence", "De la carte CMU à la fiche lue : moins de 3 secondes après la saisie, moins de 15 secondes au total")
image(sl, 'parcours.png', Cm(1.2), Cm(4.3), Cm(31.5), Cm(9.6))
puces(sl, Cm(1.5), Cm(14.1), Cm(31), Cm(3.5), [
  ("Patient sans papiers : ", "identité provisoire, rapprochée plus tard par un agent habilité, jamais automatiquement. La plateforme ne propose jamais une fiche « probable »."),
  ("Sans réseau : ", "QR d'urgence signé et chiffré, fiche transmise par la régulation avant l'arrivée ; repli USSD ou SMS à évaluer."),
], 14)

# 8. Architecture
sl = diapo("L'architecture", "Modulaire, open source, hébergée en Côte d'Ivoire, reliée aux systèmes de l'État en lecture seule par défaut")
image(sl, 'archi.png', Cm(1.2), Cm(4.2), Cm(22), Cm(13.6))
puces(sl, Cm(23.8), Cm(4.4), Cm(8.8), Cm(13.5), [
  ("Standards : ", "HL7 FHIR R4, CIM-10/11, ATC, LOINC"),
  ("Logiciels libres : ", "PostgreSQL, HAPI FHIR, Keycloak, APISIX, Kafka, Ceph, Flutter, React"),
  ("Pas de dépendance : ", "code et données propriété de l'État"),
  ("Disponibilité visée : ", "99,95 % pour la fiche d'urgence"),
], 14)

# 9. Données
sl = diapo("La gestion des données", "Séparer l'identité du médical, ne rien perdre, pouvoir tout restaurer")
blocs = [
  ("Bases séparées", "Identité, données cliniques, fiche d'urgence et journal d'audit dans des bases distinctes. Le dossier médical ne connaît le patient que par un pseudonyme."),
  ("Identité fiable", "Index patient maître : numéro CMU en clé principale, NNI en clé secondaire, gestion des doublons et fusions validées par une cellule d'identitovigilance."),
  ("Chiffrement", "Chiffrement au repos et en transit (TLS 1.3), clés dans un module matériel (HSM), chiffrement renforcé des champs les plus sensibles."),
  ("Deux centres de données", "Deux sites Tier III à Abidjan chez deux opérateurs, plus une copie hors ligne dans une autre région contre les rançongiciels (règle 3-2-1)."),
  ("Reprise après incident", "Fiche d'urgence : perte de données nulle sur site, reprise en 15 minutes. Test de restauration complet chaque trimestre."),
  ("Statistique", "Entrepôt anonymisé pour l'épidémiologie et le pilotage, envoi d'agrégats à DHIS2. Aucune exploitation commerciale."),
]
for i, (t, d) in enumerate(blocs):
    x = Cm(1.5 + (i % 3) * 10.5); y = Cm(4.6 + (i // 3) * 6.2)
    boite(sl, x, y, Cm(10), Cm(5.8), VERT_CLAIR)
    texte(sl, x + Cm(0.5), y + Cm(0.35), Cm(9), Cm(1.2), t, 17, VERT, True)
    texte(sl, x + Cm(0.5), y + Cm(1.6), Cm(9), Cm(4), d, 13.5)

# 10. Sécurité
sl = diapo("La sécurité et la confidentialité", "22 scénarios d'abus analysés, chacun avec sa parade et sa règle de détection")
gauche = [
  ("Accès réservé : ", "professionnels authentifiés par double facteur, liés aux ordres professionnels ; sessions courtes."),
  ("Juste ce qu'il faut : ", "le secouriste ne voit que la fiche d'urgence ; un administrateur ne voit aucun contenu médical."),
  ("Bris de glace encadré : ", "accès sans consentement d'un patient inconscient avec motif obligatoire, journalisé avant l'affichage, contrôlé après coup."),
  ("Données très sensibles masquées par défaut : ", "VIH, santé mentale, IVG."),
]
droite = [
  ("Transparence : ", "chaque patient voit qui a consulté ou modifié son dossier."),
  ("Journal infalsifiable ", "de tous les accès, consultable par les autorités de contrôle."),
  ("Vigie : ", "surveillance continue, détection des abus (consultation du dossier d'un proche, extraction massive), réponse défensive automatique, alerte."),
  ("Conformité : ", "loi n° 2013-450, autorisation préalable de l'ARTCI, hébergement en Côte d'Ivoire, incidents signalés à l'ANSSI / CI-CERT. Test d'intrusion indépendant avant chaque mise en service."),
]
puces(sl, Cm(1.5), Cm(4.5), Cm(15.3), Cm(13), gauche, 15)
puces(sl, Cm(17.4), Cm(4.5), Cm(15.2), Cm(13), droite, 15, puce_couleur=VERT)

# 11. Sécurité clinique
sl = diapo("Trois règles de sécurité clinique", "La plateforme aide à la décision ; elle ne remplace ni l'examen clinique ni les examens")
regles = [
  ("1", "Chaque donnée affichée comme fiable porte sa source et sa date. Une donnée déclarée par le patient est marquée « déclaratif »."),
  ("2", "Le groupe sanguin affiché ne dispense jamais du groupage de contrôle ni du contrôle au lit du malade avant transfusion. Ce rappel ne peut pas être masqué."),
  ("3", "Un patient non identifié a une fiche vide qui le dit : « aucune donnée, appliquer les protocoles standard ». Jamais de fiche d'un patient « probable »."),
]
for i, (n, t) in enumerate(regles):
    y = Cm(4.7 + i * 4.2)
    c = boite(sl, Cm(1.5), y, Cm(2.8), Cm(3.4), ROUGE if i == 1 else VERT)
    texte(sl, Cm(1.5), y, Cm(2.8), Cm(3.4), n, 36, BLANC, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    boite(sl, Cm(4.6), y, Cm(27.8), Cm(3.4), FOND_ORANGE if i == 1 else VERT_CLAIR)
    texte(sl, Cm(5.3), y, Cm(26.5), Cm(3.4), t, 18, ENCRE, False, ancre=MSO_ANCHOR.MIDDLE)

# 12. Étapes
sl = diapo("Les étapes de réalisation", "Six phases, de l'accord de principe à la généralisation ; M1 = mois de l'accord de principe")
phases = [
  ("0", "Présentation", "M-2 à M0", "Accord de principe"),
  ("1", "Cadrage et conception", "M1 à M7", "Ateliers terrain, architecture, analyse d'impact, dossier ARTCI, conventions"),
  ("2", "Produit minimum", "M8 à M17", "16 sprints de 2 semaines, audit, test d'intrusion, formation"),
  ("3", "Pilote", "M18 à M27", "5 structures d'Abidjan, évaluation indépendante"),
  ("4", "Extension régionale", "M28 à M41", "Vagues régionales"),
  ("5", "Généralisation", "M42 à M62", "Couverture nationale, transfert de compétences"),
]
for i, (n, t, per, d) in enumerate(phases):
    x = Cm(1.5 + i * 5.2)
    boite(sl, x, Cm(4.6), Cm(4.9), Cm(1.3), ORANGE if n in '23' else VERT, forme=MSO_SHAPE.CHEVRON if i else MSO_SHAPE.PENTAGON)
    texte(sl, x + Cm(0.6), Cm(4.6), Cm(3.8), Cm(1.3), f"Phase {n}", 14, BLANC, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    texte(sl, x + Cm(0.1), Cm(6.2), Cm(4.8), Cm(1.6), t, 15, VERT, True)
    texte(sl, x + Cm(0.1), Cm(7.6), Cm(4.8), Cm(0.8), per, 13, ORANGE, True)
    texte(sl, x + Cm(0.1), Cm(8.5), Cm(4.8), Cm(4), d, 12.5)
boite(sl, Cm(1.5), Cm(12.6), Cm(31), Cm(4.4), VERT_CLAIR)
puces(sl, Cm(2.1), Cm(12.9), Cm(30), Cm(4.2), [
  ("En parallèle de M2 à M12 : ", "conventions avec la CNAM, l'ONECI et le CNTS, autorisation de l'ARTCI."),
  ("Calendrier : ", "62 mois engagés, dont 10 mois de marge visible (19 %). Démarrage du pilote vers M18."),
  ("Chaque phase se termine par une décision go / no go ", "du comité de pilotage, sur critères écrits."),
], 14.5)

# 13. Gantt
sl = diapo("Le calendrier", "Barres rouges : chemin critique ; barres claires : marges")
image(sl, 'gantt.png', Cm(1.5), Cm(3.9), Cm(31), Cm(14.0))

# 14. Pilote et indicateurs
sl = diapo("Le pilote et ses indicateurs", "Cinq structures d'Abidjan, une évaluation indépendante, une décision du ministère")
puces(sl, Cm(1.5), Cm(4.5), Cm(13), Cm(12), [
  "Un CHU d'Abidjan", "Le SAMU", "Une compagnie du GSPM", "Une antenne du CNTS", "Une pharmacie ou un laboratoire",
  ("Équipement : ", "environ 60 smartphones, 40 tablettes, 300 personnes formées"),
], 16)
ind = [
  ("I1", "Fiche disponible à temps", "affichée en 10 s au plus (cible proposée : 95 %)"),
  ("I2", "Fiche complète", "groupe sanguin validé, allergies, traitements, maladies chroniques"),
  ("I3", "Usage réel en urgence", "part des prises en charge où la fiche a été consultée"),
  ("I4", "Sécurité", "bris de glace revus sous 72 h ; un événement grave suspend l'extension"),
]
for i, (c, t, d) in enumerate(ind):
    y = Cm(4.5 + i * 3.1)
    boite(sl, Cm(15.2), y, Cm(2.2), Cm(2.6), ORANGE)
    texte(sl, Cm(15.2), y, Cm(2.2), Cm(2.6), c, 20, BLANC, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    boite(sl, Cm(17.6), y, Cm(14.8), Cm(2.6), VERT_CLAIR)
    texte(sl, Cm(18.1), y + Cm(0.25), Cm(14), Cm(1), t, 16, VERT, True)
    texte(sl, Cm(18.1), y + Cm(1.2), Cm(14), Cm(1.3), d, 13)

# 15. Budget
sl = diapo("Le budget estimatif", "Hors taxes, imprévus de 10 % compris ; fourchettes à confirmer par devis en phase 1")
lignes = [("Phase 1 : cadrage et conception", "60 à 140 M FCFA"), ("Phase 2 : produit minimum", "150 à 397 M FCFA"), ("Phase 3 : pilote", "137 à 335 M FCFA"),
          ("Total phases 1 à 3 (M1 à M27)", "347 à 872 M FCFA"), ("Total phases 1 à 5 (M1 à M62)", "1,6 à 6,0 Md FCFA"), ("Exploitation annuelle après généralisation", "0,4 à 1,7 Md FCFA / an")]
for i, (t, v) in enumerate(lignes):
    y = Cm(4.6 + i * 1.75); fort = i in (3, 4)
    boite(sl, Cm(1.5), y, Cm(18), Cm(1.5), VERT if fort else VERT_CLAIR, forme=MSO_SHAPE.RECTANGLE)
    texte(sl, Cm(2.0), y, Cm(11), Cm(1.5), t, 15, BLANC if fort else ENCRE, fort, ancre=MSO_ANCHOR.MIDDLE)
    texte(sl, Cm(12.5), y, Cm(6.7), Cm(1.5), v, 15, BLANC if fort else VERT, True, PP_ALIGN.RIGHT, MSO_ANCHOR.MIDDLE)
puces(sl, Cm(20.6), Cm(4.5), Cm(12), Cm(12.5), [
  ("Le personnel ", "représente environ 60 % du coût des phases 1 à 3."),
  ("Écart bas / haut : ", "salaires, tarif d'hébergement souverain (aucune grille publique), gestion de flotte et forfaits des terminaux."),
  ("Financement le plus direct : ", "s'inscrire dans la plateforme nationale de santé numérique financée par la Banque mondiale (225 M$ approuvés le 30 avril 2026), via la DISD."),
  ("Autres pistes : ", "budget de l'État, CNAM, partenariat public-privé pour les terminaux et la connectivité."),
], 14)

# 16. Risques
sl = diapo("Les risques principaux et leurs parades", "Registre complet de 20 risques dans le dossier")
risques = [
  ("Redondance avec le dossier patient de la DISD", "Se présenter comme module national d'urgence alimenté par ce dossier ; associer la DISD dès la phase 1."),
  ("Donnée clinique fausse ou attribuée au mauvais patient", "Source et date obligatoires, double validation du groupe sanguin, identitovigilance, rappel transfusionnel bloquant."),
  ("Fuite de données ou accès illégitime", "Authentification forte, revue de chaque bris de glace, journal infalsifiable, Vigie, tests d'intrusion."),
  ("Adoption faible ou fiches vides", "Alimentation automatique par le DPI, les laboratoires et le CNTS ; ateliers avec les utilisateurs ; complétude suivie chaque mois."),
  ("Réseau ou électricité absents", "Mode dégradé QR, terminaux mobiles, procédure papier de repli connue des équipes."),
]
for i, (r, pa) in enumerate(risques):
    y = Cm(4.4 + i * 2.6)
    boite(sl, Cm(1.5), y, Cm(12.5), Cm(2.3), FOND_ORANGE)
    texte(sl, Cm(2.0), y, Cm(11.8), Cm(2.3), r, 15, ROUGE if i < 3 else ENCRE, True, ancre=MSO_ANCHOR.MIDDLE)
    boite(sl, Cm(14.3), y, Cm(18.1), Cm(2.3), VERT_CLAIR)
    texte(sl, Cm(14.8), y, Cm(17.4), Cm(2.3), pa, 14, ENCRE, ancre=MSO_ANCHOR.MIDDLE)

# 17. Demande
sl = diapo("Ce que nous demandons au ministère")
boite(sl, Cm(1.5), Cm(3.6), Cm(31), Cm(3.0), VERT)
texte(sl, Cm(2.3), Cm(3.6), Cm(29.5), Cm(3.0), "Un accord de principe pour lancer la phase 1 : cadrage et conception détaillée (environ 6 mois).", 22, BLANC, True, ancre=MSO_ANCHOR.MIDDLE)
puces(sl, Cm(1.5), Cm(7.4), Cm(31), Cm(9), [
  ("Désigner ", "un référent du projet au ministère et un interlocuteur à la DISD."),
  ("Ouvrir les échanges ", "avec la CNAM, l'ONECI et le CNTS pour préparer les conventions d'interconnexion."),
  ("Préciser ", "le mode de contractualisation envisagé (convention, marché, partenariat)."),
  ("Constituer ", "le comité de pilotage : ministère, DISD, CNAM, CNTS, SAMU, GSPM, CHU pilote."),
], 18)
texte(sl, Cm(1.5), Cm(15.6), Cm(31), Cm(1.5), "Dans les six premiers mois : ateliers terrain, mesure de la situation de départ, analyse d'impact et dossier ARTCI, devis, conventions.", 15, GRIS)

# 18. Fin
sl = p.slides.add_slide(VIDE); num[0] += 1
boite(sl, 0, 0, W, H, VERT, forme=MSO_SHAPE.RECTANGLE)
boite(sl, Cm(1.5), Cm(8.6), Cm(3), Cm(0.15), ORANGE, forme=MSO_SHAPE.RECTANGLE)
texte(sl, Cm(1.5), Cm(5.0), Cm(30), Cm(3.4), "Savoir avant le premier geste.", 40, BLANC, True)
texte(sl, Cm(1.5), Cm(9.2), Cm(30), Cm(2), "Merci de votre attention.", 22, BLANC)
texte(sl, Cm(1.5), Cm(13.8), Cm(30), Cm(2.5), ["FOR LIFE, Bingerville, Côte d'Ivoire", "Le dossier de projet complet accompagne cette présentation."], 15, RGBColor(0xC9, 0xE3, 0xD3))
p.save(SORTIE); print("diapositives :", num[0])
