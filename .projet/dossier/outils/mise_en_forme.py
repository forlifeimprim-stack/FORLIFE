"""Construit le document Word final à partir du Markdown assemblé."""
import subprocess, sys, copy
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

md, ref, sortie = sys.argv[1], sys.argv[2], sys.argv[3]
VERT = RGBColor(0x0B, 0x5E, 0x36); ORANGE = RGBColor(0xC8, 0x5F, 0x0E); ENCRE = RGBColor(0x1F, 0x29, 0x33)

# 1. document de référence (styles)
subprocess.run(['pandoc', '-o', ref, '--print-default-data-file', 'reference.docx'], check=True)
d = Document(ref)
st = d.styles
PAR_NOM = {s.name: s for s in st}
for nom in ['Normal', 'Body Text', 'First Paragraph', 'Compact']:
    if nom in PAR_NOM:
        s = PAR_NOM[nom]; s.font.name = 'Calibri'; s.font.size = Pt(10.5); s.font.color.rgb = ENCRE
        s.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
        if nom != 'Compact': s.paragraph_format.space_after = Pt(6); s.paragraph_format.line_spacing = 1.15
tailles = {1: 20, 2: 15, 3: 12.5, 4: 11, 5: 10.5}
for n, t in tailles.items():
    s = PAR_NOM[f'Heading {n}']; s.font.name = 'Calibri'; s.font.size = Pt(t); s.font.bold = True
    s.font.color.rgb = VERT if n <= 2 else (ORANGE if n == 3 else ENCRE)
    rf = s.element.rPr.rFonts
    for a in ['w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs']: rf.set(qn(a), 'Calibri')
    for a in ['w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme']:
        if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
    s.paragraph_format.space_before = Pt({1: 0, 2: 18, 3: 12, 4: 10, 5: 8}[n]); s.paragraph_format.space_after = Pt(6)
    s.paragraph_format.keep_with_next = True
PAR_NOM['Heading 1'].paragraph_format.page_break_before = True
for nom in ['Title', 'Subtitle']:
    PAR_NOM[nom].font.name = 'Calibri'; PAR_NOM[nom].font.color.rgb = VERT
sec = d.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.left_margin = sec.right_margin = Cm(2); sec.top_margin = Cm(2); sec.bottom_margin = Cm(2)
d.save(ref)

# 2. conversion
subprocess.run(['pandoc', md, '-f', 'markdown-yaml_metadata_block+pipe_tables', '-o', sortie, '--reference-doc', ref,
                '--resource-path', '.'], check=True)

# 3. retouches : tableaux, page de garde, sommaire, pied de page
d = Document(sortie)
def bordures(tbl):
    tblPr = tbl._tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for cote in ['top', 'left', 'bottom', 'right', 'insideH', 'insideV']:
        e = OxmlElement(f'w:{cote}'); e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), '4'); e.set(qn('w:color'), 'B8C4CE'); b.append(e)
    tblPr.append(b)
def fond(cell, hexa):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), hexa); tcPr.append(sh)
for tbl in d.tables:
    bordures(tbl); tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = tbl._tbl.tblPr
    for e in tblPr.findall(qn('w:tblW')): tblPr.remove(e)
    for e in tblPr.findall(qn('w:tblLayout')): tblPr.remove(e)
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    w = OxmlElement('w:tblW'); w.set(qn('w:w'), str(int(17*567))); w.set(qn('w:type'), 'dxa'); tblPr.append(w)
    ncol = len(tbl.columns)
    # largeurs proportionnelles au contenu, pour que les colonnes courtes (P, I, score) ne mangent pas la place
    import math
    # largeur minimale par colonne (mot le plus long, borné), le reste réparti selon la longueur moyenne du texte
    cm_car = 0.16 if ncol > 7 else 0.19
    mins, poids = [], []
    for j in range(ncol):
        textes = [r.cells[j].text for r in tbl.rows]
        mot = max((len(m) for x in textes for m in x.split()), default=1)
        mins.append(min(mot, 12) * cm_car + 0.35)
        longs = [len(x) for x in textes[1:]] or [1]
        poids.append(sum(longs) / len(longs))
    reste = max(0, 17 - sum(mins)); tp = sum(poids) or 1
    largeurs = [mins[j] + reste * poids[j] / tp for j in range(ncol)]
    total = sum(largeurs); largeur_twips = int(17 * 567)
    poids = largeurs
    grid = tbl._tbl.tblGrid
    for j, gc in enumerate(grid.findall(qn('w:gridCol'))):
        gc.set(qn('w:w'), str(int(largeur_twips * poids[j] / total)))
    for r in tbl.rows:
        for j, c in enumerate(r.cells[:ncol]):
            c.width = int(Cm(17) * poids[j] / total)
    taille = Pt(9) if ncol <= 4 else (Pt(8) if ncol <= 7 else Pt(7))
    for i, row in enumerate(tbl.rows):
        for c in row.cells:
            if i == 0: fond(c, '0B5E36')
            elif i % 2 == 0: fond(c, 'F1F5F2')
            for p in c.paragraphs:
                p.paragraph_format.space_after = Pt(1); p.paragraph_format.space_before = Pt(1)
                for r in p.runs:
                    r.font.size = taille
                    if i == 0: r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF); r.font.bold = True
    # répéter l'en-tête
    trPr = tbl.rows[0]._tr.get_or_add_trPr(); h = OxmlElement('w:tblHeader'); h.set(qn('w:val'), 'true'); trPr.append(h)

for p in d.paragraphs:
    if p.style.name in ('Image Caption', 'Captioned Figure') or (p.style.name == 'Caption'):
        for r in p.runs: r.font.size = Pt(9); r.font.italic = True; r.font.color.rgb = RGBColor(0x52, 0x60, 0x6D)
    if any(r._r.xpath('.//pic:pic') for r in p.runs):
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER

body = d.element.body
premier = body[0]
def para_avant(texte, taille, couleur=ENCRE, gras=False, alignement=WD_ALIGN_PARAGRAPH.LEFT, espace_avant=0):
    p = d.add_paragraph(); r = p.add_run(texte); r.font.size = Pt(taille); r.font.bold = gras; r.font.color.rgb = couleur; r.font.name = 'Calibri'
    p.alignment = alignement; p.paragraph_format.space_before = Pt(espace_avant)
    premier.addprevious(p._p); return p
para_avant("RÉPUBLIQUE DE CÔTE D'IVOIRE, proposition au Ministère de la Santé, de l'Hygiène publique et de la Couverture maladie universelle", 10, RGBColor(0x52,0x60,0x6D))
para_avant("Carnet Vital CI", 40, VERT, True, espace_avant=150)
para_avant("Dossier médical d'urgence national relié au numéro CMU, au NNI et à la banque de sang", 17, ORANGE, True)
para_avant("Dossier de projet : contexte, parcours technique, gestion des données, sécurité, étapes de réalisation, budget et risques", 12, espace_avant=18)
para_avant("Nom provisoire. Document de proposition, version 1.1 du 30 novembre 2026, avec la revue indépendante du plugin ECC.", 10, RGBColor(0x52,0x60,0x6D), espace_avant=150)
para_avant("Présenté par FOR LIFE, Bingerville, Côte d'Ivoire", 12, ENCRE, True)
# sommaire
p = para_avant("Sommaire", 20, VERT, True)
p.paragraph_format.page_break_before = True
p = d.add_paragraph(); r = p.add_run()
for typ, txt in [('begin', None), (None, 'TOC \\o "1-2" \\h \\z \\u'), ('separate', None), ('t', "Clic droit puis « Mettre à jour les champs » pour afficher le sommaire."), ('end', None)]:
    if typ in ('begin', 'separate', 'end'):
        f = OxmlElement('w:fldChar'); f.set(qn('w:fldCharType'), typ); r._r.append(f)
    elif typ == 't':
        t = OxmlElement('w:t'); t.text = txt; r._r.append(t)
    else:
        it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = txt; r._r.append(it)
premier.addprevious(p._p)
# mise à jour des champs à l'ouverture
s = d.settings.element; u = OxmlElement('w:updateFields'); u.set(qn('w:val'), 'true'); s.append(u)
# pied de page
for sec in d.sections:
    pied = sec.footer.paragraphs[0]; pied.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = pied.add_run("Carnet Vital CI, dossier de projet, FOR LIFE, 30 novembre 2026    page "); r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x52,0x60,0x6D)
    r2 = pied.add_run()
    for typ in ['begin', None, 'end']:
        if typ: f = OxmlElement('w:fldChar'); f.set(qn('w:fldCharType'), typ); r2._r.append(f)
        else: it = OxmlElement('w:instrText'); it.text = 'PAGE'; r2._r.append(it)
    r2.font.size = Pt(8)
d.core_properties.title = "Carnet Vital CI, dossier de projet"; d.core_properties.author = "FOR LIFE"
d.save(sortie)
print('ok', len(d.tables), 'tableaux')
