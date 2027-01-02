# 台本の各行 → vvproj の項目番号（同じ文は後ろの項目＝直した行を優先）と推定長さ
import json,sys
P=sys.argv[1]
d=json.load(open(P,encoding='utf-8'))['talk']
def dur(q):
    t=q.get('prePhonemeLength',0.1)+q.get('postPhonemeLength',0.1)
    for ap in q['accentPhrases']:
        for m in ap['moras']:t+=(m.get('consonantLength') or 0)+m['vowelLength']
        if ap.get('pauseMora'):m=ap['pauseMora'];t+=(m.get('consonantLength') or 0)+m['vowelLength']
    return t/q.get('speedScale',1)
items=[d['audioItems'][k] for k in d['audioKeys']]
pos={}
for i,it in enumerate(items):pos[it['text']]=i
V=open('voice_week.txt',encoding='utf-8').read().splitlines();idx=json.load(open('voice_idx.json'))
M=[];
for l,v in zip(V,idx):
    t=l.split(',',1)[1];i=pos[t];M.append(dict(v=v,item=i,dur=round(dur(items[i]['query']),3)))
json.dump(M,open('vmap.json','w'));print(len(M),'mapped')
