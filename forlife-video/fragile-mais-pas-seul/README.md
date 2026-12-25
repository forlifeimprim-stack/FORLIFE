# Vidéos « Fragile, mais pas seul » : une par lettre

Vertical 1080 × 1920, environ une minute, sous-titres incrustés. Structure : auteur et livre, résumé de la lettre, appel à lire, appel à s'abonner.

- `lettres/NN.json` : texte dit (`dit`) et sous-titres (`ecrit`, coupés par `|`).
- `voix.py` : voix off Supertonic 3 (licence MIT), voix 8, vitesse 1.0 ; écrit `vo/NN.wav` et `reperes.js`.
- `musique.py` : musique originale synthétisée, baissée sous la voix.
- `film.html` : images et animations de la lettre 1, calées sur `reperes.js` (ouvrir via un serveur local avec `#lire` pour prévisualiser).
- `rendre.js` : `planche t1 t2 …` (contrôle) ou `film sortie.mp4`.
- `assembler.sh 01 MODELE SORTIE` : tout enchaîner, −14 LUFS, plus une version légère pour WhatsApp.

Modèle vocal : `sherpa-onnx-supertonic-3-tts-int8-2026-05-11` (releases k2-fsa/sherpa-onnx, `tts-models`).

## Prononciation
Écrire « dix huit » sans trait d'union, éviter « Lui, il attend », couper « par ton nom. Tu es à moi ». Vérifier chaque réplique par transcription Whisper.

## Images (Freepik, gratuites, non IA, crédit « Photos : Freepik » à l'écran)
mariage « Low angle people celebrating wedding in nature » ; fete « Medium shot nigerian dancers outside » ; josue « Sad black man » ; tel « Adult suffering from social media addiction » ; brebis « Vertical shot of the sheep grazing in the green fields during sunset… » ; berger « Old shepherd looking to the mountains at sunset » ; lac « Sad and contemplative man sitting by the lake » ; soleil « Front view smiley man at sunset » ; banc et priere-flou : couverture du livre.
