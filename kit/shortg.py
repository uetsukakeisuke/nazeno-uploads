# 縦型ショート（1080x1920）: 既存の動画（tl/VID.json・aud/VID.wav）の1章を縦に組み直す
# 使い方: [PAL=bg,ray,dot] [HOOK="上の見出し"] [LABEL="ラベル"] python3 shortg.py VID 章番号(secsの添字) 出力.mp4 [--still 秒,秒,…]
import sys,os,json,subprocess,engine as E,cairocffi as C
from lib import *
VID,J,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
STILL=sys.argv[5].split(',') if len(sys.argv)>5 and sys.argv[4]=='--still' else None
W,H=1920,1080;SW,SH=1080,1920
d=json.load(open(os.environ.get('TLF') or f'tl/{VID}.json'));s=d['secs'][J];k=max(0,sum(x['kind']=='sec' for x in d['secs'][:J+1])-1)
GAG=VID>=11;E.V.i=11 if GAG else VID
if GAG:
    PAL=tuple(os.environ['PAL'].split(',')) if os.environ.get('PAL') else {11:('#FFE14A','#FFEC85','#F2C52E'),12:('#9ED8F5','#BCE5FA','#6FC0EB')}.get(VID,('#FFE14A','#FFEC85','#F2C52E'))
    E.gagpal(*PAL)
E.caption=lambda c,t:None;E.hud=lambda *a:None          # 字幕と上の表示は縦用に描き直す
HOOK=os.environ.get('HOOK') or s.get('title','');LABEL=os.environ.get('LABEL') or ('ありえない疑問' if GAG else d['meta'].get('title',''))
big=C.ImageSurface(C.FORMAT_RGB24,W,H);bc=C.Context(big)
sf=C.ImageSurface(C.FORMAT_RGB24,SW,SH);c=C.Context(sf);buf=sf.get_data()
CX0,CY0,CW,CH=70,70,1780,870;SC=(SW-80)/CW;Y0=590;E.TSKX[0]=1810             # 切り出す範囲と置く位置
try:
    import budoux;_P=budoux.load_default_japanese_parser().parse
except ImportError:_P=list          # pip install budoux で文節ごとの改行になる
def lines_for(t,z,maxw,f='K',n=3):
    # 「|」があればそこで改行。なければ文節の切れ目で、行の長さがなるべくそろうように改行する
    if '|' in t:
        L=t.split('|')
        while max(E.tw(c,l,z,f) for l in L)>maxw:z=int(z*.95)
        return L,z
    w=[x for x in _P(t) if x];D=lambda a,b:E.tw(c,''.join(w[a:b]),z,f)
    for k in range(1,n+1):
        best={0:(0,[])}
        for _ in range(k):
            nx={}
            for a,(co,br) in best.items():
                for b in range(a+1,len(w)+1):
                    q=D(a,b)
                    if q>maxw:break
                    v=co+(maxw-q)**2+(0 if w[b-1][-1] in '、。！？' or b==len(w) else 60000)   # 句読点の後で切るのを優先
                    if b not in nx or v<nx[b][0]:nx[b]=(v,br+[b])
            best=nx
        if len(w) in best:
            o=[];a=0
            for b in best[len(w)][1]:o.append(''.join(w[a:b]));a=b
            return o,z
    return lines_for(t,int(z*.93),maxw,f,n)
def draw(t):
    E.frame(bc,d['meta'],s,k,t);big.flush()
    bg=E.GB[0] if GAG else E.S.bg
    c.set_source_rgb(*(hx(bg) if isinstance(bg,str) else bg));c.paint()
    # 上：ラベルと見出し
    acc=E.S.acc;ink=E.DK if GAG else E.S.ink
    lz=44;lw=E.tw(c,LABEL,lz,'K')+60;rr(c,SW/2-lw/2,210,lw,78,39,acc);T(c,LABEL,SW/2,249,lz,WH,'K')
    L,z=lines_for(HOOK,90,960,'K',2);y=440-(len(L)-1)*z*.6
    for i,l in enumerate(L):T(c,l,SW/2,y+i*z*1.2,z,ink,'K')
    # 中：本編の図解を拡大して置く
    rr(c,24,Y0-16,SW-48,CH*SC+32,36,WH,.9)
    c.save();rrp(c,40,Y0,SW-80,CH*SC,28);c.clip()
    c.translate(40,Y0);c.scale(SC,SC);c.translate(-CX0,-CY0);c.set_source_surface(big);c.paint();c.restore()
    # 下：字幕（大きく）
    cur=[l for l in s['lines'] if l['t']-.12<=t]
    if cur:
        tx=cur[-1]['text'];zz=tx.startswith('Z ');tx=tx[2:] if zz else tx
        yb=Y0+CH*SC+70
        if GAG:
            nm='ずんだもん' if zz else 'めたん';col=E.ZG if zz else E.PK;w=E.tw(c,nm,40,'K')+56
            rr(c,60,yb,w,64,32,col);T(c,nm,60+w/2,yb+32,40,WH,'K');yb+=90
        L,z=lines_for(tx,66,960,'K',3)
        for i,l in enumerate(L):
            T(c,l,SW/2+3,yb+60+i*z*1.25+3,z,(0,0,0),'K',a=.18);T(c,l,SW/2,yb+60+i*z*1.25,z,ink,'K')
    # いちばん下（YouTubeの操作ボタンが重なる所）は空けて、控えめに案内
    T(c,'フル動画はチャンネルで',SW/2,1600,34,ink,'B',a=.55)
    sf.flush()
if STILL is not None:
    for n,t in enumerate(STILL):draw(float(t));sf.write_to_png(OUT if len(STILL)==1 else OUT.replace('.png',f'_{n:02}.png'))
    sys.exit()
off=0 if os.environ.get('AUDF') else sum(x['dur'] for x in d['secs'][:J]);dur=s['dur'];n=round(dur*30)
tmp=OUT+'.tmp.mp4'
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {SW}x{SH} -r 30 -i - -ss {off:.3f} -t {dur:.3f} -i {os.environ.get('AUDF') or f'aud/{VID}.wav'} -map 0:v -map 1:a -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -af afade=t=in:d=0.15,afade=t=out:st={max(0,dur-0.6):.3f}:d=0.6 -c:v libx264 -crf 20 -preset veryfast -c:a aac -b:a 160k -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -shortest {tmp}'.split(),stdin=subprocess.PIPE)
for f in range(n):draw(f/30);p.stdin.write(buf)
p.stdin.close()
if p.wait()==0:os.rename(tmp,OUT);print(OUT,round(dur,1),'s')
