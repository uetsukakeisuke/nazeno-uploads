from vids import VIDS
import parse,json,sys,os,glob,wave
def build(i,durs):
    meta,secs=parse.load(i);n=0;T=0
    for s in secs:
        t=.5 if s['kind']!='intro' else .35;o=[]
        for j,(x,d) in enumerate(s['lines']):
            dd=durs(i,n,x);o.append(dict(n=n,t=round(t,3),d=dd,text=x,dir=d));n+=1
            t+=dd+(.86 if (i==2 and (s['kind']!='sec' or s['tag'] in '目鼻耳')) or (i==5 and (s['kind']!='sec' or s['tag'] in('うわさ8','うわさ9','うわさ10','うわさ7'))) else .6)
            if not d and s['kind']=='sec':t+=.45
            if d.startswith('quiz'):t+=3.6
            elif d.startswith('think'):t+=3.2
            elif d in('title','ans') or d.startswith('ox'):t+=.45
            elif d.startswith('num') or d.startswith('big'):t+=.2
        s['lines']=o;s['start']=T;s['dur']=round((t+(.5 if s['kind']!='outro' else 3))*30)/30;T+=s['dur']
    return meta,secs,T
if __name__=='__main__':
    real=os.path.exists('dur.json');D=json.load(open('dur.json')) if real else None;base=0
    os.makedirs('tl',exist_ok=True)
    for i in VIDS:
        N=sum(len(s['lines']) for s in parse.load(i)[1]);b=base
        m,s,T=build(i,(lambda i,n,x:D[b+n]) if real else (lambda i,n,x:round(.35+len(x)*.19,2)))
        json.dump(dict(meta=m,secs=s,T=T,base=base),open(f'tl/{i}.json','w'),ensure_ascii=False);base+=N;print(i,N,f'{int(T//60)}:{int(T%60):02}')
