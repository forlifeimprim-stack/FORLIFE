#!/usr/bin/env bash
# bash assembler.sh 01 DOSSIER_MODELE DOSSIER_SORTIE  (PY = python avec sherpa-onnx, soundfile, scipy)
set -euo pipefail
cd "$(dirname "$0")"; N="$1"; S="$3"; PY="${PY:-python3}"; export NODE_PATH="${NODE_PATH:-$(npm root -g)}"; T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
[ -f "vo/$N.wav" ] && [ -z "${REFAIRE_VOIX:-}" ] || "$PY" voix.py "lettres/$N.json" "$2"
"$PY" musique.py "vo/$N.wav" "$T/mix.wav"; node rendre.js film "$T/muet.mp4"
L=$(ffmpeg -hide_banner -i "$T/mix.wav" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
v(){ python3 -c "import json,sys;print(json.loads(sys.argv[1])['$1'])" "$L"; }
ffmpeg -v error -y -i "$T/muet.mp4" -i "$T/mix.wav" -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(v input_i):measured_TP=$(v input_tp):measured_LRA=$(v input_lra):measured_thresh=$(v input_thresh):offset=$(v target_offset)" -ar 48000 -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest "$S/lettre-$N.mp4"
ffmpeg -v error -y -i "$S/lettre-$N.mp4" -vf scale=720:-2 -c:v libx264 -crf 27 -preset medium -c:a aac -b:a 128k -movflags +faststart "$S/lettre-$N-whatsapp.mp4"
