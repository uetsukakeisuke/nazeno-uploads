N=(x x 体のふしぎ モノの形クイズ ことばの里帰り 動物うそほんと 空の一日 お風呂と洗濯 街のなぜ 眠りのふしぎ お金のひみつ)
for i in $(python3 -c "from vids import VIDS;print(*VIDS)"); do
 n=$(python3 -c "import json;print(len(json.load(open('tl/$i.json'))['secs']))"); :>l.txt; for j in $(seq 0 $((n-1))); do echo "file 'seg/${i}_$j.mp4'">>l.txt; done
 f=out/$(printf %02d $i)_${N[$i]}; mv out/$(printf %02d $i)_概要欄.txt ${f}_概要欄.txt; cp sh/t$i.jpg ${f}_サムネ.jpg
 ffmpeg -v error -y -f concat -safe 0 -i l.txt -i aud/$i.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart $f.mp4
 echo "$f $(ffprobe -v error -show_entries stream=codec_type,duration,width,height -of csv=p=0 $f.mp4|tr '\n' ' ') $(du -m $f.mp4|cut -f1)MB"
 ffmpeg -hide_banner -nostats -i $f.mp4 -af ebur128=peak=true -vf blackdetect=d=0.2:pix_th=0.02 -f null - 2>&1 | grep -E "^ +(I|Peak):|black_start" | tr '\n' ' '; echo
done
