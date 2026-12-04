# 第十八部「神國論」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L114', [
    ('神國是什麼？', ['一個地方', '神在作王——而王已經來了', '就是教會', '死後的天堂'], 1,
     '可1:14-15；詩103:19。'),
    ('「讓耶穌作王」是什麼意思？', ['我給祂王位', '我向已經作王的祂降服——不靠我讓，不等我准', '我選祂作王', '祂不是王除非我讓'], 1,
     '太28:18；詩103:19；路19:14。'),
    ('我與神國的關係是什麼？', ['我建立神國', '我進入它、承受它、見證它、等候它——直到祂來', '我擴張它', '我管理它'], 1,
     '路12:32；太6:33。'),
    ('「王已經來了」，祂的作為有什麼證據？', ['沒有證據', '祂趕鬼，神的國就臨到（太12:28）；而祂還要再來', '只在天上', '只在心裡'], 1,
     '太12:28；路17:20-21。'),
], ('我是否曾把「讓耶穌作王」想成是我給祂的王位？',
    '今天有哪一個領域，我還想自己作主？',
    '這週我要做的一件事（例如：每天早上讀可1:15，對祂說「祢是王，我降服」）：'), [
    ('What is the kingdom of God?', ['A place', 'God reigning: and the King has already come', 'The church itself', 'Heaven after death'], 1,
     'Mark 1:14-15; Ps 103:19.'),
    ('What does "let Jesus be King" mean?', ['I give him the throne', 'I submit to him who already reigns: not by my yielding or permission', 'I choose him as King', 'He is not King unless I allow'], 1,
     'Matt 28:18; Ps 103:19; Luke 19:14.'),
    ('How do I relate to the kingdom?', ['I establish it', 'I enter it, inherit it, witness to it, await it: until he comes', 'I expand it', 'I manage it'], 1,
     'Luke 12:32; Matt 6:33.'),
    ('What evidence is there that the King has come?', ['None', 'He casts out demons and the kingdom has come (Matt 12:28); and he will come again', 'Only in heaven', 'Only in the heart'], 1,
     'Matt 12:28; Luke 17:20-21.'),
], ('Have I thought of "letting Jesus be King" as giving him a throne?',
    'In which area do I still want to rule myself today?',
    'The one thing I will do this week (for example: read Mark 1:15 each morning and say "you are King, I submit"):'))

mk('L115', [
    ('「已然與未然」說的是什麼？', ['神國已經完成', '王已經來了，而祂還要來——一切「完成」的話都要加上「直到祂來」', '神國還沒來', '神國只在未來'], 1,
     '路11:20；來2:8-9。'),
    ('麥子與稗子為什麼一起長？', ['神無能', '直到收割——神國是種子、是麵酵、是有稗子的田：小，但真的；慢，但必成', '神不在乎', '稗子也是麥子'], 1,
     '太13:30-33。'),
    ('我可以哀傷、可以累嗎？', ['不可以，要宣告得勝', '可以——歎息的人，正是有聖靈初結果子的人', '代表信心不夠', '要隱藏'], 1,
     '羅8:22-25。'),
    ('我與神國的關係，哪一組動詞對？', ['建立、擴張', '進入、承受、見證、等候——建立的主詞是神', '管理、發展', '宣告、完成'], 1,
     '林前15:24-26；啟11:15。'),
], ('我是否曾用「宣告得勝」否認自己的軟弱或痛苦？',
    '我現在的哪一件事，需要加上「直到祂來」？',
    '這週我要做的一件事（例如：向神說出一個我歎息的事，並誠實說「祢已作王，我仍在等候」）：'), [
    ('What does "already and not yet" say?', ['The kingdom is complete', 'The King has come and will come again: every "completed" word needs "until he comes"', 'The kingdom has not come', 'The kingdom is only future'], 1,
     'Luke 11:20; Heb 2:8-9.'),
    ('Why do wheat and weeds grow together?', ['God is powerless', 'Until harvest: the kingdom is seed, leaven, a field with weeds: small but real; slow but certain', 'God does not care', 'Weeds are also wheat'], 1,
     'Matt 13:30-33.'),
    ('May I grieve or be weary?', ['No, I must declare victory', 'Yes: those who groan are those who have the firstfruits of the Spirit', 'It means weak faith', 'Hide it'], 1,
     'Rom 8:22-25.'),
    ('Which verbs correctly describe my relation to the kingdom?', ['Establish, expand', 'Enter, inherit, witness, await: the subject of establishing is God', 'Manage, develop', 'Declare, complete'], 1,
     '1 Cor 15:24-26; Rev 11:15.'),
], ('Have I used "declaring victory" to deny my weakness or pain?',
    'Which matter of mine now needs "until he comes" added?',
    'The one thing I will do this week (for example: tell God of one thing I groan over and honestly say "you reign, and I still wait"):'))

mk('L116', [
    ('教會與神國是什麼關係？', ['同一件事', '教會是被遷進神國的群體、神國的記號與器皿——不是神國本身', '教會取代神國', '神國比教會小'], 1,
     '西1:13；弗3:10。'),
    ('「鑰匙不是國」是什麼意思？', ['教會有國', '教會拿的是鑰匙，國是祂的', '鑰匙是教會的產業', '鑰匙是牧師的'], 1,
     '太16:18-19。'),
    ('網裡有好有壞，說明什麼？', ['教會必須完美', '人數不是神國的指標；叫人生長的是神', '壞的要立刻拔掉', '好壞都不重要'], 1,
     '太13:47-50；可4:26-27；徒2:47。'),
    ('神國的意義是什麼？', ['版圖擴張', '王權的承認——「我的國不屬這世界」', '教會增長', '文化勝利'], 1,
     '約18:36；啟1:6。'),
], ('我是否把「教會增長」當成「神國擴張」？',
    '我是否用「拓展版圖」的語言，無意中取代了「王權」？',
    '這週我要做的一件事（例如：為教會代禱時，改用「求王作主」的語言，而不是「求我們增長」）：'), [
    ('How do the church and kingdom relate?', ['The same thing', 'The church is the people transferred into the kingdom, its sign and vessel: not the kingdom itself', 'The church replaces the kingdom', 'The kingdom is smaller than the church'], 1,
     'Col 1:13; Eph 3:10.'),
    ('What does "the keys are not the kingdom" mean?', ['The church owns the kingdom', 'The church holds the keys; the kingdom is his', 'Keys are the church\'s property', 'Keys belong to the pastor'], 1,
     'Matt 16:18-19.'),
    ('What does the net with good and bad fish show?', ['The church must be perfect', 'Numbers are not the measure of the kingdom; God makes it grow', 'Bad ones must be pulled out now', 'Good and bad don\'t matter'], 1,
     'Matt 13:47-50; Mark 4:26-27; Acts 2:47.'),
    ('What is the nature of the kingdom?', ['Territorial expansion', 'Recognition of his reign: "my kingdom is not of this world"', 'Church growth', 'Cultural victory'], 1,
     'John 18:36; Rev 1:6.'),
], ('Do I treat "church growth" as "kingdom expansion"?',
    'Has "expanding territory" language unwittingly replaced "his reign"?',
    'The one thing I will do this week (for example: when praying for the church, use "King, reign" rather than "make us grow"):'))

mk('L117', [
    ('在神國裡誰最大？', ['最有權柄的', '自己謙卑像小孩子的', '最多恩賜的', '最有智慧的'], 1,
     '太18:1-4。'),
    ('謙卑是什麼？', ['別人可以對我下的命令', '我自己在神面前做的動作；不是自貶', '貶低自己', '故意坐末位'], 1,
     '腓2:5-8；彼前5:5-6。'),
    ('耶穌洗腳的前提是什麼？', ['祂自卑', '祂知道萬有在祂手裡，然後才拿起手巾洗腳', '祂沒有選擇', '要證明謙卑'], 1,
     '約13:3-5；可10:42-45。'),
    ('恩典是怎麼來的？', ['謙卑換來', '祂賜的——「但他賜更多的恩典」；神阻擋驕傲的人', '行為換來', '地位換來'], 1,
     '雅4:6。'),
], ('我的謙卑，是在神面前做的，還是被別人用來要求我的？',
    '我是否曾以謙卑為名，自貶或故意坐末位？',
    '這週我要做的一件事（例如：在一件事上主動服事一位沒人注意的人，不求人知道）：'), [
    ('Who is greatest in the kingdom?', ['The most powerful', 'Whoever humbles himself like a child', 'The most gifted', 'The wisest'], 1,
     'Matt 18:1-4.'),
    ('What is humility?', ['A command others may give me', 'A movement I make before God myself; not self-disparagement', 'Belittling myself', 'Deliberately taking the last seat'], 1,
     'Phil 2:5-8; 1 Pet 5:5-6.'),
    ('What was the premise of Jesus washing feet?', ['He debased himself', 'He knew all things were in his hands, then took the towel', 'He had no choice', 'To prove humility'], 1,
     'John 13:3-5; Mark 10:42-45.'),
    ('How does grace come?', ['Earned by humility', 'He gives it: "but he gives more grace"; God opposes the proud', 'Earned by works', 'By position'], 1,
     'Jas 4:6.'),
], ('Is my humility made before God, or demanded of me by others?',
    'Have I, in the name of humility, belittled myself or taken the last seat on purpose?',
    'The one thing I will do this week (for example: serve someone unnoticed in one matter, without wanting it known):'))

mk('L118', [
    ('「願你的國降臨」是什麼？', ['我的報告', '我的祈求——我求，因為那國是祂的', '我的計畫', '我的宣告'], 1,
     '太6:9-10,13。'),
    ('大衛要為神建殿，神說了什麼？', ['好，你去建', '你豈可建造殿宇給我？——我必為你建立家室', '你不夠資格', '現在不是時候'], 1,
     '撒下7:5,11,16。'),
    ('建立的主詞是誰？', ['我', '神；我是同工、是活石，不是建造者', '教會', '牧師'], 1,
     '詩127:1；林前3:6-7,9。'),
    ('如果我這一生沒建起任何看得見的東西，我在神國裡算什麼？', ['白費', '我做，而我不扛——國度、權柄、榮耀全是祂的', '失敗', '次等'], 1,
     '林前3:9,11；太6:13。'),
], ('我是否把「建立屬神的體系」當成「我在建立」？',
    '我現在在扛什麼本來是神要扛的事？',
    '這週我要做的一件事（例如：每天念太6:9-13，並特別在「願你的國降臨」一句停下來，求祂作王）：'), [
    ('What is "your kingdom come"?', ['My report', 'My petition: I ask because the kingdom is his', 'My plan', 'My declaration'], 1,
     'Matt 6:9-10, 13.'),
    ('What did God say when David wanted to build him a house?', ['Go and build', 'Would you build me a house? I will build you a house', 'You are unqualified', 'Not now'], 1,
     '2 Sam 7:5, 11, 16.'),
    ('Who is the subject of building?', ['I am', 'God; I am a co-worker, a living stone, not the builder', 'The church', 'The pastor'], 1,
     'Ps 127:1; 1 Cor 3:6-7, 9.'),
    ('If I build nothing visible in my life, what am I in the kingdom?', ['A waste', 'I work but do not carry it: kingdom, power and glory are all his', 'A failure', 'Second-rate'], 1,
     '1 Cor 3:9, 11; Matt 6:13.'),
], ('Do I treat "building God\'s system" as "I am building"?',
    'What am I carrying that God meant to carry?',
    'The one thing I will do this week (for example: pray Matt 6:9-13 daily, pausing at "your kingdom come" to ask him to reign):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
