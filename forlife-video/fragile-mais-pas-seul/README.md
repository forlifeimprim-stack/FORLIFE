# Vidéos « Fragile, mais pas seul » : une par lettre

Vertical 1080 × 1920, 3 minutes, sous-titres incrustés. Structure : auteur et livre, résumé expliqué de la lettre, conseils concrets, appel à lire, appel à s'abonner, annonce de la lettre suivante.

Une seule vidéo par lettre (demande de l'auteur). Faites : 1, 2, 3, 4.

- `textes/NN.txt` (lettres 2 et suivantes) : le texte découpé en sous-titres, avec les pauses. Format expliqué dans `reperer.py`.
- `vo/NN-1.mp3`… : prises de voix (non versionnées ; copies dans les fichiers du projet, `fragile-mais-pas-seul/videos/voix/`).
- `segments.py prise.mp3 > NN-k.seg` puis `reperer.py NN DOSSIER_SEG` : trouve l'instant de chaque sous-titre et écrit `lettres/NN.json`.
- `caler.py lettres/NN.json` : assemble les prises, écrit `vo/NN.wav` et `reperes/NN.js`. Les phrases communes (présentation, « Voilà le message de cette lettre », pièges, « Lis la lettre entière », « abonne-toi ») sont reprises des prises de la lettre 1 (`01-1`, `01-3`, `01-4`) : elles ne coûtent plus de crédits.
- `musique.py` : musique originale synthétisée (kora, piano, cordes), une tonalité, une allure et des sections par lettre (`LETTRES`), 13,7 dB sous la voix.
- `film.html` : lettre 1. `serie.html` + `moteur.js` + `scenes/NN.js` : lettres suivantes (photos, textes à l'écran, crédits). `serie.html?l=02#lire` pour prévisualiser.
- `LETTRE=02 node rendre.js planche $(LETTRE=02 node planche-auto.js)` : planche de contrôle dans `/tmp/planche-02.png`.
- `PY=… bash assembler.sh 02 SORTIE` : tout enchaîner, −14 LUFS, un fichier `lettre-02-3min.mp4`.
- `voix_supertonic.py` : ancienne voix gratuite (licence MIT) de la version d'une minute ; solution de repli.

Nouvelle lettre : écrire les 2 prises (environ 2 200 caractères), `textes/NN.txt`, `scenes/NN.js`, une entrée dans `LETTRES`.

## Voix
ElevenLabs, « Isac – Agent Voice » (`SomyDQQmnE7TsltdiDgp`, accent ivoirien léger, eleven_v4). Voix validée par l'auteur : ne pas en changer. Environ 2 200 crédits par nouvelle lettre (10 000 gratuits par mois).
**Le forfait gratuit n'a pas de licence commerciale et demande de citer elevenlabs.io dans le titre.** Pour promouvoir le livre : prendre un forfait payant et refaire les prises.
Vérifier chaque prise par transcription Whisper.

## Images (Freepik / Magnific, gratuites, non IA)
Crédit à l'écran, et « Designed by Magnific, www.magnific.com » dans la légende de publication.
mariage « Low angle people celebrating wedding in nature » ; fete « Medium shot nigerian dancers outside » ; tambours « Medium shot men playing drums » (16130603) ; famille « Medium shot happy african people » (11241214) ; josue « Sad black man » ; trottoir « Full shot black man sitting outdoors » (26559703) ; front « Portrait of sensitive man » (27643373) ; ecoute « People meeting in support group » (94573949) ; tel « Adult suffering from social media addiction » ; brebis « Vertical shot of the sheep grazing in the green fields during sunset… » ; berger « Old shepherd looking to the mountains at sunset » ; arbre « Tree on green field during golden hour » (12647002) ; lac « Sad and contemplative man sitting by the lake » ; soleil « Front view smiley man at sunset » ; banc et priere-flou : couverture du livre.

Ajouts pour les lettres 2 à 4 : awa « Depressed woman at home front view » (31842975) ; bac « Overworked african american pupil studying all night for exam » (417797995) ; lampe « African american girl studying with exhaustion… » (416754689) ; main « Daughter holding her mothers hand in the hospital » (18642290) ; chemin : couverture d'« Enseigne-nous à bien compter nos jours ».
Le téléchargement Freepik gratuit est limité (atteint après 4 photos le 26/12) : quelques photos à la fois, noter à l'avance les plus utiles.

## Images (Flickr, jeu Open Images, licence CC BY 2.0 : auteur à citer, recadrage signalé)
- armure : Thomas Quine, « Armour with gold trim », https://www.flickr.com/photos/quinet/15241906356
- avion : Egil Fujikawa Nes, « Gol plane in the sunset », https://www.flickr.com/photos/egilfujikawanes/3536126388
- cadenas : donvix, « Cade ado! », https://www.flickr.com/photos/donvix/5478698461
- comprimes : National Assembly for Wales, « Do you know what a legal high is? / Ydych chi’n gwybod beth  », https://www.flickr.com/photos/nationalassemblyforwales/14770053048
- couture : Andrew Vargas, « DSC_2292f », https://www.flickr.com/photos/vatobob/3932084677
- cuirasse : Son of Groucho, « With Optional iPhone Clip (iClip™) », https://www.flickr.com/photos/sonofgroucho/5053117627
- four : USAG- Humphreys, « Family Safety Day - Camp Humphreys, Korea - 120803 », https://www.flickr.com/photos/usaghumphreys/7745054420
- gateau : cplbasilisk, « yummy cake », https://www.flickr.com/photos/cplbasilisk/2468890994
- gateau2 : Eduardo Quevedo, « Spring Wedding Cake », https://www.flickr.com/photos/eduardoquevedo/3580508136
- lion : Ralph Daily, « Kwanza », https://www.flickr.com/photos/ralphandjenny/5587184176
- machine : A Yee, « Singer Machine - performed many stitches », https://www.flickr.com/photos/57412095@N05/9037618269
- micro : mario, « Listening to Marillion », https://www.flickr.com/photos/64738468@N00/8126543148
- montre : Ram Karthik, « Metal watch -  taken using Xiaomi MI3 », https://www.flickr.com/photos/ramkarthik/14738084718
- nuit : Hovenweep National Monument, « Milky Way at the Square Tower Group », https://www.flickr.com/photos/hovenweepnps/9474270518
- nuit2 : Rich, « Milky Way », https://www.flickr.com/photos/richbachman/21938179088
- pate : Thomas van de Weerd, « Baking Pizza », https://www.flickr.com/photos/thms/4869453780
- pierres : Ryndon Ricks, « Rocky Creek », https://www.flickr.com/photos/ryndon/15271170935
- robe : Gloria, « Sew », https://www.flickr.com/photos/gloryday/8729950745
- tissu : alaina buzas, « Wamba Catholic Hospital (4) », https://www.flickr.com/photos/alaina_marie/5018715340
