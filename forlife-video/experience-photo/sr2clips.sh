#!/bin/bash
# convertit les sorties SR (fps natif, 1440x2560) en images 30 i/s 1080x1920 étalonnées
G="scale=1080:1920:flags=lanczos,eq=contrast=1.05:saturation=1.1:gamma=0.98,colorbalance=rm=0.03:bm=-0.03:rh=0.02:bh=-0.02,unsharp=3:3:0.25:3:3:0"
for n in "$@"; do
  d=/tmp/w/sr/out/$n; fps=$(cat $d/fps.txt)
  mkdir -p assets/clips/$n; rm -f assets/clips/$n/*
  ffmpeg -nostdin -v error -y -framerate $fps -i $d/%04d.png -vf "fps=30,$G" -q:v 2 -start_number 0 assets/clips/$n/%03d.jpg
  echo "$n $(ls assets/clips/$n | wc -l)"
done
