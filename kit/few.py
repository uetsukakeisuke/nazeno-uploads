import sys,engine as E,cairocffi as C
from sheet import allshots
from PIL import Image
w,h=640,360;o=Image.new('RGB',(w*3,h*4));s=C.ImageSurface(C.FORMAT_RGB24,1920,1080);c=C.Context(s)
for j,a in enumerate(sys.argv[2:14]):
    i,k=map(int,a.split('.'));E.V.i=i;E._bg.clear();m,sec,kk,t=allshots(i)[k];E.frame(c,m,sec,kk,t);s.flush();o.paste(Image.frombuffer('RGB',(1920,1080),bytes(s.get_data()),'raw','BGRX').resize((w,h),Image.LANCZOS),(j%3*w,j//3*h))
o.save(sys.argv[1],quality=90)
