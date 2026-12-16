#!/bin/bash
# name src start dur rot
while read n s a d r; do
  [ -z "$n" ] && continue
  rot=""; [ "$r" = 1 ] && rot="-vf transpose=2"
  mkdir -p in/$n out/$n; rm -f in/$n/* out/$n/*
  ffmpeg -nostdin -v error -y -ss $a -i /tmp/w/src/$s.mp4 -t $d $rot -start_number 0 in/$n/%04d.png
  fps=$(ffprobe -v error -select_streams v -show_entries stream=r_frame_rate -of csv=p=0 /tmp/w/src/$s.mp4)
  echo "$fps" > out/$n/fps.txt
  python3 -I /tmp/w/sr/batch.py in/$n out/$n
  echo "$n done $(ls in/$n | wc -l) $(date +%T)"
done < list.txt
