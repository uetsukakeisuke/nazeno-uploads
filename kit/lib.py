import cairocffi as C, math, random, contextlib
W,H=1920,1080
def hx(s):return tuple(int(s[i:i+2],16)/255 for i in(1,3,5))
BG=hx('#EAF0F1');INK=hx('#22313F');SUB=hx('#5D707C');LINE=hx('#A9B8BF');WH=(1,1,1);PALE=hx('#D5E0E3')
ACC=dict(intro='#2F4858',onion='#85537E',egg='#D2921E',pasta='#47815A',apple='#BE3F3A',chili='#DB5F25',range='#33759F',curry='#A66A22',outro='#2F4858')
ACC={k:hx(v) for k,v in ACC.items()}
RED=hx('#CF4436');BLUE=hx('#4C93BF');GREEN=hx('#5C9A62');YEL=hx('#F2B93B');BROWN=hx('#9A6236');CREAM=hx('#FFF6DE');STEEL=hx('#B9C6CC')
def mix(a,b,k):return tuple(a[i]*(1-k)+b[i]*k for i in range(3))
def cl(x):return 0. if x<0 else 1. if x>1 else x
def e(t,t0,d=.6):
    x=cl((t-t0)/d);return 1-(1-x)**3
def io(t,t0,d=1.):
    x=cl((t-t0)/d);return x*x*(3-2*x)
def pop(t,t0,d=.5):
    x=cl((t-t0)/d)
    if x<=0:return 0
    return 1+2.2*(x-1)**3+1.2*(x-1)**2
def fill(c,col,a=1):c.set_source_rgba(*col,a);c.fill()
def fillp(c,col,a=1):c.set_source_rgba(*col,a);c.fill_preserve()
def stroke(c,col,w=5,a=1):
    c.set_source_rgba(*col,a);c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
def circ(c,x,y,r,col,a=1):
    if r>0:c.new_path();c.arc(x,y,r,0,2*math.pi);fill(c,col,a)
def ring(c,x,y,r,col,w=5,a=1):
    if r>0:c.new_path();c.arc(x,y,r,0,2*math.pi);stroke(c,col,w,a)
def ellp(c,x,y,rx,ry):
    rx=max(rx,.01);ry=max(ry,.01);c.new_path();c.save();c.translate(x,y);c.scale(rx,ry);c.arc(0,0,1,0,2*math.pi);c.restore()
def ell(c,x,y,rx,ry,col,a=1):
    if rx>0 and ry>0:ellp(c,x,y,rx,ry);fill(c,col,a)
def rrp(c,x,y,w,h,r):
    r=min(r,w/2,h/2);c.new_path()
    c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def rr(c,x,y,w,h,r,col,a=1):
    if w>0 and h>0:rrp(c,x,y,w,h,r);fill(c,col,a)
def rrs(c,x,y,w,h,r,col,lw=5,a=1):
    rrp(c,x,y,w,h,r);stroke(c,col,lw,a)
def line(c,pts,col,w=5,a=1,dash=None):
    c.new_path();c.move_to(*pts[0])
    for p in pts[1:]:c.line_to(*p)
    if dash:c.set_dash(dash)
    stroke(c,col,w,a);c.set_dash([])
def arrow(c,x0,y0,x1,y1,k=1,col=INK,w=8,hd=24,a=1):
    if k<=.02:return
    X=x0+(x1-x0)*k;Y=y0+(y1-y0)*k;an=math.atan2(y1-y0,x1-x0)
    line(c,[(x0,y0),(X-math.cos(an)*hd*.6,Y-math.sin(an)*hd*.6)],col,w,a)
    c.new_path();c.move_to(X,Y)
    for s in(-1,1):c.line_to(X-hd*math.cos(an+s*.5),Y-hd*math.sin(an+s*.5))
    c.close_path();fill(c,col,a)
F={}
def T(c,s,x,y,size,col=INK,f='B',al='c',a=1):
    if a<=.01:return 0
    c.select_font_face('Zen'+f);c.set_font_size(size)
    k=(s,size,f)
    if k not in F:c.save();c.identity_matrix();F[k]=c.text_extents(s)[4];c.restore()
    w=F[k];X=x-w/2 if al=='c' else x-w if al=='r' else x
    c.new_path();c.move_to(X,y+size*.37);c.set_source_rgba(*col,a);c.show_text(s);c.new_path();return w
@contextlib.contextmanager
def at(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);s=max(s,.001);c.scale(s,s)
    if rot:c.rotate(rot)
    yield;c.restore()
def chip(c,s,x,y,size,bg,fg=WH,k=1,f='B'):
    if k<=.01:return
    c.select_font_face('Zen'+f);c.set_font_size(size);w=c.text_extents(s)[4]+size*1.3
    with at(c,x,y,k):rr(c,-w/2,-size*.9,w,size*1.8,size*.35,bg);T(c,s,0,0,size,fg,f)
def drop(c,x,y,r,col,a=1,rot=0):
    with at(c,x,y,1,rot):
        c.new_path();c.move_to(0,-r*1.7);c.curve_to(r*.5,-r*.9,r,-r*.4,r,r*.15);c.arc(0,r*.15,r,0,math.pi);c.curve_to(-r,-r*.4,-r*.5,-r*.9,0,-r*1.7);fill(c,col,a)
def enz(c,x,y,r,col,rot=0,a=1):   # 酵素=欠けた円
    with at(c,x,y,1,rot):
        c.new_path();c.move_to(0,0);c.arc(0,0,r,.55,2*math.pi-.55);c.close_path();fill(c,col,a);circ(c,-r*.1,-r*.5,r*.12,WH,a)
def cross(c,x,y,r,col,w=14,a=1):
    line(c,[(x-r,y-r),(x+r,y+r)],col,w,a);line(c,[(x-r,y+r),(x+r,y-r)],col,w,a)
def check(c,x,y,r,col,k=1):
    if k>0:line(c,[(x-r,y),(x-r*.25,y+r*.7)]+([(x-r*.25+r*1.35*k,y+r*.7-r*1.5*k)]),col,r*.35)
# ---------- 食べ物 ----------
def onionp(c):
    c.new_path();c.move_to(0,-120);c.curve_to(14,-80,38,-72,70,-50);c.curve_to(125,-12,122,78,40,98);c.curve_to(15,104,-15,104,-40,98);c.curve_to(-122,78,-125,-12,-70,-50);c.curve_to(-38,-72,-14,-80,0,-120);c.close_path()
def onion(c,x,y,s=1):
    with at(c,x,y,s):
        for i in range(-3,4):line(c,[(i*7,98),(i*13,118)],hx('#B98E57'),4)
        onionp(c);fill(c,hx('#C98445'))
        for k in(-.78,-.42,0,.42,.78):
            c.new_path();c.move_to(0,-112);c.curve_to(k*40,-70,k*135,-20,k*110,30);c.curve_to(k*90,75,k*40,92,k*22,99);stroke(c,hx('#A9642D'),4,.75)
        c.new_path();c.move_to(-72,-22);c.curve_to(-92,0,-92,30,-82,46);stroke(c,hx('#EBB982'),9)
def onionhalf(c,x,y,s=1):   # 断面(平らな面が下)
    with at(c,x,y,s):
        c.new_path();c.arc(0,0,100,math.pi,0);c.close_path();fill(c,hx('#E7D9EA'))
        for i,r in enumerate((98,78,58,38,18)):
            c.new_path();c.arc(0,0,r,math.pi,0);stroke(c,hx('#B58DB4'),4)
def eggp(c,rx=78,ry=100):
    c.new_path();c.move_to(0,-ry);c.curve_to(rx*.75,-ry,rx,-ry*.1,rx,ry*.28);c.curve_to(rx,ry*.78,rx*.55,ry,0,ry);c.curve_to(-rx*.55,ry,-rx,ry*.78,-rx,ry*.28);c.curve_to(-rx,-ry*.1,-rx*.75,-ry,0,-ry);c.close_path()
def egg(c,x,y,s=1,col=hx('#EBC9A4'),rot=0):
    with at(c,x,y,s,rot):
        eggp(c);fill(c,col);c.new_path();c.move_to(-48,-20);c.curve_to(-44,-48,-32,-66,-20,-74);stroke(c,mix(col,WH,.6),9)
def eggcut(c,x,y,s=1,ringk=0,yolk=YEL):
    with at(c,x,y,s):
        eggp(c);fillp(c,WH);stroke(c,PALE,5);circ(c,0,22,48,mix(yolk,hx('#5F6B4A'),ringk));circ(c,0,22,48-9*ringk,yolk)
def pasta(c,x,y,s=1):
    with at(c,x,y,s):
        ell(c,0,40,125,52,WH);ellp(c,0,40,125,52);stroke(c,LINE,5);ell(c,0,34,92,34,PALE)
        for i in range(8):
            ellp(c,(i%3-1)*8,24-i*7,80-i*8,30-i*2.6);stroke(c,hx('#E9B950') if i%2 else hx('#D9A236'),9)
        circ(c,-18,-18,15,RED);circ(c,24,-4,13,RED)
        with at(c,6,-38,1,.5):ell(c,0,0,26,11,GREEN)
def applep(c):
    c.new_path();c.move_to(0,-58);c.curve_to(30,-92,108,-82,104,0);c.curve_to(102,62,58,108,26,102);c.curve_to(10,97,-10,97,-26,102);c.curve_to(-58,108,-102,62,-104,0);c.curve_to(-108,-82,-30,-92,0,-58);c.close_path()
def apple(c,x,y,s=1):
    with at(c,x,y,s):
        applep(c);fill(c,hx('#CB4640'));line(c,[(0,-55),(4,-84),(14,-104)],BROWN,9)
        with at(c,44,-96,1,-.35):ell(c,0,0,32,14,GREEN)
        c.new_path();c.move_to(-78,-12);c.curve_to(-78,-38,-66,-54,-50,-58);stroke(c,hx('#EB918A'),10)
def applecut(c,x,y,s=1,k=0):
    flesh=mix(hx('#FFF7DC'),hx('#B9854F'),k)
    with at(c,x,y,s):
        applep(c);fillp(c,flesh);stroke(c,hx('#CB4640'),9);line(c,[(0,-55),(4,-84),(14,-104)],BROWN,9)
        ellp(c,0,18,36,44);stroke(c,mix(flesh,BROWN,.35),4)
        for q in(-1,1):
            with at(c,q*13,18,1,q*.2):drop(c,0,4,9,hx('#5A3A22'))
def chili(c,x,y,s=1,rot=0,col=hx('#D63A2A')):
    with at(c,x,y,s,rot):
        c.new_path();c.move_to(-92,-40);c.curve_to(-60,-72,-26,-58,0,-20);c.curve_to(28,18,66,42,124,44);c.curve_to(70,82,-10,74,-52,30);c.curve_to(-78,4,-96,-12,-92,-40);c.close_path();fill(c,col)
        c.new_path();c.move_to(-100,-26);c.curve_to(-104,-62,-72,-78,-48,-64);c.curve_to(-60,-48,-84,-44,-100,-26);c.close_path();fill(c,GREEN)
        line(c,[(-84,-60),(-104,-84),(-100,-102)],GREEN,11)
        c.new_path();c.move_to(-44,-14);c.curve_to(-20,22,20,46,54,52);stroke(c,hx('#F08A78'),8)
def mwave(c,x,y,s=1,glow=0):
    with at(c,x,y,s):
        rr(c,-140,-85,280,170,18,hx('#4A5D69'));rr(c,-122,-67,186,134,10,mix(hx('#22313F'),hx('#F6C867'),.15+.6*glow))
        for i in range(3):circ(c,102,-42+i*36,11,PALE if i else YEL)
        rr(c,-110,85,34,12,3,INK);rr(c,76,85,34,12,3,INK)
def curry(c,x,y,s=1):
    with at(c,x,y,s):
        ell(c,0,10,145,74,WH);ellp(c,0,10,145,74);stroke(c,LINE,5)
        ell(c,18,12,104,48,hx('#A8651F'));ell(c,-44,0,66,44,hx('#FFFDF4'))
        for px,py,q in((40,-6,0),(72,18,.4),(18,32,.9)):
            with at(c,px,py,1,q):rr(c,-15,-11,30,22,6,hx('#E98A3A') if q else hx('#E8CE7C'))
def knife(c,x,y,s=1,rot=0,dull=False):
    with at(c,x,y,s,rot):   # 刃先(下辺)の中央が原点
        c.new_path();c.move_to(-150,-64);c.line_to(120,-64);c.line_to(120,0);c.line_to(-95,0);c.curve_to(-130,-10,-146,-36,-150,-64);c.close_path();fill(c,STEEL if not dull else hx('#A2ACB0'))
        if dull:
            for i in range(6):circ(c,-70+i*32,2,8,BG)
        else:line(c,[(-92,-4),(116,-4)],WH,5)
        rr(c,120,-70,130,42,12,hx('#4B3A30'));circ(c,150,-49,5,STEEL);circ(c,215,-49,5,STEEL)
def eye(c,x,y,s=1,tear=0,t=0):
    with at(c,x,y,s):
        c.new_path();c.move_to(-80,0);c.curve_to(-40,-52,40,-52,80,0);c.curve_to(40,46,-40,46,-80,0);c.close_path();fillp(c,WH);stroke(c,INK,8);circ(c,0,-2,30,INK);circ(c,10,-12,9,WH)
        if tear>0:
            q=(t*.7)%1;drop(c,-10,55+q*70,16*tear,BLUE,1-q**3)
def flame(c,x,y,s,t=0):
    with at(c,x,y,s*(1+.04*math.sin(t*9+x))):
        for k,col in((1,RED),(.6,YEL)):
            c.new_path();c.move_to(0,-80*k+20);c.curve_to(12*k,-40*k+20,50*k,-18*k+20,42*k,22*k+20);c.curve_to(36*k,52*k+10,-36*k,52*k+10,-42*k,22*k+20);c.curve_to(-46*k,-6*k+20,-14*k,-20*k+20,0,-80*k+20);c.close_path();fill(c,col)
def thermo(c,x,y,h,k,col=RED,lab=None):
    rr(c,x-18,y-h,36,h+10,18,WH);rrs(c,x-18,y-h,36,h+10,18,INK,5);circ(c,x,y+22,34,WH);ring(c,x,y+22,34,INK,5);circ(c,x,y+22,24,col)
    rr(c,x-9,y-(h-18)*k,18,(h-18)*k+14,9,col)
def pot(c,x,y,s=1,col=hx('#5B7C8D')):
    with at(c,x,y,s):
        rr(c,-215,-64,430,26,13,mix(col,INK,.35));rrp(c,-170,-90,340,200,30);fill(c,col);rr(c,-182,-100,364,24,10,mix(col,WH,.3))
def glass(c,x,y,s,col,lev=.8):
    with at(c,x,y,s):
        c.new_path();b=lambda q:(-70+16*q)
        y0=100-200*lev;l=b((y0+100)/200)
        c.move_to(l+6,y0);c.line_to(-l-6,y0);c.line_to(50,94);c.line_to(-50,94);c.close_path();fill(c,col)
        c.new_path();c.move_to(-70,-100);c.line_to(-54,100);c.line_to(54,100);c.line_to(70,-100);stroke(c,INK,6)
ICON=dict(onion=onion,egg=lambda c,x,y,s=1:eggcut(c,x,y,s),pasta=pasta,apple=apple,chili=chili,range=mwave,curry=curry)
ORDER=['onion','egg','pasta','apple','chili','range','curry']
