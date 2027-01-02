#!/bin/bash
cd /home/claude/work/kit/kit
declare -A D=([40]=20270103 [27]=20270104 [41]=20270105 [28]=20270106 [43]=20270107 [29]=20270108 [42]=20270109)
for i in 40 27 41 28 43 29 42; do
 n=$(python3 -c "import json;print(len(json.load(open('tl/$i.json'))['secs']))"); :>l$i.txt
 for j in $(seq 0 $((n-1))); do echo "file 'seg/${i}_$j.mp4'">>l$i.txt; done
 f=out/v${D[$i]}.mp4
 ffmpeg -v error -y -f concat -safe 0 -i l$i.txt -i aud/$i.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $f
 cp sh/t$i.jpg out/t${D[$i]}.jpg
 echo "$i $f $(ffprobe -v error -show_entries format=duration -of csv=p=0 $f) $(du -m $f|cut -f1)MB"
 ffmpeg -hide_banner -nostats -i $f -af ebur128=peak=true -vf blackdetect=d=0.2:pix_th=0.02 -f null - 2>&1 | grep -E "^ +(I|Peak):|black_start" | tr '\n' ' '; echo
done
