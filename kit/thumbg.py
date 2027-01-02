import engine as E,json,cairocffi as C
from engine import *
from PIL import Image
import os,sys
VID=int(sys.argv[1]);E.gagpal(*os.environ['PAL'].split(','))
L1,L2,ICO,BOX1,BOX2=sys.argv[2:7]
d=json.load(open(f'tl/{VID}.json'));E.V.i=11;E.V.sec=d['secs'][1];E.V.k=0;setth(11,0,'sec')
s=C.ImageSurface(C.FORMAT_RGB24,1920,1080);c=C.Context(s);bgdraw(c)
with at(c,1580,340):burst(c,0.3,330,1500,S.acc,40,.9)
circ(c,1595,355,250,DK);circ(c,1580,340,250,WH);ring(c,1580,340,250,DK,18)
ic(c,ICO,1580,340,360);ic(c,'zany-face',1790,620,200)
outl(c,L1,70,280,min(150,int(150*1250/tw(c,L1,150,'K'))),DK,WH,30,'l')
outl(c,L2,60,560,min(230,int(230*1300/tw(c,L2,230,'K'))),hx('#E2364B'),WH,38,'l')
rr(c,60,800,980,190,24,DK);T(c,BOX1,550,860,58,YEL,'K');T(c,BOX2,550,940,46,WH,'K')
s.flush();Image.frombuffer('RGB',(1920,1080),bytes(s.get_data()),'raw','BGRX').resize((1280,720),Image.LANCZOS).save(f'sh/t{VID}.jpg',quality=93)
