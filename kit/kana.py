import json,sys
t=json.load(open(sys.argv[1],encoding='utf-8'))['talk'];print(len(t['audioKeys']))
a=int(sys.argv[2]);b=int(sys.argv[3])
for i,k in enumerate(t['audioKeys']):
    q=t['audioItems'][k].get('query')
    if a<=i<b:print(i,''.join(''.join(m['text'] for m in ap['moras'])+('、' if ap.get('pauseMora') else '/') for ap in q['accentPhrases']) if q else None)
