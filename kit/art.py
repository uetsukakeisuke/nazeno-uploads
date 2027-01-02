from lib import *
import json,io as _io
import resvg_py
_d=json.load(open('package/icons.json'));_al=_d.get('aliases',{})
pi=math.pi;_c={}
def raw(n):
    if n in _al:n=_al[n]['parent']
    i=_d['icons'][n];return f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="640" viewBox="0 0 {i.get("width",32)} {i.get("height",32)}">{i["body"]}</svg>'
def png(n):
    if n not in _c:_c[n]=C.ImageSurface.create_from_png(_io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=raw(n)))))
    return _c[n]
_s={}
def ic(c,n,x,y,size,rot=0,a=1):
    if size<3:return
    if n[0]=='"':
        w=n[1:]
        if len(w)>1:
            z=min(size*.4,size*1.02/len(w));W_=len(w)*z+size*.24;rr(c,x-W_/2,y-size*.33,W_,size*.66,size*.12,WH,a);rrs(c,x-W_/2,y-size*.33,W_,size*.66,size*.12,mix(AC[0],WH,.3),6,a);T(c,w,x,y,z,AC[0],'K',a=a);return
        sz=min(size*.8,size*1.5/len(w));circ(c,x,y,size*.58,WH,a);ring(c,x,y,size*.58,mix(AC[0],WH,.45),6,a);T(c,w,x,y,min(sz,size*.95/max(1,len(w))*1.05),AC[0],'K',a=a);return
    if n[0]=='!':
        with at(c,x,y,size/200,rot):CU[n[1:]](c)
        return
    q=max(8,int(size/8+.5)*8);k=(n,q)
    if k not in _s:
        s=C.ImageSurface(C.FORMAT_ARGB32,q,q);d=C.Context(s);d.scale(q/640,q/640);d.set_source_surface(png(n));d.get_source().set_filter(C.FILTER_BEST);d.paint();_s[k]=s
    c.save();c.translate(x,y);c.scale(size/q,size/q)
    if rot:c.rotate(rot)
    c.set_source_surface(_s[k],-q/2,-q/2);c.get_source().set_filter(C.FILTER_GOOD);c.paint_with_alpha(a) if a<1 else c.paint();c.restore()
AC=[hx('#2F4858')]
SK=hx('#F3C6A5');SKD=hx('#D99B77');GOLD=hx('#E0B04A');COP=hx('#B8713F');SIL=hx('#C3CCD1');GR=hx('#8C9AA3');DK=hx('#2B3440');PINK=hx('#E98C93');SKY=hx('#6DB6E3');NAVY=hx('#1D2B4A')
CU={}
def cu(f):CU[f.__name__]=f;return f
def poly(c,p,col,a=1):
    c.new_path();c.move_to(*p[0])
    for q in p[1:]:c.line_to(*q)
    c.close_path();fill(c,col,a)
def curve(c,p,col,w,a=1,dash=None):
    c.new_path();c.move_to(*p[0])
    for i in range(1,len(p),3):c.curve_to(*p[i],*p[i+1],*p[i+2])
    if dash:c.set_dash(dash)
    stroke(c,col,w,a);c.set_dash([])
def blob(c,p,col,a=1):
    c.new_path();c.move_to(*p[0])
    for i in range(1,len(p),3):c.curve_to(*p[i],*p[i+1],*p[i+2])
    c.close_path();fill(c,col,a)
@cu
def belly(c):blob(c,[(-20,-95),(10,-100),(5,-50),(10,-45),(70,-60),(95,0),(75,50),(50,100),(-50,95),(-70,60),(-80,30),(-40,20),(-20,0),(-5,-30),(-35,-60),(-20,-95)],PINK);curve(c,[(35,-25),(62,-18),(64,18),(48,40)],hx('#F7BFC3'),12)
@cu
def gate(c):ell(c,0,0,80,90,hx('#E58C8A'));poly(c,[(0,-60),(50,40),(-50,40)],hx('#7A2E35'));line(c,[(-6,-52),(-46,40)],WH,10);line(c,[(6,-52),(46,40)],WH,10)
@cu
def pencap(c):
    rr(c,-34,-95,68,190,26,hx('#3C7FC0'));rr(c,-34,40,68,55,8,hx('#2F6AA3'));rr(c,20,-60,26,120,12,hx('#2F6AA3'));circ(c,0,-72,12,hx('#14283A'))
@cu
def manhole(c):
    circ(c,0,0,95,hx('#6B757D'));ring(c,0,0,80,hx('#8E989F'),7)
    for i in range(-2,3):
        for j in range(-2,3):
            if i*i+j*j<7:rr(c,i*27-9,j*27-9,18,18,4,hx('#8E989F'))
@cu
def milkpack(c):
    poly(c,[(-62,-30),(-40,-72),(40,-72),(62,-30)],hx('#C3D6E4'));rr(c,-62,-30,124,125,4,WH);rrs(c,-62,-30,124,125,4,hx('#A9BDCB'),4);
    with punch(c,20,-100,14):rr(c,-42,-100,84,30,2,hx('#D3E2EC'))
    rr(c,-62,18,124,40,0,hx('#5AA0D6'));T(c,'牛乳',0,38,30,WH,'K')
AC_BG=[BG]
@cu
def cutter(c):
    with at(c,0,0,1,-.5):
        rr(c,-30,-22,130,44,16,hx('#F0B429'));rr(c,10,-30,34,16,6,DK);poly(c,[(-30,-14),(-85,-14),(-100,14),(-30,14)],SIL)
        for i in range(3):line(c,[(-42-i*17,-14),(-50-i*17,14)],GR,3)
@cu
def blade(c):
    poly(c,[(-90,-30),(90,-30),(70,30),(-110,30)],SIL)
    for i in range(5):line(c,[(-60+i*30,-30),(-80+i*30,30)],GR,4)
@cu
def round(c):circ(c,0,0,70,YEL);circ(c,0,0,24,DK)
@cu
def hex(c):poly(c,[(76*math.cos(k*pi/3),76*math.sin(k*pi/3)) for k in range(6)],YEL);circ(c,0,0,24,DK)
@cu
def squareF(c):
    p=[(-50,70),(80,70),(50,-60),(-80,-60)]
    for a,b in zip(p,p[1:]+p[:1]):line(c,[a,b],hx('#C28A52'),15)
@cu
def triF(c):
    p=[(-80,70),(80,70),(0,-70)]
    for a,b in zip(p,p[1:]+p[:1]):line(c,[a,b],hx('#C28A52'),15)
def _roe(c,col,hi,con=0):
    rnd=random.Random(4)
    if con:blob(c,[(-95,10),(-60,-70),(60,-60),(95,-5),(60,70),(-60,75),(-95,10)],mix(col,hx('#8A2B12'),.35))
    for i in range(34):
        a=rnd.random()*6.28;r=rnd.random()**.5*72;x,y=r*math.cos(a)*1.1,r*math.sin(a)*.8;circ(c,x,y,15,col);circ(c,x-4,y-5,4,hi)
@cu
def ikura(c):_roe(c,hx('#F2702E'),hx('#FFD2B0'))
@cu
def sujiko(c):_roe(c,hx('#D94A28'),hx('#F7B093'),1)
@cu
def caviar(c):_roe(c,hx('#23262E'),hx('#8C93A0'))
@cu
def ostrich(c):
    for x in(-14,16):line(c,[(x,30),(x-4,92)],hx('#D8A27C'),8)
    ell(c,-8,10,58,40,hx('#2E2B33'));ell(c,-52,0,24,20,WH);curve(c,[(34,0),(62,-10),(34,-60),(52,-78)],hx('#E3B592'),14);circ(c,56,-82,15,hx('#E3B592'));poly(c,[(68,-86),(96,-78),(68,-74)],YEL);circ(c,60,-86,4,DK)
@cu
def flatcamel(c):ic(c,'camel',0,0,200);
@cu
def fatbody(c):ell(c,0,10,90,74,hx('#D9A566'));circ(c,60,-50,30,hx('#D9A566'));circ(c,70,-56,5,DK);ic(c,'sweat-droplets',-40,-70,60)
def _cells(c,col):
    for x,y in((-45,-35),(25,-45),(-5,15),(55,25),(-55,45)):ell(c,x,y,34,26,col);ell(c,x,y,17,12,mix(col,DK,.25))
@cu
def bloodred(c):_cells(c,hx('#D6453E'))
@cu
def bloodblue(c):_cells(c,hx('#3E86D6'))
@cu
def zebracow(c):
    rr(c,-70,-30,130,66,26,DK)
    for x in(-55,-30,20,45):rr(c,x-6,20,14,66,5,DK)
    rr(c,50,-62,42,44,14,DK);rr(c,74,-40,26,20,8,hx('#E7B9A8'));circ(c,74,-50,4,WH)
    for x in(-52,-28,-4,20,42):poly(c,[(x,-30),(x+9,-30),(x+4,36),(x-5,36)],WH)
def _sky(c,a,b,sun):
    c.save();rrp(c,-95,-75,190,150,22);c.clip();g=C.LinearGradient(0,-75,0,75);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint();circ(c,45,-25,22,sun);c.restore()
@cu
def skyblue(c):_sky(c,hx('#3E8FD6'),hx('#A9D8F2'),hx('#FFF3B8'))
@cu
def skyblack(c):
    _sky(c,hx('#05070F'),hx('#10162B'),hx('#FFF3B8'))
    for x,y in((-60,-40),(-30,20),(10,50),(-75,40),(0,-50)):circ(c,x,y,3,WH)
def _trail(c,L):_sky(c,hx('#4B9BDC'),hx('#BFE2F5'),hx('#8FC7EE'));line(c,[(60-L,30),(55,-28)],WH,9,.9);ic(c,'airplane',62,-34,40,.25)
@cu
def trailshort(c):_trail(c,40)
@cu
def traillong(c):_trail(c,140)
@cu
def bun(c):
    c.new_path();c.arc(0,20,85,pi,0);c.curve_to(85,50,60,56,0,52);c.curve_to(-60,56,-85,50,-85,20);c.close_path();fill(c,BLUE)
@cu
def fast(c):ic(c,'high-voltage',20,0,150);[line(c,[(-95,y),(-35,y)],YEL,10) for y in(-30,0,30)]
@cu
def slow(c):
    ic(c,'speaker-high-volume',-30,0,120)
    for i in range(3):c.new_path();c.arc(10,0,40+i*24,-.6,.6);stroke(c,GR,8)
@cu
def towel(c):
    rr(c,-80,-60,160,130,16,hx('#8CC3C0'));rr(c,-80,20,160,14,0,WH);rr(c,-80,42,160,6,0,WH)
    for i in range(9):line(c,[(-72+i*18,70),(-72+i*18,86)],hx('#8CC3C0'),6)
@cu
def film(c):rr(c,-80,-80,160,160,20,hx('#DCEAF0'));rr(c,-80,-80,160,160,20,SKY,.35);line(c,[(-40,30),(30,-40)],WH,12);line(c,[(0,40),(40,0)],WH,8)
@cu
def warmw(c):rr(c,-75,-75,150,150,24,hx('#F0876B'));arrow(c,0,50,0,-50,1,WH,14,40)
@cu
def coldw(c):rr(c,-75,-75,150,150,24,hx('#5A9BD0'));arrow(c,0,-50,0,50,1,WH,14,40)
@cu
def oil(c):drop(c,0,20,52,hx('#E8B22E'));ell(c,-16,24,9,18,hx('#FBE29A'))
@cu
def cotton(c):
    for x,y,r in((-34,0,38),(34,0,38),(0,-34,40),(0,26,38)):circ(c,x,y,r,WH)
    for x,y in((-34,50),(34,50),(0,66)):ell(c,x,y,16,26,hx('#9A7B4F'))
def _sig(c,g):
    rr(c,-95,-42,190,84,42,hx('#3A444D'))
    for x,k in((-58,g),(0,hx('#6B5F2E')),(58,hx('#6B3430'))):circ(c,x,0,26,k)
    circ(c,-65,-8,7,WH,.6)
@cu
def signal(c):_sig(c,hx('#1FC9A4'))
@cu
def gsig(c):circ(c,0,0,80,hx('#3A444D'));circ(c,0,0,62,hx('#3DB54A'))
@cu
def bsig(c):circ(c,0,0,80,hx('#3A444D'));circ(c,0,0,62,hx('#16BFA6'))
@cu
def tactile(c):
    rr(c,-80,-80,160,160,12,hx('#F3C52B'))
    for i in range(4):
        for j in range(4):circ(c,-54+i*36,-54+j*36,12,hx('#D9A512'))
@cu
def whitetire(c):circ(c,0,0,85,hx('#EFEADB'));ring(c,0,0,85,hx('#C9C2AE'),5);circ(c,0,0,48,SIL);circ(c,0,0,14,GR)
@cu
def roundstone(c):
    for x,y,r in((-45,30,38),(35,32,40),(-5,-28,38)):circ(c,x,y,r,hx('#A9B0B5'));circ(c,x-10,y-10,9,hx('#CDD3D7'))
@cu
def blunt(c):rrs(c,-100,-40,170,80,36,GR,6);rr(c,-100,-40,170,80,36,hx('#E7EDF1'));rr(c,-100,-6,170,12,0,hx('#3C7FC0'));rr(c,30,-28,24,20,6,DK)
@cu
def sharp(c):
    blob(c,[(-100,-40),(-20,-40),(20,-30),(98,30),(98,40),(60,40),(0,40),(-100,40),(-100,40),(-100,-40),(-100,-40)][:10],hx('#E7EDF1'));line(c,[(-100,-40),(-30,-40),(98,34),(98,40),(-100,40),(-100,-40)],GR,6);poly(c,[(-100,-40),(-30,-40),(98,34),(98,40),(-100,40)],hx('#E7EDF1'));rr(c,-100,8,120,12,0,hx('#3C7FC0'));poly(c,[(-22,-30),(6,-30),(20,-12),(-14,-12)],DK)
@cu
def stairs(c):
    poly(c,[(-90,-60),(-30,-60),(-30,-15),(25,-15),(25,30),(85,30),(85,80),(-90,80)],hx('#B99A78'));ic(c,'person-running',-35,-95,90,.5)
@contextlib.contextmanager
def punch(c,x,y,r):
    c.save();c.new_path();c.rectangle(-400,-400,800,800);c.new_sub_path();c.arc(x,y,r,0,6.2832);c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.clip();c.set_fill_rule(C.FILL_RULE_WINDING);yield;c.restore()
def _coin(c,col,txt,hole=0,giza=0,ink=None,two=None):
    if hole:
        with punch(c,0,0,20):_coin2(c,col,txt,hole,giza,two)
    else:_coin2(c,col,txt,hole,giza,two)
def _coin2(c,col,txt,hole,giza,two):
    d=mix(col,DK,.35);circ(c,0,0,92,d)
    if giza:
        for i in range(60):a=i/60*2*pi;line(c,[(86*math.cos(a),86*math.sin(a)),(94*math.cos(a),94*math.sin(a))],mix(col,DK,.55),3)
    circ(c,0,0,84,two or col);
    if two:circ(c,0,0,58,col)
    ring(c,0,0,74,mix(col,DK,.18),3)
    if hole:
        ring(c,0,0,22,d,4);T(c,txt[0],0,-46,38,d,'K');T(c,txt[1],0,48,34,d,'K')
    else:T(c,txt[0],0,-10,76 if len(txt[0])<3 else 58,d,'K');T(c,txt[1],0,44,26,d,'K')
@cu
def yen1(c):_coin(c,hx('#DCE2E5'),('1','円'))
@cu
def yen5(c):_coin(c,hx('#E3BE5C'),('五','円'),1)
@cu
def yen10(c):_coin(c,hx('#C98753'),('10','円'))
@cu
def giza10(c):_coin(c,hx('#B9784A'),('10','円'),0,1)
@cu
def yen50(c):_coin(c,hx('#CBD4D9'),('50','円'),1,1)
@cu
def yen100(c):_coin(c,hx('#CBD4D9'),('100','円'),0,1)
@cu
def yen500(c):_coin(c,hx('#DCE2E5'),('500','円'),0,1,two=hx('#DDBB62'))
@cu
def nohole5(c):_coin(c,hx('#E3BE5C'),('五','円'))
@cu
def nohole50(c):_coin(c,hx('#CBD4D9'),('50','円'),0,1)
@cu
def bill(c):
    rr(c,-98,-50,196,100,8,hx('#E6DCC3'));rrs(c,-92,-44,184,88,5,hx('#A08A5A'),3);rr(c,-70,-44,22,88,0,hx('#BFD7E8'));ell(c,42,10,26,34,hx('#B9A678'));circ(c,42,-18,17,hx('#CDBB90'));T(c,'一万円',-8,0,20,hx('#7A6738'),'K')

def recolor(new,src,f):
    import re as R
    def g(m):
        h=m[0];r,gg,b=[int(h[i:i+2],16)/255 for i in(1,3,5)];q=f(r,gg,b);return '#%02X%02X%02X'%tuple(int(255*cl(v)) for v in q)
    _d['icons'][new]=dict(_d['icons'][src],body=R.sub(r'#[0-9A-Fa-f]{6}',g,_d['icons'][src]['body']))
    CU[new]=lambda c:ic(c,new,0,0,200)
def _gold(r,g,b):
    if b>r+.15:l=.3*r+.59*g+.11*b;return (.98,.28+.45*(l-.3),.12)
    return r,g,b
recolor('kingyo','fish',_gold)
def _grey(r,g,b):
    if r>b+.15:l=(r+g+b)/3;return (l*1.15,)*3
    return r,g,b
recolor('greychick','hatching-chick',_grey)
def _kw(r,g,b):
    if r>.5 and g<.3:return .05,.55,.72
    if r>g and g<.4:return .04,.42,.6
    return r,g,b
recolor('kawasemi','bird',_kw)
@cu
def tire(c):
    for i in range(28):
        a=i*2*pi/28;line(c,[(84*cos_(a),84*sin_(a)),(95*cos_(a),95*sin_(a))],hx('#1B1F24'),13)
    circ(c,0,0,90,hx('#24292F'));ring(c,0,0,74,hx('#3B424A'),4);circ(c,0,0,56,hx('#BFC8CE'));circ(c,0,0,44,hx('#8E9AA3'))
    for i in range(5):a=i*2*pi/5-pi/2;line(c,[(0,0),(46*cos_(a),46*sin_(a))],hx('#DDE4E8'),15)
    circ(c,0,0,13,hx('#6B7780'))
from math import cos as cos_,sin as sin_
@cu
def carbon(c):
    blob(c,[(-95,70),(-70,30),(-40,-50),(0,-55),(40,-50),(70,30),(95,70),(60,84),(-60,84),(-95,70)],hx('#22262B'));rnd=random.Random(2)
    for i in range(46):
        y=rnd.uniform(-35,72);w=14+(y+50)*.62;circ(c,rnd.uniform(-w,w),y,rnd.uniform(2,5),hx('#555D66'))
    for x,y in((-84,34),(80,20),(60,-30),(-62,-22)):circ(c,x,y,6,hx('#22262B'))
@cu
def pellets(c):
    for x,y in((-50,30),(-10,40),(35,32),(-30,0),(14,2),(56,-4),(-8,-36),(30,-32)):circ(c,x,y,21,hx('#A8693A'));circ(c,x-6,y-7,6,hx('#D19A68'))
@cu
def flatcamel(c):
    c.save();c.new_path();c.rectangle(-200,-200,400,400);c.new_sub_path();c.move_to(-28,-100);c.line_to(90,-100);c.line_to(90,-24);c.line_to(-28,-18);c.close_path();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.clip();c.set_fill_rule(C.FILL_RULE_WINDING);ic(c,'two-hump-camel',0,0,200);c.restore()
    for x in(0,44):ell(c,x,-18,22,13,hx('#F4AF62'))
@cu
def kabocha(c):
    G=hx('#3E7A46');D=hx('#2F6238')
    for x,w in((-58,44),(58,44),(-30,50),(30,50),(0,46)):ell(c,x,14,w,66,G if x else hx('#4B8C53'));c.new_path();ellp(c,x,14,w,66);stroke(c,D,4)
    for x,y in((-60,0),(-28,30),(6,-12),(34,24),(62,4),(-4,50)):circ(c,x,y,5,hx('#A9C77B'))
    rr(c,-11,-84,22,40,8,hx('#8A6B3E'))
def _bottle(c,col,pet,lab_):
    rr(c,-17,-98,34,24,6,hx('#E5493A') if pet else hx('#3DA35D'))
    blob(c,[(-15,-74),(-15,-50),(-44,-46),(-44,-14),(-44,20),(-44,50),(-44,70),(-20,70),(20,70),(44,70),(44,50),(44,20),(44,-14),(44,-46),(15,-50),(15,-74)],col,.9)
    if pet:
        for x in(-30,0,30):blob(c,[(x-15,64),(x-16,84),(x-10,96),(x,96),(x+10,96),(x+16,84),(x+15,64)],mix(col,DK,.18))
    else:rr(c,-44,62,88,32,10,mix(col,DK,.1))
    rr(c,-45,-12,90,44,2,WH);T(c,lab_,0,10,26,hx('#E5493A') if pet else hx('#3DA35D'),'K')
@cu
def petbottle(c):_bottle(c,hx('#8CC9EC'),1,'炭酸')
@cu
def teabottle(c):_bottle(c,hx('#C9A14E'),0,'お茶')
@cu
def planewin(c):rr(c,-62,-85,124,170,58,hx('#C9D2D8'));rr(c,-46,-68,92,136,44,hx('#6DB6E3'));ell(c,-4,40,40,16,WH,.8)
@cu
def sqwin(c):
    rr(c,-68,-85,136,170,0,hx('#C9D2D8'));rr(c,-50,-67,100,134,0,hx('#6DB6E3'));ell(c,-4,40,38,14,WH,.8)
    for s in(-1,1):line(c,[(s*50,-67),(s*66,-84),(s*62,-94),(s*84,-99)],hx('#E5493A'),7);line(c,[(s*50,67),(s*64,80),(s*62,90),(s*82,98)],hx('#E5493A'),7)
def _road(c,side):
    rr(c,-92,-70,184,140,12,hx('#56626B'))
    for i in range(6):rr(c,-76+i*27,-48,16,96,1,WH)
    if side:rr(c,-82,-56,164,9,1,WH);rr(c,-82,47,164,9,1,WH)
@cu
def cross(c):_road(c,0)
@cu
def ladderx(c):_road(c,1)
@cu
def shirt(c,*_):
    L=hx('#9FB2BF');P=[(-34,-72),(-92,-40),(-74,4),(-54,-6),(-54,84),(54,84),(54,-6),(74,4),(92,-40),(34,-72)];poly(c,P,WH);line(c,P+[P[0]],L,6)
    poly(c,[(-34,-72),(0,-32),(-22,-20),(-46,-64)],hx('#E6EDF1'));poly(c,[(34,-72),(0,-32),(22,-20),(46,-64)],hx('#E6EDF1'));line(c,[(-34,-72),(0,-32),(34,-72)],L,6);line(c,[(0,-30),(0,82)],L,4)
    for y in(-6,24,54):circ(c,0,y,5,L)
@cu
def yellowshirt(c):
    shirt(c);ell(c,-64,-14,20,16,hx('#E8C33A'),.75);ell(c,64,-14,20,16,hx('#E8C33A'),.75);ell(c,0,-40,26,12,hx('#E8C33A'),.75)
def _mir(c,wide):
    rr(c,-7,40,14,58,3,hx('#E87A1D'));circ(c,0,-22,76,hx('#E87A1D'));c.save();c.new_path();c.arc(0,-22,62,0,6.3);c.clip();circ(c,0,-22,62,hx('#BFE0F2'));circ(c,0,60,74,hx('#6B7780'));s=34 if wide else 80
    for x in((-30,28) if wide else (0,)):ic(c,'automobile',x,10 if wide else 6,s)
    c.restore();ell(c,-26,-52,16,9,WH,.8)
@cu
def curvem(c):_mir(c,1)
@cu
def flatm(c):rr(c,-62,-80,124,160,8,hx('#8E9AA3'));rr(c,-50,-68,100,136,4,hx('#BFE0F2'));ic(c,'automobile',0,24,92);line(c,[(-30,-30),(-6,-54)],WH,8)
@cu
def fridge(c):
    rr(c,-62,-98,124,196,16,hx('#DDE7EC'));rrs(c,-62,-98,124,196,16,hx('#7D8E98'),6);line(c,[(-62,-30),(62,-30)],hx('#7D8E98'),6)
    rr(c,38,-80,10,36,5,hx('#7D8E98'));rr(c,38,-14,10,56,5,hx('#7D8E98'));ell(c,-30,-70,8,14,WH,.9)
@cu
def column(c):
    rr(c,-60,-96,120,24,6,hx('#C9B48A'));rr(c,-60,72,120,24,6,hx('#C9B48A'));rr(c,-42,-72,84,144,4,hx('#E8DCC0'))
    for x in(-22,0,22):line(c,[(x,-66),(x,66)],hx('#C9B48A'),6)
@cu
def spring(c):
    P=[];n=7
    for j in range(n*2+1):P.append(((-1)**j*48 if 0<j<n*2 else 0,-80+160*j/(n*2)))
    line(c,P,hx('#5F7F96'),14);line(c,[(-60,-88),(60,-88)],hx('#2B3440'),12);line(c,[(-60,88),(60,88)],hx('#2B3440'),12)
@cu
def drum(c):
    rr(c,-60,-90,120,180,10,hx('#2F6AA3'));ell(c,0,-90,60,16,hx('#5C93C9'))
    for y in(-30,30):line(c,[(-60,y),(60,y)],hx('#1F4E7E'),6)
# ---- 2027-01 追加
@cu
def castella(c):
    poly(c,[(-95,-10),(95,-10),(95,60),(-95,60)],hx('#F3C654'));rr(c,-95,-48,190,40,6,hx('#8A4A1E'));rr(c,-95,52,190,14,4,hx('#A8642A'))
    for x in(-32,32):line(c,[(x,-48),(x,66)],hx('#E0B040'),4)
@cu
def konpeito(c):
    for (x,y,col) in((-40,-20,'#F7A8C4'),(38,-30,'#FFE27A'),(0,40,'#A8D8F0'),(-55,50,'#FFFFFF'),(55,45,'#B8E6A0')):
        with at(c,x,y):
            poly(c,[(34*math.cos(k*pi/6)*(1 if k%2 else .72),34*math.sin(k*pi/6)*(1 if k%2 else .72)) for k in range(12)],hx(col));ring(c,0,0,22,hx('#E8D8C8'),2,.5)
@cu
def croquette(c):
    ell(c,0,10,92,62,hx('#C8782E'));ell(c,0,4,84,54,hx('#E09A42'))
    import random as _r;R=_r.Random(3)
    for _ in range(40):circ(c,R.uniform(-75,75),R.uniform(-40,48),R.uniform(3,7),hx('#F2C070'))
@cu
def ramune(c):
    rr(c,-34,-20,68,110,22,hx('#7FC8E8'),.9);poly(c,[(-34,-10),(-16,-60),(16,-60),(34,-10)],hx('#7FC8E8'),.9)
    rr(c,-18,-92,36,34,8,hx('#5AA8D0'));circ(c,0,-44,13,hx('#E8F6FC'));rr(c,-30,20,60,40,6,WH,.6)
@cu
def capybara(c):
    ell(c,0,20,88,58,hx('#A0703E'));rr(c,40,-46,70,74,30,hx('#A0703E'));rr(c,78,-30,36,44,16,hx('#7A5230'))
    circ(c,60,-42,11,hx('#7A5230'));circ(c,74,-18,6,DK);circ(c,104,-14,4,DK)
    for x in(-50,-10,30,60):rr(c,x,62,18,28,6,hx('#7A5230'))
@cu
def redpanda(c):
    curve(c,[(-40,40),(-80,50),(-100,20),(-98,-10)],hx('#B5552A'),30)
    for y in(34,12,-8):line(c,[(-98+6,y),(-98-14,y)],hx('#F2E2C8'),6)
    ell(c,10,40,60,44,hx('#5A2A1A'));circ(c,20,-30,56,hx('#C8602E'))
    for x in(-18,58):poly(c,[(x-20,-60),(x,-100),(x+18,-62)],hx('#C8602E'));poly(c,[(x-10,-66),(x,-88),(x+8,-66)],hx('#F2E2C8'))
    ell(c,-4,-34,14,10,hx('#F2E2C8'));ell(c,44,-34,14,10,hx('#F2E2C8'));ell(c,20,-8,22,14,hx('#F2E2C8'))
    circ(c,0,-38,6,DK);circ(c,40,-38,6,DK);circ(c,20,-14,6,DK)
@cu
def mayo(c):
    rr(c,-42,-50,84,140,36,hx('#FFF6D8'));rrs(c,-42,-50,84,140,36,hx('#E8D8A0'),4);poly(c,[(-30,-46),(30,-46),(12,-86),(-12,-86)],hx('#FFF6D8'))
    rr(c,-14,-100,28,18,5,hx('#D0453A'));rr(c,-42,0,84,44,6,hx('#D0453A'),.85);circ(c,0,22,14,WH)
@cu
def tux(c):
    poly(c,[(-80,-60),(-30,-80),(0,-20),(30,-80),(80,-60),(86,90),(-86,90)],hx('#23262E'));poly(c,[(-30,-80),(0,-20),(30,-80),(0,-84)],WH)
    poly(c,[(-22,-74),(0,-64),(0,-56),(-22,-48)],hx('#23262E'));poly(c,[(22,-74),(0,-64),(0,-56),(22,-48)],hx('#23262E'))
    for y in(0,30):circ(c,0,y,6,hx('#C3CCD1'))
@cu
def hamburg(c):
    ell(c,0,40,98,34,hx('#F2F2EE'));ell(c,0,22,70,40,hx('#7A4222'));ell(c,-6,10,56,26,hx('#93552E'));ell(c,10,6,36,12,hx('#5A2E14'),.6)
    circ(c,70,34,16,hx('#E86A3A'));ell(c,-66,36,20,12,hx('#5FA83A'))
@cu
def venus(c):
    circ(c,0,0,88,hx('#E8C27A'));circ(c,-20,-18,70,hx('#F2D79A'),.6)
    for y,w in((-40,120),(0,150),(36,130)):rr(c,-w/2,y,w,12,6,hx('#D9A85A'),.55)
@cu
def mercury(c):
    circ(c,0,0,80,hx('#A8A8B0'))
    for x,y,r in((-30,-20,16),(25,10,12),(-5,40,10),(35,-35,9)):circ(c,x,y,r,hx('#8A8A94'))
@cu
def skytree(c):
    poly(c,[(-30,98),(30,98),(8,-70),(-8,-70)],hx('#C9D6E3'));line(c,[(-30,98),(-8,-70)],hx('#8FA3B8'),4);line(c,[(30,98),(8,-70)],hx('#8FA3B8'),4)
    for y in(60,20,-20):line(c,[(-24+(98-y)*.0,y),(24,y-20)],hx('#8FA3B8'),3);line(c,[(24,y),(-24,y-20)],hx('#8FA3B8'),3)
    rr(c,-22,-20,44,16,6,hx('#5B7A99'));rr(c,-17,-52,34,12,5,hx('#5B7A99'));line(c,[(0,-70),(0,-100)],hx('#8FA3B8'),5)
@cu
def flea(c):
    for x0,x1,y1 in((-20,-70,80),(0,-20,90),(25,60,85)):curve(c,[(x0,20),(x0-10,50),(x1,60),(x1,y1)],hx('#6B3A1E'),9)
    ell(c,0,-5,70,48,hx('#8A4A24'));ell(c,-10,-20,40,18,hx('#B06A3A'),.6);circ(c,58,-20,22,hx('#6B3A1E'));circ(c,66,-26,5,WH)
    curve(c,[(70,-35),(90,-60),(95,-70),(92,-80)],hx('#6B3A1E'),5)
