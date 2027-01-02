# nazeno-uploads

YouTube「@なぜのひきだし」の自動制作・投稿用リポジトリ（2027-01-02〜、PC不要）。

- main ブランチ
  - kit/ … 制作キット（README.md に手順。音声は VOICEVOX CORE：kit/vv_setup.sh, kit/vv.py）
  - topics.txt … 作ったテーマと問いの履歴（重複禁止）
  - policy.md … 投稿方針。「依頼者が決めたこと」の節は予定タスクが書き換えない
  - stats/views.csv … 毎日の投稿タスクが記録する再生データ
  - weekly/YYYY-MM-DD/ … 週ごとの概要欄・queue_add.json などのテキスト
- queue ブランチ … 投稿待ちの動画・サムネ・queue.json（毎日の投稿タスクが1本ずつ予約投稿）
