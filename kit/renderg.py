import os;VID=int(os.environ.get('VID','11'))
PAL=tuple(os.environ['PAL'].split(',')) if os.environ.get('PAL') else {11:('#FFE14A','#FFEC85','#F2C52E'),12:('#9ED8F5','#BCE5FA','#6FC0EB')}[VID]
import sys,json,subprocess,os,engine as E,cairocffi as C
W,H=1920,1080

def go(i,j):
    d=json.load(open(f'tl/{i}.json'));s=d['secs'][j];k=max(0,sum(x['kind']=='sec' for x in d['secs'][:j+1])-1);E.V.i=11;E.gagpal(*PAL)
    sf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(sf);buf=sf.get_data();n=round(s['dur']*30)
    out=f'seg/{i}_{j}.mp4';tmp=f'seg/tmp_{i}_{j}.mp4'
    if os.path.exists(out):return
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 18 -preset veryfast -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -video_track_timescale 15360 {tmp}'.split(),stdin=subprocess.PIPE)
    for f in range(n):E.frame(c,d['meta'],s,k,f/30);sf.flush();p.stdin.write(buf)
    p.stdin.close()
    if p.wait()==0:os.rename(tmp,out);print(i,j,n,flush=True)
if __name__=='__main__':
    os.makedirs('seg',exist_ok=True);w,nw=int(sys.argv[1]),int(sys.argv[2]);J=[(i,j) for i in (VID,) for j in range(len(json.load(open(f'tl/{i}.json'))['secs']))]
    for q,(i,j) in enumerate(J):
        if q%nw==w:go(i,j)
