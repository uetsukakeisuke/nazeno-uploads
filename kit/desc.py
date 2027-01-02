from vids import VIDS
import json,os
TT={2:'あくびはなぜうつる？体のふしぎ10選【ゆっくり見られる図解雑学】',3:'ペンのキャップの穴、なんのため？モノの形クイズ全10問【図解雑学】',4:'「イクラ」は日本語じゃない？言葉のふるさと10選【図解雑学】',5:'金魚の記憶は3秒？動物のうわさ〇×クイズ全10問【図解雑学】',6:'月はなぜついてくる？空のふしぎ10選 朝から夜まで【図解雑学】',7:'タオルのゴワゴワ、犯人は水だった。お風呂と洗濯の悩み10選【図解雑学】',8:'緑なのになぜ青信号？街を歩いて見つける「なぜ」10選【図解雑学】',9:'寝るときビクッとなるのはなぜ？眠りのふしぎ10選【図解雑学】',10:'100円玉の表はどっち？お金のひみつ カウントダウン10【図解雑学】'}
LD={2:'あくび、しゃっくり、鳥肌、お風呂の指のしわ。頭から足まで、自分の体の「なぜ？」を10こめぐります。',3:'ペンのキャップの穴、丸いマンホール、ジーンズの小さなポケット。身近なモノの形の理由を、3択クイズで全10問。',4:'サボる、イクラ、ボイコット、完璧、ランドセル、てんぷら。いつもの言葉の「ふるさと」を地図でたどります。',5:'金魚の記憶は3秒？ウサギはさびしいと死ぬ？よく聞く動物のうわさ10こを、〇か×かで確かめます。',6:'空はなぜ青いのか、雲はなぜ落ちてこないのか、月はなぜついてくるのか。朝から夜まで、空を見上げる10のふしぎ。',7:'鏡のくもり、部屋干しのにおい、タオルのゴワゴワ、縮んだセーター。毎日の「困った」に、理由から答えます。',8:'青信号、点字ブロック、黒いタイヤ、電線の鳥、新幹線の鼻。駅まで歩きながら、10の「なぜ」を見つけます。',9:'寝入りばなのビクッ、夢、金縛り、いびき。ある夜をのぞきながら、眠りの10のふしぎを見ていきます。',10:'硬貨の表と裏、昭和64年の硬貨、5円玉の絵、ギザ10、新しいお札。財布の中の「へえ」を第10位からカウントダウン。'}
TG={2:'雑学 体のふしぎ 豆知識',3:'雑学 クイズ デザイン',4:'雑学 語源 日本語',5:'雑学 動物 クイズ',6:'雑学 空 天気',7:'雑学 洗濯 お風呂',8:'雑学 街歩き 乗り物',9:'雑学 睡眠 夢',10:'雑学 お金 硬貨'}
SR={2:['https://www.nature.com/articles/nature.2013.12175','https://scienceportal.jst.go.jp/newsflash/20130122_01/'],3:['https://www.mentalfloss.com/article/545682/surprising-reason-why-pen-caps-have-tiny-holes-top','https://www.alic.go.jp/koho/kikaku03_001662.html','https://www.kokusen.go.jp/t_box/data/t_box-faq_qa2014_35.html','https://eb.com/story/why-do-jeans-have-that-tiny-pocket','https://trafficnews.jp/post/128616/2'],4:['https://news.mynavi.jp/article/20210803-1931613/','https://hugkum.sho.jp/773654','https://www.jpf.go.jp/j/kansai/resource/dl/A2-005_kabocha_bind.pdf'],5:['https://www.discoverwildlife.com/fish/goldfish-memory','https://www.pref.aichi.jp/soshiki/nososi/zebralikestripingcow-site.html'],6:[],7:['https://www.hokudai.ac.jp/news/200318_pr.pdf','https://tokubai.co.jp/news/articles/5160'],8:['https://kuruma-news.jp/post/1110868','https://trafficnews.jp/post/678277','https://trafficnews.jp/post/105819','https://kuruma-news.jp/post/126548'],9:['https://allabout.co.jp/gm/gc/438838','https://medicalnote.jp/features/sleep_disorders/article02/'],10:['https://www.jprime.jp/articles/-/25577','https://www.boj.or.jp/about/annai/genba/focusboj/focusboj46.htm','https://watch.impress.co.jp/docs/news/1178987.html','https://media.moneyforward.com/articles/1063']}
NOTE={2:'※しゃっくりが2日以上続くなど、気になる症状があるときは医療機関に相談してください。\n',9:'※眠れない日や日中の強い眠気、いびきの途中で息が止まる様子があるときは、医療機関に相談してください。\n',7:'※塩素系漂白剤と酸性の洗剤は、ぜったいに混ぜないでください。衣類は洗濯表示に従ってください。\n',5:'※ペットが食べない、便が出ないときは、早めに動物病院へ。\n'}
def desc(i):
    d=json.load(open(f'tl/{i}.json'));o=[LD[i],'','▼目次'];f=lambda t:f'{int(t//60)}:{int(t%60):02}'
    for s in d['secs']:o.append(f(s['start'])+' '+({'intro':'はじめに','outro':'まとめ'}.get(s['kind']) or s['title']))
    o+=['',NOTE.get(i,'')+'音声：VOICEVOX:四国めたん','イラスト：Fluent Emoji（Microsoft, MIT License）ほか']
    if SR[i]:o+=['','▼おもな参考資料']+SR[i]
    o+=['','※内容には諸説あるものを含みます。','',' '.join('#'+x for x in TG[i].split())];return '\n'.join(o)
if __name__=='__main__':
    os.makedirs('out',exist_ok=True)
    for i in VIDS:
        t=TT[i].replace('【ゆっくり見られる図解雑学】','【図解雑学】');assert len(t)<=100;open(f'out/{i:02}_概要欄.txt','w').write(t+'\n\n'+desc(i)+'\n');print(i,len(t),t)
