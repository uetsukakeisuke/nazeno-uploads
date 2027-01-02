# 書き出したwav(項目番号+1)を wav/NNN.wav（旧スタイル）と wav{V}/NNN.wav（ネタ系, atempo1.12, 48k mono float）に置く
import json,os,glob,subprocess,sys,re
src=sys.argv[1];M=json.load(open('vmap.json'))
F={int(os.path.basename(f)[:3]):f for f in glob.glob(src+'/*.wav')}
os.makedirs('wav',exist_ok=True)
cnt={}
for m in M:
    v=m['v'];f=F[m['item']+1]
    if v>=40:
        dst=f"wav/{m['item']+1:03}.wav"
        if not os.path.exists(dst):os.link(f,dst) if os.stat(f).st_dev==os.stat('.').st_dev else subprocess.run(['cp',f,dst])
    else:
        n=cnt.get(v,0);cnt[v]=n+1;os.makedirs(f'wav{v}',exist_ok=True)
        subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af','atempo=1.12','-ar','48000','-ac','1','-c:a','pcm_f32le',f'wav{v}/{n:03}.wav'],check=True)
# 実測の長さと見積もりの差
import wave,soundfile as sf
bad=0
for m in M:
    f=F[m['item']+1];d=sf.info(f).duration
    if abs(d-m['dur'])>.05:bad+=1;print('差',m,round(d,3))
print('done',len(M),'bad',bad)
