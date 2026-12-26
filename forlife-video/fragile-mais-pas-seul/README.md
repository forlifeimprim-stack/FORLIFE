# Vidéos « Fragile, mais pas seul » : une par lettre

Vertical 1080 × 1920, 3 minutes, sous-titres incrustés. Structure : auteur et livre, résumé expliqué de la lettre, conseils concrets, appel à lire, appel à s'abonner, annonce de la lettre suivante.

- `lettres/NN.json` : les répliques. Chacune a une clé (utilisée par le film et la musique), sa prise de voix (`source`), l'instant de chaque sous-titre dans cette prise, et le silence ajouté après (`plus`).
- `vo/NN-1.mp3`… : prises de voix (non versionnées ; copies dans les fichiers du projet, `fragile-mais-pas-seul/videos/voix/`).
- `caler.py` : assemble les prises, écrit `vo/NN.wav` et `reperes.js`.
- `musique.py` : musique originale synthétisée (kora, piano, cordes), mineure pour l'oubli, majeure pour la réponse de Dieu, baissée sous la voix.
- `film.html` : images et animations de la lettre 1 (ouvrir via un serveur local avec `#lire` pour prévisualiser).
- `rendre.js` : `planche t1 t2 …` (contrôle) ou `film sortie.mp4`.
- `assembler.sh 01 SORTIE` : tout enchaîner, −14 LUFS, plus une version légère pour WhatsApp.
- `voix_supertonic.py` : ancienne voix gratuite (licence MIT) de la version d'une minute ; solution de repli.

## Voix
ElevenLabs, « Isac – Agent Voice » (`SomyDQQmnE7TsltdiDgp`, accent ivoirien léger, eleven_v4). Environ 2 900 crédits par vidéo de 3 minutes (10 000 gratuits par mois).
**Le forfait gratuit n'a pas de licence commerciale et demande de citer elevenlabs.io dans le titre.** Pour promouvoir le livre : prendre un forfait payant et refaire les prises.
Vérifier chaque prise par transcription Whisper.

## Images (Freepik / Magnific, gratuites, non IA)
Crédit à l'écran, et « Designed by Magnific, www.magnific.com » dans la légende de publication.
mariage « Low angle people celebrating wedding in nature » ; fete « Medium shot nigerian dancers outside » ; tambours « Medium shot men playing drums » (16130603) ; famille « Medium shot happy african people » (11241214) ; josue « Sad black man » ; trottoir « Full shot black man sitting outdoors » (26559703) ; front « Portrait of sensitive man » (27643373) ; ecoute « People meeting in support group » (94573949) ; tel « Adult suffering from social media addiction » ; brebis « Vertical shot of the sheep grazing in the green fields during sunset… » ; berger « Old shepherd looking to the mountains at sunset » ; arbre « Tree on green field during golden hour » (12647002) ; lac « Sad and contemplative man sitting by the lake » ; soleil « Front view smiley man at sunset » ; banc et priere-flou : couverture du livre.
