#!/bin/bash
G="scale=1080:1920:flags=lanczos,unsharp=5:5:0.7:5:5:0,eq=contrast=1.06:saturation=1.12:gamma=0.98,colorbalance=rm=0.03:bm=-0.03:rh=0.02:bh=-0.02"
while read n s a d r; do
  [ -z "$n" ] && continue; rot=""; [ "$r" = 1 ] && rot="transpose=2,"
  mkdir -p assets/clips/$n; rm -f assets/clips/$n/*
  ffmpeg -nostdin -v error -y -ss $a -i /tmp/w/src/$s.mp4 -t $d -vf "${rot}fps=30,$G" -q:v 3 -start_number 0 assets/clips/$n/%03d.jpg
  echo "$n $(ls assets/clips/$n | wc -l)"
done
