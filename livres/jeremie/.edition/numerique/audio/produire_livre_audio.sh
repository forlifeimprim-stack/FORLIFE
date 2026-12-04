#!/usr/bin/env bash
# Produit le livre audio complet : chaque script de scripts/ est lu par la voix féminine locale
# (Supertonic 3, voix 4), puis monté sur l'instrumental avec monter_audio.py.
#   bash produire_livre_audio.sh /chemin/instrumental.m4a [dossier_sortie]
set -euo pipefail
ICI="$(cd "$(dirname "$0")" && pwd)"
MUSIQUE="$1"; SORTIE="${2:-$ICI/livre-audio}"
H="${FORLIFE_VOIXOFF_HOME:-$HOME/.forlife-voixoff}"
VOIXOFF="$ICI/../../../../../voixoff"
mkdir -p "$SORTIE" "$SORTIE/voix"
DUREE_MUSIQUE=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$MUSIQUE")
i=0
for script in "$ICI"/scripts/*.txt; do
  nom="$(basename "$script" .txt)"
  voix="$SORTIE/voix/$nom.wav"
  if [ ! -s "$voix" ]; then
    echo "== Lecture : $nom"
    "$H/venv/bin/python" "$VOIXOFF/voixoff2.py" "$script" "$voix" \
      --modele "$H/models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11" --voix 4 --vitesse 0.98 --etapes 16
  fi
  if [ -s "$SORTIE/$nom.mp3" ] && [ "$SORTIE/$nom.mp3" -nt "$voix" ]; then i=$((i+1)); continue; fi
  # Chaque partie commence à un autre endroit de l'instrumental, pour varier l'écoute.
  duree_voix=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$voix")
  debut=$(python3 -c "m=$DUREE_MUSIQUE; v=$duree_voix+20; print(max(0.0, ($i*431.0) % max(1.0, m - v)))")
  echo "== Montage : $nom (musique à partir de ${debut%.*} s)"
  python3 "$ICI/monter_audio.py" "$voix" "$MUSIQUE" "$SORTIE/$nom.mp3" --debut-musique "$debut" --intro 8 --outro 8
  i=$((i+1))
done
echo "Livre audio terminé dans $SORTIE"
