#!/bin/bash
# master BT.709 plage TV + version légère WhatsApp + affiche en image 0
set -e; cd "$(dirname "$0")"
VF="scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p"
ffmpeg -v error -y -i out/video.mp4 -i audio/mix.wav -map 0:v -map 1:a -vf "$VF" -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:v libx264 -crf 16 -preset slow -c:a aac -b:a 256k -shortest -movflags +faststart out/Forlife_Noel2026_spot_1080x1920.mp4
ffmpeg -v error -y -i out/Forlife_Noel2026_spot_1080x1920.mp4 -vf "scale=720:-2:flags=lanczos,$VF" -color_range tv -colorspace bt709 \
  -c:v libx264 -crf 27 -preset slow -c:a aac -b:a 128k -movflags +faststart out/Forlife_Noel2026_spot_WhatsApp_720.mp4
ls -la out/*.mp4
