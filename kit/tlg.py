import os;VID=int(os.environ.get('VID','11'))
import parse,json
D=json.load(open(f'dur{VID}.json'))
def build():
    meta,secs=parse.load(VID);n=0;T=0
    for s in secs:
        t={'intro':.3,'sec':1.9,'outro':.4}[s['kind']];o=[]
        for x,d in s['lines']:
            dd=D[n];o.append(dict(n=n,t=round(t,3),d=dd,text=x,dir=d));n+=1
            t+=dd+.3
            if d.startswith('boom'):t+=.75
            elif d.startswith('tsk'):t+=.4
            elif d=='title':t+=1.0
            elif d.startswith('ox') or d.startswith('num'):t+=.25
        s['lines']=o;s['start']=T;s['dur']=round((t+(.2 if s['kind']!='outro' else 2.5))*30)/30;T+=s['dur']
    return meta,secs,T
m,s,T=build();json.dump(dict(meta=m,secs=s,T=T,base=0),open(f'tl/{VID}.json','w'),ensure_ascii=False);print(f'{int(T//60)}:{T%60:04.1f}',len(s))
