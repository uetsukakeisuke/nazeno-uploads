import json,subprocess,sys
from PIL import Image
D={40:'20270103',27:'20270104',41:'20270105',28:'20270106',43:'20270107',29:'20270108',42:'20270109'}
for i,dd in D.items():
    d=json.load(open(f'tl/{i}.json'));T=[]
    for s in d['secs']:
        for l in s['lines']:
            if l['dir'].split(' ')[0] in('num','vs'):T.append(s['start']+l['t']+min(l['d']*.9,l['d']-.1))
    W,H=384,216;cols=6;rows=(len(T)+cols-1)//cols;o=Image.new('RGB',(W*cols,H*rows))
    for k,t in enumerate(T):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',f'out/v{dd}.mp4','-frames:v','1','-vf',f'scale={W}:{H}','/tmp/f.png'],check=True)
        o.paste(Image.open('/tmp/f.png'),(k%cols*W,k//cols*H))
    o.save(f'sh/n{i}.jpg',quality=85);print(i,len(T))
