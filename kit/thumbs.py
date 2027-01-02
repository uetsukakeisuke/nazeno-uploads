import engine as E,json,cairocffi as C
from engine import *
from PIL import Image
TX={2:('指のシワ','ふやけてない！？','hand-with-fingers-splayed','体のふしぎ 10'),3:('この穴、','なんのため？','!pencap','モノの形クイズ 10問'),4:('イクラは','日本語じゃない','!ikura','ことばの里帰り 10'),5:('金魚の記憶','3秒はウソ','!kingyo','動物〇× 10'),6:('月はなぜ','ついてくる？','full-moon-face','空のふしぎ 10'),7:('ゴワゴワの','犯人は、水','!towel','お風呂と洗濯の悩み 10'),8:('緑なのに','なぜ青信号？','!signal','街のなぜ 10'),9:('寝るとき','ビクッとなる理由','sleeping-face','眠りのふしぎ 10'),10:('100円玉の','表はどっち？','!yen100','お金のひみつ 10')}
def out(c,s,x,y,z,col,oc,w):
    c.select_font_face('ZenK');c.set_font_size(z);c.new_path();c.move_to(x,y+z*.37);c.text_path(s);c.set_source_rgb(*oc);c.set_line_width(w);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgb(*col);c.fill()
for i,(a,b,ico,tg) in TX.items():
    d=json.load(open(f'tl/{i}.json'));E.V.i=i;E.V.sec=d['secs'][0];E.V.k=0;setth(i,0,'intro');s=C.ImageSurface(C.FORMAT_RGB24,1920,1080);c=C.Context(s);bgdraw(c)
    dk=S.dark;circ(c,1500,370,335,S.card if dk else WH,.92);ring(c,1500,370,335,S.acc,16)
    if i==7:rr(c,0,0,1920,1080,0,hx('#D9EEEE'),.0)
    ic(c,ico,1500,370,480)
    oc=S.bg if dk else WH;z=min(250,int(1090*100/tw(c,a,100,'K')));z2=min(310,int(1760*100/tw(c,b,100,'K')))
    out(c,a,70,560,z,S.ink,oc,38);out(c,b,60,870,z2,YEL if dk else hx('#D93A2B'),oc,42)
    c.select_font_face('ZenK');c.set_font_size(70);tw_=c.text_extents(tg)[4];rr(c,60,90,tw_+80,120,20,S.acc if not dk else YEL);T(c,tg,100,150,70,WH if not dk else DK,'K','l')
    s.flush();Image.frombuffer('RGB',(1920,1080),bytes(s.get_data()),'raw','BGRX').resize((1280,720),Image.LANCZOS).save(f'sh/t{i}.jpg',quality=93)
o=Image.new('RGB',(1920,1080))
for j,i in enumerate(TX):o.paste(Image.open(f'sh/t{i}.jpg').resize((640,360)),(j%3*640,j//3*360))
o.save('sh/T.jpg')
