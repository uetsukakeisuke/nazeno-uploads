#!/bin/bash
# 投稿待ち（queue ブランチの中身を展開したフォルダ）を、公開日時どおり YouTube に予約投稿する。
# 使い方: bash queue_upload.sh フォルダ [--dry-run]
# 先に YouTube 側の題名と照合し、同じ題名があれば投稿しない。結果は フォルダ/done.txt（投稿できたファイル名）。
set -u
D=$1; DRY=${2:-}; YT=/mnt/project-files/youtube-uploader/yt.py
PYTHONDONTWRITEBYTECODE=1 python3 - "$D" "$DRY" "$YT" <<'P'
import sys,json,subprocess,os
D,DRY,YT=sys.argv[1:4]
sys.path.insert(0,os.path.dirname(YT))
import yt,requests
tok,cid,_=yt.access("naze"); H={"Authorization":"Bearer "+tok}
have,t=set(),None
while True:
    k=dict(part="snippet",playlistId="UU"+cid[2:],maxResults=50)
    if t:k["pageToken"]=t
    r=requests.get(yt.API+"/youtube/v3/playlistItems",params=k,headers=H,timeout=60)
    if not r.ok: sys.exit("一覧が取れない: "+yt.err(r))
    d=r.json(); have|={i["snippet"]["title"].strip() for i in d["items"]}; t=d.get("nextPageToken")
    if not t:break
bad=0
for q in json.load(open(f"{D}/queue.json")):
    if q["title"].strip() in have: print("SKIP（同じ題名が既にある）",q["file"]); continue
    open(f"{D}/desc.txt","w").write(q["description"])
    c=[sys.executable,YT,"upload","naze",f"{D}/{q['file']}","--title",q["title"],"--description-file",f"{D}/desc.txt",
       "--tags",",".join(q.get("tags",[])),"--privacy","private","--publish-at",q["publish_at"]]
    if q.get("thumb"): c+=["--thumbnail",f"{D}/{q['thumb']}"]
    if DRY: c.append("--dry-run")
    r=subprocess.run(c,capture_output=True,text=True); print(q["file"],q["publish_at"],(r.stdout if not DRY else ("OK" if r.returncode==0 else "NG"))+r.stderr,flush=True)
    if r.returncode: bad=1; break
    if not DRY: open(f"{D}/done.txt","a").write(q["file"]+"\n")
sys.exit(bad)
P
