# wav/001.wav... (台本の行順) から dur.json と map.json を作る
import json,wave,parse
from vids import VIDS
D=[];M=[];n=0
for i in VIDS:
    for s in parse.load(i)[1]:
        for t,d in s['lines']:
            n+=1;f=f'wav/{n:03}.wav';w=wave.open(f);D.append(w.getnframes()/w.getframerate()/.95);M.append(f)
            r=D[-1]/len(t)
            if not .105<r<.34:print('読み要確認',n,round(D[-1],2),t)
json.dump(D,open('dur.json','w'));json.dump(M,open('map.json','w'));print(n,'lines',round(sum(D)/60,1),'min')
