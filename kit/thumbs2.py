import engine as E,json,cairocffi as C
from engine import *
from PIL import Image
TX={40:('パンは','日本語じゃない','bread','食べ物のふるさと 10'),41:('トナカイは','日本語じゃない','deer','動物の名前のふるさと 10'),42:('マヨネーズは','島の名前だった','!mayo','地名から生まれた言葉 10'),43:('太陽の中心は','何度？','sun-with-face','熱さランキング 10')}
def out(c,s,x,y,z,col,oc,w):
    c.select_font_face('ZenK');c.set_font_size(z);c.new_path();c.move_to(x,y+z*.37);c.text_path(s);c.set_source_rgb(*oc);c.set_line_width(w);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgb(*col);c.fill()
for i,(a,b,ico,tg) in TX.items():
    d=json.load(open(f'tl/{i}.json'));E.vid(i);E.V.sec=d['secs'][0];E.V.k=0;setth(E.V.i,0,'intro');s=C.ImageSurface(C.FORMAT_RGB24,1920,1080);c=C.Context(s);bgdraw(c)
    dk=S.dark;circ(c,1500,370,335,S.card if dk else WH,.92);ring(c,1500,370,335,S.acc,16)
    ic(c,ico,1500,370,480)
    oc=S.bg if dk else WH;z=min(250,int(1090*100/tw(c,a,100,'K')));z2=min(310,int(1760*100/tw(c,b,100,'K')))
    out(c,a,70,560,z,S.ink,oc,38);out(c,b,60,870,z2,YEL if dk else hx('#D93A2B'),oc,42)
    c.save();c.identity_matrix();c.select_font_face('ZenK');c.set_font_size(70);tw_=c.text_extents(tg)[4];c.restore();rr(c,60,90,tw_+80,120,20,S.acc if not dk else YEL);T(c,tg,100,150,70,WH if not dk else DK,'K','l')
    s.flush();Image.frombuffer('RGB',(1920,1080),bytes(s.get_data()),'raw','BGRX').resize((1280,720),Image.LANCZOS).save(f'sh/t{i}.jpg',quality=92)
