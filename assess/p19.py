# 第十九部「末世論」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L119', [
    ('聖經講末世的第一句話是什麼？', ['災難要來了', '神救眾人的恩典已經顯明——恩典在先，等候榮耀顯現', '算出日子', '敵基督是誰'], 1,
     '多2:11-13。'),
    ('耶穌再來的日子，我該怎麼做？', ['推算日期', '不推算；儆醒、做工、忍耐等候', '恐懼逃避', '無所謂'], 1,
     '太24:36；徒1:7-8。'),
    ('「盼望」的錨是什麼？', ['樂觀的心情', '如同靈魂的錨，通入幔內——因為作先鋒的耶穌已經進去了', '準確的時間表', '自己的努力'], 1,
     '來6:19-20；彼前1:3-5。'),
    ('每天早晨起床，我的根據是什麼？', ['我的意志', '祂的憐憫不致斷絕，每早晨都是新的', '我的計畫', '我的恐懼'], 1,
     '哀3:22-23；帖前4:18。'),
], ('我的「末世觀」帶給我的是恐懼，還是盼望？',
    '我是否曾被「末世講座」嚇過，今天需要把它交給主？',
    '這週我要做的一件事（例如：每天讀哀3:22-23，對祂說「祢的憐憫每早晨都是新的」）：'), [
    ('What is the first word Scripture speaks about the end?', ['Disaster is coming', 'The grace of God has appeared: grace first, then await his glory', 'Calculate the date', 'Who the Antichrist is'], 1,
     'Titus 2:11-13.'),
    ('How should I live regarding the day of Christ\'s return?', ['Calculate the date', 'Do not calculate; watch, work and wait patiently', 'Flee in fear', 'Be indifferent'], 1,
     'Matt 24:36; Acts 1:7-8.'),
    ('What is the anchor of hope?', ['An optimistic mood', 'An anchor of the soul entering within the veil: the forerunner Jesus has gone in', 'An accurate timetable', 'My own effort'], 1,
     'Heb 6:19-20; 1 Pet 1:3-5.'),
    ('On what do I rise each morning?', ['My will', 'His mercies never cease; they are new every morning', 'My plan', 'My fear'], 1,
     'Lam 3:22-23; 1 Thess 4:18.'),
], ('Does my view of the end bring me fear or hope?',
    'Have I been frightened by end-times lectures, and do I need to hand that to the Lord today?',
    'The one thing I will do this week (for example: read Lam 3:22-23 daily and say "your mercies are new every morning"):'))

mk('L120', [
    ('死亡是什麼？', ['神的安排而已', '仇敵——但已被勝過', '終點', '睡了一場'], 1,
     '林前15:26；來2:14-15。'),
    ('離開身體之後呢？', ['一片黑暗', '就是與主同住——今日', '等到復活才有意識', '去煉獄'], 1,
     '腓1:21,23；路23:42-43；林後5:8。'),
    ('中間狀態是終點嗎？', ['是', '不是——終點是帶著身體與基督同在', '是，靈魂永遠無身體', '是，沒有復活'], 1,
     '林後5:4；帖前4:13-14。'),
    ('對沒信主就過世的家人，我可以怎麼說？', ['確定他們得救', '隱祕的事是屬耶和華的；我不替神判定任何一個人的結局', '確定他們沉淪', '什麼都不要說'], 1,
     '申29:29；創18:25。'),
], ('我對死亡的恐懼，有沒有帶到十字架前？',
    '我是否替某位已過世的家人下過判定？',
    '這週我要做的一件事（例如：讀腓1:21-23，對祂說「對我來說，活著就是基督，死了更好」）：'), [
    ('What is death?', ['Merely God\'s arrangement', 'An enemy: but already defeated', 'The end', 'A sleep'], 1,
     '1 Cor 15:26; Heb 2:14-15.'),
    ('What after leaving the body?', ['Darkness', 'To be at home with the Lord: today', 'No consciousness until resurrection', 'Purgatory'], 1,
     'Phil 1:21, 23; Luke 23:42-43; 2 Cor 5:8.'),
    ('Is the intermediate state the end?', ['Yes', 'No: the end is being with Christ in the body', 'Yes, souls forever without bodies', 'Yes, there is no resurrection'], 1,
     '2 Cor 5:4; 1 Thess 4:13-14.'),
    ('What may I say about family who died without faith?', ['That they are surely saved', 'The secret things belong to the Lord; I do not judge anyone\'s end for God', 'That they are surely lost', 'Say nothing'], 1,
     'Deut 29:29; Gen 18:25.'),
], ('Have I brought my fear of death to the cross?',
    'Have I passed a verdict on a deceased family member?',
    'The one thing I will do this week (for example: read Phil 1:21-23 and say "to live is Christ, to die is gain"):'))

mk('L121', [
    ('基督怎樣再來？', ['隱祕地', '祂怎樣去，還要怎樣來——親自地、可見地、帶著榮耀地', '只在心裡', '藉著教會增長'], 1,
     '徒1:9-11；太24:30-31。'),
    ('日子該如何看待？', ['要推算', '沒有人知道；我不推算，也不讓人用日子嚇我', '看異象', '看災難多寡'], 1,
     '太24:36,42-44。'),
    ('祂為什麼還沒來？', ['祂耽延了', '不是耽延，是寬容——祂不願有一人沉淪', '祂忘了', '祂不能'], 1,
     '彼後3:8-9。'),
    ('千禧年與被提的立場，是什麼？', ['得救的條件', '不是得救的條件，也不是團契的門檻；我可持守，不論斷持不同的弟兄', '要分裂教會的理由', '要隨意改變的'], 1,
     '啟20:4-6；啟22:20。'),
], ('我對「再來」的立場，有沒有成了論斷弟兄的理由？',
    '我手上有沒有一件要忠心做完的事？',
    '這週我要做的一件事（例如：讀彼後3:11-13，並在一件拖延的事上忠心行動）：'), [
    ('How will Christ return?', ['Secretly', 'As he went, so he will come: personally, visibly, in glory', 'Only in the heart', 'Through church growth'], 1,
     'Acts 1:9-11; Matt 24:30-31.'),
    ('How should I regard the day?', ['Calculate it', 'No one knows; I do not calculate nor let anyone frighten me with dates', 'Look for visions', 'Count disasters'], 1,
     'Matt 24:36, 42-44.'),
    ('Why has he not yet come?', ['He is delayed', 'Not delay but patience: he does not want anyone to perish', 'He forgot', 'He cannot'], 1,
     '2 Pet 3:8-9.'),
    ('What of millennial and rapture positions?', ['A condition of salvation', 'Not a condition of salvation nor a threshold for fellowship; I hold mine without judging those who differ', 'A reason to split churches', 'Something to change at will'], 1,
     'Rev 20:4-6; Rev 22:20.'),
], ('Has my position on his return become a reason to judge brothers?',
    'Is there a task in my hands I should faithfully finish?',
    'The one thing I will do this week (for example: read 2 Pet 3:11-13 and act faithfully on one delayed matter):'))

mk('L122', [
    ('復活是什麼？', ['靈魂不死', '帶著身體復活——神造的是活的人，祂救的也是活的人', '輪迴', '只是比喻'], 1,
     '林前15:42-44。'),
    ('「屬靈的身體」是什麼？', ['沒有身體', '被聖靈充滿、不再朽壞的身體', '靈體', '幻影'], 1,
     '林前15:44；林前15:20,23。'),
    ('基督徒也要站在基督臺前，這與「不定罪」矛盾嗎？', ['矛盾', '不矛盾——站在那裡的是已經不被定罪的人；那日是顯露與賞賜的日子', '要重新決定得救與否', '只有惡人受審'], 1,
     '約5:24；林後5:10；羅14:10,12。'),
    ('結局已定，我今天的勞苦還有意義嗎？', ['沒有', '有——我的勞苦在主裡面不是徒然的', '只有宗教事工有', '看結果'], 1,
     '林前15:58。'),
], ('我是否把「復活」想成只是靈魂的事？',
    '我今天的哪一件勞苦，需要記得「在主裡面不是徒然」？',
    '這週我要做的一件事（例如：在一件平凡的工作上，默念林前15:58，並向祂獻上）：'), [
    ('What is resurrection?', ['The immortality of the soul', 'Rising with the body: God made a living person and saves a living person', 'Reincarnation', 'Merely a metaphor'], 1,
     '1 Cor 15:42-44.'),
    ('What is a "spiritual body"?', ['No body', 'A body filled by the Spirit, no longer perishable', 'A spirit being', 'A phantom'], 1,
     '1 Cor 15:44; 1 Cor 15:20, 23.'),
    ('Believers also stand at Christ\'s judgment seat; does this contradict "no condemnation"?', ['It contradicts', 'No: those standing there are already not condemned; the day is of revealing and reward', 'It re-decides salvation', 'Only the wicked are judged'], 1,
     'John 5:24; 2 Cor 5:10; Rom 14:10, 12.'),
    ('If the end is settled, does my labour today matter?', ['No', 'Yes: my labour in the Lord is not in vain', 'Only religious ministry does', 'Depends on results'], 1,
     '1 Cor 15:58.'),
], ('Do I think of "resurrection" as only about the soul?',
    'Which of my labours today needs the reminder "not in vain in the Lord"?',
    'The one thing I will do this week (for example: in an ordinary task, silently say 1 Cor 15:58 and offer it to him):'))

mk('L123', [
    ('講地獄最多的是誰？', ['後來的教會', '耶穌——就是為我受咒詛的那一位', '舊約先知', '保羅'], 1,
     '太25:41,46；加3:13。'),
    ('神對惡人的心意是什麼？', ['喜悅他們死亡', '斷不喜悅惡人死亡，惟喜悅他轉離所行的道而活', '無所謂', '預定他們沉淪'], 1,
     '結33:11；彼後3:9。'),
    ('永火是為誰預備的？', ['為人預備', '為魔鬼和他的使者預備；國是為人預備的', '為異教徒', '為不信的人'], 1,
     '太25:34,41。'),
    ('對所愛卻沒信主就過世的人，我該怎麼做？', ['判定他們沉淪', '隱祕的事屬耶和華；我交在審判全地的主手裡——祂豈不行公義嗎？', '判定他們得救', '不再提'], 1,
     '申29:29；創18:25。'),
], ('我是否曾用地獄來嚇人，而不是帶著眼淚講？',
    '我所愛卻未信主就過世的人，我能否把他們交在公義的主手裡？',
    '這週我要做的一件事（例如：為一位尚未信主的人，每天用結33:11 禱告）：'), [
    ('Who spoke most about hell?', ['The later church', 'Jesus, the one who became a curse for me', 'The OT prophets', 'Paul'], 1,
     'Matt 25:41, 46; Gal 3:13.'),
    ('What is God\'s heart toward the wicked?', ['He delights in their death', 'He takes no pleasure in the death of the wicked but that they turn and live', 'Indifference', 'He predestines them to perish'], 1,
     'Ezek 33:11; 2 Pet 3:9.'),
    ('For whom was the eternal fire prepared?', ['For people', 'For the devil and his angels; the kingdom was prepared for people', 'For pagans', 'For unbelievers'], 1,
     'Matt 25:34, 41.'),
    ('What do I do for loved ones who died without faith?', ['Pronounce them lost', 'The secret things belong to the Lord; I entrust them to the Judge of all the earth: will he not do right?', 'Pronounce them saved', 'Never mention them'], 1,
     'Deut 29:29; Gen 18:25.'),
], ('Have I used hell to frighten people rather than speaking of it with tears?',
    'Can I entrust loved ones who died without faith to the righteous Lord?',
    'The one thing I will do this week (for example: pray daily for one unbelieving person using Ezek 33:11):'))

mk('L124', [
    ('結局是「我們上去」還是「祂下來」？', ['我們上去', '祂下來——神的帳幕在人間，祂要親自與我們同在', '我們逃離世界', '世界被燒毀'], 1,
     '啟21:1-4。'),
    ('新天新地是什麼？', ['取代舊世界', '更新——坐寶座的說「我將一切都更新了」，所以我今天的勞苦不是徒然', '全部燒掉', '完全另一個地方'], 1,
     '啟21:5；羅8:19-21；彼後3:13。'),
    ('我得勝是靠什麼？', ['我贏了', '因羔羊的血；作王的樣子是事奉祂、見祂的面', '我的努力', '我的信心大小'], 1,
     '啟12:11；啟22:3-5。'),
    ('一切榮耀歸給誰？', ['歸給我', '歸給神——子也要自己服父，叫神在萬物之上，為萬物之主', '歸給教會', '歸給信徒'], 1,
     '林前15:28；啟22:20-21。'),
], ('我對「天堂」的想像，是「坐在雲上彈琴」，還是「神與人同住」？',
    '我今天做的事，有沒有因為這結局而被賦予意義？',
    '這週我要做的一件事（例如：讀啟21:1-5，把一件正辛苦的事交給那位「將一切都更新」的主）：'), [
    ('Is the end "we go up" or "he comes down"?', ['We go up', 'He comes down: God\'s dwelling is with people; he will be with us himself', 'We flee the world', 'The world is burned up'], 1,
     'Rev 21:1-4.'),
    ('What are the new heavens and new earth?', ['A replacement of the old world', 'Renewal: the One on the throne says "I am making all things new," so my labour today is not in vain', 'Everything burned', 'Another place entirely'], 1,
     'Rev 21:5; Rom 8:19-21; 2 Pet 3:13.'),
    ('By what do I overcome?', ['I won', 'By the blood of the Lamb; reigning means serving him and seeing his face', 'My effort', 'The size of my faith'], 1,
     'Rev 12:11; Rev 22:3-5.'),
    ('To whom does all glory go?', ['To me', 'To God: the Son will submit to the Father so that God may be all in all', 'To the church', 'To believers'], 1,
     '1 Cor 15:28; Rev 22:20-21.'),
], ('Is my picture of heaven "sitting on clouds playing harps" or "God dwelling with people"?',
    'Has this ending given meaning to what I do today?',
    'The one thing I will do this week (for example: read Rev 21:1-5 and hand a draining matter to the One who makes all things new):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
