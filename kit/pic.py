# python3 pic.py 動画番号 文字列 [gag PAL] : その行のショットの終わり近くを1枚
import sys,json,os,engine as E,cairocffi as C
from PIL import Image
i=int(sys.argv[1]);key=sys.argv[2];g=i<40
d=json.load(open(f'tl/{i}.json'))
if g:E.V.i=11;E.gagpal(*os.environ['PAL'].split(','))
else:E.vid(i)
k=-1
for s in d['secs']:
    if s['kind']=='sec':k+=1
    for l in s['lines']:
        if key in l['text']:
            sf=C.ImageSurface(C.FORMAT_RGB24,1920,1080);c=C.Context(sf)
            if g:t=l['t']+l['d']*.9
            else:
                sh=[x for x in E.shots(s) if x['t0']<=l['t']][-1];t=sh['t0']+(sh['t1']-sh['t0'])*.9
            E.frame(c,d['meta'],s,max(k,0),t);sf.flush();Image.frombuffer('RGB',(1920,1080),bytes(sf.get_data()),'raw','BGRX').resize((960,540)).save(f'sh/p{i}.jpg');print('ok',t);sys.exit()
