# Voix off des pubs Forlife

Voix féminine française **Piper « fr_FR-siwis-medium »**, choisie par Elisée le 16/12/2026 pour toutes les
vidéos publicitaires (la « FOR LIFE voix off » clonée reste la voix des livres audio et narrations).
Gratuite, locale, sans limite de texte.

```bash
bash voixoff/pub/forlife_voix_pub.sh texte.txt sortie/        # débit 0.93 par défaut
bash voixoff/pub/forlife_voix_pub.sh texte.txt sortie/ 0.98   # un peu plus posé
```

- Une ligne du texte = une phrase. Sortie : `l00.wav`, `l01.wav`… (une par phrase, pour caler chaque phrase sur
  son plan) et `voix.wav` (tout enchaîné), en 48 kHz, -16 LUFS.
- Durée visée des pubs : 15 à 25 s (40 s maximum). Débit ni trop rapide ni trop lent : rester entre 0.90 et 1.0.
- Mixage dans la vidéo : -14 LUFS, musique baissée d'environ 12 dB sous la voix.

## Réglages « voix vivante » (validés le 16/12/2026)
| réglage | valeur | effet |
|---|---|---|
| `--debit` (length_scale) | 0.93 | rythme publicitaire |
| `--expressivite` (noise_scale) | 0.72 | intonation plus variée (0.667 = neutre ; au-delà de 0.8 la diction se dégrade) |
| `--rythme` (noise_w) | 1.0 | durées de syllabes moins mécaniques |
| mastering | coupe-bas 85 Hz, -2 dB à 250 Hz, +3 dB à 3,5 kHz, air à 9 kHz, compression 3:1 | voix plus présente et proche |

Piper est aléatoire : chaque phrase est lue 5 fois et **Whisper small** garde la prise la plus fidèle au texte
(score affiché). Un score bas sur une phrase = la réécouter ou la reformuler.

## Prononciation : `lexique.tsv`
Les mots que la voix lit mal sont réécrits avant la lecture (ex. shooting → « choutinng », Forlife →
« Forlaillfe », JMS Picture → « Ji Èm Èss Piktcheur »). Pour en ajouter un, vérifier les phonèmes :
`python -c "from piper import PiperVoice; v=PiperVoice.load('…/fr_FR-siwis-medium.onnx'); print(v.phonemize('mot'))"`.
Écrire les nombres en lettres (« cinq mille francs », « zéro sept, soixante-dix-neuf… »).
