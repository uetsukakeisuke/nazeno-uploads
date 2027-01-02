import os;VID=int(os.environ.get('VID','11'))
# 声の配置 + BGM + 音量調整
import sys,json,subprocess,numpy as np,soundfile as sf
SR=48000;i=int(sys.argv[1]);d=json.load(open(os.environ.get('TLF') or f'tl/{i}.json'));tl=d['secs'];T=d['T'];N=int(T*SR)+SR;base=d['base']
CF={11:(116,2,'m','B'),12:(120,-1,'g','A'),2:(76,0,'e','A'),3:(96,2,'m','B'),4:(72,-2,'g','C'),5:(100,5,'m','A'),6:(70,3,'e','C'),7:(88,-3,'g','A'),8:(92,0,'g','B'),9:(58,-4,'b','C'),10:(84,1,'e','B')}
bpm,key,ins,prog=CF.get(i,[(116,2,'m','B'),(120,-1,'g','A'),(112,4,'e','C'),(124,0,'m','A'),(118,-3,'g','B'),(110,1,'e','A'),(122,3,'m','C')][i%7]);b=60/bpm;f=lambda m:440*2**((m-69)/12);out=np.zeros((N,2),np.float32);rng=np.random.default_rng(i)
def note(kind,m,du):
    t=np.arange(int(du*SR))/SR;x=f(m);s2=np.sin
    if kind=='e':y=s2(2*np.pi*x*t+1.1*np.exp(-t*3)*s2(2*np.pi*x*t))*np.exp(-t*1.1)+.22*s2(4*np.pi*x*t)*np.exp(-t*2.6);a=.008
    elif kind=='m':y=(s2(2*np.pi*x*t)*np.exp(-t*5)+.3*s2(2*np.pi*3.93*x*t)*np.exp(-t*18))*1.1;a=.003
    elif kind=='g':y=sum(s2(2*np.pi*x*h*t)*np.exp(-t*(1.8+h*1.1))/h**1.3 for h in range(1,7))*.75;a=.004
    elif kind=='b':y=(s2(2*np.pi*x*t)+.35*s2(2*np.pi*2.76*x*t)*np.exp(-t*3))*np.exp(-t*1.6)*.8;a=.006
    elif kind=='p':y=(s2(2*np.pi*x*t)+.4*s2(2*np.pi*x*1.004*t)+.2*s2(4*np.pi*x*t))*.6;a=.5
    y*=np.minimum(1,t/a)*np.minimum(1,(du-t)/.15);return y.astype(np.float32)
ca={}
def put(k,m,du,t0,g,pan):
    q=(k,m,round(du,3))
    if q not in ca:ca[q]=note(*q)
    y=ca[q];s=int(t0*SR);n=min(len(y),N-s)
    if n>0:out[s:s+n,0]+=y[:n]*g*(1-pan);out[s:s+n,1]+=y[:n]*g*pan
P={'A':[(41,(60,64,67,69)),(43,(59,62,67,71)),(40,(59,62,64,67)),(45,(60,64,67,71)),(38,(60,65,69,72)),(43,(59,65,69,71)),(48,(59,64,67,71)),(45,(60,64,67,72))],
'B':[(48,(60,64,67,71)),(45,(60,64,67,69)),(41,(60,65,69,72)),(43,(59,62,65,71)),(48,(60,64,67,71)),(40,(59,62,64,67)),(41,(60,64,65,69)),(43,(62,65,67,71))],
'C':[(45,(60,64,67,71)),(41,(60,64,67,69)),(48,(59,64,67,71)),(43,(59,62,67,69)),(38,(60,65,69,72)),(40,(59,62,64,67)),(41,(57,60,64,67)),(43,(57,60,62,67))]}[prog]
sc=[72,74,76,79,81,84]
for si,s in enumerate(tl):
    tr=key+[0,0,2,-3,0,-2,3,0,2,-3,0,0,0][si];st=s['start'];en=st+s['dur']
    for k in range(int(np.ceil(s['dur']/(4*b)))):
        t0=st+k*4*b
        if t0>=en-1.2:break
        bs,ch=P[k%8];put('e',bs+tr,4*b,t0,.28,.5)
        if ins in'eb':
            for j,m in enumerate(ch):put('p' if ins=='b' else 'e',m+tr,3.9*b,t0+.02*j,.05 if ins=='b' else .085,.35+.1*j)
        if ins in'gm':
            pat=[0,2,1,3,2,1,3,2] if ins=='g' else [0,None,2,1,None,3,2,None]
            for q,z in enumerate(pat):
                if z is not None:put(ins,ch[z]+tr,1.6*b+.4,t0+q*b/2,.11,.35+.08*z)
            if ins=='m':[put('e',m+tr,1.2*b,t0+o*b,.045,.5) for o in(1,3) for m in ch[1:]]
        if k%2 or (k//4)%2:
            for q in range(8):
                if rng.random()<(.18 if ins=='b' else .3):put('b' if ins in'be' else 'm',int(rng.choice(sc))+tr,1.2,t0+q*b/2+rng.uniform(0,.012),.05,rng.uniform(.25,.75))
w=out.copy()
for dl,g in((.031,.25),(.047,.2),(.071,.16),(.113,.12),(.167,.08)):
    n=int(dl*SR);w[n:,0]+=out[:-n,1]*g;w[n:,1]+=out[:-n,0]*g
e=int(T*SR);w=w[:e];w[:SR]*=np.linspace(0,1,SR)[:,None];w[-4*SR:]*=np.linspace(1,0,4*SR)[:,None];w*=.06/np.sqrt((w**2).mean())
v=np.zeros(e+SR*5,np.float32)
for s in tl:
    for l in s['lines']:
        x=sf.read(f"{os.environ.get('WAVD') or f'wav{VID}'}/{l['n']:03}.wav",dtype='float32')[0]
        assert abs(len(x)/SR-l['d'])<.15,(l,len(x)/SR);p=int((s['start']+l['t'])*SR);v[p:p+len(x)]+=x
v=v[:e];a=np.abs(v)>.01;v=v/np.sqrt((v[a]**2).mean())*.13
# 効果音: 正解/〇× と章の切りかえ
fx=np.zeros(e+SR*4,np.float32)
def blip(t0,ms,g):
    for j,m in enumerate(ms):y=note('b',m,1.1);p=int((t0+j*.09)*SR);fx[p:p+len(y)]+=y*g
for s in tl:
    if s['kind']=='sec':blip(s['start']+.05,(72,76,79,84),.06)
    if s['kind']=='sec':
        q=np.arange(int(.5*SR))/SR;y=(np.sin(2*np.pi*55*q*(1-q*.6))*np.exp(-q*9)*.5).astype(np.float32);p=int((s['start']+.05)*SR);fx[p:p+len(y)]+=y
    for l in s['lines']:
        t0=s['start']+l['t']
        if l['dir'].startswith('tsk'):blip(t0+.05,(84,91),.035)
        if l['dir'].startswith('boom'):
            q=np.arange(int(.45*SR))/SR;y=(np.sin(2*np.pi*70*q*(1-q*.8))*np.exp(-q*10)*.7+np.random.default_rng(1).normal(0,1,len(q))*np.exp(-q*30)*.12).astype(np.float32);p=int(t0*SR);fx[p:p+len(y)]+=y
        if l['dir']=='ans':blip(t0+.3,(76,79,84,88),.06)
        elif l['dir'].startswith('ox'):blip(t0+.1,(79,84,88) if l['dir'][3]=='o' else (67,62),.06)
env=np.convolve(np.abs(v)[::480],np.ones(60)/60,'same');g=1-.45*np.clip(env/.03,0,1);g=np.interp(np.arange(e),np.arange(len(env))*480,g)
m=(v+fx[:e])[:,None]+w*g[:,None]*.32
sf.write(os.environ.get('TMPF') or f'/tmp/m{i}.wav',m,SR,subtype='FLOAT')
subprocess.run(['ffmpeg','-v','error','-y','-i',os.environ.get('TMPF') or f'/tmp/m{i}.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000',os.environ.get('AUDF') or f'aud/{i}.wav'],check=True)
bg=np.sqrt((w[a[:e]]**2).mean())*.32*.55;print(i,'声/BGM dB',round(20*np.log10(.13/bg),1))
