from fns import *
import fns,parse,re
CX,CY=960,480
class V:i=2;sec=None;k=0;n=7   # 今の動画・章
def H(*a):return [hx('#'+x) for x in a]
GB=['#FFE14A','#FFEC85','#F2C52E']
ST=['#C2452F','#3B5BA5','#124443'];TTLI=[None]
TH={
2:dict(bg='#FBEFE7',acc=H('C8553D','3F7FA6','8A5A9E','B5413C','5F7F3E','2F7FA0','A04A78','3E8A7A','5A62A8','B06A1F'),one='side'),
3:dict(bg='#FFF6DC',acc=H('2F6AA3','5A6770','C98A12','3D5A99','3A86C0','D07A10','3C5C94','2E83B8','B5484A','9A6A35'),one='stack'),
4:dict(bg='#F2E8D5',acc=H('3B5BA5','C2452F','3E7F4F','8B2F3C','7A5A1E','A33B2A','8A4B2A','C26A17','3A7C8C','B5487A'),one='side'),
5:dict(bg='#EDF5E6',acc=H('D9731A','8A6A2F','C08A22','B04A7A','DB5C82','A87B12','3F6E93','9A6A7A','8A5A3A','3A4450'),one='stack'),
6:dict(bg='#DCEFF9',acc=H('1E6FBF','3C86B5','2F6FA8','4C6E8C','5A5F96','A04E86','A8401E','6A4A90','4B4F95','F2CE6B'),one='stack'),
7:dict(bg='#D9EEEE',acc=H('2E8C94','4B8B3B','B5643C','D0603A','6F5FA8','2F8F7A','8A6A4A','3F78B0','A88A10','C08A10'),one='side'),
8:dict(bg='#E6EEF2',acc=H('0F8F7C','B98500','C43D36','39434C','D0661A','4A5A66','2F7FA8','C0762A','5F6E78','2B62AE'),one='stack'),
9:dict(bg='#131C3A',acc=H('F0A07A','F2C75C','8FB4F0','9AD6A8','E8C08A','E58CB8','A99BEF','8FC8E8','9DC4D8','FFC46B'),one='side'),
11:dict(bg=GB[0],acc=H('E2364B','1F78C8','E07A10','7A3FB0','D6337A','1E8A5A','2E5FD0','C2410C','0E7C86','B0207A'),one='stack'),
10:dict(bg='#0F3B3A',acc=H('E8A0B0','BFD98A','F0D080','D5DEE2','EBC45F','9FD0E6','E09A66','F0B84A','BFD98A','FFD45C'),one='stack')}
SKYS=[('#8CC8EE','#E4F4FC'),('#9AD0EF','#EAF6FB'),('#86C5F0','#E8F6FF'),('#A9BAC6','#DDE5EA'),('#98A5BE','#D6DCE6'),('#BFD9E8','#FCEBD8'),('#F39A6B','#FBDDB4'),('#A99BC9','#F2D3C4'),('#8F93C4','#D9D3E6'),('#101A3A','#2B3B6B')]
def setth(i,k,kind):
    d=TH[i];a=d['acc'];S.bg=hx(d['bg']);S.acc=a[min(k,len(a)-1)] if kind=='sec' else (a[0] if i not in(9,10) else a[-1])
    S.dark=i in(9,10) or (i==6 and (kind=='outro' or k==9) and kind!='intro')
    if i==6 and S.dark:S.bg=hx('#1B2750');S.acc=a[6]
    S.ink=hx('#F3F5FA') if S.dark else INK;S.sub=hx('#AEBBD6') if S.dark else SUB
    S.card=mix(S.bg,WH,.1) if S.dark else WH;S.on=hx('#18223C') if S.dark else WH
    AC[0]=S.acc if not S.dark else hx('#2B3B6B')
tc=lambda s:s.replace('℃','度').replace('→','：')
def tw(c,s,z,f):
    c.select_font_face('Zen'+f);c.set_font_size(z);k=(s,z,f)
    if k not in F:c.save();c.identity_matrix();F[k]=c.text_extents(s)[4];c.restore()
    return F[k]
def wrap(s):
    m=len(s)/2;b=[i+1 for i,ch in enumerate(s[:-1]) if ch in'、。？！ ']
    b=[i for i in b if abs(i-m)<len(s)*.3]
    if not b:b=[i+1 for i,ch in enumerate(s[:-2]) if ch in'はがのをにでと'and abs(i-m)<len(s)*.25] or [int(m)]
    j=min(b,key=lambda i:abs(i-m));return s[:j].rstrip('、'),s[j:]
def FT(c,s,x,y,z,w,col=None,f='K',al='c',a=1,mn=.62):
    "幅wに収める。縮めすぎるなら2行"
    s=tc(s);W_=tw(c,s,z,f);col=col or S.ink
    if W_<=w:T(c,s,x,y,z,col,f,al,a);return z
    if w/W_>=mn:z=int(z*w/W_);T(c,s,x,y,z,col,f,al,a);return z
    p=wrap(s);z2=min(z,int(z*.98*w/max(tw(c,q,z,f) for q in p)));T(c,p[0],x,y-z2*.66,z2,col,f,al,a);T(c,p[1],x,y+z2*.66,z2,col,f,al,a);return z2*2.3
# ---- 台座(動画ごとに変える)
def plate(c,x,y,r,k=1):
    if k<=.02:return
    i=V.i
    with at(c,x,y,k):
        if i==2:circ(c,0,0,r,WH);c.new_path();c.arc(0,0,r,-.8,1.9);stroke(c,mix(S.acc,WH,.45),9)
        elif i==3:rr(c,-r+9,-r+11,2*r,2*r,r*.3,mix(S.acc,BG,.35));rr(c,-r,-r,2*r,2*r,r*.3,WH);rrs(c,-r,-r,2*r,2*r,r*.3,S.acc,8)
        elif i==4:
            rr(c,-r,-r,2*r,2*r,2,WH);n=9
            for j in range(n+1):
                q=-r+2*r*j/n
                for p in((q,-r),(q,r),(-r,q),(r,q)):circ(c,*p,r*.055,S.bg)
            rrs(c,-r*.82,-r*.82,1.64*r,1.64*r,4,mix(S.acc,WH,.5),4)
        elif i==5:ell(c,0,r*.82,r*.95,r*.2,mix(S.acc,S.bg,.72))
        elif i==6:circ(c,0,0,r,S.card,.55 if not S.dark else .9)
        elif i==7:circ(c,0,0,r,mix(S.acc,WH,.86));ring(c,0,0,r,mix(S.acc,WH,.55),6);ell(c,-r*.5,-r*.55,r*.2,r*.12,WH,.95)
        elif i==8:rrp(c,-r,-r,2*r,2*r,r*.16);fill(c,WH);rrs(c,-r*.93,-r*.93,1.86*r,1.86*r,r*.12,S.acc,7);line(c,[(0,r),(0,r+26)],GR,12)
        elif i==9:circ(c,0,0,r,S.card);circ(c,0,0,r*.86,mix(S.card,S.acc,.1))
        elif i==10:circ(c,0,0,r,mix(S.bg,WH,.12));ring(c,0,0,r,mix(S.bg,S.acc,.6),5)
        elif i==11:circ(c,r*.09,r*.1,r,DK);circ(c,0,0,r,WH);ring(c,0,0,r,DK,r*.07)
def nopl(n):return n[0]=='"' or (V.i==10 and (n.startswith('!yen') or n.startswith('!giza') or n.startswith('!nohole') or n=='!bill'))
def obj(c,n,x,y,r,k,t,ph=0):
    "台座つきアイコン"
    if k<=.02:return
    b=math.sin(t*1.7+ph)*r*.025
    if nopl(n):ic(c,n,x,y+b,r*1.85*k);return
    plate(c,x,y,r,k);ic(c,n,x,y+b-(r*.02 if V.i!=5 else 0),r*(1.28 if V.i!=5 else 1.72)*k)
# ---- 配置
def items(s):
    o=[]
    for st_,g in enumerate(re.split(r' / ',s)):
        for w in re.split(r' (?=[!"A-Za-z0-9\-]+[^ ]*(?::|$| ))',g):
            a,_,b=w.strip().partition(':');o.append((a,b,st_))
    return o
def row(c,t,D,L,a):
    I=items(a);n=len(I);ns=I[-1][2]+1;d=L[1] if len(L)>1 else D;p=min(500,1620/n);r=min(185,p*.41);lb=any(b for _,b,_ in I);y=-50 if lb else -10
    for j,(ic_,b,s) in enumerate(I):
        k=pop(t,.1+s*d*.88/ns+.09*j*(ns==1 or 1)*(.4 if ns>1 else 1));x=(j-(n-1)/2)*p;obj(c,ic_,x,y,r,k,t,j)
        if b:FT(c,b,x,y+r+(62 if V.i!=8 else 78),min(58,r*.36+8),p*.97,None,'K',a=min(1,max(0,k)))
def flow(c,t,D,L,a):
    I=[w.strip().partition(':')[::2] for w in a.split(' > ')];n=len(I);d=max(1.,(L[1] if len(L)>1 else D)*.8);p=min(620,1560/n);r=min(180,p*.335)
    for j,(ic_,b) in enumerate(I):
        t0=.1+j*d/n;x=(j-(n-1)/2)*p;k=pop(t,t0);obj(c,ic_,x,-50,r,k,t,j)
        if b:FT(c,b,x,-50+r+(62 if V.i!=8 else 78),56,p*.94,None,'K',a=min(1,max(0,k)))
        if j:
            xm=x-p/2;g=(p-2*r)*.34
            if nopl(ic_) or nopl(I[j-1][0]):g*=.6
            arrow(c,xm-g,-50,xm+g,-50,e(t,t0-.25,.4),S.acc,14,36)
def vs(c,t,D,L,a):
    I=[w.partition(':')[::2] for w in re.split(r' (?=[!"A-Za-z0-9\-]+[^ :]*:)',a)]
    for j,(ic_,b) in enumerate(I):
        k=e(t,.1+j*min(1.,D*.25),.5);x=(-1 if j==0 else 1)*400;x+=(1-k)*(-120 if j==0 else 120);col=S.acc if j else mix(S.acc,S.ink,.55)
        if k<=.01:continue
        rr(c,x-370,-310,740,620,36,S.card if S.dark else mix(col,WH,.86) if V.i!=7 else mix(col,WH,.9),k);rrs(c,x-370,-310,740,620,36,mix(col,S.bg,.35),5,k)
        ic(c,ic_,x,-75+5*math.sin(t*1.7+j),300*pop(t,.2+j*min(1.,D*.25)))
        p=re.split('[→＝：]',b)
        if len(p)>1:FT(c,p[0],x,148,48,690,S.sub if not S.dark else None,'B',a=k);FT(c,p[1],x,232,66,690,None if S.dark else col,'K',a=k)
        else:FT(c,b,x,190,66,690,None,'K',a=k)
    k=pop(t,.5);circ(c,0,-20,40*k,S.acc)
    if k>.5:[poly(c,[(q*22,-20),(q*5,-33),(q*5,-7)],S.on if S.dark else WH) for q in(-1,1)]
def one(c,t,D,L,a):
    ic_,b,s=(a.split(':')+['',''])[:3];k=pop(t,.1);q=e(t,.35)
    if TH[V.i]['one']=='side' and b:
        obj(c,ic_,-430,-10,250,k,t);x=250
        z=FT(c,b,x,-10 if not s else -50,104,820,None,'K',a=q,mn=.5)
        line(c,[(x-380*q,100),(x+380*q,100)],S.acc,10) if not s else FT(c,s,x,90,54,820,S.acc if not S.dark else S.sub,'B',a=e(t,.8))
    else:
        obj(c,ic_,0,-105 if b else 0,205,k,t)
        if b:FT(c,b,0,200 if s else 225,88,1500,None,'K',a=q)
        if s:FT(c,s,0,290,50,1400,S.acc if not S.dark else S.sub,'B',a=e(t,.8))
def deco(c,t,w,y):   # bigの飾り
    i=V.i;k=e(t,.25,.6);w=min(w,1500)
    if i in(2,6,9):line(c,[(-w/2*k,y),(w/2*k,y)],S.acc,12)
    elif i in(3,10):
        for s in(-1,1):line(c,[(s*(w/2+60),-90),(s*(w/2+60+50*k),-120)],S.acc,12);line(c,[(s*(w/2+70),0),(s*(w/2+70+60*k),0)],S.acc,12);line(c,[(s*(w/2+60),90),(s*(w/2+60+50*k),120)],S.acc,12)
    elif i==4:rrs(c,-w/2-60,-170,w+120,340,10,mix(S.acc,S.bg,.2),8,k)
    elif i==5:rr(c,-w/2*k,y-46,w*k,44,0,YEL,.5)
    elif i==7:
        for j in range(5):circ(c,(j-2)*w/4.6+20*math.sin(t+j),y+50+14*math.sin(t*1.3+j*2),(16+j%3*9)*k,mix(S.acc,WH,.6))
    elif i==8:rr(c,-w/2-70,-175,w+140,350,30,S.acc,k);rrs(c,-w/2-52,-157,w+104,314,20,WH,7,k)
    elif i==11:rr(c,-w/2*k-10,y-30,(w+20)*k,26,4,S.acc)
def big(c,t,D,L,a):
    b,_,s=a.partition(':');b=tc(b);w=min(1440,tw(c,b,130,'K'));sg=V.i==8;deco(c,t,max(w,tw(c,s,56,'B') if s else 0),95 if not s else 60)
    q=e(t,.05,.4);y=-12 if not s else -45
    with at(c,0,y,.9+.1*q):FT(c,b,0,0,130,1440,WH if sg else None,'K',a=q,mn=.55)
    if s:FT(c,s,0,105 if not sg else 95,56,1440,WH if sg else S.sub,'B',a=e(t,.5))
def num(c,t,D,L,a):
    b,_,s=a.partition(':');b=tc(b);k=pop(t,.1,.6);m=re.match(r'([^0-9]*)([\d,.]+)(.*)',b);z=290
    w=tw(c,b,z,'K');
    if w>1450:z=int(z*1450/w)
    if m and re.search(r'\d',m[3]):m=None
    if V.i in(9,10,6,11):z=min(z,int(z*(470 if V.i!=11 else 520)/tw(c,b,z,'K'))) if not m else min(z,int(290*470/(tw(c,m[1],159,'K')*(m[1]!='')+tw(c,m[2],290,'K')+tw(c,m[3],159,'K')*(m[3]!=''))))
    if V.i in(3,5,8,11):circ(c,0,-50,330*k,mix(S.acc,WH,.82) if V.i!=11 else WH);V.i==11 and ring(c,0,-50,330*k,DK,14)
    elif V.i in(9,10,6):ring(c,0,-75,285,mix(S.bg,S.acc,.35),10,k if k<1 else 1);c.new_path();c.arc(0,-75,285,-pi/2,-pi/2+2*pi*io(t,.2,1.6));stroke(c,S.acc,14)
    with at(c,0,-50 if V.i not in(6,9,10) else -75,k):
        if m:
            p=[(m[1],z*.55),(m[2],z),(m[3],z*.55)];ws=[tw(c,x,int(y),'K') if x else 0 for x,y in p];x=-sum(ws)/2
            for (s_,y),w_ in zip(p,ws):
                if s_:T(c,s_,x,(z-y)*.3,int(y),S.acc,'K','l')
                x+=w_
        else:T(c,b,0,0,z,S.acc,'K')
    FT(c,s,0,330 if V.i==11 else 205 if V.i not in(3,5,8,9,10,6,11) else 270 if V.i in(6,9,10) else 235,72,1500,None,'K',a=e(t,.5))
def mark(c,o,x,y,r,k,w=None):
    w=w or r*.24
    if o:c.new_path();c.arc(x,y,r,-pi/2,-pi/2+2*pi*k);stroke(c,hx('#E5493A'),w)
    else:
        r*=.82
        for i,(sx) in enumerate((1,-1)):
            q=cl(k*2-i)
            if q:line(c,[(x-r*sx,y-r),(x-r*sx+2*r*sx*q,y-r+2*r*q)],hx('#2F74C8') if not S.dark else hx('#7FB4F5'),w)
def ox(c,t,D,L,a):
    o,_,s=a.partition(':');o=o.strip()=='o';mark(c,o,0,-85,190,io(t,.05,.55));FT(c,s,0,220,82,1500,None,'K',a=e(t,.5))
def count(c,t,t0,n,x,y):
    if t0<t<t0+n:
        u=(t-t0)%1;circ(c,x,y,62,S.acc);c.new_path();c.arc(x,y,76,-pi/2,-pi/2+2*pi*(1-(t-t0)/n));stroke(c,S.acc,9);T(c,str(n-int(t-t0)),x,y,72,WH,'K')
def quiz(c,t,D,L,a,ld):
    O=a.split('|');A=len(L)>1 and t>=L[1]+.3;ta=t-(L[1]+.3) if len(L)>1 else -1
    for j,s in enumerate(O):
        ok=s.startswith('*');s=s.lstrip('*');k=e(t,.1+j*.35,.5);y=-190+j*190;x=(1-k)*300;al=k*(1 if not A or ok else .32);z=1+.04*pop(ta,0) if A and ok else 1
        with at(c,x,y,z):
            rr(c,-740,-76,1480,160,40,mix(S.acc,BG,.3),al*.6);rr(c,-740,-82,1480,160,40,S.acc if A and ok else WH,al);rrs(c,-740,-82,1480,160,40,S.acc,7,al);circ(c,-655,-2,50,YEL if A and ok else S.acc,al);T(c,str(j+1),-655,-2,62,INK if A and ok else WH,'K',a=al)
            FT(c,s,-565,-2,62,1180,WH if A and ok else INK,'K','l',al)
    if len(L)>1:count(c,t,L[1]-3.2,3,660,-310)
    if A:mark(c,1,620,[i for i,s in enumerate(O) if s[0]=='*'][0]*190-190,62,io(ta,0,.4),18)
def think(c,t,D,L,a,ld):
    FT(c,V.sec['title'],0,-250,84,1560,None,'K')
    for s in(-1,1):
        k=pop(t,.2+.2*(s>0));b=1+.03*math.sin(t*4+s)
        with at(c,s*330,55,k*b):rr(c,-230,-190,460,380,50,WH);rrs(c,-230,-190,460,380,50,hx('#E5493A') if s<0 else hx('#2F74C8'),10);mark(c,s<0,0,0,115,1)
    count(c,t,D-3.2,3,0,55)
def bar(c,t,D,L,a):
    I=[w.rsplit(':',1) for w in a.split(' ')];m=max(float(v) for _,v in I);U={5:'約4〜5年',2:'約1〜2年'} if V.i==10 else {128:'128匹',55:'55匹'}
    for j,(n,v) in enumerate(I):
        y=-110+j*230;k=io(t,.3+j*.7,1);v=float(v);FT(c,n,-420,y,60,560,None,'K','r' if 0 else 'r');w=880*v/m*(1 if V.i==5 else 1 if j==0 else .83)
        rr(c,-390,y-65,w*k,130,18,S.acc if j==0 else mix(S.acc,S.ink,.3));T(c,U[int(v)],-390+w*k+24 if w<700 else -390+w*k-24,y,64,S.ink if w<700 else (INK if S.dark else WH),'K','l' if w<700 else 'r',a=k)
    if V.i==5:lab(c,'30分間に、体にとまった吸血バエの数' if 0 else 'からだにとまっていた、血を吸う虫の数',0,250,46,S.sub)
# ---- 背景・HUD・扉
_bg={}
def vgrad(c,a,b):
    g=C.LinearGradient(0,0,0,H_);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
H_=1080
def bgdraw(c):
    i,k=V.i,V.k;kind=V.sec['kind'];c.set_source_rgb(*S.bg);c.paint();rnd=random.Random(i)
    if i==2:
        circ(c,200,150,420,WH,.35);circ(c,1750,950,520,mix(S.acc,WH,.5),.18)
    elif i==3:
        for j in range(0,24,2):
            a=j*pi/12;c.new_path();c.move_to(960,480);c.line_to(960+1600*cos(a),480+1600*sin(a));c.line_to(960+1600*cos(a+pi/12),480+1600*sin(a+pi/12));c.close_path();fill(c,hx('#FFEBB5'),.55)
    elif i==4:
        for y in(0,1054):
            for j in range(-1,50):poly(c,[(j*80,y+26),(j*80+20,y),(j*80+60,y),(j*80+40,y+26)],(hx(ST[0]),hx(ST[1]))[j%2])
        for j in range(5):ring(c,1780,60,60+j*26,mix(S.acc,S.bg,.8),4)
    elif i==5:
        for j in range(0,1920,60):line(c,[(j,0),(j,1080)],hx('#DCE9D2'),2)
        for j in range(0,1080,60):line(c,[(0,j),(1920,j)],hx('#DCE9D2'),2)
    elif i==6:
        a,b=SKYS[0 if kind=='intro' else 9 if kind=='outro' else k];vgrad(c,hx(a),hx(b))
        if S.dark:[circ(c,rnd.uniform(0,1920),rnd.uniform(0,860),rnd.uniform(1.5,4),WH,.7) for _ in range(90)]
        else:
            for _ in range(5):x,y=rnd.uniform(0,1900),rnd.uniform(120,760);[circ(c,x+q*60,y+abs(q)*14,62-abs(q)*14,WH,.16) for q in(-2,-1,0,1,2)]
    elif i==7:
        for j in range(0,1920,120):line(c,[(j,0),(j,1080)],hx('#C9E4E4'),5)
        for j in range(0,1080,120):line(c,[(0,j),(1920,j)],hx('#C9E4E4'),5)
        rr(c,88,118,1744,744,44,hx('#BFDBDB'));rr(c,80,106,1760,744,44,hx('#FBFDFD'))
    elif i==8:
        x=-40
        while x<1960:w=rnd.uniform(110,220);h=rnd.uniform(120,420);rr(c,x,870-h,w,h,6,hx('#D9E4EA'));[rr(c,x+16+q*34,890-h+p*44,18,24,3,hx('#E9F1F4')) for q in range(int((w-20)//34)) for p in range(int((h-30)//44))];x+=w+10
        rr(c,0,862,1920,218,0,hx('#46525B'))
    elif i==9:
        vgrad(c,*[(hx('#0E1530'),hx('#22305E')),(hx('#1A2350'),hx('#4B4474')),(hx('#26305F'),hx('#8A5A6B'))][0 if kind!='sec' or k<8 else k-7]);[circ(c,rnd.uniform(0,1920),rnd.uniform(0,860),rnd.uniform(1.2,3.4),WH,.5) for _ in range(80)]
    elif i==11:
        for j in range(72):
            a=j*pi/36;a2=a+pi/36*.45;c.new_path();c.move_to(960,470);c.line_to(960+1800*cos(a),470+1800*sin(a));c.line_to(960+1800*cos(a2),470+1800*sin(a2));c.close_path();fill(c,hx(GB[1]),.8)
        for x in range(0,1920,34):
            for y in range(0,1080,34):
                d=((x-960)**2/1.6+(y-470)**2)**.5
                if d>820:circ(c,x+(y//34%2)*17,y,min(9,(d-820)/40),hx(GB[2]))
    elif i==10:
        for j in range(-12,24,2):poly(c,[(j*100,0),(j*100+100,0),(j*100-500,1080),(j*100-600,1080)],hx(ST[2]))
def hud(c,t,T0):
    i,k,n=V.i,V.k,V.n;sec=V.sec;m=sec['kind']
    if m=='intro':return
    if m=='outro' and i not in(8,6):return
    if i==2:
        body(c,1848,200,.46,col=mix(S.acc,WH,.55));x,y=BP[sec['tag']];b=1+.25*sin(t*4);circ(c,1848+x*.46,200+y*.46,13*b,RED);T(c,sec['tag'],1848,338,40,S.acc,'K')
    elif i==3:
        for j in range(10):x=960+(j-4.5)*92;circ(c,x,62,32,S.acc if j==k else mix(S.acc,WH,.55) if j<k else WH);ring(c,x,62,32,S.acc,4);T(c,str(j+1),x,62,36,WH if j<=k else S.acc,'K')
    elif i==4:
        rrs(c,66,52,tw(c,sec['tag'],38,'K')+150,66,8,S.acc,4);T(c,'ふるさと',86,86,24,S.acc,'B','l');T(c,sec['tag'].replace('から',''),190,86,38,S.acc,'K','l')
    elif i==5:
        for j in range(10):
            x=1142+j*74;rr(c,x-32,26,64,64,10,WH);rrs(c,x-32,26,64,64,10,S.acc if j==k else LINE,4)
            if j<k:mark(c,j in(3,6,9),x,58,18,1,6)
            else:T(c,str(j+1),x,58,32,S.acc if j==k else LINE,'K')
    elif i==6:
        if m=='outro':return
        P=[(620+j*17,96-64*sin(j/40*pi)) for j in range(41)];line(c,P,S.sub,4,.7,[4,12]);u=k/9;x,y=620+680*u,96-64*sin(u*pi);(circ(c,x,y,24,hx('#FFD45C')),ring(c,x,y,24,hx('#E8A920'),4)) if k<7 else ic(c,'crescent-moon',x,y,60);T(c,sec['tag'],80,62,54,S.ink,'K','l')
    elif i==7:ic(c,'envelope',126,58,76);T(c,sec['tag'],180,60,46,S.acc,'K','l');FT(c,sec['title'],1830,60,36,1400,S.sub,'B','r')
    elif i==8:
        u=(V.k+min(1,t/sec['dur']))/10 if m=='sec' else 1;line(c,[(120,892),(1800,892)],hx('#6E7B85'),8);line(c,[(120,892),(120+1680*u,892)],YEL,8)
        for j in range(10):circ(c,120+168*j+84,892,10,YEL if u*10>=j+.5 else hx('#8C99A2'))
        flip(c,'person-walking',120+1680*u,866+4*abs(sin(t*5)) if 0 else 872,66)
        if m=='sec':chip(c,sec['tag'],1740-tw(c,sec['tag'],38,'K')/2,60,38,S.acc,WH,1,'K')
    elif i==9:
        mm=sec['tag'];T(c,mm,80,64,56,S.acc,'K','l');ic(c,'crescent-moon' if k<8 else 'sun',1840,70,84)
    elif i==10:
        for j in range(10):x=990+j*94;on=j==k;circ(c,x,62,36 if on else 27,S.acc if on else mix(S.bg,WH,.14 if j>k else .4));T(c,str(10-j),x,62,44 if on else 32,hx('#123') if 0 else (DK if on or j<k else S.sub),'K')
def door(c,t,D):   # 章の扉
    i=V.i;s=V.sec;ttl,tg,ico=s['title'],s['tag'],s['icon'];k=e(t,.1,.5);p=pop(t,.35,.6);x,y=960,480
    if i==2:
        body(c,400,490,1.62,col=mix(S.acc,WH,.5));bx,by=BP[tg];ring(c,400+bx*1.62,490+by*1.62,55+10*sin(t*4),RED,10,k);FT(c,tg,1180,210,76,700,S.acc,'K');FT(c,ttl,1180,390,100,1080,None,'K',a=k,mn=.8);ic(c,ico,1180,660,250*p)
    elif i==3:
        rr(c,260,140,1400,700,60,S.acc,k);rr(c,290,170,1340,640,44,WH,k);chip(c,tg,960,140,84,YEL,INK,p,'K');ic(c,ico,960,390,290*p);FT(c,ttl,960,680,88,1260,None,'K',a=k)
    elif i==4:
        with at(c,960,480,k,-.02*(1)):rr(c,-760,-330,1520,660,12,WH);line(c,[(160,-270),(160,270)],LINE,4);ic(c,ico,460,-130,270*p) if 1 else 0;FT(c,ttl,-300,-60,170,820,None,'K');T(c,tg.replace('生まれ','生まれ'),-300,120,64,S.acc,'K');[line(c,[(240,90+j*70),(690,90+j*70)],LINE,4) for j in range(3)]
        with at(c,1280,640,p,-.25):ring(c,0,0,105,hx(ST[0]),8);ring(c,0,0,82,hx(ST[0]),4);T(c,'里帰り',0,-14,42,hx(ST[0]),'K');T(c,f'{V.k+1}/10',0,34,34,hx(ST[0]),'K')
    elif i==5:
        with at(c,960,470,k,.012*sin(t)):rr(c,-800,-300,1600,620,24,WH);rrs(c,-780,-280,1560,580,16,S.acc,7)
        chip(c,tg,420,230,64,S.acc,WH,p,'K');ic(c,ico,960,380,290*p);FT(c,ttl,960,660,92,1440,None,'K',a=k);T(c,'？',1560,370,220,mix(S.acc,WH,.5),'K',a=k)
    elif i==6:
        T(c,tg,960,230,110,S.acc,'K',a=k);ic(c,ico,960,460,290*p);FT(c,ttl,960,730,100,1600,None,'K',a=k)
    elif i==7:
        ic(c,'envelope-with-arrow',330,300,220*p);chip(c,tg,300,480,54,S.acc,WH,p,'K')
        with at(c,1130,470,k):rr(c,-620,-250,1240,500,60,mix(S.acc,WH,.85));poly(c,[(-610,-60),(-690,0),(-610,60)],mix(S.acc,WH,.85));ic(c,ico,0,-120,190);FT(c,'「'+ttl+'」',0,110,80,1140,None,'K')
    elif i==8:
        rr(c,945,500,30,370,4,GR);
        with at(c,960,400,k):rr(c,-780,-270,1560,560,40,S.acc);rrs(c,-755,-245,1510,510,28,WH,8);ic(c,ico,-540,10,300);FT(c,tg,210,-130,52,1000,mix(S.acc,WH,.75),'B');FT(c,ttl,210,50,92,1000,WH,'K')
    elif i==9:
        T(c,tg.split('前')[-1].split('後')[-1],960,290,250,S.acc,'K',a=k);T(c,'午後' if '後' in tg else '午前',960,120,56,S.sub,'B',a=k);ic(c,ico,960,540,200*p);FT(c,ttl,960,750,92,1600,None,'K',a=k)
    elif i==10:
        q=io(t,0,.35);z=1+2.2*(1-q);c.save()
        with at(c,470,470,z):ring(c,0,0,270,S.acc,16,q);circ(c,0,0,240,mix(S.bg,WH,.12),q);T(c,str(10-V.k),0,-20,330 if V.k else 250,S.acc,'K',a=q);T(c,'位',150,130,80,S.ink,'K',a=q)
        c.restore();FT(c,ttl,1240,330,104,960,None,'K',a=k);ic(c,ico,1240,620,270*p)
def ttl(c,t,D):    # 題名
    i=V.i;m=V.meta;k=e(t,.1,.7);I=TTLI[0] or {2:'person',3:'red-question-mark',4:'ship',5:'!kingyo',6:'sun',7:'bathtub',8:'person-walking',9:'crescent-moon',10:'purse'}[i]
    with at(c,960,470,.94+.06*k):
        if i in(3,8,10,7):rr(c,-820,-290,1640,560,50,S.acc if not S.dark else mix(S.bg,WH,.1),k)
        if i==4:rr(c,-800,-290,1600,560,10,WH,k)
        w=i in(3,7,8);ic(c,I,0,-190,200*pop(t,.2));p=m['title'];FT(c,p,0,20,130,1500,WH if w else None,'K',a=k);FT(c,m['sub'],0,175,56,1500,WH if w else S.sub,'B',a=e(t,.6))
        line(c,[(-300*k,108),(300*k,108)],YEL if w or S.dark else S.acc,9)
def caption(c,s):
    i=V.i;z=48;s=s.rstrip('。') if 0 else s
    col=S.ink if i!=8 else WH
    if i!=8:rr(c,0,880,1920,200,0,mix(S.bg,(0,0,0),.28) if S.dark else WH,.82);line(c,[(0,880),(1920,880)],S.acc,5)
    if i==4:
        for j in range(-1,50):poly(c,[(j*80,1080),(j*80+20,1054),(j*80+60,1054),(j*80+40,1080)],(hx(ST[0]),hx(ST[1]))[j%2])
    y=980 if i!=8 else 1000
    if tw(c,s,z,'B')<=1660:T(c,s,960,y-6,z,col,'B')
    else:
        a,b=wrapc(s);zz=min(z,int(z*1740/max(tw(c,a,z,'B'),tw(c,b,z,'B'))));T(c,a,960,y-38,zz,col,'B');T(c,b,960,y+32,zz,col,'B')
def wrapc(s):
    m=len(s)/2;b=[i+1 for i,ch in enumerate(s[:-1]) if ch in'、。？！'];j=min(b,key=lambda i:abs(i-m)) if b else int(m);return s[:j],s[j:]
LAY=dict(row=row,flow=flow,vs=vs,one=one,big=big,num=num,ox=ox,quiz=quiz,think=think,bar=bar)
def shots(sec):
    o=[]
    for j,l in enumerate(sec['lines']):
        d=l['dir']
        if d in('=','ans'):o[-1]['ls'].append(l)
        else:o.append(dict(d=d or 'door',ls=[l]))
    for a,b in zip(o,o[1:]+[None]):a['t0']=a['ls'][0]['t']-.2 if a is not o[0] else 0;a['t1']=b['ls'][0]['t']-.2 if b else sec['dur']
    return o
def frame(c,meta,sec,k,t):
    V.meta=meta;V.sec=sec;V.k=k;setth(V.i,k,sec['kind']);key=(V.i,k,sec['kind'])
    if key not in _bg:
        _bg.clear();s=C.ImageSurface(C.FORMAT_RGB24,W,H_);bgdraw(C.Context(s));_bg[key]=s
    c.set_source_surface(_bg[key]);c.paint()
    if 'sh' not in sec:sec['sh']=shots(sec)
    sh=[s for s in sec['sh'] if s['t0']<=t+1e-6][-1];u=t-sh['t0'];D=sh['t1']-sh['t0'];L=[l['t']-sh['t0'] for l in sh['ls']] or [0];L[0]=0
    nm,_,a=sh['d'].partition(' ')
    if nm!='door':hud(c,t,0)
    if nm=='door':door(c,u,D)
    elif nm=='title':ttl(c,u,D)
    else:
        with at(c,CX,CY+(8 if V.i==7 else 0)):
            if V.i==7:c.scale(.94,.94)
            c.save();q=e(u,0,.3);c.translate(40*(1-q),0)
            if nm=='fn':FN[a](c,u,D,L)
            elif nm=='route':p,_,b=a.partition(':');fns.route(c,u,D,L,p,b)
            elif nm in('quiz','think'):LAY[nm](c,u,D,L,a,0)
            else:LAY[nm](c,u,D,L,a)
            c.restore()
    cur=[l for l in sec['lines'] if l['t']-.12<=t]
    if cur:caption(c,cur[-1]['text'])
    if t<.45 and not(k==0 and sec['kind']=='intro'):   # 章の切りかえ
        q=io(t,0,.45);m=V.i%4
        if m==0:rr(c,1920*q,0,1920,1080,0,S.acc)
        elif m==1:rr(c,0,-1080*q,1920,1080,0,S.acc)
        elif m==2:rr(c,-1920*q,0,1920,1080,0,S.acc)
        else:
            for j in range(6):rr(c,j*320+320*q/1,0,320*(1-q),1080,0,S.acc)
# ===== 枠11: ギャグ寄り（2人の掛け合い・テンポ速め）=====
PK=hx('#E0457B');ZG=hx('#4FA83A')
def outl(c,s,x,y,z,col,oc,w,al='c',a=1):
    c.select_font_face('ZenK');c.set_font_size(z);ww=c.text_extents(s)[4];X=x-ww/2 if al=='c' else x if al=='l' else x-ww
    c.new_path();c.move_to(X,y+z*.37);c.text_path(s);c.set_source_rgba(*oc,a);c.set_line_width(w);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgba(*col,a);c.fill();return ww
def stars(c,n,x,y,r,k=1):
    for j in range(5):
        q=pop(k,j*.08,.3) if k<5 else 1
        if q<=.01:continue
        P=[(x+j*r*2.3+r*q*(1 if m%2==0 else .45)*cos(-pi/2+m*pi/5),y+r*q*(1 if m%2==0 else .45)*sin(-pi/2+m*pi/5)) for m in range(10)]
        poly(c,P,hx('#E2364B') if j<n else hx('#E9D9A0'));c.new_path();c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();stroke(c,DK,4)
def burst(c,t,r0,r1,col,n=28,a=1):
    rnd=random.Random(int(t*12))
    for j in range(n):
        an=j*2*pi/n+rnd.uniform(-.06,.06);l=rnd.uniform(.75,1.1);w=rnd.uniform(.02,.045)
        c.new_path();c.move_to(r0*cos(an-w),r0*sin(an-w)*.62);c.line_to(r1*l*cos(an),r1*l*sin(an)*.62);c.line_to(r0*cos(an+w),r0*sin(an+w)*.62);c.close_path();fill(c,col,a)
def boom(c,t,D,L,a):
    b,_,s=a.partition(':');b=tc(b);k=pop(t,0,.35);sh=max(0,1-t/.35)
    burst(c,t,520,1300,DK,22,.4*min(1,t/.12+.2))
    dx=random.Random(int(t*60)).uniform(-1,1)*18*sh;dy=random.Random(int(t*60)+7).uniform(-1,1)*14*sh
    with at(c,dx,dy-20,k,-.04):
        z=min(240,int(240*1500/max(1,tw(c,b,240,'K'))));rr(c,-tw(c,b,z,'K')/2-60+14,-z*.62+16,tw(c,b,z,'K')+120,z*1.24,30,DK)
        rr(c,-tw(c,b,z,'K')/2-60,-z*.62,tw(c,b,z,'K')+120,z*1.24,30,S.acc);outl(c,b,0,0,z,WH,DK,z*.1)
    if s:FT(c,s,0,250,64,1500,DK,'K',a=e(t,.3))
LAY['boom']=boom
_shots0=shots
def shots(sec):
    if V.i==11:
        for l in sec['lines']:
            if l['dir'].startswith('tsk'):l['tk']=l['dir'][4:];l['dir']='='
    o=_shots0(sec)
    if V.i==11 and sec['kind']=='sec' and sec['lines']:
        t1=sec['lines'][0]['t']-.15;o[0]['t0']=t1;o.insert(0,dict(d='door',ls=[],t0=0,t1=t1))
    return o
_hud0=hud
def hud(c,t,T0):
    if V.i!=11:return _hud0(c,t,T0)
    sec=V.sec
    if sec['kind']!='sec':return
    rr(c,46,30,250,74,14,DK);T(c,'疑問',96,67,34,YEL,'K');T(c,f'No.{V.k+1}',208,67,46,WH,'K')
    rr(c,1386,30,488,74,14,WH);rrs(c,1386,30,488,74,14,DK,5);T(c,'くだらなさ',1478,67,30,DK,'K');stars(c,int(sec['tag']),1580,66,20)
_door0=door
def door(c,t,D):
    if V.i!=11:return _door0(c,t,D)
    s=V.sec;k=e(t,.05,.35);p=pop(t,.15,.45)
    with at(c,960,470,1):
        burst(c,t,520,1400,S.acc,40,.9)
        with at(c,0,-250,pop(t,0,.35),-.05):rr(c,-230+12,-70+12,460,140,20,DK);rr(c,-230,-70,460,140,20,YEL);rrs(c,-230,-70,460,140,20,DK,8);T(c,f'疑問 No.{V.k+1}',0,0,80,DK,'K')
        ic(c,s['icon'],0,-30,260*p)
        z=min(118,int(118*1640/max(1,tw(c,s['title'],118,'K'))));outl(c,s['title'],0,200,z,WH,DK,z*.1,a=k)
        rr(c,-300,268,600,86,18,WH,k);rrs(c,-300,268,600,86,18,DK,5,k);T(c,'くだらなさ',-160,311,34,DK,'K',a=k);stars(c,int(s['tag']),-30,311,22,t*3)
_ttl0=ttl
def ttl(c,t,D):
    if V.i!=11:return _ttl0(c,t,D)
    m=V.meta;k=e(t,.05,.4)
    with at(c,960,450,.9+.1*k):
        burst(c,t,560,1500,S.acc,40,.85)
        z=min(150,int(150*1640/tw(c,m['title'],150,'K')));rr(c,-860+16,-120+16,1720,250,40,DK);rr(c,-860,-120,1720,250,40,WH);rrs(c,-860,-120,1720,250,40,DK,10);outl(c,m['title'],0,5,z,S.acc,DK,z*.08)
        rr(c,-700,170,1400,90,20,DK,k);FT(c,m['sub'],0,215,52,1340,YEL,'K',a=k)
_cap0=caption
def caption(c,s):
    if V.i!=11:return _cap0(c,s)
    z_=s.startswith('Z ');s=s[2:] if z_ else s;col=ZG if z_ else PK;nm='ずんだもん' if z_ else 'めたん'
    rr(c,0,884,1920,196,0,WH,.94);rr(c,0,878,1920,10,0,DK)
    rr(c,40,848,tw(c,nm,40,'K')+56,64,32,col);rrs(c,40,848,tw(c,nm,40,'K')+56,64,32,DK,5);T(c,nm,68,880,40,WH,'K','l')
    z=50;y=990
    if tw(c,s,z,'K')<=1700:T(c,s,960,y,z,DK,'K')
    else:
        a,b=wrapc(s);zz=min(z,int(z*1760/max(tw(c,a,z,'K'),tw(c,b,z,'K'))));T(c,a,960,y-34,zz,DK,'K');T(c,b,960,y+36,zz,DK,'K')

_frame0=frame
def frame(c,meta,sec,k,t):
    _frame0(c,meta,sec,k,t)
    if V.i!=11:return
    for l in sec['lines']:
        if 'tk' in l and l['t']-.1<=t<=l['t']+l['d']+1.2:
            u=t-l['t']+.1;q=pop(u,0,.3);a=min(1,(l['t']+l['d']+1.2-t)/.25);txt=tc(l['tk']);z=60;w=tw(c,txt,z,'K')+70
            with at(c,TSKX[0]-w/2,800,q,-.05):
                rr(c,-w/2+8,-52+8,w,104,22,DK,a);rr(c,-w/2,-52,w,104,22,WH,a);rrs(c,-w/2,-52,w,104,22,DK,6,a);T(c,txt,0,0,z,hx('#E2364B'),'K',a=a)
            break

def gagpal(bg,ray,dot):
    GB[:]=[bg,ray,dot];TH[11]['bg']=bg

# ===== 2027-01 追加：同じ枠を複数の動画で使う（動画番号→枠・色・地図）=====
TSKX=[1880]   # ツッコミ札の右端（縦型ショートは内側に寄せる）
STY={40:4,41:4,42:4,43:10}
VC={
40:dict(bg='#F7ECD9',acc=H('B5462B','2F6E9E','7A8B2E','8B2F5C','C27A12','3E7F6F','A3402A','5A5FA8','B0602A','2E7DA3'),st=('#B5462B','#E0A526'),ttli='fork-and-knife-with-plate',mv=dict(c=(66,27),s=(8,10),wrap=-150,ymin=-12),wr=['ポルトガル','スペイン','オランダ','インドネシア','フランス','インド','イギリス','北海道']),
41:dict(bg='#E9F2E1',acc=H('2F7A4A','A0522D','3B6EA5','B5892A','6A4FA0','C0552F','2E8A7A','8A5A2E','B04A6A','4A6E2E'),st=('#2F7A4A','#C98A2E'),ttli='paw-prints',mv=dict(c=(150,12),s=(4.4,5.2),wrap=-25,ymin=-58),wr=['北海道','マレーシア','オーストラリア','ブラジル','ネパール','アンゴラ','カルタゴ','中国']),
42:dict(bg='#E4EEF6',acc=H('2B5C9E','C2452F','3E7F4F','8B2F8C','C27A12','2E7FA0','A33B4A','5A6A1E','B5487A','3A5C8C'),st=('#2B5C9E','#E07A2E'),ttli='world-map',mv=dict(c=(150,20),s=(4.4,5.2),wrap=-25,ymin=-58),wr=['メノルカ島','ニーム','ジェノバ','タキシード','ビキニ環礁','マラトン','シャンパーニュ','カナリア諸島','チワワ州','ハンブルク']),
43:dict(bg='#2A1C38',acc=H('9FD0F0','BFD9F0','E8EEF2','F2C2A0','F5A06A','F7864E','F26B3A','EE5A2A','FFE066','FFB020'),st=('#C2452F','#3B5BA5','#3A2450'),ttli='thermometer'),
}
def vid(i):
    V.i=STY.get(i,i);v=VC.get(i)
    if not v:return
    d=TH[V.i];d['bg']=v['bg'];d['acc']=v['acc'];ST[:len(v['st'])]=v['st'];TTLI[0]=v.get('ttli')
    if 'mv' in v:fns.MV.update(v['mv'])
    if 'wr' in v:fns.WR[:]=v['wr']
