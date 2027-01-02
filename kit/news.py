import sys,engine as E,cairocffi as C
from sheet import allshots
from PIL import Image
i=int(sys.argv[1]);E.V.i=i;A=allshots(i)
NS={2:(6,7,8),3:(6,7,8),4:(6,7,8),5:(7,8),6:(6,7,8),7:(6,7,8),8:(5,6,7),9:(3,4,7),10:(0,1,2)}[i]
A=[a for j,a in enumerate(A) if (a[1]['kind']=='sec' and a[2] in NS) or j==3]
if i in(2,4,8):A.append([a for a in allshots(i) if a[1]['kind']=='outro'][0])
w,h=384,216;o=Image.new('RGB',(w*5,h*((len(A)+4)//5)));s=C.ImageSurface(C.FORMAT_RGB24,1920,1080);c=C.Context(s)
for j,a in enumerate(A):E.frame(c,*a);s.flush();o.paste(Image.frombuffer('RGB',(1920,1080),bytes(s.get_data()),'raw','BGRX').resize((w,h),Image.LANCZOS),(j%5*w,j//5*h))
o.save(f'sh/n{i}.jpg',quality=88)
