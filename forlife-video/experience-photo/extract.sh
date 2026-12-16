#!/bin/bash
# name src start dur rot
G="scale=1080:1920:flags=lanczos,unsharp=5:5:0.7:5:5:0,eq=contrast=1.06:saturation=1.12:gamma=0.98,colorbalance=rm=0.03:bm=-0.03:rh=0.02:bh=-0.02"
while read n s a d r; do
  [ -z "$n" ] && continue
  rot=""; [ "$r" = 1 ] && rot="transpose=2,"
  mkdir -p assets/clips/$n; rm -f assets/clips/$n/*
  ffmpeg -nostdin -v error -y -ss $a -i /tmp/w/src/$s.mp4 -t $d -vf "${rot}fps=30,$G" -q:v 3 -start_number 0 assets/clips/$n/%03d.jpg
  echo "$n $(ls assets/clips/$n | wc -l)"
done <<'L'
A v10 13.6 4.0 1
B1 v09 6.0 1.5
B2 v10 21.4 1.5 1
B3 v08 16.0 1.5
B4 v07 4.2 1.5
C1 v08 10.0 1.5
C2 v06 11.5 1.5
C3 v05 10.8 1.5
C4 v09 15.0 1.5
D1 v16 10.0 1.5
D2 v12 34.4 1.5
T1 v17 21.0 4.75
T2 v17 26.35 4.0
T3 v17 30.5 1.9
X v09 16.2 2.2
E v10 3.0 9.0 1
L
