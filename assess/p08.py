# 第八部「人論」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L48', [
    ('本課說「神的形像」帶給人的是什麼？', ['外貌像神', '被賜下的地位——價值是被宣告的，不是被證明的', '靠表現得來的成績', '只有信徒才有'], 1,
     '創1:27；創9:6；那個地位在我出生以前就發出，沒有被撤回，也沒有人能從我身上拿走。'),
    ('失智、重病、嬰兒或身心障礙者，他們的價值如何？', ['價值少一點', '同樣有神的形像，地位一天都不會少', '要看他們的產出', '要看他們是否信主'], 1,
     '創9:6 與雅3:9 把形像放在每一個人身上，不論他們能做什麼。'),
    ('雅3:9 提醒我們什麼？', ['舌頭不重要', '不能用同一張嘴頌讚主、又咒詛照神形像被造的人', '只要別咒詛信徒', '咒詛是自由'], 1,
     '每一個我遇見的人，身上都有同一個印。'),
    ('林後3:18「敞著臉得以看見主的榮光」說明形像的更新靠什麼？', ['靠我努力模仿', '靠敞著臉看祂，正在被祂變成', '靠我的行為成績', '靠別人的評價'], 1,
     '我不是在努力變成基督的樣子，我是正在被祂變成（羅8:29；西3:10）。'),
], ('我是否仍用學歷、收入或表現，定義自己或別人的價值？',
    '我看不起的是哪一類人？我是否忘了他們身上也有同一個印？',
    '這週我要做的一件事（例如：對一位我輕看的人，刻意說一句尊重的話，並想「他有神的形像」）：'), [
    ('What does the lesson say the "image of God" gives a person?', ['A resemblance in appearance', 'A given standing: worth is declared, not proven', 'A record earned by performance', 'Something only believers have'], 1,
     'Gen 1:27; 9:6; that standing was issued before my birth, has not been withdrawn, and no one can take it from me.'),
    ('What about the worth of someone with dementia, serious illness, an infant, or a disability?', ['Their worth is less', 'They bear the same image of God and their standing is not diminished by a day', 'It depends on their output', 'It depends on whether they believe'], 1,
     'Gen 9:6 and James 3:9 place the image on every person, whatever they can do.'),
    ('What does James 3:9 remind us?', ['The tongue is unimportant', 'We cannot bless the Lord and curse those made in God\'s likeness with the same mouth', 'Only do not curse believers', 'Cursing is free'], 1,
     'Every person I meet bears the same mark.'),
    ('2 Cor 3:18, "beholding with unveiled face," shows that renewal of the image comes by what?', ['My effort at imitation', 'Looking at him with unveiled face, being changed by him', 'My record of deeds', 'Others\' assessment'], 1,
     'I am not trying to become like Christ; I am being made like him (Rom 8:29; Col 3:10).'),
], ('Do I still define my own or others\' worth by degrees, income or performance?',
    'Whom do I look down on? Have I forgotten they bear the same mark?',
    'The one thing I will do this week (for example: say one respectful word to someone I look down on, thinking "he bears God\'s image"):'))

mk('L49', [
    ('創2:7 說人成為什麼？', ['一個被關在身體裡的靈魂', '有靈的活人——塵土加氣息', '兩樣東西的拼合', '純粹的物質'], 1,
     '神造的不是一個裝在身體裡的靈魂，是一個活的人。'),
    ('約1:14「道成了肉身」對我如何看自己的身體有何啟示？', ['身體是次要的', '身體不可能是壞的，否則神就不會取一個身體', '身體要被捨棄', '身體只是暫時的容器'], 1,
     '我的盼望不是離開這個身體，是這個身體要被改變形狀（林前15:42-44）。'),
    ('睡覺、吃飯、看醫生，本課怎麼看？', ['不屬靈', '身子是聖靈的殿——好好睡覺是敬拜，看醫生是順服', '只有禱告才屬靈', '要減少'], 1,
     '林前6:19-20；羅12:1。'),
    ('「我會累、會餓、會老」，本課怎麼說？', ['設計瑕疵', '那不是設計瑕疵，那是設計；神知道我們不過是塵土，祂的反應是憐憫', '是罪的記號', '要靠信心消除'], 1,
     '詩103:14；神知道我們的本體。'),
], ('我不喜歡自己的身體嗎？聖經怎麼看它？',
    '我是否把休息、飲食、看醫生，看作「不屬靈」？',
    '這週我要做的一件事（例如：好好睡一晚，睡前讀林前6:19-20，說「這是敬拜」）：'), [
    ('What does Gen 2:7 say the human became?', ['A soul trapped in a body', 'A living being: dust plus breath', 'A combination of two things', 'Pure matter'], 1,
     'God did not make a soul housed in a body but a living person.'),
    ('What does "the Word became flesh" (John 1:14) show about how I see my body?', ['The body is secondary', 'The body cannot be bad, or God would not have taken one', 'The body is to be discarded', 'The body is only a temporary container'], 1,
     'My hope is not to leave this body but that it be changed in form (1 Cor 15:42-44).'),
    ('What does the lesson say about sleeping, eating and seeing a doctor?', ['Unspiritual', 'The body is the Spirit\'s temple: sleeping well is worship, seeing a doctor is obedience', 'Only prayer is spiritual', 'Reduce them'], 1,
     '1 Cor 6:19-20; Rom 12:1.'),
    ('What does the lesson say about "I get tired, hungry and old"?', ['A design flaw', 'Not a flaw but the design; God knows we are dust, and his response is compassion', 'A sign of sin', 'Faith should eliminate it'], 1,
     'Ps 103:14; God knows our frame.'),
], ('Do I dislike my body? How does Scripture see it?',
    'Do I label rest, food and seeing a doctor as "unspiritual"?',
    'The one thing I will do this week (for example: sleep well, read 1 Cor 6:19-20 at bedtime and say "this is worship"):'))

mk('L50', [
    ('本課怎麼說男與女承載神形像的程度？', ['男多一些', '同樣完整地承載，沒有一半的形像', '女少一些', '各承載一半'], 1,
     '創1:27-28。'),
    ('創2:18「幫助者」的意思是什麼？', ['次等的助手', '從來不是次等；這是神自己的稱號之一（詩121:2）', '男人的僕人', '只負責家務'], 1,
     '「幫助」不含次等。'),
    ('創3:16「你丈夫必管轄你」本課怎麼看？', ['神的命令', '墮落的後果，不是神的命令——我不把咒詛當成聖旨', '婚姻的常態', '教會的規範'], 1,
     '弗5:21,25 要求彼此順服，丈夫為教會捨己的方式愛妻子；凡是被別人拿來要求我的「無己」，都不是無己，是控制。'),
    ('「順服」被用來要求一方忍受傷害時，本課怎麼看？', ['必須順服', '一切捨己，我先對自己說；拿「無己」來要求別人是控制，不是無己', '傷害是考驗', '離開就是不順服'], 1,
     '一切要求，我先讀對我自己說的那一段。'),
], ('我是否曾把創3:16 的後果，當成神對男女關係的旨意？',
    '我是否曾用「順服」或「無己」去要求別人忍受，而不是先要求自己？',
    '這週我要做的一件事（例如：讀弗5:21-33，先把對自己說的那一段寫下來）：'), [
    ('How does the lesson describe the extent to which male and female bear God\'s image?', ['Men more', 'Equally and fully; there is no half-image', 'Women less', 'Each bears half'], 1,
     'Gen 1:27-28.'),
    ('What does "helper" in Gen 2:18 mean?', ['An inferior assistant', 'Never inferior; it is one of God\'s own titles (Ps 121:2)', 'A servant of the man', 'Only in charge of housework'], 1,
     '"Helper" carries no inferiority.'),
    ('How does the lesson read "he shall rule over you" in Gen 3:16?', ['A command of God', 'A consequence of the fall, not a command: I must not treat a curse as a decree', 'The norm for marriage', 'A church regulation'], 1,
     'Eph 5:21, 25 call for mutual submission and husbands loving wives by giving themselves up; whatever "selflessness" others demand of me is not selflessness but control.'),
    ('When "submission" is used to demand one partner put up with harm, how does the lesson see it?', ['Must submit', 'All self-denial I say first to myself; demanding "selflessness" of others is control, not selflessness', 'Harm is a test', 'Leaving is disobedience'], 1,
     'Every demand I make, I read first the passage addressed to me.'),
], ('Have I treated the consequence of Gen 3:16 as God\'s will for men and women?',
    'Have I used "submission" or "selflessness" to demand others put up with things, instead of first asking it of myself?',
    'The one thing I will do this week (for example: read Eph 5:21-33 and first write down the part addressed to me):'))

mk('L51', [
    ('本課說工作的起源是什麼？', ['犯罪之後的懲罰', '受造的託付——神給人的第一份工作在犯罪以前', '人自己發明的', '只屬於祭司'], 1,
     '創2:15 在犯罪之前；創3:17-19 咒詛的是「地」，不是工作本身。'),
    ('本課說受託治理的對象是什麼？', ['人', '這片地、這份工，不是人；在人中間，主的方式是服事', '天使', '教會'], 1,
     '太20:25-28 外邦人有君王轄管，但在你們中間不可這樣。'),
    ('創2:15「修理看守」的兩個詞，本課指出什麼？', ['與工作無關', '耕種與事奉是同一個字，看守與守誡命是同一個字——工作本來帶著事奉的性質', '只是園藝術語', '是命令不是祝福'], 1,
     '所以我今天的工作，本來就帶著事奉的性質（西3:23-24）。'),
    ('我的工作平凡、被看不起，甚至在家帶孩子，本課怎麼說？', ['不重要', '無論做甚麼，都要從心裡做，像是給主做的；堅立我手所做之工的是神（詩90:17）', '要換成教會事奉', '只有牧者的工作蒙喜悅'], 1,
     '出31:3-5 神也用靈充滿工匠；教會服事不一定比職場更蒙喜悅。'),
], ('我是否覺得自己的工作不如教會事奉屬靈？',
    '我是否在工作上過勞，忘了「該停下來的時候停下來」也是誡命？',
    '這週我要做的一件事（例如：每天工作前說西3:23，做完後也交給主）：'), [
    ('What does the lesson say is the origin of work?', ['A punishment after sin', 'A creation trust: God\'s first job for humans came before the fall', 'Humans invented it', 'It belongs only to priests'], 1,
     'Gen 2:15 is before the fall; Gen 3:17-19 curses the ground, not work itself.'),
    ('What does the lesson say is the object of the delegated rule?', ['People', 'The earth and the work, not people; among people the Lord\'s way is service', 'Angels', 'The church'], 1,
     'Matt 20:25-28: the Gentiles have rulers, but it shall not be so among you.'),
    ('What does the lesson point out about the two words "work and keep" in Gen 2:15?', ['Unrelated to work', '"Serve/till" is one word and "keep/guard commandments" is one word: work has the nature of service', 'Mere gardening terms', 'A command, not a blessing'], 1,
     'So my work today carries the nature of service (Col 3:23-24).'),
    ('My work is ordinary and looked down on, even staying home with children. What does the lesson say?', ['Unimportant', 'Whatever you do, work heartily as for the Lord; it is God who establishes the work of my hands (Ps 90:17)', 'Switch to church ministry', 'Only the pastor\'s work pleases God'], 1,
     'Exod 31:3-5: God also fills craftsmen with his Spirit; church ministry is not necessarily more pleasing than workplace labour.'),
], ('Do I feel my work is less spiritual than church ministry?',
    'Do I overwork and forget that "stopping when it is time to stop" is also a commandment?',
    'The one thing I will do this week (for example: before work say Col 3:23, and hand the finished work to the Lord):'))

mk('L52', [
    ('創2:18「那人獨居不好」是在什麼時候說的？', ['犯罪之後', '犯罪之前，世界還沒有罪', '洪水之後', '出埃及之後'], 1,
     '所以我會孤單、我需要人，不是我的毛病，是我被造的方式。'),
    ('加6:2「重擔要互相擔當」與加6:5「各人必擔當自己的擔子」如何並存？', ['互相矛盾', '重擔（過重的）互相擔，擔子（自己的責任）自己擔——要擔該擔的，不該我擔的還給它的主人', '只有第一句有效', '只有第二句有效'], 1,
     '我可以說「這是你自己的事」，同時仍願意擔別人壓不住的重擔。'),
    ('獨處與孤立的差別是什麼？', ['沒有差別', '獨處是為了回到關係中；孤立是為了躲起來', '獨處是罪', '孤立是靈修'], 1,
     '路5:16 耶穌退到曠野禱告；箴18:1 離群的求自己的心願。'),
    ('我被人傷過，不敢再靠近誰，本課怎麼說？', ['不需要任何人', '我不需要對所有人敞開，但需要一到兩個可以說真話的人', '要對所有人敞開', '孤立最安全'], 1,
     '取消需要，不是無己，是自我保護（約壹4:20）。'),
], ('我是否曾把「取消需要」當成「無己」？',
    '我有沒有一到兩個可以說真話的人？',
    '這週我要做的一件事（例如：主動聯絡一位可以說真話的人，說一件真實的事）：'), [
    ('When was "it is not good for the man to be alone" (Gen 2:18) said?', ['After the fall', 'Before the fall, when the world had no sin', 'After the flood', 'After the exodus'], 1,
     'So my loneliness and my need for people are not my defect but the way I was made.'),
    ('How do Gal 6:2, "bear one another\'s burdens," and Gal 6:5, "each will bear his own load," coexist?', ['They contradict', 'Heavy burdens are borne together, one\'s own load (responsibility) by oneself: carry what is mine and return what is not to its owner', 'Only the first is valid', 'Only the second is valid'], 1,
     'I can say "this is your own matter" while still being willing to carry what another cannot bear alone.'),
    ('What is the difference between solitude and isolation?', ['No difference', 'Solitude is for returning to relationship; isolation is for hiding', 'Solitude is sin', 'Isolation is devotion'], 1,
     'Luke 5:16: Jesus withdrew to pray; Prov 18:1: one who isolates himself seeks his own desire.'),
    ('I have been hurt and dare not come close to anyone. What does the lesson say?', ['I need no one', 'I need not open to everyone but need one or two people who can hear the truth', 'Open to everyone', 'Isolation is safest'], 1,
     'Cancelling need is not selflessness but self-protection (1 John 4:20).'),
], ('Have I treated "cancelling need" as "selflessness"?',
    'Do I have one or two people to whom I can tell the truth?',
    'The one thing I will do this week (for example: contact someone I can tell the truth to and say one real thing):'))

mk('L53', [
    ('詩8:3-4「人算什麼」，本課說這兩件事同時是真的？', ['我很大；神很小', '我很小，而那位造星宿的竟然走過來看我', '我不重要', '神不在乎人'], 1,
     '有限不是缺陷，是受造的本分；神所看重的，正是這個有限的你。'),
    ('林後4:7「寶貝放在瓦器裡」是為了什麼？', ['瓦器很貴', '要顯明這莫大的能力是出於神，不是出於我們', '瓦器不會壞', '要隱藏寶貝'], 1,
     '這是刻意的安排；所以我可以說「我做不到」，可以取捨、休息、老去。'),
    ('「人定勝天」「只要努力就能」，本課怎麼看？', ['完全正確', '與聖經的有限觀不同；承認有限不是放棄，是受造的本分（詩90:12）', '放棄就好', '只要有信心就能'], 1,
     '求神指教我們怎樣數算自己的日子，好叫我們得著智慧的心。'),
    ('「人算什麼」的最終答案是什麼？', ['一段關於我的論述', '一個人——那位成為比天使小一點的耶穌（來2:6-9）', '一套哲學', '科學的結論'], 1,
     '詩8 的人，在耶穌身上得到完全應驗。'),
], ('我是否常把自己的有限（累、老、忘記）當成缺陷，而羞愧？',
    '我是否在「承認有限」與「放棄」之間分不清？',
    '這週我要做的一件事（例如：取捨一件做不完的事，對自己說「這是受造的本分」）：'), [
    ('Ps 8:3-4, "what is man." The lesson says which two things are both true?', ['I am great; God is small', 'I am small, and the One who made the stars came to look at me', 'I do not matter', 'God does not care about people'], 1,
     'Limitation is not a defect but the creature\'s place; what God values is precisely this limited you.'),
    ('Why is the "treasure in jars of clay" (2 Cor 4:7)?', ['Clay jars are costly', 'To show that the surpassing power belongs to God and not to us', 'Clay jars never break', 'To hide the treasure'], 1,
     'It is deliberate; so I can say "I cannot," choose, rest and grow old.'),
    ('How does the lesson see "man conquers nature" and "effort can do anything"?', ['Entirely right', 'Different from Scripture\'s view of limit; admitting limit is not giving up but the creature\'s place (Ps 90:12)', 'Just give up', 'Only faith can'], 1,
     'Teach us to number our days that we may get a heart of wisdom.'),
    ('What is the final answer to "what is man"?', ['A discourse about me', 'A man: Jesus, who was made a little lower than the angels (Heb 2:6-9)', 'A philosophy', 'A scientific conclusion'], 1,
     'The man of Psalm 8 is fully fulfilled in Jesus.'),
], ('Do I often feel ashamed of my limits (tiredness, age, forgetting) as if they were defects?',
    'Can I tell "admitting limits" from "giving up"?',
    'The one thing I will do this week (for example: set aside one task I cannot finish and say to myself "this is the creature\'s place"):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
