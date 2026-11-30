# Bibliothèque des films Forlife Com

| Film | Dossier | Fichier final | Réutilisable |
|---|---|---|---|
| Spot Noël 2026 v3 (ordre de fabrication : écran → zoom → presse → résultat, 38 s) | `noel-2026/noel_v3.html` | `out/Forlife_Noel2026_spot_v3_voixoff_1080x1920.mp4` | réparation des images doublées des rushes WhatsApp (moyenne des voisines), `audio_v3.py` |
| Spot Noël 2026 v2 (couleurs de Noël, voix off ElevenLabs « Elisa », 36 s) | `noel-2026/noel_v2.html` | `out/Forlife_Noel2026_spot_v2_voixoff_1080x1920.mp4` | timeline `S` calée sur la voix, neige à graine fixe, voix placée phrase par phrase + ducking (`audio_v2.py`) |
| Spot Noël 2026 (t-shirts personnalisés, 32 s, 9:16) | `noel-2026/` | `out/Forlife_Noel2026_spot_1080x1920.mp4` (+ `_WhatsApp_720.mp4`) | vague « formes du logo » (`wipe()`), étiquette d'étape partagée qui roule 1→2→3, prix dont un chiffre roule (2 500 → 2 000), carton contact avec numéro chiffre par chiffre, rendu Python en 3 tranches parallèles (`render.py full`), SFX synthétisés + loudnorm 2 passes (`audio.py`), logo détouré `brand/logo.png` / `logo_dark.png` |

Notes : les rushes lourds (`assets/clips/`) et les sorties (`out/`, `sub/`) ne sont pas versionnés.
Musique du spot Noël : générée avec ElevenLabs Music (compte d'Elisée), 120 BPM, temps sur les secondes entières.
