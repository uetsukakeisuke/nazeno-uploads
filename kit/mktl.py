import json,subprocess,os
M=json.load(open('vmap.json'))
old=[40,41,42,43];D=[];MP=[]
for v in old:
    for m in M:
        if m['v']==v:D.append(m['dur']/.95);MP.append(f"wav/{m['item']+1:03}.wav")
json.dump(D,open('dur.json','w'));json.dump(MP,open('map.json','w'));json.dump(old,open('vids.json','w'))
print(subprocess.run(['python3','tlmake.py'],capture_output=True,text=True).stdout)
for v in [27,28,29]:
    if not os.path.exists(f'wav{v}'):json.dump([round(m['dur']/1.12,3) for m in M if m['v']==v],open(f'dur{v}.json','w'))
    e=dict(os.environ,VID=str(v));print(v,subprocess.run(['python3','tlg.py'],capture_output=True,text=True,env=e).stdout)
