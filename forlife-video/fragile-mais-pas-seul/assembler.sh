#!/usr/bin/env bash
# bash assembler.sh 01 DOSSIER_SORTIE  (PY = python avec numpy, soundfile, scipy ; prises de voix dans vo/01-1.mp3, vo/01-2.mp3…)
set -euo pipefail
cd "$(dirname "$0")"; N="$1"; S="$2"; PY="${PY:-python3}"; export NODE_PATH="${NODE_PATH:-$(npm root -g)}"; T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
"$PY" caler.py "lettres/$N.json"
"$PY" musique.py "vo/$N.wav" "$T/mix.wav" & M=$!; node rendre.js film "$T/muet.mp4"; wait $M
L=$(ffmpeg -hide_banner -i "$T/mix.wav" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
v(){ python3 -c "import json,sys;print(json.loads(sys.argv[1])['$1'])" "$L"; }
ffmpeg -v error -y -i "$T/muet.mp4" -i "$T/mix.wav" -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(v input_i):measured_TP=$(v input_tp):measured_LRA=$(v input_lra):measured_thresh=$(v input_thresh):offset=$(v target_offset)" -ar 48000 -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest "$S/lettre-$N.mp4"
ffmpeg -v error -y -i "$S/lettre-$N.mp4" -vf scale=720:-2 -c:v libx264 -crf 27 -preset medium -c:a aac -b:a 128k -movflags +faststart "$S/lettre-$N-whatsapp.mp4"
