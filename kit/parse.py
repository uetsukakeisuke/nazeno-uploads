import re
R=[('辛','から'),('璧を、まっとうする','へきを、まっとうする'),('「璧」は','「へき」は'),('「玉」','「たま」'),('「土」','「つち」'),('藺相如','りんしょうじょ'),('圧する巻','あっする、まき'),('有り難し','ありがたし'),('有り難いこと','ありがたいこと'),('「は」','は'),('秦が','しんが'),('趙という','ちょうという'),('科挙','かきょ'),('韓非子','かんぴし'),('膜','まく'),('四方八方','しほうはっぽう'),('藻に','もに'),('脂肪','しぼう'),('皮脂','ひし'),('鼻先','はなさき'),('中身','なかみ'),('500系','ごひゃくけい'),('金縛り','かなしばり'),('睡眠麻痺','すいみんまひ'),('入眠時ぴくつき','にゅうみんじぴくつき'),('今日お腹','きょう、お腹'),('お腹','おなか'),('切り口','きりくち'),('三宅精一','みやけせいいち'),('稲穂','いなほ'),('一石二鳥','いっせきにちょう'),('空っぽ','からっぽ'),('湯船','ゆぶね'),('脱衣所','だついじょ'),('「サボ」','サボ'),('Fと、J','エフと、ジェイ'),('膜','まく'),('1両','いちりょう'),('下がり坂','くだりざか'),('下り坂','くだり坂'),('上へ。冷たい水は、下へ','うえへ。冷たい水は、したへ'),('下から上へ','したから、うえへ'),('下から空気','したから空気'),('下から当てる','したから当てる'),('風を、下','風を、した'),('上は熱いのに、下は','うえは熱いのに、したは'),('0時','れいじ'),('木の壁','きの壁'),('綿を','めんを'),('仲立ち','なかだち')]
def rd(t):
    for a,b in R:t=t.replace(a,b)
    return t
def load(i):
    secs=[dict(kind='intro',lines=[])];meta={}
    for l in open(f's/v{i}.txt'):
        l=l.rstrip()
        if not l:continue
        if l[0]=='%':meta['title'],meta['sub']=l[2:].split('|');continue
        if l[0]=='#':a,b,c=l[2:].split('|');secs.append(dict(kind='sec',title=a,tag=b,icon=c,lines=[]));continue
        if l[0]=='$':secs.append(dict(kind='outro',lines=[]));continue
        t,_,d=l.partition('@');secs[-1]['lines'].append([t.strip(),d.strip()])
    return meta,secs
if __name__=='__main__':
    out=[];idx=[]
    for i in range(2,11):
        m,s=load(i)
        for x in s:
            for t,d in x['lines']:out.append(rd(t));idx.append(i)
    import os;os.makedirs('/mnt/user-data/outputs',exist_ok=True)
    open('/mnt/user-data/outputs/voice_all.txt','w').write('\n'.join(out)+'\n');print(len(out),[idx.count(i) for i in range(2,11)],[l for l in out if ',' in l])
