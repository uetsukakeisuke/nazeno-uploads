# python3 estdur.py X.vvproj : 各項目の長さ（秒、atempo前）を一覧（index 長さ 文）
import json,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))['talk']
def dur(q):
    t=q.get('prePhonemeLength',0.1)+q.get('postPhonemeLength',0.1)
    for ap in q['accentPhrases']:
        for m in ap['moras']:t+=(m.get('consonantLength') or 0)+m['vowelLength']
        if ap.get('pauseMora'):m=ap['pauseMora'];t+=(m.get('consonantLength') or 0)+m['vowelLength']
    return t/q.get('speedScale',1)
for i,k in enumerate(d['audioKeys']):
    it=d['audioItems'][k];print(i,round(dur(it['query']),3) if it.get('query') else 0,it['text'])
