from vids import VIDS
import json,os,subprocess
bad=[];miss=0;tot=0
for i in VIDS:
    for j,s in enumerate(json.load(open(f'tl/{i}.json'))['secs']):
        f=f'seg/{i}_{j}.mp4';tot+=1
        if not os.path.exists(f):miss+=1;continue
        n=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f],capture_output=True,text=True).stdout)
        if n!=round(s['dur']*30):bad.append(f);os.remove(f)
print('total',tot,'missing',miss,'stale',bad)
