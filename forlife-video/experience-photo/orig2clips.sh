#!/bin/bash
# originaux Full HD (extraits du PC) -> images 30 i/s étalonnées
G="scale=1080:1920:flags=lanczos,eq=contrast=1.05:saturation=1.1:gamma=0.98,colorbalance=rm=0.03:bm=-0.03:rh=0.02:bh=-0.02"
cd /tmp/w/film
while read n f off d; do
  [ -z "$n" ] && continue
  [ -f /tmp/w/orig/$f.mp4 ] || { echo "manque $f"; continue; }
  mkdir -p assets/clips/$n; rm -f assets/clips/$n/*
  R=""; case $f in v10_*) R="transpose=2,";; esac
  ffmpeg -nostdin -v error -y -ss $off -i /tmp/w/orig/$f.mp4 -t $d -vf "${R}fps=30,$G" -q:v 2 -start_number 0 assets/clips/$n/%03d.jpg
  echo "$n $(ls assets/clips/$n | wc -l)"
done <<'L'
A v10_a 0.3 4.0
B2 v10_b 0.3 1.5
B1 v09_a 0.3 1.5
X v09_b 1.5 2.2
C4 v09_b 0.3 1.5
C2 v06_a 0.3 1.5
Cb1 v06_b 0.3 1.5
Cb2 v05_a 0.3 1.5
C3 v05_b 0.3 1.5
C1 v08_a 0.3 1.5
B3 v08_b 0.3 1.5
B4 v07_a 0.3 1.5
D1 v16_a 0.3 1.5
D2 v12_a 0.3 1.5
T1 T_interview 0.3 4.75
T2 T_interview 5.65 4.0
T3 T_interview 9.8 1.9
L
