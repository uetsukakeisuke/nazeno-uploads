# python3 sheet.py v [from] : 各ショットの後半を一覧
import sys,json,engine as E,cairocffi as C
from PIL import Image
import numpy as np
def allshots(i):
    d=json.load(open(f'tl/{i}.json'));o=[];k=-1
    for s in d['secs']:
        if s['kind']=='sec':k+=1
        for sh in E.shots(s):o.append((d['meta'],s,max(k,0),sh['t0']+(sh['t1']-sh['t0'])*.86))
    return o
if __name__=='__main__':
    i=int(sys.argv[1]);E.vid(i);A=allshots(i);w,h=480,270;n=20
    s=C.ImageSurface(C.FORMAT_RGB24,1920,1080);c=C.Context(s)
    for p in range(0,len(A),n):
        out=Image.new('RGB',(w*4,h*5))
        for j,(m,sec,k,t) in enumerate(A[p:p+n]):
            try:E.frame(c,m,sec,k,t)
            except Exception as ex:print(i,p+j,sec.get('title'),repr(ex));import traceback;traceback.print_exc(limit=-2)
            s.flush();im=Image.frombuffer('RGB',(1920,1080),bytes(s.get_data()),'raw','BGRX').resize((w,h),Image.LANCZOS);out.paste(im,(j%4*w,j//4*h))
        out.save(f'sh/{i}_{p//n}.jpg',quality=88)
    print(i,len(A))
