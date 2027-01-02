# VID=番号 PAL=... python3 gsheet.py : 全ショット静止画の一覧（各行の終わり近く＋章の扉）
import os,sys,json,engine as E,cairocffi as C
from PIL import Image
VID=int(os.environ['VID']);PAL=os.environ['PAL'].split(',')
d=json.load(open(f'tl/{VID}.json'));E.V.i=11;E.gagpal(*PAL)
A=[];k=-1
for j,s in enumerate(d['secs']):
    if s['kind']=='sec':k+=1;A.append((s,max(k,0),0.9,'door'))
    for l in s['lines']:
        A.append((s,max(k,0),l['t']+min(l['d'],l['d']*0.85+0.3),l['text'][:14]))
sf=C.ImageSurface(C.FORMAT_RGB24,1920,1080);c=C.Context(sf);w,h=400,225;n=30
os.makedirs('sh',exist_ok=True)
for p in range(0,len(A),n):
    out=Image.new('RGB',(w*5,h*6),'white')
    for j,(s,k,t,lab) in enumerate(A[p:p+n]):
        try:E.frame(c,d['meta'],s,k,t)
        except Exception as ex:print('ERR',p+j,lab,repr(ex))
        sf.flush();im=Image.frombuffer('RGB',(1920,1080),bytes(sf.get_data()),'raw','BGRX').resize((w,h),Image.LANCZOS);out.paste(im,(j%5*w,j//5*h))
    out.save(f'sh/g{VID}_{p//n:02d}.jpg',quality=85)
print(VID,len(A))
