#!/usr/bin/env bash
# Voix off des vidéos publicitaires Forlife (voix féminine Piper siwis, choisie par Elisée le 16/12/2026).
#   bash voixoff/pub/forlife_voix_pub.sh texte.txt dossier_sortie [débit=0.93]
# Installation automatique (~2 min, ~700 Mo avec le contrôle Whisper) dans $FORLIFE_VOIXOFF_HOME (défaut ~/.forlife-voixoff).
set -euo pipefail
ICI="$(cd "$(dirname "$0")" && pwd)"; H="${FORLIFE_VOIXOFF_HOME:-$HOME/.forlife-voixoff}"
M="$H/models/vits-piper-fr_FR-siwis-medium"
mkdir -p "$H/models"
[ -x "$H/venv-pub/bin/python" ] || python3 -m venv "$H/venv-pub"
"$H/venv-pub/bin/python" -c "import piper, soundfile, sherpa_onnx" 2>/dev/null || "$H/venv-pub/bin/pip" install -q piper-tts soundfile numpy sherpa-onnx
if [ ! -f "$M/fr_FR-siwis-medium.onnx" ]; then
  curl -sSL -o "$H/models/siwis.tar.bz2" https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-fr_FR-siwis-medium.tar.bz2
  tar xjf "$H/models/siwis.tar.bz2" -C "$H/models" && rm "$H/models/siwis.tar.bz2"
fi
# Whisper small (~640 Mo) : choisit la meilleure de 5 prises par phrase. FORLIFE_SANS_VERIF=1 pour s'en passer.
W="$H/models/sherpa-onnx-whisper-small"
if [ -z "${FORLIFE_SANS_VERIF:-}" ] && [ ! -f "$W/small-tokens.txt" ]; then
  curl -sSL -o "$H/models/whisper.tar.bz2" https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2
  tar xjf "$H/models/whisper.tar.bz2" -C "$H/models" && rm "$H/models/whisper.tar.bz2"
fi
"$H/venv-pub/bin/python" "$ICI/voix_pub.py" "$1" "$2" --modele "$M/fr_FR-siwis-medium.onnx" --debit "${3:-0.93}"
