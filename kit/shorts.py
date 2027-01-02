# 縦型ショートをまとめて作る。使い方: python3 shorts.py shorts.json 出力フォルダ [--kana | --still]
# shorts.json: [{"v":動画番号,"key":"章題の一部","hook":"上の見出し","title":"投稿タイトル","name":"ファイル名","label":"(任意)","pal":"(ネタ系)背景,集中線,点","lines":{"行番号0〜":"差し替えるせりふ"または["せりふ","指示"]},"voice":{"行番号":"読み上げだけの表記"},"kana":{"行番号":"AquesTalk風カナ（vv.py の fix と同じ）"}}]
# 1章ぶんの声を VOICEVOX CORE で作り直し、本編と同じ間・BGMで縦に組む（本編の wav や tl は不要）。先に bash vv_setup.sh
import sys,os,json,subprocess,wave
from concurrent.futures import ThreadPoolExecutor
argv=sys.argv[:];sys.argv=sys.argv[:1]
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import parse
L=json.load(open(argv[1]));OUT=os.path.abspath(argv[2]);MODE=argv[3] if len(argv)>3 else ''
for p in(OUT,'tl','aud','sw'):os.makedirs(p,exist_ok=True)
import importlib.util
src=open('voicew.py').read().split('out=[];idx=[]')[0];ns={'__file__':os.path.abspath('voicew.py')};exec(src,ns);rdg=ns['rd']
def run(a,**e):
    r=subprocess.run(a,env=dict(os.environ,**e),capture_output=True,text=True)
    if r.returncode:sys.exit(f'失敗 {a}\n{r.stderr[-2000:]}')
    return r.stdout
def prep(x):
    v=x['v'];meta,secs=parse.load(v);J=[i for i,s in enumerate(secs) if x['key'] in s.get('title','')]
    assert len(J)==1,(x['key'],J);J=J[0];s=secs[J]
    for n,t in x.get('lines',{}).items():
        if isinstance(t,list):s['lines'][int(n)]=list(t)
        else:s['lines'][int(n)][0]=t
    x['id']=f'{v}_{J}';x['J']=J;x['gag']=11<=v<40;x['meta']=meta;x['secs']=secs
    out=[]
    for n,(t,d) in enumerate(s['lines']):
        z=t.startswith('Z ');t=t[2:] if z else t;t=x.get('voice',{}).get(str(n),t)
        t=(rdg(t) if x['gag'] or v>=40 else parse.rd(t)).replace(',','、')
        out.append(('ずんだもん' if z else '四国めたん')+'(ノーマル),'+t)
    open(f"sw/{x['id']}.fix",'w').write(''.join(f'{n}\t{k}\n' for n,k in x.get('kana',{}).items()));f=f"sw/{x['id']}.txt";open(f,'w').write('\n'.join(out)+'\n');return f
def voice(x):
    f=prep(x);i=x['id']
    if MODE=='--kana':print('##',x['name']);print(run(['python3','vv.py',f,'--kana']));return
    w=f'sw/{i}';sig=open(f).read()+open(f'sw/{i}.fix').read();ck=f'sw/{i}.done'
    if not(os.path.exists(ck) and open(ck).read()==sig):run(['python3','vv.py',f,w,'--base','0','--tempo','1.12' if x['gag'] else '0.95','--fix',f'sw/{i}.fix'])
    open(ck,'w').write(sig)   # 同じせりふなら次回は作り直さない
    s=x['secs'][x['J']];t=1.9 if x['gag'] else .5;o=[]
    for n,(tx,d) in enumerate(s['lines']):
        a=wave.open(f'{w}/{n:03}.wav');dd=a.getnframes()/a.getframerate();o.append(dict(n=n,t=round(t,3),d=dd,text=tx,dir=d))
        if x['gag']:   # tlg.py と同じ間
            t+=dd+.3+(.75 if d.startswith('boom') else .4 if d.startswith('tsk') else 1. if d=='title' else .25 if d[:2]=='ox' or d.startswith('num') else 0)
        else:          # tlmake.py と同じ間
            t+=dd+(.6 if d else 1.05)+(3.6 if d.startswith('quiz') else 3.2 if d.startswith('think') else .45 if d in('title','ans') or d[:2]=='ox' else .2 if d.startswith(('num','big')) else 0)
    s['lines']=o;s['start']=0;s['dur']=round((t+(.2 if x['gag'] else .5)+.6)*30)/30
    json.dump(dict(meta=x['meta'],secs=x['secs'],T=s['dur'],base=0),open(f'tl/s{i}.json','w'),ensure_ascii=False)
    json.dump(dict(meta=x['meta'],secs=[s],T=s['dur'],base=0),open(f'tl/a{i}.json','w'),ensure_ascii=False)
    json.dump([f'{w}/{n:03}.wav' for n in range(len(o))],open(f'sw/{i}.map.json','w'))
    run(['python3','audiog.py' if x['gag'] else 'audio.py',str(x['v'])],VID=str(x['v']),TLF=f'tl/a{i}.json',MAPF=f'sw/{i}.map.json',WAVD=w,AUDF=f'aud/s{i}.wav',TMPF=f'/tmp/m{i}.wav')
    print('声',x['name'],round(s['dur'],1),'秒',flush=True)
def env(x):
    e=dict(TLF=f"tl/s{x['id']}.json",AUDF=f"aud/s{x['id']}.wav",HOOK=x['hook'])
    if x.get('label'):e['LABEL']=x['label']
    if x.get('pal'):e['PAL']=x['pal']
    return e
def draw(x):
    i=x['id']
    if MODE=='--still':
        T=','.join(str(l['t']+max(.1,l['d']-.1)) for l in x['secs'][x['J']]['lines']);run(['python3','shortg.py',str(x['v']),str(x['J']),f"{OUT}/{i}.png",'--still',T],**env(x))
    else:run(['python3','shortg.py',str(x['v']),str(x['J']),f"{OUT}/{x['name']}.mp4"],**env(x))
    print('絵',x['name'],flush=True)
from functools import partial
with ThreadPoolExecutor(1 if MODE=='--kana' else 3) as p:list(p.map(voice,L))
if MODE!='--kana':
    with ThreadPoolExecutor(os.cpu_count() or 2) as p:list(p.map(draw,L))
    if not MODE:
        with open(f'{OUT}/投稿用テキスト.txt','w') as f:
            for x in L:
                f.write(f"■ {x['name']}.mp4\n【タイトル】\n{x['title']}\n【説明】\n{x['hook'].replace('|','')}\nフル動画はチャンネル「なぜのひきだし」で公開中です。\n音声：VOICEVOX:四国めたん{'、VOICEVOX:ずんだもん' if x['gag'] else ''}\n\n")
