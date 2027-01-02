# なぜのひきだし 週次制作キット

毎週金曜の予定タスクがこのフォルダを使う。チャンネル: @なぜのひきだし（YouTube Studio、内蔵ブラウザでログイン済みのはず）

## 置き場所
- このPC: C:\Users\info\Videos\zatsugaku9\kit.zip（このキット）、topics.txt（作ったテーマの履歴。重複禁止）
- 週ごとの出力: C:\Users\info\Videos\nazeno\YYYY-MM-DD\

## 手順（クラウドのワークスペースで）
1. kit.zip を device_stage_files で取り込み、展開。`pip install --break-system-packages resvg_py-*.whl cairocffi soundfile numpy pillow fonttools`。fonts/* を ~/.fonts へ。ffmpeg 確認。
2. テーマを7つ決める（topics.txt と重複しない、身近な疑問、1本10項目、8分強）。見せ方は毎回変える（YouTubeの量産コンテンツ対策）。
   スタイル枠は engine.TH の 2..10。今週使う7枠を vids.json に書く（例 [2,3,4,6,7,8,10]）。前週と違う組み合わせを選ぶ。
3. 台本 s/v{枠}.txt を書く（書式は s/ の既存例と parse.py 参照。`% 題|副題`, `# 章題|タグ|アイコン`, `$`=まとめ, 行は `せりふ @ 指示`）。
   - 事実は必ず WebSearch で確認。確認できないものは書かない。医療・安全は注意書き。
   - 枠ごとのHUD/扉はタグに依存: 2=体の部位(engine.BP にある語)、4=国名(fns.PL)、6/9=時刻、10=順位カウントダウン（10章）。合わないなら engine.py の hud/door を調整。
   - fn（専用アニメ）や !カスタム絵は必要に応じて fns.py / art.py に追加。fluent アイコン名は package/icons.json に存在するか確認。
   - 各動画 8分を超えるように（目安: 1本 ≈ 60〜70行、約1600字）。
4. `python3 parse.py` → voice_all.txt。読み替えは parse.R。
5. VOICEVOX（このPCのアプリ、四国めたん ノーマル）:
   - voice_all.txt を出力フォルダへ commit。computer use で VOICEVOX（resolve_access→request_access、ファイルメニューは full control が必要）。
   - ファイル > 新規プロジェクト → テキスト読み込み → 名前を付けて保存(.vvproj) → device_bash で `python3 kana.py X.vvproj 0 999` で読みを全行点検 → 誤読行を直した txt を追加読み込み → 音声書き出し（フォルダ選択ダイアログ: フォルダのアイコンをクリック→「フォルダーの選択」）。
   - 書き出しファイルは 先頭が空行1つ＋行番号 = index+1。直した行は末尾に追加されるので、zip する時に差し替えて 001.wav〜 の連番にする。
   - 終わったら release_full_control / release_lock。
6. wav を wav/ に置き `python3 mkdur.py && python3 tlmake.py`（各動画 8:00 超えを確認）。
7. 確認: `python3 sheet.py 枠` で sh/ にコンタクトシート → 目で見て直す（文字の重なり・絵の不一致）。
8. `python3 render.py 0 2 & python3 render.py 1 2 & wait; python3 chk.py`、`for i in 枠; do python3 audio.py $i; done`
9. desc.py の TT/LD/TG/SR を今週分に書き換え、thumbs.py の TX も。fin.sh の N 配列に名前。`mkdir out; python3 desc.py; python3 thumbs.py; bash fin.sh`（LUFS -15前後、黒画面なし）。
10. out/ を SendUserFile ＋ 出力フォルダへ commit。topics.txt に追記して commit。kit 自体を更新したら kit.zip も上書き。
11. アップロード: 内蔵ブラウザで studio.youtube.com → 動画をアップロード → 「ファイルを選択」。ファイル選択画面はClaudeから操作できないので SendUserMessage でユーザーに7本を選んでもらう。
    その後ドラフトごとに タイトル/説明/子ども向けでない を入れ、公開設定で「スケジュールを設定」→ 翌土曜から毎日1本 18:00 に予約公開。
    サムネはファイル選択が必要なのでユーザーに依頼（サムネjpgを送る）。

---
# 【2026-12-22〜 現行スタイル】ギャグ寄り・2人の掛け合い（ありえない仮定×軽い下ネタ）
上の「落ち着いた雑学」手順は旧スタイル。毎週の制作はこちらで行う。見本：s/v11.txt（当たり前すぎる疑問）、s/v12.txt（ありえない仮定を本気で計算）。

## 台本（s/v{番号}.txt、番号は 20 以上の未使用の整数）
- 1本11問＋はじめに＋まとめ。8分を少し超える（目安 115〜125行、約2900字）。`VID=番号 python3 tlg.py` で長さを確認し、足りなければ掛け合いを足す。
- 話者：行頭 `Z ` はずんだもん（ボケ・質問役、語尾「〜のだ」）、それ以外は四国めたん（真顔でマジメに答える役）。
- 章の書式：`# 問いのタイトル|くだらなさ(1〜5)|アイコン`。章の頭の扉は自動で出る（1行目に指示を付けてよい）。
- 指示：one / row / flow / vs / big / num / ox / title / = に加えて
  - `@ boom 文字`：大きいポップ（集中線つき）。**1問に最大1回**。多いと見た目がうるさい（依頼者の指摘）。
  - `@ tsk 文字`：小さいツッコミ札（前の絵のまま右下に出る）。
- 数字の場面（num）は「数字＋単位」。単位に数字を入れない（m3 ではなく m³）。
- ネタの配分（依頼者の指示）：ありえない仮定を物理・研究データで本気で計算するのが軸。下ネタは軽く、うんち・おならに偏らせない（1本で合わせて2問まで）。ちんちん・おっぱい・金玉・乳首など体のネタも入れる。ただし解剖・生物・物理の雑学として扱い、性行為や性的な描写はしない。体の数字は論文など信頼できる出典で確かめる。
- タイトルとサムネはぼかす（「アレ」「胸のアレ」など）。本編のセリフでは言ってよい。
- 読点は1文に0〜1個。事実は必ず Web 検索で確認し、出典を概要欄に載せる。計算は概算と明記。

## 音声（VOICEVOX）
- 読み込みテキストは1行1セリフで `四国めたん(ノーマル),セリフ` / `ずんだもん(ノーマル),セリフ`（セリフに半角コンマ禁止）。parse.rd で読み替え。
- 新規プロジェクト → テキスト読み込み → 名前を付けて保存 → kana.py で全行点検 → 誤読は直した行を同じ形式の別ファイルで追加読み込み → 音声書き出し（空フォルダを選ぶ）。
- 書き出しファイル番号 = 行番号+2（先頭に空行）。直した行は末尾。zip で取り込み、`atempo=1.12` をかけて wav{番号}/NNN.wav（48kHz mono float）に置き、長さを dur{番号}.json に保存（v12 の手順を参照）。

## 映像・音
- 色は1本ごとに変える。PAL="背景,集中線,点" の例：黄 #FFE14A,#FFEC85,#F2C52E／水色 #9ED8F5,#BCE5FA,#6FC0EB／ピンク #F7B6C8,#FBD3DE,#EE8FAA／黄緑 #C8E68A,#DDF0B4,#A8D45E／オレンジ #FFC98A,#FFDDB4,#F5A65B／薄紫 #CDB8F0,#E0D3F7,#AE93E6／ミント #A8E6D2,#C9F0E3,#7ED3BA。
- `VID=番号 python3 tlg.py` → 静止画で全ショット確認 → `VID=番号 python3 audiog.py 番号` → `VID=番号 PAL=... python3 renderg.py 0 2 & VID=番号 PAL=... python3 renderg.py 1 2 & wait` → seg/{番号}_*.mp4 を concat して aud/{番号}.wav を AAC 192k で合わせる。
- サムネ：`PAL=... python3 thumbg.py 番号 "1行目" "2行目？" アイコン名 "箱の上" "箱の下"`（sh/t{番号}.jpg）。
- クレジット：音声 VOICEVOX:四国めたん、VOICEVOX:ずんだもん。

## 2026-12-25 回の追記（作業メモ）
- 7本分を1つのテキスト（voicew.py 20 21 … → voice_week.txt、1行=1セリフ）にして、VOICEVOX は1プロジェクトで読み込み・書き出しすると手数が少ない。書き出しファイル番号 = プロジェクトの項目番号+1（項目0は空行）。直した行は別txtで追加読み込み→末尾に追加される。
- VOICEVOX のメニュー操作は背景操作では不可。最初に request_full_control が必要。保存ダイアログのファイル名はフォルダが開いている状態で「ファイル名だけ」を入力する（フルパスは拒否されることがある）。
- 書き出し（約840行）は1時間ほどかかる。その間に .vvproj の query からモーラ長を足すと各行の長さがほぼ正確（誤差0.03秒以内）に出るので、それで dur*.json → tlg.py → renderg.py を先に始めてよい（audiog の許容誤差0.08秒以内）。
- gsheet.py：`VID=番号 PAL=... python3 gsheet.py` で全ショット（各行の終わり近く＋扉）の一覧を sh/g番号_NN.jpg に出す。
- 画面の文字に「→」「μ」は使わない（フォントに無く崩れる）。μSv は「マイクロSv」と書く。
- kana.py で見つかった誤読：辛い→ツライ（からい）、お米→オベエ（おこめ）、小・中・大→ナカ、爪切り→ツマキリ、その間に→ソノカン、海の上→ウミノジョウ、毎日水を→スイ、82億人分→ワケ。voicew.py の R2 に入れてある。
- GitHub への push には、この予定タスクに uetsukakeisuke/nazeno-uploads の push 権限が付いている必要がある（2026-12-25 回は未付与で push できなかった）。

## 2027-01-02 回の追記（作業メモ）
- 配分は policy.md（普通の雑学4本＝言葉のふるさと3＋違う形式1、ネタ系3）。旧スタイルは同じ枠を複数本で使えるように engine.py に STY/VC を追加：動画番号40〜はSTY{番号:枠}、VC に色・帯の色(st)・題名アイコン(ttli)・地図の範囲(mv)・まとめの地図の地名(wr)。render.py / sheet.py は E.vid(番号) を呼ぶ。audio.py の CF にも番号を足す。
- 地図：fns.MV で範囲を変えられる（世界全体は c=(150,20),s=(4.4,5.2),wrap=-25）。地名は fns.PL に追加。まとめの地図は `@ fn wroute`（ヨーロッパの密集は左に名前の列）。
- 音声は 7本を1つのテキスト（voicew.py 40 27 41 28 43 29 42）。読みの直しは R2 に足して voicew を再実行し、増えた行だけを voice_fix*.txt で追加読み込み。mapv.py X.vvproj → vmap.json（台本の各行→プロジェクトの項目。同じ文は後ろの項目を使う）。mktl.py で dur/map/tl を作る。
- 書き出し後：PC側で wav を zip（ファイル名は先頭3桁＝項目番号+1）→ stage → `python3 wavs.py 展開先`。audio.py/audiog.py の長さの許容は0.15秒に広げた（vvproj からの見積もりと実測で最大0.08秒ほどずれる）。
- 描画は見積もりの長さで書き出し中に先に始めてよい（render.py は NOCHK=1 で wav なしでも動く）。runall.sh を2本並列で約20分。fin2.sh で結合・LUFS・黒画面確認、numchk.py で数字の場面を完成品から静止画確認、pic.py で1ショット確認。
- 概要欄と queue_add.json は mkdesc.py、旧スタイルのサムネは thumbs2.py。
- 新しい読みの誤り：金星→キンボシ（きんせい）、骨に→コツニ、垂れた→シダレタ、生の肉→セエノニク、草の主→クサノオモ、「学者の宇田川」→ノオダガワ（読点で区切る）。
- 書き出しの途中でPCがロック画面になることがある（書き出しは続いていた）。ロック画面には触らない。

---
# 【2027-01-02〜】音声は VOICEVOX CORE（クラウド）で作る ※上の VOICEVOX アプリの手順より優先
依頼者が 2027-01-02 に「VOICEVOX 音声モデル利用規約」「VOICEVOX ONNX Runtime 利用規約」に同意済み。声はアプリと同じ（四国めたん ノーマル=2、ずんだもん ノーマル=3、同じ設定で長さも一致を確認済み）。
computer use・VOICEVOX アプリ・許可画面は使わない。音声のためにPCを操作しない。
1. `bash vv_setup.sh`（~/vv に core・ONNX Runtime・辞書・0.vvm を用意。github.com からダウンロード、約2分）。
2. 読みの点検：`python3 vv.py 台本行.txt --kana > kana.txt` で全行のカタカナ読みを出し、誤読を探す（kana.py の代わり）。
3. 誤読は fix.txt に「行番号(0始まり)<TAB>AquesTalk風カナ」で書く。区切り / ごとにアクセント ' が1つ必要。疑問の上がり調子は末尾に ？。例 `12<TAB>ニッポンジュ'ウ`。または台本の表記をひらがなに変えてもよい。
4. 書き出し：
   - 普通の雑学（めたん1人、parse.py の voice_all.txt、1行=1せりふ）：`python3 vv.py voice_all.txt wav --base 1 --fix fix.txt` → wav/001.wav〜（mkdur.py がそのまま読む）。7本分を1つにまとめた場合は、各動画の行範囲に分けて wav/ に置き直す。
   - ネタ系（2人、「四国めたん(ノーマル),…」「ずんだもん(ノーマル),…」の行）：`python3 vv.py voice_NN.txt wavNN --base 0 --tempo 1.12 --fix fix.txt` → wavNN/000.wav〜（audiog.py が読む。atempo 1.12 は書き出し時にかかる）。
5. クレジットは今までどおり「VOICEVOX:四国めたん」「VOICEVOX:ずんだもん」。

---
# 【2027-01-02〜】PC不要の運用 ※上の「置き場所」「PCへ commit」などより優先
- このキット・topics.txt・policy.md は GitHub uetsukakeisuke/nazeno-uploads の main ブランチにある。予定タスクはクラウドだけで動き、PC（laptop-n49kerkh）は使わない。
- 出力：動画とサムネは queue ブランチへ（投稿待ち）、テキスト（概要欄・queue_add.json・台本）は main の weekly/YYYY-MM-DD/ へ。動画は SendUserFile でも送る。
- キットを直したら main の kit/ を直接更新して commit・push する（kit.zip は作らない）。

---
# 【2027-01-02〜】縦型ショート（週14本）
依頼者の決定：投稿済みの動画から1問ずつ選び、縦1080×1920に組み直す。見た目は試作で承認済み（上から、ラベル・見出し・本編の図解・大きな字幕）。
1. 準備：`bash vv_setup.sh`、`pip install --break-system-packages resvg_py-*.whl cairocffi pillow budoux`、fonts/* を ~/.fonts へ。
2. ネタ選び：公開済みの動画の s/v*.txt から14章。shorts/used.txt にある章は使わない。普通の雑学8本・ネタ系6本を交互に、同じ動画からは3章まで。再生数の多い動画の章と、問いだけで気になる章を優先する。
3. shorts_YYYYMMDD.json を書く（書式は shorts.py の先頭、見本は shorts_20270102.json）。
   - 1行目の「ひとつめは」「第1問」「最後のうわさ」など、本編の順番に触れる言い方は lines で差し替える。前後の章に触れるせりふも直す。
   - hook は「|」で2行に分ける（1行10字ほど）。ネタ系は pal を1本ごとに変える。数字や事実は差し替えるときに検算する。
4. `python3 shorts.py X.json 出力 --kana` で読みを点検 → voice（表記）か kana（AquesTalk風カナ）で直す。
5. `python3 shorts.py X.json 静止画 --still` で全場面の静止画を作り、はみ出し・改行・重なりを目で確かめる。
6. `python3 shorts.py X.json 出力`（声は作り直さない。14本で10分ほどなので裏で動かす）。長さは60秒以内が目安。
7. 出力の「投稿用テキスト.txt」にタイトルと説明欄（クレジット入り）ができる。used.txt に「動画番号 章題」を追記し、json は weekly/日付/ にも置く。
8. 投稿：下の「YouTube への投稿は yt.py」に従い、14本を `yt.py upload naze` で予約投稿する（題名・説明・タグは投稿用テキスト.txt と json のとおり）。

---
# 【2027-01-02 17時〜】YouTube への投稿は yt.py（Windsor・手動アップロードは使わない）
- 道具：/mnt/project-files/youtube-uploader/（README.md と yt.py、チャンネル名 naze）。プロジェクト「YouTube 事業（増田）」のスレッドからだけ使える。auth/ の中身は表示しない。
- 長い動画：金曜10:40の回が queue ブランチに積む → 金曜14:43の回が `kit/queue_upload.sh フォルダ` で7本まとめて予約投稿する（先に YouTube 側の題名と照合し、同じ題名は飛ばす）。
- 投稿できた分（done.txt）は queue から外し（孤立コミットで queue だけ force-push）、main の stats/scheduled.csv に 公開日時,動画ID,ファイル,題名 を追記する。
- 公開日の起点は、queue.json と stats/scheduled.csv のうち、いちばん遅い公開日の翌日。queue が空でも「明日から」にしない。
- 毎日17:17の Windsor の回は予備。queue に残りがあれば1日1本投稿する。ふだんは再生データの記録だけになる。
- 許可が切れた（no longer works）ときは、queue に残して終え、依頼者に許可の押し直しを頼む。
