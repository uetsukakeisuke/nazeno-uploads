# VOICEVOX CORE で台本の行を wav にする（VOICEVOXアプリの代わり。許可画面なし）。
# 先に: bash vv_setup.sh
# 使い方:
#   python3 vv.py IN.txt OUTDIR --base 1            # 普通の雑学（めたん1人）: OUTDIR/001.wav〜
#   python3 vv.py IN.txt OUTDIR --base 0 --tempo 1.12  # ネタ系（2人）: OUTDIR/000.wav〜
#   --kana      読み（カタカナ）を全行表示して点検する（kana.py の代わり）。書き出しはしない
#   --fix F     読みの直し。F の各行は「行番号(0始まり)<TAB>AquesTalk風カナ」例: 12\tニッポンジュ'ウ（区切り / ごとにアクセント ' が1つ必要）
# IN.txt の行: 「四国めたん(ノーマル),せりふ」「ずんだもん(ノーマル),せりふ」または せりふだけ（=めたん）
import sys,os,io,glob,argparse,subprocess
import numpy as np,soundfile as sf
from voicevox_core.blocking import Onnxruntime,OpenJtalk,Synthesizer,VoiceModelFile
ap=argparse.ArgumentParser();ap.add_argument('inp');ap.add_argument('out',nargs='?',default='wav')
ap.add_argument('--base',type=int,default=1);ap.add_argument('--tempo',type=float,default=1.0)
ap.add_argument('--kana',action='store_true');ap.add_argument('--fix')
a=ap.parse_args();D=os.environ.get('VV_DIR',os.path.expanduser('~/vv'))
SP={'四国めたん':2,'ずんだもん':3};SR=48000
S=Synthesizer(Onnxruntime.load_once(filename=glob.glob(D+'/ort/*/lib/libvoicevox_onnxruntime.so*')[0]),OpenJtalk(glob.glob(D+'/open_jtalk_dic_utf_8-*')[0]))
with VoiceModelFile.open(D+'/vvm/0.vvm') as m:S.load_voice_model(m)
L=[]
for l in open(a.inp,encoding='utf-8-sig').read().splitlines():
    if not l.strip():continue
    sid=2;t=l
    if ',' in l and l.split(',',1)[0].split('(')[0] in SP:
        sid=SP[l.split(',',1)[0].split('(')[0]];t=l.split(',',1)[1]
    L.append((sid,t))
FX={}
if a.fix:
    for l in open(a.fix,encoding='utf-8').read().splitlines():
        if '\t' in l:i,k=l.split('\t',1);FX[int(i)]=k.strip()
os.makedirs(a.out,exist_ok=True)
for i,(sid,t) in enumerate(L):
    q=S.create_audio_query_from_kana(FX[i],sid) if i in FX else S.create_audio_query(t,sid)
    if a.kana:print(i,'めたん' if sid==2 else 'ずんだ',t,'|',q.kana);continue
    q.output_sampling_rate=SR
    w,_=sf.read(io.BytesIO(S.synthesis(q,sid)),dtype='float32')
    f=os.path.join(a.out,f'{i+a.base:03}.wav')
    if a.tempo!=1.0:
        sf.write(f'/tmp/_vv{os.getpid()}.wav',w,SR);subprocess.run(['ffmpeg','-v','error','-y','-i',f'/tmp/_vv{os.getpid()}.wav','-af',f'atempo={a.tempo}','-ar',str(SR),'-ac','1',f],check=True)
    else:sf.write(f,w,SR,subtype='PCM_16')
if not a.kana:print(len(L),'lines ->',a.out)
