from art import *
import json
class S:ink=INK;sub=SUB;acc=ACC['intro'];card=WH;bg=BG;dark=0;line=LINE
FN={}
def fn(f):FN[f.__name__]=f;return f
sin,cos=math.sin,math.cos
def lab(c,s,x,y,z=42,col=None,k=1,f='B',al='c'):
    if k>0:T(c,s,x,y+(1-min(k,1))*16,z,col or S.ink,f,al,a=min(1,max(0,k)))
def tag(c,s,x,y,k=1,z=40,col=None):chip(c,s,x,y,z,col or S.acc,WH,k)
def qb(p0,p1,p2,u):return tuple((1-u)**2*p0[i]+2*u*(1-u)*p1[i]+u*u*p2[i] for i in(0,1))
def path(c,pts,col,w,k=1,a=1):
    n=max(1,int((len(pts)-1)*k))
    if k>0:line(c,pts[:n+1],col,w,a)
# 座標は中心(0,0)、左右±780、上下±340。L=各行の開始秒, D=長さ
# ---- 2 体
def body(c,x,y,s,on=None,col=None,onc=None):
    col=col or mix(S.acc,WH,.7)
    with at(c,x,y,s):
        circ(c,0,-150,38,col);rr(c,-46,-104,92,150,34,col)
        line(c,[(-56,-82),(-84,0),(-92,62)],col,26);line(c,[(56,-82),(84,0),(92,62)],col,26)
        line(c,[(-24,40),(-28,130),(-28,206)],col,32);line(c,[(24,40),(28,130),(28,206)],col,32)
        line(c,[(-28,210),(-46,212)],col,24);line(c,[(28,210),(46,212)],col,24)
BP=dict(顔=(0,-142),頭=(0,-178),胸=(0,-72),お腹=(0,6),腕=(72,-40),指=(92,68),足=(28,200),目=(-13,-158),鼻=(0,-146),耳=(37,-150))
@fn
def vessel(c,t,D,L):
    k=io(t,D*.35,1.2);w=55+85*k
    rr(c,-760,-w-46,1520,2*w+92,40,hx('#F3C9B5'));rr(c,-760,-w-18,1520,2*w+36,30,hx('#D9695F'));rr(c,-760,-w,1520,2*w,10,hx('#F2A79B'))
    for i in range(16):
        x=-820+(i*107+t*(260-60*k))%1640;y=((i*53)%100/50-1)*(w-34)*.8
        if abs(x)<735:ell(c,x,y,32,22,hx('#C43D36'));ell(c,x,y,15,9,hx('#A52F2B'))
    ic(c,'shaved-ice',-560,-250,150);lab(c,'冷える',-420,-250,52,BLUE,1-k)
    if k>0:
        lab(c,'温めようと、急に広がる',120,-262,60,RED,k,'K')
        for x in(-300,0,300):arrow(c,x,-w+20,x,-w-70,k,RED,12,32);arrow(c,x,w-20,x,w+70,k,RED,12,32)
    lab(c,'のどの奥の血管',0,290,44)
@fn
def diaphragm(c,t,D,L):
    u=.5+.5*sin(t*1.7);y=40+70*u
    rr(c,-330,-330,660,650,130,mix(hx('#F6D8C6'),S.bg,.2))
    for s in(-1,1):
        with at(c,s*130,-120,1.+.12*u):blob(c,[(0,-140),(s*90,-120),(s*120,20),(s*110,120),(s*60,140),(-s*70,120),(-s*80,90),(-s*80,0),(-s*70,-130),(0,-140)],hx('#E89A9E'))
    line(c,[(0,-320),(0,-210),(-70,-150)],hx('#C9777E'),20);line(c,[(0,-210),(70,-150)],hx('#C9777E'),20)
    c.new_path();c.move_to(-325,y+60);c.curve_to(-200,y-70,200,y-70,325,y+60);stroke(c,hx('#B5413C'),26)
    ic(c,'!belly',0,y+170-40*u,170)
    k=e(t,.4);line(c,[(330,y+50),(440,40)],S.ink,4,k);lab(c,'横隔膜',560,40,64,hx('#B5413C'),k,'K')
    lab(c,'胸',-430,-170,56,None,k);lab(c,'お腹',-450,190,56,None,k)
    lab(c,'息を吸う' if cos(t*1.7)>0 else '息をはく',560,-190,52,S.acc,1,'K')
    arrow(c,560,-130 if cos(t*1.7)>0 else -60,560,-60 if cos(t*1.7)>0 else -130,1,S.acc,12,30)
@fn
def gut(c,t,D,L):
    n=60;up=[];dn=[];w=lambda x:150-95*math.exp(-((x-(-900+(t*260)%1900))/130)**2)
    for i in range(n+1):
        x=-760+i*1520/n;up.append((x,-w(x)));dn.append((x,w(x)))
    for o,col in((34,hx('#D97B80')),(0,hx('#F7C6C4'))):
        p=[(x,y-o) for x,y in up]+[(x,y+o) for x,y in dn[::-1]];poly(c,p,col)
    q=-900+(t*260)%1900
    for i in range(14):
        x0=-700+i*110;x=x0+max(0,q+150-x0) if q+150>x0 else x0
        y=((i*37)%10-5)*16
        x+=((i*41)%9)*24 if x>x0 else 0
        if x<740:
            if i%3:ring(c,x,y*.8,14+i%4*5,BLUE,5)
            else:circ(c,x,y,17,hx('#B98246'))
    lab(c,'胃や腸の中',-560,-260,46);arrow(c,-250,-250,330,-250,e(t,.5),RED,14,36);lab(c,'ぎゅっと、ちぢんで押し流す',30,262,52,RED,e(t,.6),'K')
@fn
def goosebump(c,t,D,L):
    k=e(t,(L[1] if len(L)>1 else D*.5)+.3,1.2);pts=[(-780,60)]
    X=[-480,0,480]
    for i in range(157):
        x=-780+i*10;pts.append((x,60-110*k*sum(math.exp(-((x-a)/90)**2) for a in X)))
    poly(c,pts+[(780,330),(-780,330)],hx('#F3CDB2'));line(c,pts[1:],hx('#D8996F'),10)
    for a in X:
        r=.95*(1-k);top=(a+200*sin(r),40-110*k-200*cos(r));root=(a-60*(1-k),230)
        line(c,[root,(a,50-110*k),top],hx('#4A3428'),16);circ(c,*root,20,hx('#4A3428'))
        m=(a+150-30*k,90-70*k);line(c,[(root[0]+14,root[1]-30),m],RED,22+12*k)
    lab(c,'毛',-330,-200,50,None,1-k);line(c,[(130,90-40*k),(230,-40)],S.ink,4);lab(c,'小さな筋肉',300,-80,52,RED,1,'K')
    if k:lab(c,'ちぢむと、毛が立つ！',0,-325,60,RED,k,'K')
@fn
def nerve(c,t,D,L):
    p=e(t,.8,.8)
    rr(c,-780,-30,1560,90,45,hx('#F0D48A'));rr(c,-780,-10,1560,50,25,hx('#E5B64B'))
    for i in range(8):
        x=-780+(t*420+i*210)%1680
        if x>-120+200*(1-p)*8 and p>.1:continue
        if x<770:ic(c,'high-voltage',x,15,80)
    y=-420+230*p;rr(c,-150,y-70,300,210,36,hx('#7C8B96'));T(c,'体重',0,y+30,66,WH,'K')
    lab(c,'足',-690,-110,54);lab(c,'脳へ',690,-110,54)
    if p>.9:cross(c,420,15,60,RED) if 0 else None;lab(c,'信号が、とどかない',430,150,54,RED,e(t,1.5),'K')
    lab(c,'神経',-560,130,48)
@fn
def bodymap(c,t,D,L):
    body(c,0,0,1.6)
    for i,(p,s,q) in enumerate([('頭','キーン',(1,-300)),('目','まばたき',(-1,-300)),('耳','自分の声',(1,-210)),('顔','あくび',(-1,-215)),('鼻','ふたつの穴',(-1,-130)),('胸','しゃっくり',(1,-110)),('腕','鳥肌',(1,10)),('お腹','お腹の音',(-1,20)),('指','しわしわ',(1,130)),('足','しびれ',(1,285))]):
        k=e(t,.2+i*.25);x,y=BP[p];x*=1.6;y*=1.6;X=q[0]*420
        line(c,[(x,y),(x+(X-x)*k,y+(q[1]-y)*k)],S.acc,5);circ(c,x,y,15*k,RED);lab(c,s,X+q[0]*24,q[1],54,None,k,'K','l' if q[0]>0 else 'r')
# ---- 3 形
@fn
def capair(c,t,D,L):
    rr(c,-780,-190,1560,380,60,hx('#F1B9AF'));rr(c,-780,-130,1560,260,40,hx('#F9DCD5'))
    c.save();c.rectangle(-780,-130,1560,260);c.clip()
    for i in range(18):
        x=-800+(t*330+i*93)%1640;y=((i*47)%9-4)*26
        if -210<x<210:y*=.16
        circ(c,x,y,10,hx('#57A6D8'))
    c.restore()
    for s in(-1,1):rr(c,-190,(-128 if s<0 else 34),380,94,30,hx('#3C7FC0'))
    lab(c,'小さな穴',0,-250,56,hx('#2F6AA3'),1,'K');arrow(c,0,-215,0,-30,e(t,.4),hx('#2F6AA3'),8,26)
    arrow(c,-640,0,-300,0,e(t,.6),BLUE,18,44);arrow(c,300,0,680,0,e(t,1.2),BLUE,18,44);lab(c,'空気が通る！',440,260,60,BLUE,e(t,1.4),'K')
@fn
def lids(c,t,D,L):
    t1=L[1] if len(L)>1 else D
    k=e(t,t1);x0=-330*k
    poly(c,[(x0-300,150),(x0-150,20),(x0+300,20),(x0+150,150)],hx('#2B3440')) 
    for a,b in(((x0-300,150),(x0+150,150)),((x0-150,20),(x0+300,20)),((x0-300,150),(x0-150,20)),((x0+300,20),(x0+150,150))):line(c,[a,b],GR,16)
    u=(t%3.2)/3.2;y=-230+520*io(u,.25,.55);r=io(u,.05,.3)
    c.save();c.rectangle(-900,-400,1800,545 if y<120 else 500);c.clip()
    if y<150:
        with at(c,x0,y,1,r*.95):rr(c,-205,-24,410,48,8,hx('#8E989F'));rr(c,-205,-24,410,14,6,hx('#B7C0C5'))
    c.restore()
    lab(c,'ななめにすると…',x0,-300,54,None,1-k)
    if k:
        with at(c,400,0,k):
            rr(c,-190,-190,380,380,8,hx('#C5CED3'));line(c,[(-190,225),(190,225)],BLUE,14);line(c,[(-185,-185),(185,185)],RED,16)
            T(c,'辺',0,280,50,BLUE,'K');T(c,'対角線のほうが長い',0,-250,52,RED,'K')
@fn
def hexpen(c,t,D,L):
    c.translate(0,35);c.scale(.9,.9)
    k=e(t,L[1] if len(L)>1 else D*.5)
    P=[(230*cos(i*pi/3),230*sin(i*pi/3)) for i in range(6)];poly(c,P,hx('#F0B83C'));poly(c,[(a*.86,b*.86) for a,b in P],hx('#E7C79B'));circ(c,0,0,62,DK)
    for i,(a,s) in enumerate([(-90,'人さし指'),(30,'親指'),(150,'中指')]):
        r=math.radians(a);q=pop(t,.4+i*.45);d=199+96+120*(1-q)
        with at(c,d*cos(r),d*sin(r),1,r+pi/2):rr(c,-82,-95,164,190,80,hx('#F3C6A5'));
        x,y=(560*cos(r),460*sin(r)) if a!=-90 else (330,-300)
        lab(c,s,x,y,54,None,q,'K')
        if k:line(c,[(199*cos(r)-115*sin(r),199*sin(r)+115*cos(r)),(199*cos(r)+115*sin(r),199*sin(r)-115*cos(r))],RED,18,k)
    if k:lab(c,'3本とも「面」に当たる',-480,-210,52,RED,k,'K')
@fn
def fj(c,t,D,L):
    R=['QWERTYUIOP','ASDFGHJKL','ZXCVBNM']
    rr(c,-780,-270,1560,540,40,hx('#CBD5DA'))
    for j,r in enumerate(R):
        for i,ch in enumerate(r):
            x=-690+j*45+i*148;y=-165+j*160;h=ch in'FJ';p=pop(t,.5+(ch=='J')*.3) if h else 0
            rr(c,x-62,y-66,124,136,18,hx('#A7B4BB'));rr(c,x-62,y-70-8*p,124,128,18,mix(WH,S.acc,p) if h else WH);T(c,ch,x-18 if not h else x,y-20-8*p,54,WH if p>.5 else INK,'K')
            if h:rr(c,x-26,y+30-8*p,52,10,5,YEL)
    for x,s in((-690+45+3*148,'左手'),(-690+45+6*148,'右手')):
        k=pop(t,1.4);ic(c,'backhand-index-pointing-up',x,120+5*sin(t*4),150*k);lab(c,s+'の人さし指',x,305,40,None,e(t,1.5))
@fn
def milkside(c,t,D,L):
    k=e(t,.6)
    poly(c,[(-330,-60),(-210,-200),(210,-200),(330,-60)],hx('#DCE9F2'));rr(c,-330,-60,660,400,6,WH);rrs(c,-330,-60,660,400,6,hx('#A9BDCB'),5);rr(c,-230,-300,460,104,6,hx('#EAF2F7'));rrs(c,-230,-300,460,104,6,hx('#A9BDCB'),5)
    rr(c,-330,90,660,130,0,hx('#5AA0D6'));T(c,'牛乳',0,155,90,WH,'K')
    circ(c,140,-303,42,S.bg)
    ring(c,140,-300,78,RED,8,k);line(c,[(225,-300),(430,-300)],RED,6,k);lab(c,'くぼみ',540,-300,60,RED,k,'K')
    k=e(t,1.5);arrow(c,-430,-250,-250,-250,k,BLUE,14,36);lab(c,'あけ口は',-590,-285,54,BLUE,k,'K');lab(c,'反対側',-590,-215,54,BLUE,k,'K')
@fn
def cardboard(c,t,D,L):
    k=e(t,.3,1.4);B=hx('#C99A62');p=[]
    rr(c,-760,-190,1520,40,8,B);rr(c,-760,150,1520,40,8,B)
    P=[(-740+i*148,-146 if i%2 else 146) for i in range(11)]
    for i,(a,b) in enumerate(zip(P,P[1:])):
        q=cl(k*10-i)
        if q:line(c,[a,(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q)],hx('#A8763F'),20)
    for i in range(0,9):
        q=e(t,1.8+i*.12)
        if q:poly(c,[P[i],P[i+1],P[i+2]],YEL,.45*q)
    lab(c,'三角形が、ずらり',0,-265,60,S.acc,e(t,1.8),'K')
# ---- 4 ことば
@fn
def kabe(c,t,D,L):
    k=e(t,L[1] if len(L)>1 else D*.5)
    for x,ch,ok,b in((-380,'璧',1,'玉'),(380,'壁',0,'土')):
        rr(c,x-260,-300,520,560,20,WH);T(c,ch,x,-30,420,INK,'M')
        if k:
            rrs(c,x-215,-38,430,185,24,RED if ok else BLUE,12,k);lab(c,f'下は「{b}」',x,305,54,RED if ok else BLUE,k,'K')
    lab(c,'完璧の「璧」',-380,-335,44,S.sub);lab(c,'かべ',380,-335,44,S.sub)
@fn
def scrolls(c,t,D,L):
    k=io(t,.7,.9)
    def sc_(x,y,w,col):rr(c,x-w/2,y-34,w,68,34,col);circ(c,x-w/2+10,y,40,hx('#8A5A34'));circ(c,x+w/2-10,y,40,hx('#8A5A34'))
    for j,n in enumerate((4,3)):
        for i in range(n):sc_((i-(n-1)/2)*330,240-j*84,270,hx('#EADBB8'))
    for i in range(2):sc_((i-.5)*330,72,270,hx('#EADBB8'))
    y=-380+365*k;sc_(0,y,480,hx('#F5D36B'));lab(c,'いちばんよい答案',0,y,44,INK,1,'K')
    q=e(t,L[1] if len(L)>1 else 2)
    if q:
        for x in(-330,330):arrow(c,x,-110,x,0,q,RED,14,36)
        lab(c,'上から圧する巻 ＝ 圧巻',0,-250,70,RED,q,'K')
LAND=json.load(open('land.json'))
MV=dict(c=(66,36),s=(9.6,12.2),wrap=-150,ymin=5);WR=[]
def ll(lo,la,sh=None):
    if (lo if sh is None else sh)<MV['wrap']:lo+=360
    return (lo-MV['c'][0])*MV['s'][0],-(la-MV['c'][1])*MV['s'][1]
def landmap(c,col):
    for p in LAND:
        m=sum(x for x,_ in p)/len(p)
        if MV['wrap']==-150 and (max(x for x,_ in p)<-30 or min(x for x,_ in p)>172):continue
        if MV['wrap']!=-150:
            if sum(y for _,y in p)/len(p)<-60:continue
            q=[x+360 if x<MV['wrap'] else x for x,_ in p]
            if max(q)-min(q)>=300 and max(x for x,_ in p)-min(x for x,_ in p)>300:continue
            sh=None if max(q)-min(q)<300 else m
        else:sh=m
        c.new_path()
        for i,(x,y) in enumerate(p):(c.line_to if i else c.move_to)(*ll(x,max(y,MV['ymin']),sh))
        c.close_path();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);fill(c,col);c.set_fill_rule(C.FILL_RULE_WINDING)
PL=dict(フランス=(2.4,47),ロシア=(40,57),アイルランド=(-8.5,53.5),日本=(138,36.5));PL['オランダ']=(5.3,52.2);PL['ポルトガル']=(-8,39.5);PL['カンボジア']=(105,12.5);PL['古代中国・趙']=(114.5,37);PL['昔の中国']=(113,34);PL['中国']=(113,34)
PL.update({'スペイン':(-4,40.5),'インドネシア':(106.8,-6.2),'インド':(78.5,11),'イギリス':(-1.5,52.5),'北海道':(142.5,43.2),'マレーシア':(110,2),'オーストラリア':(145.3,-15.5),'ブラジル':(-50,-12),'ネパール':(84,28.2),'アンゴラ':(17.5,-12),'カルタゴ':(10.3,36.9),'メノルカ島':(4.1,39.9),'ニーム':(4.4,43.8),'ジェノバ':(8.9,44.4),'タキシード':(-74.2,41.2),'ビキニ環礁':(165.4,11.6),'マラトン':(23.9,38.2),'シャンパーニュ':(4.0,49.0),'カナリア諸島':(-15.6,28.2),'チワワ州':(-106.1,28.6),'ハンブルク':(10,53.6),'ギリシャ':(22,39)})
def mapclip(c):c.save();rrp(c,-800,-350,1600,690,30);c.clip();rr(c,-800,-350,1600,690,30,hx('#CFE0E4'));landmap(c,hx('#FFFDF6'))
def hop(c,a,b,k,col,w=8):
    m=((a[0]+b[0])/2,min(a[1],b[1])-130);n=max(1,int(40*k));P=[qb(a,m,b,i/40) for i in range(n+1)];line(c,P,col,w,1,[18,16]);return P[-1]
def route(c,t,D,L,place,label):
    a=ll(*PL[place]);b=ll(*PL['日本'])
    mapclip(c);k=io(t,.9,max(1.2,D-2));P=hop(c,a,b,k,RED);c.restore()
    circ(c,*b,14,S.acc);q=pop(t,.2);circ(c,*a,24*q,RED);circ(c,*a,9*q,WH)
    if k<1:ic(c,'airplane' if 0 else 'love-letter',P[0],P[1]-10,70)
    x=max(-520,min(520,a[0]));y=a[1]+110 if a[1]<180 else a[1]-150
    with at(c,x,y,q):
        c.select_font_face('ZenK');w=max(len(place)*62,len(label)*42)+70;rr(c,-w/2,-56,w,150,20,WH);T(c,place,0,-8,60,RED,'K');T(c,label,0,56,40,INK)
    if place!='北海道':lab(c,'日本',b[0]+16,b[1]+58,46,S.acc,1,'K')
@fn
def wroute(c,t,D,L):
    O=WR+['日本'];mapclip(c);n=len(O);st=D*.8/n
    for i,o in enumerate(O[:-1]):
        k=io(t,.4+i*st,st*.9)
        if k:hop(c,ll(*PL[o]),ll(*PL['日本']),k,RED,6)
    c.restore();P={o:ll(*PL[o]) for o in O}
    cl=sorted([o for o in O if P[o][0]<-350],key=lambda o:P[o][1]);y0=-300 if len(cl)>4 else -240
    for i,o in enumerate(O):
        q=pop(t,.2+i*st);x,y=P[o];circ(c,x,y,(14 if o!='日本' else 20)*q,S.acc if o!='日本' else RED)
        if o in cl:
            j=cl.index(o);ly=y0+j*60;lx=-380
            line(c,[(x,y),(lx-12,ly)],mix(INK,WH,.5),3,min(1,q));lab(c,o,lx,ly,38,INK,min(1,q),'K','l')
        else:
            dx,dy=LOFF.get(o,(0,50));lab(c,o,max(-700,min(700,x+dx)),y+dy,38,INK if o!='日本' else RED,min(1,q),'K')
LOFF={'北海道':(110,-30),'中国':(0,52),'日本':(40,55),'マレーシア':(0,50),'ネパール':(-40,46)}
@fn
def worldroute(c,t,D,L):
    mapclip(c);O=['フランス','ロシア','アイルランド','中国','オランダ','ポルトガル','カンボジア','日本']
    for i,o in enumerate(O[1:]):
        k=io(t,.4+i*D*.105,D*.1)
        if k:hop(c,ll(*PL[O[i]]),ll(*PL[o]),k,RED,7)
    c.restore()
    for i,o in enumerate(O):
        q=pop(t,.2+i*D*.105);x,y=ll(*PL[o]);circ(c,x,y,20*q,S.acc);lab(c,o,x+(150 if o=='オランダ' else -140 if o=='カンボジア' else 0),y+(-46 if o=='アイルランド' else -8 if o in('オランダ','カンボジア') else 56),44,INK,min(1,q),'K')
# ---- 5 動物
@fn
def ostrichnest(c,t,D,L):
    rr(c,-780,120,1560,220,0,hx('#E6C98E'));ell(c,180,125,190,62,hx('#CDAA69'))
    for i in range(4):ell(c,80+i*62,118,38,50,hx('#FBF3DF'))
    k=.5+.5*sin(t*1.6)
    for x in(-330,-250):line(c,[(x,20),(x-10,190)],hx('#D8A27C'),18)
    ell(c,-290,-60,200,130,hx('#2E2B33'));ell(c,-470,-90,70,60,WH)
    x,y=120+18*k,55-16*k;curve(c,[(-150,-110),(-20,-250),(90,-180),(x,y)],hx('#E3B592'),34);circ(c,x,y,34,hx('#E3B592'));poly(c,[(x+10,y+10),(x+34,y+62),(x+36,y-2)],YEL);circ(c,x+10,y-10,8,DK)
    lab(c,'地面に浅い穴',420,235,48);lab(c,'卵の向きを変えている',330,-230,58,S.acc,e(t,L[1] if len(L)>1 else 1),'K')
@fn
def hump(c,t,D,L):
    ic(c,'two-hump-camel',-240,20,640);k=e(t,.5)
    ring(c,-135,-85,150,RED,10,k);line(c,[(15,-95),(205,-70)],RED,7,k)
    with at(c,460,-40,pop(t,.7)):circ(c,0,0,250,hx('#FBE9B0'));[circ(c,-120+(i%4)*80+(i//4%2)*36,-130+i//4*84,40,hx('#F0C75A')) for i in range(16)];T(c,'脂肪',0,0,110,INK,'K')
    lab(c,'水ではなく、あぶら',460,270,52,RED,e(t,1.1),'K')
@fn
def octoheart(c,t,D,L):
    ic(c,'octopus',-200,10,640);b=1+.12*max(0,sin(t*6));k=pop(t,.4);q=pop(t,L[1] if len(L)>1 else 2)
    ic(c,'red-heart',-200,-120,140*k*b);line(c,[(-120,-130),(235,-200)],RED,6,min(1,k));lab(c,'全身へ送る心臓 ×1',500,-200,54,RED,k,'K')
    for x in(-275,-125):ic(c,'blue-heart',x,20,110*q*b)
    if q>0:line(c,[(-75,20),(235,40)],BLUE,6);lab(c,'えらへ送る心臓 ×2',500,40,54,BLUE,q,'K');lab(c,'合わせて3つ',500,200,66,S.ink,q,'K')
@fn
def neck(c,t,D,L):
    G=hx('#E9B44C');k=e(t,.4)
    ic(c,'giraffe',-560,0,480);ic(c,'person',500,20,400)
    for i in range(7):
        q=pop(t,.5+i*.16);y=-270+i*88
        with at(c,-150,y,q):rr(c,-70,-38,140,74,22,hx('#F5EBD3'));rrs(c,-70,-38,140,74,22,hx('#B99C66'),6);T(c,str(i+1),0,0,44,hx('#8A6D36'),'K')
        with at(c,190,-95+i*32,q):rr(c,-30,-13,60,26,9,hx('#F5EBD3'));rrs(c,-30,-13,60,26,9,hx('#B99C66'),4)
    lab(c,'キリン 7個',90,290,54,S.acc,e(t,1.8),'K');lab(c,'人間 7個',190,175,48,S.acc,e(t,1.8),'K')
@fn
def bearhair(c,t,D,L):
    rr(c,-780,200,1560,150,0,hx('#2A2A30'));T(c,'黒い肌',-560,275,52,WH,'K');k=e(t,L[1] if len(L)>1 else 2)
    for i in range(8):
        x=-480+i*130;rr(c,x-34,-240,68,450,34,hx('#BCD6E4'),.75);rr(c,x-15,-225,30,430,15,S.bg)
    for i in range(5):
        x=-360+i*195;u=cl((t*.5+i*.2)%1.3)
        line(c,[(x-90,-340),(x-90+u*130,-340+u*330)],YEL,9)
        if k and u>=1:[line(c,[(x+40,-10),(x+40+70*cos(a),-10+70*sin(a))],YEL,7) for a in(-2.6,-2,-1.2,-.5)]
    lab(c,'透明な毛',650,-130,50);lab(c,'中は空洞',650,-60,50)
    if k:T(c,'光がちらばって、白く見える',110,275,60,WH,'K',a=k)
# ---- 6 空
SP=[hx(x) for x in('#D6453E','#EE8A2E','#F2C93B','#57A85A','#3E9BD0','#3C5FB5','#7A4FA3')]
@fn
def prism(c,t,D,L):
    k=io(t,.3,.8);q=io(t,1.1,1)
    line(c,[(-760,130),(-760+655*k,130-120*k)],WH,22)
    for i,col in enumerate(SP):
        if q:
            a=(60,-10+i*7);b=(760,-190+i*66);line(c,[a,(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q)],col,26)
    poly(c,[(0,-220),(230,190),(-230,190)],hx('#DDF0F8'),.92);line(c,[(0,-220),(230,190),(-230,190),(0,-220)],hx('#8DB9CC'),8)
    lab(c,'太陽の光',-600,210,52);lab(c,'いろいろな色',440,300,56,None,q,'K')
@fn
def scatter(c,t,D,L):
    k=e(t,L[1] if len(L)>1 else 2);rnd=random.Random(5)
    for i in range(60):circ(c,rnd.uniform(-560,760),rnd.uniform(-300,300),7,hx('#7F98A6'))
    ic(c,'sun',-690,-60,190)
    for y,col in((60,SP[0]),(120,SP[0])):line(c,[(-560+x*20,y+12*sin(x*.35-t*6)) for x in range(int(66*io(t,.3,1.5)))] or [(0,0)],col,9)
    for j in range(7):
        x,y=-400+j*170,-170+(j%3)*70
        g=io(t,.4+j*.2,.8)
        for a in range(8):
            r0=26+((t*70+a*9)%60);an=a*pi/4+j;line(c,[(x+r0*cos(an),y+r0*sin(an)),(x+(r0+46)*cos(an),y+(r0+46)*sin(an))],hx('#2F7FE0'),9,g)
        circ(c,x,y,16,hx('#5B7482'))
    lab(c,'青は散らばる',330,-310,62,hx('#1E62C0'),k,'K');lab(c,'赤は、まっすぐ進みやすい',330,240,54,SP[0],k,'K')
@fn
def clouddrop(c,t,D,L):
    k=e(t,L[1] if len(L)>1 else 2);ic(c,'cloud',0,-20,900,0,.75);rnd=random.Random(2)
    for i in range(26):
        x=rnd.uniform(-330,330);y=(rnd.uniform(0,200)+t*(22-20*k))%200-40;circ(c,x,y,13,hx('#4F9FD3'));circ(c,x-4,y-4,4,WH)
    lab(c,'1秒に約1cm',-590,-150,54,hx('#2F7FC0'),1,'K');arrow(c,-590,-95,-590,60,e(t,.4),hx('#2F7FC0'),14,38)
    if k:
        for x in(-340,-60,220):arrow(c,x,340+10*sin(t*4),x,200+10*sin(t*4),k,RED,18,46)
        lab(c,'上向きの空気の流れ',590,290,46,RED,k,'K')
@fn
def raindrop(c,t,D,L):
    k=e(t,L[1] if len(L)>1 else 2,1)
    circ(c,-400,-20,120,hx('#4F9FD3'));circ(c,-440,-62,24,WH,.7);lab(c,'小さい粒＝まんまる',-400,200,54,None,1,'K')
    if k:
        with at(c,360,-10,1.15):blob(c,[(-190,50),(-190,-130),(190,-130),(190,50),(180,85),(90,60),(0,58),(-90,60),(-180,85),(-190,50)],hx('#3E86C6'));ell(c,-90,-30,30,20,WH,.6)
        for x in(220,360,500):arrow(c,x,200+8*sin(t*5),x,95+8*sin(t*5),k,RED,14,36)
        lab(c,'大きい粒＝下が平ら',360,255,54,RED,k,'K')
@fn
def thunder(c,t,D,L):
    q=len(L)>1 and t>=L[1];t0=t-L[1] if q else t;n=10 if q else 3;dist='約3.4km' if q else '約1km'
    ic(c,'cloud-with-lightning',-600,-110,300);ic(c,'person',630,10,260)
    if t0<.25:rr(c,-960,-540,1920,1080,0,WH,.8*(1-t0/.25))
    u=cl(t0/max(1.5,D/len(L)*.7))
    for i in range(6):
        r=1100*u-i*60
        if r>0:c.new_path();c.arc(-560,20,r,-.2,.2);stroke(c,S.acc,9,1-i/6)
    lab(c,f'{int(u*n)}秒',0,-180,130,S.acc,1,'K');arrow(c,-430,190,500,190,1,S.ink,8,30);lab(c,f'光ってから{n}秒 → '.replace(' → ','、')+dist,20,260,60,RED,e(t0,.8),'K')
@fn
def rainray(c,t,D,L):
    k=io(t,.4,2.4);circ(c,-60,0,290,hx('#8CC6E8'),.55);ring(c,-60,0,290,hx('#4F9FD3'),9)
    P=[(-760,-230),(-250,-220),(205,120)]
    def seg(a,b,col,w,u):
        if u>0:line(c,[a,(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)],col,w)
    seg(P[0],P[1],WH,22,cl(k*4))
    for i,col in enumerate(SP):
        h=(205+i*1.5,85+i*14);o=(-215+i*7,248-i*9);seg((-250,-220+i*1.5),h,col,8,cl(k*4-1));seg(h,o,col,8,cl(k*4-2));seg(o,(-760,330-i*36) if 0 else (-700,300-i*40+80),col,10,cl(k*4-3))
    [(circ(c,x-w/2-44,y,30,S.acc,q),T(c,n,x-w/2-44,y,40,WH,'K',a=q),lab(c,s,x,y,48,None,q)) for n,s,x,y,w,q in(('1','曲がる',-330,-290,144,1),('2','はね返る',420,130,192,e(t,1.4)),('3','また曲がる',60,325,240,e(t,2)))]
    if len(L)>1:lab(c,'色ごとに、分かれる',480,-250,60,S.acc,e(t,L[1]),'K')
@fn
def rainbowpos(c,t,D,L):
    rr(c,-800,210,1600,140,0,hx('#9CC27E'));ic(c,'sun',-640,-170,230);ic(c,'person-standing' if 0 else 'person',-120,120,230);k=io(t,.5,1.4)
    c.save();c.rectangle(-800,-400,1600,610);c.clip()
    for i,col in enumerate(SP):c.new_path();c.arc(520,210,360-i*22,pi,pi+pi*k);stroke(c,col,22)
    c.restore();arrow(c,-500,-120,-210,40,e(t,.3),YEL,12,36);lab(c,'太陽は、背中側',-560,0,54,None,1,'K');arrow(c,0,90,170,40,e(t,1.6),RED,14,38);lab(c,'虹は、正面',30,-30,56,RED,e(t,1.6),'K')
@fn
def twinkle(c,t,D,L):
    rr(c,-800,-350,1600,690,30,hx('#16223F'));c.save();rrp(c,-800,-350,1600,690,30);c.clip();b=.65+.35*sin(t*9)*sin(t*5.3)
    ic(c,'star',-600,-220,130*(.85+.2*b),0,b)
    for i in range(4):
        y=-100+i*95;P=[(-800+x*20,y+26*sin(x*.16+t*(1.4+i*.3)+i)) for x in range(81)];line(c,P,hx('#6FA8D6'),44,.28)
    w=lambda s:s*26*sin(t*6+s)
    line(c,[(-560,-190),(-330+w(1),-60),(-90+w(1.6),40),(160+w(.8),150),(390,250)],hx('#FFE9A0'),10)
    ic(c,'eye',470,270,150);c.restore();T(c,'ゆれる空気の層',480,-20,56,WH,'K');T(c,'宇宙',-380,-280,46,WH)
# ---- 7 風呂・洗濯
@fn
def fog(c,t,D,L):
    k=e(t,L[1] if len(L)>1 else 2);q=e(t,L[2] if len(L)>2 else 99);rnd=random.Random(8)
    rr(c,-60,-330,640,660,40,hx('#B8C4CA'));rr(c,-30,-300,580,600,24,mix(hx('#DDEFF5'),WH,.6*q))
    for i in range(70):
        z=pop(t,.1+i*.02);ell(c,rnd.uniform(0,520),rnd.uniform(-275,275),(9+i%5*5)*z,(10+i%5*5)*z,hx('#7FB5D0'),.9)
    for i in range(6):
        u=(t*.35+i/6)%1;curve(c,[(-640+u*520,200-i*70),(-600+u*520,160-i*70),(-560+u*520,240-i*70),(-520+u*520,200-i*70)],hx('#E79B7B'),12,k*sin(u*pi))
    lab(c,'水の粒',680,-250,54,hx('#3B86A8'),1,'K');lab(c,'あたたかい湯気',-430,-290,54,hx('#CF6A43'),k,'K')
    if q:
        for i in range(5):x,y=100+i*90,-160+i*80;[arrow(c,x,y,x+95*cos(a),y+95*sin(a),q,YEL,8,22) for a in(-2.6,-1.5,-.4)]
        lab(c,'光がちらばる',-430,290,56,S.acc,q,'K')
@fn
def dryclock(c,t,D,L):
    circ(c,-420,0,290,WH);ring(c,-420,0,290,S.acc,16);k=io(t,.4,2.2)
    c.new_path();c.move_to(-420,0);c.arc(-420,0,250,-pi/2,-pi/2+k*5*pi/6);c.close_path();fill(c,hx('#7CC28D'),.7)
    for h in range(12):a=h*pi/6-pi/2;T(c,str(h or 12),-420+225*cos(a),225*sin(a),44,INK,'K')
    a=-pi/2+k*5*pi/6;line(c,[(-420,0),(-420+180*cos(a),180*sin(a))],INK,16)
    G=[(0,250),(120,245),(240,235),(330,215),(420,160),(510,40),(600,-150),(690,-290)]
    line(c,[(10,-300),(10,270),(750,270)],S.ink,7);q=io(t,1,3);path(c,[(x+20,y) for x,y in G],RED,14,q)
    line(c,[(400,-290),(400,265)],GREEN,6,1,[14,14]);lab(c,'5時間',400,315,48,GREEN,1,'K');lab(c,'菌の数',120,-270,48);ic(c,'microbe',640,90,120*pop(t,3))
    if len(L)>1:lab(c,'とにかく早く！',-420,335,54,S.acc,e(t,L[1]),'K')
@fn
def fibers(c,t,D,L):
    k=e(t,L[1] if len(L)>1 else 2)
    for i in range(5):
        y=-250+i*125;P=[(-780+x*20,y+20*sin(x*.13+i*1.7)) for x in range(79)];line(c,P,hx('#D9CBB0'),44);line(c,P,hx('#EFE5CF'),22)
    for i in range(4):
        for j in range(5):
            x=-600+j*300+(i%2)*120;y=-188+i*125;z=pop(t,.4+.07*(i*5+j));drop(c,x,y+8,(17+9*k)*z,hx('#4F9FD3'));
            if k:rr(c,x-13,y-50,26,100,12,hx('#4F9FD3'),.75*k)
    chip(c,'特別な水' if not k else '水がのりのように、くっつける',0,0,58,RED if k else hx('#2F7FC0'),WH,1,'K')
@fn
def convect(c,t,D,L):
    rr(c,-560,-230,1120,540,90,WH);c.save();rrp(c,-510,-190,1020,460,60);c.clip()
    g=C.LinearGradient(0,-190,0,270);g.add_color_stop_rgb(0,*hx('#F08A6B'));g.add_color_stop_rgb(.5,*hx('#D9B8C0'));g.add_color_stop_rgb(1,*hx('#5C9FD6'));c.set_source(g);c.paint()
    for i in range(8):
        u=(t*.3+i/8)%1;up=i%2;circ(c,-430+i*122,(250-420*u) if up else (-170+420*u),20,hx('#FFD2BC') if up else hx('#BFE0F7'),.95)
    c.restore();arrow(c,-250,170,-250,-110,e(t,.3),WH,18,46);arrow(c,250,-110,250,170,e(t,.8),WH,18,46)
    T(c,'あたたかい',-80,-120,56,WH,'K');T(c,'冷たい',70,200,56,WH,'K');ic(c,'person-taking-bath',680,-190,170)
@fn
def micelle(c,t,D,L):
    k=io(t,L[1] if len(L)>1 else D*.4,1.4);m=io(t,L[2] if len(L)>2 else D*.7,max(1.5,D-(L[2] if len(L)>2 else 0)))
    if k<.02:
        with at(c,0,0,pop(t,.1)):
            circ(c,-330,0,120,hx('#4C93BF'));curve(c,[(-210,0),(-60,-90),(60,90),(330,0)],hx('#E2A93B'),36);T(c,'頭',-330,0,80,WH,'K')
        lab(c,'水が好き',-330,200,58,hx('#33759F'),1,'K');lab(c,'油が好きなしっぽ',150,200,58,hx('#A8741A'),1,'K');return
    X=650*m;Y=-40*sin(m*3)
    rr(c,-780,215,1560,80,10,hx('#C7CFD3'));lab(c,'よごれた面',-600,255,40)
    circ(c,X,Y+60-60*m,150,hx('#E0AC3A'));T(c,'油',X,Y+60-60*m,90,WH,'K')
    for i in range(14):
        a=i*2*pi/14+t*.15;r=420-155*k-0;x,y=X+r*cos(a),Y+60-60*m+r*sin(a)*.95;line(c,[(x,y),(X+(r-125)*cos(a),Y+60-60*m+(r-125)*sin(a))],hx('#E2A93B'),12);circ(c,x,y,26,hx('#4C93BF'))
    lab(c,'包んで、流す！' if m>.05 else 'しっぽが油につきささる',-430 if m>.05 else -480,-280,56,S.acc,1,'K')
@fn
def bubblelight(c,t,D,L):
    k=e(t,L[1] if len(L)>1 else 2);q=e(t,L[2] if len(L)>2 else 99)
    if k<.02:
        rr(c,-620,-100,300,200,50,hx('#4FA36B'));T(c,'石けん',-470,0,56,WH,'K');arrow(c,-270,0,-110,0,e(t,.4),S.ink,12,34);circ(c,190,0,260,hx('#CFEBD8'),.7);ring(c,190,0,260,hx('#7CC493'),8);circ(c,110,-90,36,WH);lab(c,'うすい膜＝うすい色',190,310,54,None,1,'K');return
    rnd=random.Random(3)
    for i in range(46):
        x,y=-560+(i%12)*96+(i//12%2)*48,-150+i//12*96;r=60+i%3*6;circ(c,x,y,r,mix(hx('#E3F3E8'),WH,q));ring(c,x,y,r,hx('#A9CFB7'),4)
    for i in range(3):
        P=[(-700+i*330,-340)];rr_=random.Random(i+20);x=-560+i*330;y=-140
        for j in range(7):P.append((x-60+j*42+rr_.uniform(-45,45),y+j%2*rr_.uniform(60,220)))
        P.append((P[-1][0]+170,-340));path(c,[((P[a][0]*(1-u)+P[a+1][0]*u),(P[a][1]*(1-u)+P[a+1][1]*u)) for a in range(8) for u in(0,.25,.5,.75)],YEL,8,cl((t-(L[1] if len(L)>1 else 2))/2.5))
    lab(c,'全部の色がまざる ＝ 白' if q else '光が、あちこちにはね返る',0,300,64,S.acc,1,'K')
@fn
def static(c,t,D,L):
    k=e(t,L[1] if len(L)>1 else D-1.6);u=sin(t*5)*40*(1-k)
    rr(c,-620-60*k,-190,500,330,40,hx('#D98E6A'));T(c,'ウール',-370-60*k,-120,54,WH,'K');rr(c,120+60*k,-190,500,330,40,hx('#6E93C4'));T(c,'化学繊維',370+60*k,-120,54,WH,'K')
    n=int(cl(t/max(2,D*.5))*10)
    for i in range(n):
        x=-560+i%5*95-60*k;y=-20+i//5*90;circ(c,x,y,34,RED);T(c,'＋',x,y,44,WH,'K');x+=740+120*k;circ(c,x,y,34,hx('#2E5FA8'));T(c,'−' if 0 else 'ー',x,y,44,WH,'K')
    if k and (t*3)%1<.6:ic(c,'high-voltage',0,-30,270)
    if k:lab(c,'バチッ！',0,-280,100,hx('#D98A00'),k,'K')
    else:lab(c,'こすれると、電気がかたよる',0,-280,60,None,1,'K');arrow(c,-90+u,60,90+u,60,1,S.ink,12,32)
# ---- 8 街
@fn
def tactiles(c,t,D,L):
    k=pop(t,L[1] if len(L)>1 else 1.5)
    for x,s,q in((-390,'線＝進め',pop(t,.1)),(390,'点＝止まれ・注意',k)):
        with at(c,x,-40,q):
            rr(c,-240,-240,480,480,30,hx('#F3C52B'))
            if x<0:[rr(c,-180+i*100,-200,60,400,28,hx('#D9A512')) for i in range(4)]
            else:[circ(c,-165+i%5*82,-165+i//5*82,27,hx('#D9A512')) for i in range(25)]
        lab(c,s,x,265,62,None,q,'K')
    if k>0:ic(c,'person-walking',-390,-40+30*sin(t*2) ,150)
@fn
def doppler(c,t,D,L):
    rr(c,-800,170,1600,120,0,hx('#6B7780'));[rr(c,-800+i*160-(0),224,90,12,4,WH) for i in range(10)]
    c.save();c.rectangle(-800,-345,1600,515);c.clip()
    v=150;T_=8.;tt=t%T_;x=-520+tt*v if len(L)<2 else -60
    for i in range(14):
        te=tt-i*.42 if len(L)<2 else 0
        if len(L)<2:
            if te<-1.4:continue
            xe=-520+te*v;r=(tt-te)*250
        else:
            ph=(t*1.2)%1;r=(i+ph)*70;xe=x-(i+ph)*34
            if i>9:continue
        ring(c,xe,60,r,S.acc,7,max(0,.75-r/1500)) if r>0 else None
    c.restore();flip(c,'ambulance',x,90,230)
    if len(L)<2:ic(c,'person',640 if D<0 else 260,90,190)
    if len(L)>1:
        k=e(t,L[1]);q=e(t,L[2]) if len(L)>2 else 0
        lab(c,'間隔がせまい＝高い音',470,-290,56,RED,k,'K');lab(c,'間隔が広い＝低い音',-470,-290,56,BLUE,q,'K')
    else:lab(c,'近づく ＝ 高い',-330,-290,56,RED,1,'K');lab(c,'遠ざかる ＝ 低い',430,-290,56,BLUE,1,'K')
def flip(c,n,x,y,s):
    c.save();c.translate(x,y);c.scale(-1,1);ic(c,n,0,0,s);c.restore()
@fn
def sag(c,t,D,L):
    Y=lambda x:130 if x<-100 else 130-260*io(x,-100,1100)**1
    P=[(-800+i*20,Y(-800+i*20)+45) for i in range(81)];poly(c,P+[(800,350),(-800,350)],hx('#B8C4B2'));line(c,P,hx('#5C6870'),34)
    for i in range(5):
        x=-800+((t*150+i*330)%1650);x=x if x<0 else x*.82;an=math.atan2(Y(x+20)-Y(x-20),40)
        c.save();c.translate(x,Y(x)-12);c.scale(-1,1);ic(c,'automobile',0,0,130,-an);c.restore()
    k=e(t,.5);lab(c,'ゆるい上り坂',420,-260,62,RED,k,'K');arrow(c,220,20,700,-110,k,RED,10,32)
    if len(L)>1:lab(c,'気づかず、少しおそくなる',-330,-200,56,S.acc,e(t,L[1]),'K')
@fn
def jam(c,t,D,L):
    rr(c,-800,-40,1600,170,0,hx('#6B7780'));[rr(c,-790+i*160,120,90,8,4,WH) for i in range(10)];V=[100,80,60,40,20,0]
    for i in range(6):
        x=620-i*(262-20*e(t,.6*i+.3));b=e(t,.6*i+.5);flip(c,'automobile',x,40,170)
        if b:circ(c,x-84,44,15*b,hx('#FF3B30'));circ(c,x-84,44,30*b,hx('#FF3B30'),.3);lab(c,['少し','もっと','さらに','さらに','さらに','停止'][i],x,-95,46,mix(YEL,RED,i/5),b,'K')
    arrow(c,640,-210,-600,-210,io(t,.3,3.5),RED,14,40);lab(c,'ブレーキの波が、後ろへ伝わる',0,-280,60,RED,1,'K');lab(c,'進む向き',560,210,44);arrow(c,420,260,700,260,1,S.ink,8,28)
@fn
def ballast(c,t,D,L):
    k=e(t,.8);rnd=random.Random(1);flip(c,'railway-car',0,-190,330)
    rr(c,-420,-35,840,22,4,hx('#7A868E'));[rr(c,-400+i*150,-13,90,36,4,hx('#A08A6C')) for i in range(6)]
    for i in range(150):
        y=rnd.uniform(35,165);w=430+(y-35)*1.6;x=rnd.uniform(-w,w);a=rnd.random()*3;r=rnd.uniform(16,27);poly(c,[(x+r*cos(a+j*1.26)*(1+.2*(j%2)),y+r*sin(a+j*1.26)) for j in range(5)],mix(hx('#8C959A'),hx('#B4BBBF'),rnd.random()))
    rr(c,-800,178,1600,170,0,hx('#B99A72'))
    for i in range(7):x=-450+i*150;arrow(c,x*.5,50,x*1.1,235,k,RED,12,34)
    lab(c,'重さを、広く散らす',0,300,60,WH,k,'K')
@fn
def tunnel(c,t,D,L):
    k=len(L)>1 and t>L[1];u=io(t,.3,max(2,(L[1] if len(L)>1 else D)));x=-700+330*u
    rr(c,-420,-230,1000,420,0,hx('#8A9A7C'));rr(c,-420,-60,1000,200,0,hx('#39424A'));rr(c,-800,140,1600,30,0,hx('#7A868E'))
    c.save();c.rectangle(-420,-60,1000,200);c.clip()
    for i in range(8):xx=-330+((t*420+i*115)%900);line(c,[(xx,-40),(xx+30,40),(xx,120)],hx('#8FD0F2'),9,.9)
    c.restore()
    with at(c,x,70,2.6):CU['blunt'](c)
    T(c,'トンネルの中の空気が押される',80,-150,50,WH,'K')
    if k:
        q=pop(t,L[1]+.2);ic(c,'collision',690,30,230*q);lab(c,'ドン！',690,-140,84,RED,q,'K')
@fn
def townroute(c,t,D,L):
    I=['!signal','!tactile','ambulance','!tire','automobile','!cross','bird','!curvem','railway-track','high-speed-train'];P=[(-702+i*156,130*sin(i*1.3)) for i in range(10)];k=io(t,.2,D*.75)
    Q=[(-780+j*13,130*sin((-78+j*13)/156*1.3)) for j in range(121)];line(c,Q,hx('#C9CFD2'),50);path(c,Q,S.acc,12,k)
    for i,(x,y) in enumerate(P):q=pop(t,.3+i*D*.065);circ(c,x,y,72*q,WH);ring(c,x,y,72*q,S.acc,7);ic(c,I[i],x,y,98*q)
    x=-780+1560*k;ic(c,'person-walking',x,90*sin((x+660)/220*1.3)-150,130) if 0 else None
# ---- 9 眠り（暗い画面）
@fn
def heatout(c,t,D,L):
    k=e(t,L[1] if len(L)>1 else 2);body(c,0,10,1.45,col=hx('#5B6BA0'));g=.5+.5*sin(t*2)
    ell(c,0,-40,52,90,mix(hx('#E8663F'),hx('#4E86D9'),k),.95)
    for sx in(-1,1):
        for x,y in((sx*136,104),(sx*50,312)):
            circ(c,x,y,40,hx('#F0794C'),.9)
            for j in range(3):u=(t*.6+j/3)%1;circ(c,x+sx*(50+130*u),y-20*u,22*(1-u)+6,hx('#F7A27A'),1-u)
    lab(c,'熱を逃がす',-470,110,58,hx('#F7A27A'),1,'K');lab(c,'手足から',470,110,58,hx('#F7A27A'),1,'K')
    if k:lab(c,'体の奥は、冷えていく',430,-190,58,hx('#8DB8F5'),k,'K');line(c,[(70,-60),(210,-160)],hx('#8DB8F5'),5,k)
@fn
def remeye(c,t,D,L):
    x=150*sin(t*5)*(1 if (t%3)<2.2 else .2)
    for s in(-1,1):
        X=s*330;ell(c,X,0,270,170,hx('#F3C6A5'))
        c.save();ellp(c,X,10,220,115);c.clip();rr(c,X-240,-120,480,260,0,hx('#E8B592'));circ(c,X+x*.7,10,88,hx('#DDA47E'));circ(c,X+x*.7,0,60,hx('#E9BC9C'));c.restore()
        curve(c,[(X-220,40),(X-110,150),(X+110,150),(X+220,40)],hx('#7A4C36'),13)
        for i in range(5):a=.5+i*.53;line(c,[(X-170*cos(a)*1.1,30+95*sin(a)),(X-195*cos(a)*1.15,55+110*sin(a))],hx('#7A4C36'),8)
    arrow(c,-120,-260,-320,-260,1,S.acc,12,34);arrow(c,120,-260,320,-260,1,S.acc,12,34);lab(c,'まぶたの下で、きょろきょろ',0,290,60,S.ink,1,'K')
@fn
def hypno(c,t,D,L):
    x0,w=-600,1300;st_=[0,1,2,3,3,2,4,2,3,3,2,4,2,3,2,4,2,2,4,4,2,4,4,0];Y={0:-230,4:-120,1:-10,2:100,3:210};k=io(t,.3,max(2.5,D*.7))
    for s,n in((0,'目ざめ'),(4,'レム'),(1,'浅い'),(3,'深い')):line(c,[(x0,Y[s]),(x0+w,Y[s])],hx('#3B4C7A'),3);lab(c,n,x0-30,Y[s],44,S.ink if s!=4 else hx('#F2B2D0'),1,'B','r')
    P=[];n=len(st_)
    for i,s in enumerate(st_):P+=[(x0+i*w/n,Y[s]),(x0+(i+1)*w/n,Y[s])]
    X=x0+w*k;c.save();c.rectangle(x0-20,-400,w*k+20,800);c.clip();line(c,P,hx('#8FB4F0'),12)
    for i,s in enumerate(st_):
        if s==4:line(c,[(x0+i*w/n,Y[4]),(x0+(i+1)*w/n,Y[4])],hx('#F08CB8'),24)
    c.restore();[lab(c,f'{h}時' if 0 else s,x0+i*w/4,285,42,S.sub) for i,(h,s) in enumerate([(0,'23時'),(0,'1時'),(0,'3時'),(0,'5時'),(0,'7時')])]
    if len(L)>1:
        a=e(t,L[1]);lab(c,'前半は深い眠り',-330,-310,50,hx('#8FB4F0'),a,'K');lab(c,'明け方はレムが増える',420,-310,50,hx('#F08CB8'),a,'K')
    else:
        for i in range(4):q=e(t,.8+i*.6);lab(c,'約90分',x0+90+i*w*.205+60,-295,42,YEL,q if D>0 else 0)
@fn
def dreambrain(c,t,D,L):
    k=e(t,L[1] if len(L)>1 else 2);blob(c,[(-330,60),(-380,-240),(-80,-330),(60,-290),(330,-260),(400,-20),(290,120),(200,230),(60,170),(0,180),(-180,200),(-310,160),(-330,60)],hx('#D98AA8'))
    g=.6+.4*sin(t*5);circ(c,60,20,120+14*g,hx('#FFD45C'),.35);circ(c,60,20,105,hx('#FFB93B'));T(c,'感情・記憶',60,20,42,INK,'K')
    blob(c,[(-310,50),(-360,-200),(-190,-280),(-90,-290),(-110,-150),(-130,20),(-160,110),(-240,130),(-310,120),(-310,50)],mix(hx('#E3A0B9'),hx('#55618C'),k))
    lab(c,'よく働く',590,20,60,hx('#FFD45C'),1,'K');line(c,[(200,20),(440,20)],hx('#FFD45C'),5)
    if k:T(c,'すじ道',-220,-90,40,WH,'K',a=k);lab(c,'お休み中',-600,-90,60,hx('#A9B6E0'),k,'K');ic(c,'zzz',-470,-230,130*k)
    line(c,[(-470,-90),(-350,-90)],hx('#A9B6E0'),5,k);lab(c,'夢を見ている脳のイメージ',0,300,44,S.sub)
@fn
def wakeup(c,t,D,L):
    x0,w=-640,1280;k=io(t,.4,max(3,D*.65));line(c,[(x0,-250),(x0,230),(x0+w,230)],hx('#6A7BB0'),6);X=x0+w*.72
    P=[(x0+i*w/60,190-340*io(i/60,.25,.5)) for i in range(61)];path(c,P,hx('#F7A27A'),14,k);Q=[(x0+i*w/60,210-300*io(i/60,.4,.45)) for i in range(61)]
    if len(L)>1:path(c,Q,YEL,12,io(t,L[1],2));lab(c,'目ざめのホルモン',330,130,48,YEL,e(t,L[1]),'K')
    lab(c,'体温',-240,-40,52,hx('#F7A27A'),1,'K');line(c,[(X+180,-300),(X+180,230)],S.ink,5,1,[14,14]);ic(c,'alarm-clock',X+180,-300,110);lab(c,'深夜',x0+60,285,44,S.sub);lab(c,'7:00',X+180,285,50,S.ink,1,'K')
    if len(L)>2:q=pop(t,L[2]);circ(c,X+80,-105,20*q,RED);lab(c,'準備完了！',X-60,-230,62,hx('#FF8A7A'),q,'K')
# ---- 10 お金
@fn
def coin1(c,t,D,L):
    with at(c,0,-30,3.2*pop(t,.1)):CU['yen1'](c)
    k=e(t,.6);q=e(t,L[1] if len(L)>1 else 2);line(c,[(0,-30),(294*k,-30)],RED,12);circ(c,0,-30,12,RED);chip(c,'半径 1cm',480,-30,56,RED,WH,k,'K')
    if q:line(c,[(-294,-290),(-294,310)],BLUE,4,q);line(c,[(294,-290),(294,310)],BLUE,4,q);arrow(c,0,305,-290,305,q,BLUE,10,30);arrow(c,0,305,290,305,q,BLUE,10,30);chip(c,'はしからはし 2cm',-560,255,50,BLUE,WH,q,'K')
@fn
def coin5(c,t,D,L):
    for i in range(5):
        with at(c,-560+i*280,-70,1.48*pop(t,.2+i*.28)):CU['yen1'](c)
    rr(c,-720,110,1440,130,8,hx('#F3DDA0'));k=e(t,1.8)
    for i in range(51):line(c,[(-700+i*28,112),(-700+i*28,112+(70 if i%10==0 else 48 if i%5==0 else 30))],INK,4)
    for i in range(6):T(c,str(i*2),-700+i*280,208,38,INK,'K')
    lab(c,'5枚で、ぴったり10cm',0,300,66,S.acc,k,'K')
@fn
def coinfloat(c,t,D,L):
    k=e(t,L[1] if len(L)>1 else 2);y=14*sin(t*1.6)*.4
    P=[(-780+i*20,30+46*math.exp(-((-780+i*20)/230)**2)+3*sin(i*.5+t*2)) for i in range(79)];poly(c,P+[(780,330),(-780,330)],hx('#7FC3E6'));line(c,P,hx('#3F8FC0'),10)
    ell(c,0,42+y,230,36,hx('#9AA6AD'));ell(c,0,30+y,230,36,hx('#DCE2E5'));T(c,'1円',0,30+y,40,hx('#7F8B92'),'K')
    if k:
        for x in(-200,200):arrow(c,x,220,x*1.1,95,k,RED,14,38)
        lab(c,'水の表面の力が、ささえる',0,275,60,WH,k,'K')
    lab(c,'そっと置くと…',0,-200,60,None,1,'K')
@fn
def yen5parts(c,t,D,L):
    G=hx('#E3BE5C');d=mix(G,DK,.4);k=[e(t,x) for x in (L+[99,99])[:3]]
    with at(c,-230,0):
        circ(c,0,0,330,d);circ(c,0,0,308,G)
        for i in range(24):
            a=i*pi/12
            with at(c,0,0,1,a):rr(c,-9,-118,18,42,3,mix(d,RED,k[2]))
        ring(c,0,0,82,mix(d,RED,k[2]),12)
        for i in range(7):line(c,[(-270+i*8,150+i*18),(270-i*8,150+i*18)],mix(d,hx('#1F6FB0'),k[1]),8)
        curve(c,[(60,-270),(220,-230),(270,-60),(190,90)],mix(d,GREEN,k[0]),12)
        for i in range(11):
            p=(60+200*(i/10)**.8*(1.1-.35*(i/10)**3),-265+i*34)
            with at(c,p[0]+14,p[1],1,.6):ell(c,0,0,13,27,mix(d,GREEN,k[0]))
        circ(c,0,0,70,S.bg);ring(c,0,0,70,d,6);T(c,'五円',-150,-120,80,d,'K')
    for i,(s,n,col) in enumerate([('稲穂','農業',GREEN),('水の線','水産業',hx('#1F6FB0')),('歯車','工業',RED)]):
        if k[i]:y=-190+i*190;circ(c,250,y,34*k[i],col);T(c,str(i+1),250,y,40,WH,'K');lab(c,s+' ＝ '+n,310,y,64,None,k[i],'K','l')
@fn
def holo(c,t,D,L):
    a=sin(t*1.5)
    with at(c,0,-35,.9,a*.05):
        rr(c,-620,-300,1240,600,30,hx('#E8DFC8'));rrs(c,-590,-270,1180,540,18,hx('#A08A5A'),6);T(c,'一万円',-60,-140,90,hx('#7A6738'),'K');rr(c,-520,-270,190,540,0,hx('#C9DDEC'))
        g=C.LinearGradient(-520+90*a,-270,-330+90*a,270)
        for i,s in enumerate(('#F6D5E5','#CDE7F8','#D8F5DC','#FBF0C4','#E3D3F5')):g.add_color_stop_rgb(i/4,*hx(s))
        c.rectangle(-520,-270,190,540);c.set_source(g);c.fill()
        x=-425;ell(c,x,150,80,90,hx('#6E7F99'));ell(c,x+6*a,10,60,74,hx('#C4B295'));blob(c,[(x-62,0),(x-70,-90),(x+70,-90),(x+62,0),(x+40,-40),(x-40,-40),(x-62,0)],hx('#4C4640'))
        for s in(-1,1):circ(c,x+s*22+24*a,8,6,DK)
        line(c,[(x+26*a,14),(x+36*a,34)],hx('#9A8465'),5);line(c,[(x-14+24*a,52),(x+14+24*a,52)],hx('#8C5A4A'),5)
        ell(c,330,110,170,170,hx('#B9A678'));circ(c,330,-60,95,hx('#CDBB90'))
    lab(c,'かたむけると、顔の向きが変わる',80,330,54,S.acc,e(t,L[1] if len(L)>1 else 1),'K')
