import re, sys, glob, collections
from spellchecker import SpellChecker
sp = SpellChecker(language='fr')
inconnus = collections.defaultdict(list)
for f in sorted(glob.glob(sys.argv[1] + '/*.md')):
    if f.endswith('-corrige.md'): continue
    for n, ligne in enumerate(open(f, encoding='utf-8'), 1):
        for mot in re.findall(r"[A-Za-zÀ-ÿœŒæ]+(?:-[A-Za-zÀ-ÿœŒ]+)*", ligne.replace("’","'")):
            for m in mot.split('-'):
                if m[:1].isupper(): continue
                if m.lower() not in sp:
                    inconnus[m.lower()].append(f"{f.split('/')[-1][:3]}:{n}")
for m, l in sorted(inconnus.items()):
    print(m, len(l), ' '.join(l[:4]))
