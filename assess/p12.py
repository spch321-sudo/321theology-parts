# 第十二部「救恩論」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L77', [
    ('救恩的第一個動作是什麼？（弗2:4-5）', ['我先改好', '神的那個「然而」——在我們死在過犯中的時候就叫我們活過來', '我先決志', '我先禱告'], 1,
     '祂不是在我好一點的時候救我。'),
    ('羅8:30 的五個動詞（預先定下、召、稱義、榮耀）主詞是誰？', ['我', '都是神——這條鏈子沒有斷過', '教會', '天使'], 1,
     '救恩從頭到尾是神的作為，而我真實地參與其中。'),
    ('弗2:8-10 對「行為」的位置怎麼說？', ['行為是得救的條件', '行為不是根據，是目的——我們是祂的工作，為要叫我們行善', '行為無關緊要', '行為可以補足恩典'], 1,
     '我做的好事沒有白費，只是它們從來不是我進門的方式。'),
    ('我努力得動，本課怎麼看？', ['這是我的功勞', '正是因為祂已經叫我活過來了；這不是放手的理由，是竭力的理由（腓2:12-13）', '努力是多餘的', '努力使恩典無效'], 1,
     '腓1:6 開工的那一位，負責完工。'),
], ('我是否仍覺得救恩的某一部分要靠我的表現？',
    '我是否把「神做」與「我做」放成了對立？',
    '這週我要做的一件事（例如：讀弗2:1-10，在「然而」之後寫一句我今天要感謝的事）：'), [
    ('What is the first movement of salvation (Eph 2:4-5)?', ['I improve first', 'God\'s "but": while we were dead in trespasses he made us alive', 'I decide first', 'I pray first'], 1,
     'He did not save me when I was a little better.'),
    ('Who is the subject of the five verbs in Rom 8:30 (predestined, called, justified, glorified)?', ['I', 'All God: the chain has never broken', 'The church', 'Angels'], 1,
     'Salvation is from start to finish God\'s work, and I truly take part in it.'),
    ('What does Eph 2:8-10 say about the place of works?', ['Works are a condition for salvation', 'Works are not the ground but the purpose: we are his workmanship, created for good works', 'Works do not matter', 'Works can supplement grace'], 1,
     'The good I do is not wasted; it was just never my way in.'),
    ('How does the lesson see my ability to strive?', ['It is my merit', 'It is precisely because he has made me alive; not a reason to let go but a reason to strive (Phil 2:12-13)', 'Striving is superfluous', 'Striving nullifies grace'], 1,
     'Phil 1:6: the one who began the work is responsible for completing it.'),
], ('Do I still feel some part of salvation depends on my performance?',
    'Have I set "God does" and "I do" against each other?',
    'The one thing I will do this week (for example: read Eph 2:1-10 and after "but" write one thing I thank him for today):'))

mk('L78', [
    ('「揀選」的所在地是哪裡？', ['在我的內心感覺', '在基督裡（弗1:4）——所以要確認時，看向祂，不是看向自己的內心', '在教會的名單', '在我的行為'], 1,
     '神從創立世界以前，在基督裡揀選了我們。'),
    ('揀選的功能是什麼？', ['焦慮、分類、優越', '安慰、謙卑、差遣', '排除他人', '使人懶惰'], 1,
     '約15:16 揀選了我們，並且分派我們去結果子。'),
    ('既然神揀選了，還需要傳福音嗎？', ['不需要', '需要——神揀選，而祂用的方法是福音的傳講（帖後2:13-14）；我照樣去傳，不必用壓力', '只要禱告', '只傳給被揀選的'], 1,
     '啟22:17；太11:28 邀請是向所有人發出的。'),
    ('林前1:26-29 那份「被揀選」的名單上寫的是誰？', ['有智慧、有能力的', '愚拙的、軟弱的、卑賤的、被人厭惡的——使一切有血氣的，在神面前一個也不能自誇', '祭司', '有學問的人'], 1,
     '正好是我這種人。'),
], ('我是否把「被揀選」想成「我比別人特別」？',
    '想到揀選，我心中是焦慮，還是安慰？',
    '這週我要做的一件事（例如：讀弗1:3-6，用「祂先找到我」寫一句感謝，並邀請一位朋友）：'), [
    ('Where is election located?', ['In my inner feeling', 'In Christ (Eph 1:4): so when I want assurance I look to him, not into myself', 'On the church roll', 'In my deeds'], 1,
     'He chose us in Christ before the foundation of the world.'),
    ('What is the function of election?', ['Anxiety, classification, superiority', 'Comfort, humility, sending', 'Excluding others', 'Making people lazy'], 1,
     'John 15:16: he chose us and appointed us to go and bear fruit.'),
    ('Since God has elected, is preaching the gospel still needed?', ['Not needed', 'Needed: God elects and the means he uses is the preaching of the gospel (2 Thess 2:13-14); I go and preach without pressure', 'Just pray', 'Preach only to the elect'], 1,
     'Rev 22:17; Matt 11:28: the invitation goes out to everyone.'),
    ('Who is on the "chosen" list of 1 Cor 1:26-29?', ['The wise and powerful', 'The foolish, weak, low and despised: so that no human being might boast before God', 'Priests', 'The learned'], 1,
     'Exactly people like me.'),
], ('Do I think "chosen" means "I am more special than others"?',
    'When I think of election, is my heart anxious or comforted?',
    'The one thing I will do this week (for example: read Eph 1:3-6, write one thanksgiving "he found me first," and invite a friend):'))

mk('L79', [
    ('耶穌對尼哥底母（全城最好的人）說「你必須重生」，說明什麼？', ['他不夠好', '問題從來不是「我還差多少」，是「有沒有新的生命」', '要多行善', '重生只給壞人'], 1,
     '約3:1-8，尼哥底母是法利賽人、以色列人的先生；不是改良，是重造。'),
    ('結36:26 的動詞，主詞是誰？', ['我', '神——換心的是祂，不是我', '教會', '牧者'], 1,
     '弗2:4-5；多3:5 神的憐憫，藉著重生的洗和聖靈的更新。'),
    ('約3:8「你不曉得從哪裡來」，本課怎麼說？', ['沒有重生就不會知道', '查不出那一刻是正常的；而「你聽見風的響聲」', '要找出時間', '要追憶日期'], 1,
     '重生的根據是新生命的記號，不是記得哪一天。'),
    ('約壹寫給我們的目的是什麼？', ['給我一張考卷', '為了給確據：「要叫你們知道自己有永生」（約壹5:13）', '讓人懷疑', '分別真假信徒'], 1,
     '重生的人有新的記號，而這些是為了安慰，不是為了審查。'),
], ('我以為自己還差多少才「夠好」？耶穌對最好的人說的，我聽見了嗎？',
    '我是否曾為了「找不出重生的那一天」而不安？',
    '這週我要做的一件事（例如：讀約3:1-8 與結36:25-27，寫下我新生命的一個記號）：'), [
    ('Jesus tells Nicodemus (the best man in town) "you must be born again." What does it show?', ['He was not good enough', 'The problem is never "how much am I lacking" but "do I have new life"', 'Do more good', 'Rebirth is only for bad people'], 1,
     'John 3:1-8: Nicodemus was a Pharisee and teacher of Israel; not improvement but re-creation.'),
    ('Who is the subject of the verbs in Ezek 36:26?', ['I', 'God: he gives the new heart, not I', 'The church', 'The pastor'], 1,
     'Eph 2:4-5; Titus 3:5: God\'s mercy, through the washing of rebirth and renewal by the Holy Spirit.'),
    ('What does the lesson say about John 3:8, "you do not know where it comes from"?', ['Without rebirth you will not know', 'Not being able to find the moment is normal; and "you hear its sound"', 'Find the time', 'Recall the date'], 1,
     'The ground of rebirth is the signs of new life, not remembering which day.'),
    ('What is the purpose of 1 John written for us?', ['To give me an exam', 'To give assurance: "that you may know that you have eternal life" (1 John 5:13)', 'To cause doubt', 'To separate true and false believers'], 1,
     'The reborn have new signs, and these are for comfort, not for inspection.'),
], ('How much do I think I still lack to be "good enough"? Have I heard what Jesus said to the best of men?',
    'Have I been uneasy because I cannot find the day of my rebirth?',
    'The one thing I will do this week (for example: read John 3:1-8 and Ezek 36:25-27 and write one sign of my new life):'))

mk('L80', [
    ('悔改與信心的關係是什麼？', ['兩件獨立的事', '悔改是轉離，信心是轉向——同一個轉身', '悔改在信心之後很久', '信心就是感覺'], 1,
     '可1:15；徒20:21。'),
    ('悔改是不是「哭得夠不夠」？', ['是', '不是，是有沒有轉身；而轉身會被看見（太3:8）', '是眼淚多寡', '是情緒強度'], 1,
     '林後7:10 依著神的意思憂愁生出悔改，世俗的憂愁是叫人死。'),
    ('我要先改好才能來嗎？（路15:20）', ['要', '不必——相離還遠的時候，父親就跑了', '看情況', '要先受苦'], 1,
     '路15:18,20；不是先改好才能來。'),
    ('信心的有效性在哪裡？', ['在強度', '不在強度，在對象——小信心抓住真基督，勝過大信心抓住假盼望', '在感覺', '在行為'], 1,
     '可9:24 我信！但我信不足，求主幫助；耶穌行了那個神蹟。'),
], ('我是在「感覺悔改」，還是真的轉身？我需要轉離什麼、轉向誰？',
    '我是否覺得「信心太小，神不接納」？',
    '這週我要做的一件事（例如：具體寫出「我要轉離的一件事」和「我要轉向的那一位」，並禱告可9:24）：'), [
    ('What is the relation between repentance and faith?', ['Two independent things', 'Repentance is turning from, faith is turning to: one turning', 'Repentance comes long after faith', 'Faith is a feeling'], 1,
     'Mark 1:15; Acts 20:21.'),
    ('Is repentance "crying enough"?', ['Yes', 'No, it is whether I turn; and the turning can be seen (Matt 3:8)', 'It is the amount of tears', 'It is emotional intensity'], 1,
     '2 Cor 7:10: godly grief produces repentance; worldly grief produces death.'),
    ('Must I improve first before coming? (Luke 15:20)', ['Yes', 'No: while he was still far off, the father ran', 'Depends', 'Must suffer first'], 1,
     'Luke 15:18, 20; I need not improve first.'),
    ('Where does the effectiveness of faith lie?', ['In its strength', 'Not in strength but in its object: small faith gripping the true Christ beats great faith gripping a false hope', 'In feeling', 'In works'], 1,
     'Mark 9:24, "I believe; help my unbelief"; Jesus performed the miracle.'),
], ('Am I "feeling repentance" or truly turning? What must I turn from, and to whom?',
    'Do I feel "my faith is too small for God to accept"?',
    'The one thing I will do this week (for example: write down specifically "the one thing I turn from" and "the one I turn to," and pray Mark 9:24):'))

mk('L81', [
    ('「稱義」是什麼？', ['我的狀態變好', '神的宣告，不是我的狀態', '我的感覺', '我的努力的結果'], 1,
     '羅5:1；稱義不是神說「算了」，是神說「已經付了」。'),
    ('神怎麼可以稱罪人為義而不失公義？（羅3:25-26）', ['神忽略罪', '神設立耶穌作挽回祭，使人知道祂自己為義，也稱信耶穌的人為義', '罪人自己贖罪', '神改變了標準'], 1,
     '箴17:15 定惡人為義是耶和華所憎惡的——所以必須有挽回祭。'),
    ('稱義之後我今天犯了罪呢？', ['神又生我的氣、重新裁決', '我今天的表現改變我的經歷，不改變我的地位；而我也不會因此仍在罪中（羅6:1-2：斷乎不可）', '稱義取消', '可以任意犯罪'], 1,
     '羅5:1 是已經下的判決，不是每天重新裁決。'),
    ('羅4:5 的信心對象是誰？', ['我自己的好行為', '稱罪人為義的神——不是稱好人為義，是稱罪人為義', '教會', '傳統'], 1,
     '那份名單上有我。'),
], ('我是否每天重新裁決自己「夠不夠資格」？',
    '我是否把「稱義」與「成聖」混在一起？',
    '這週我要做的一件事（例如：讀羅3:23-26 與羅5:1，把「已經下的判決」寫成一句話放在每天看得到的地方）：'), [
    ('What is "justification"?', ['My condition improving', 'God\'s declaration, not my condition', 'My feelings', 'The result of my effort'], 1,
     'Rom 5:1; justification is not God saying "never mind" but God saying "it has been paid."'),
    ('How can God declare a sinner righteous without ceasing to be just (Rom 3:25-26)?', ['God overlooks sin', 'God put Jesus forward as a propitiation, so that he is himself just and the justifier of those who believe in Jesus', 'Sinners atone for themselves', 'God changed the standard'], 1,
     'Prov 17:15: justifying the wicked is an abomination to the Lord: hence a propitiation was necessary.'),
    ('What if I sin today after being justified?', ['God is angry again and re-decides', 'My performance today changes my experience, not my standing; and I am not therefore still in sin (Rom 6:1-2: by no means)', 'Justification is cancelled', 'I may sin freely'], 1,
     'Rom 5:1 is a verdict already given, not re-judged every day.'),
    ('Who is the object of faith in Rom 4:5?', ['My own good deeds', 'The God who justifies the ungodly: not the good but the ungodly', 'The church', 'Tradition'], 1,
     'I am on that list.'),
], ('Do I re-judge daily whether I "qualify"?',
    'Do I mix "justification" and "sanctification"?',
    'The one thing I will do this week (for example: read Rom 3:23-26 and Rom 5:1 and put "the verdict already given" in one sentence where I see it daily):'))

mk('L82', [
    ('「稱義」與「收納」的差別是什麼？', ['沒有差別', '稱義使我無罪，收納使我有家', '收納是稱義的一部分', '稱義比收納大'], 1,
     '羅8:14-17；加4:4-7。'),
    ('浪子回家時，他要的與父親給的是什麼？', ['一樣的', '他要的是一個雇工的位置；父親給的是一個身分——袍子已經拿出來了', '父親拒絕他', '父親要他先還債'], 1,
     '路15:22；他不是申請升等，是身分的更換。'),
    ('奴僕的心與兒子的心有什麼不同？', ['沒有不同', '奴僕的心怕被趕走；兒子的心怕讓父親傷心——我失敗時可以回家，不必躲起來', '兒子不犯錯', '奴僕更敬虔'], 1,
     '羅8:15。'),
    ('呼叫「阿爸！父！」的是誰在叫？', ['是我擠出來的勇氣', '是祂差來的靈在我心裡叫的（加4:6）', '是教會代我叫', '是天使'], 1,
     '羅8:16 聖靈與我們的心同證我們是神的兒女。'),
], ('我雖然知道被赦免了，卻仍覺得自己是個外人嗎？',
    '我的父親形象，如何影響我叫神「父」？',
    '這週我要做的一件事（例如：每天早上用「阿爸，父」開頭禱告，只說一句）：'), [
    ('What is the difference between "justification" and "adoption"?', ['No difference', 'Justification makes me guiltless; adoption gives me a home', 'Adoption is part of justification', 'Justification is greater than adoption'], 1,
     'Rom 8:14-17; Gal 4:4-7.'),
    ('When the prodigal returns, what does he ask for and what does the father give?', ['The same thing', 'He asks for a servant\'s place; the father gives an identity: the robe is already brought out', 'The father refuses him', 'The father makes him repay first'], 1,
     'Luke 15:22; he is not applying for promotion but an exchange of identity.'),
    ('How do the spirit of a slave and the spirit of a son differ?', ['No difference', 'A slave fears being driven away; a son fears grieving the Father: when I fail I can come home, not hide', 'Sons do not err', 'Slaves are more godly'], 1,
     'Rom 8:15.'),
    ('Who is crying "Abba! Father!"?', ['A courage I squeezed out', 'The Spirit he sent into my heart (Gal 4:6)', 'The church on my behalf', 'Angels'], 1,
     'Rom 8:16: the Spirit himself bears witness with our spirit that we are children of God.'),
], ('Though I know I am forgiven, do I still feel like an outsider?',
    'How does my picture of my own father affect how I call God "Father"?',
    'The one thing I will do this week (for example: begin each morning prayer with "Abba, Father," just that one line):'))

mk('L83', [
    ('「與基督聯合」的核心是什麼？', ['我得到一些東西', '救恩不是我得到一些東西，是我被放進一位', '我模仿基督', '我與基督平等'], 1,
     '加2:20；弗1:3 在基督裡蒙福。'),
    ('「現在活著的不再是我」，我到哪裡去了？', ['我消失了', '「不再是我」指誰作主，不是指我還在不在；我如今在肉身活著，我還在相信，我還在被愛', '我被取代', '我變成神'], 1,
     '聯合需要兩個；若我消失了，那不是聯合，是取代。'),
    ('羅6:11「當看自己是死的」是什麼意思？', ['自我暗示', '記帳——與羅4:3「算為義」同一個字；是承認已經真的事，不是使事情成真', '施法', '壓抑感覺'], 1,
     '宣告不是使事情成真，是承認已經真的事。'),
    ('約15:5「離了我，你們不能做甚麼」，本課怎麼比喻？', ['我是水源', '工具是水管，不是水源', '我獨立做事', '祂在遠方'], 1,
     '離了祂，我不能做什麼。'),
], ('我是把基督當成「我得到的東西」，還是「我被放進的那一位」？',
    '我是否把「不再是我」誤解成「我要消失」？',
    '這週我要做的一件事（例如：讀羅6:3-11，用「記帳」的方式寫下三句「在基督裡，我已經……」）：'), [
    ('What is the core of "union with Christ"?', ['I obtain some things', 'Salvation is not me obtaining things but me being placed into a Person', 'I imitate Christ', 'I am equal with Christ'], 1,
     'Gal 2:20; Eph 1:3: blessed in Christ.'),
    ('"It is no longer I who live": where did I go?', ['I disappeared', '"No longer I" is about who is Lord, not whether I exist; I now live in the flesh, I still believe, I am still loved', 'I was replaced', 'I became God'], 1,
     'Union needs two; if I disappeared it would be replacement, not union.'),
    ('What does Rom 6:11, "consider yourselves dead," mean?', ['Self-suggestion', 'Accounting: the same word as "credited" in Rom 4:3; acknowledging what is already true, not making it true', 'Casting a spell', 'Suppressing feelings'], 1,
     'Declaration does not make things true; it acknowledges what is already true.'),
    ('How does the lesson picture John 15:5, "apart from me you can do nothing"?', ['I am the source', 'The instrument is the pipe, not the spring', 'I work independently', 'He is far away'], 1,
     'Apart from him, I can do nothing.'),
], ('Do I treat Christ as "something I obtain" or "the One I am placed into"?',
    'Do I misread "no longer I" as "I must disappear"?',
    'The one thing I will do this week (for example: read Rom 6:3-11 and, by "accounting," write three sentences "In Christ, I already..."):'))

mk('L84', [
    ('來10:14 的「已經聖潔，正在成聖」怎麼並存？', ['互相矛盾', '地位上已經聖潔（完成式），生命上正在成聖（進行中）——兩句在同一節', '只有一個是真的', '成聖已完成不必再努力'], 1,
     '「便叫那得以成聖的人永遠完全。」'),
    ('保羅稱哥林多教會為「聖徒」（林前1:2），是因為什麼？', ['他們表現好', '那個稱呼是地位，不是因為表現', '他們都完全', '只是客氣'], 1,
     '哥林多教會問題很多，仍被稱為聖徒。'),
    ('林後3:18 說改變從哪裡來？', ['從用力來', '從注視來——敞著臉看主的榮光，變成主的形狀；操練是把我放在能看見祂的位置上', '從規條來', '從別人的評價來'], 1,
     '帖前5:23 願神親自使你們全然成聖。'),
    ('成聖有沒有進度表？', ['有，是線性的', '不是線性的；保羅說：「這不是說我已經得著了」', '成聖完成後就不再跌倒', '看年資'], 1,
     '腓3:12；腓1:6。'),
], ('我是否因為「還是不聖潔」，而覺得自己不配叫「聖徒」？',
    '我的操練是在「用力」，還是在「注視」？',
    '這週我要做的一件事（例如：每天花五分鐘敞著臉看耶穌——讀一段福音書，只看祂的臉）：'), [
    ('How do "already holy" and "being made holy" in Heb 10:14 coexist?', ['They contradict', 'In standing already holy (completed), in life being made holy (in progress): two statements in one verse', 'Only one is true', 'Sanctification is complete so no effort is needed'], 1,
     '"He has perfected for all time those who are being sanctified."'),
    ('Why does Paul call the Corinthian church "saints" (1 Cor 1:2)?', ['They performed well', 'The title is standing, not performance', 'They were all perfect', 'Just politeness'], 1,
     'The Corinthian church had many problems yet is called saints.'),
    ('Where does 2 Cor 3:18 say change comes from?', ['From exertion', 'From beholding: with unveiled face looking at the glory of the Lord and being changed into his image; discipline places me where I can see him', 'From rules', 'From others\' opinion'], 1,
     '1 Thess 5:23: may God himself sanctify you completely.'),
    ('Does sanctification have a progress chart?', ['Yes, linear', 'It is not linear; Paul says, "Not that I have already obtained this"', 'After it is complete I never stumble', 'It depends on seniority'], 1,
     'Phil 3:12; Phil 1:6.'),
], ('Do I feel unworthy to be called a "saint" because I am still not holy?',
    'Is my discipline "exertion" or "beholding"?',
    'The one thing I will do this week (for example: spend five minutes a day beholding Jesus: read a Gospel passage looking only at his face):'))

mk('L85', [
    ('腓1:6 說誰負責完工？', ['我', '開工的那一位——必成全這工', '教會', '我的毅力'], 1,
     '「那在你們心裡動了善工的，必成全這工，直到耶穌基督的日子。」'),
    ('保守我的是什麼？', ['我的堅忍', '祂的代求——因為祂長遠活著（來7:25）；不是我抓住祂，是祂抓住我（約10:28-29）', '我的決心', '教會的看守'], 1,
     '誰也不能從我父手裡把他們奪去。'),
    ('「保守」是不是「不跌倒」？', ['是', '不是；保守是跌倒了還會被撿回來——祂知道我會跌倒幾次，然後祂還是為我死了', '跌倒就失去救恩', '要靠努力不跌倒'], 1,
     '路22:32 我已經為你祈求，免得你的信心喪失。'),
    ('警告的經文（來3:12-13）的用法是什麼？', ['審查別人是否得救', '「天天彼此相勸」，不是彼此審查', '恐嚇', '用來定罪'], 1,
     '警告是愛的工具，不是分類的工具。'),
], ('我是否曾害怕有一天自己會離開神？這個害怕是向誰說的？',
    '我是否用警告經文去審查人，而不是互相相勸？',
    '這週我要做的一件事（例如：讀約10:27-29，大聲說「誰也不能把我從祂手裡奪去」）：'), [
    ('Who is responsible for completing the work according to Phil 1:6?', ['I am', 'The One who began it, who will complete it', 'The church', 'My perseverance'], 1,
     '"He who began a good work in you will complete it until the day of Jesus Christ."'),
    ('What keeps me?', ['My perseverance', 'His intercession, because he always lives (Heb 7:25); it is not that I hold him but that he holds me (John 10:28-29)', 'My resolve', 'The church\'s watching'], 1,
     'No one is able to snatch them out of my Father\'s hand.'),
    ('Is "being kept" the same as "never falling"?', ['Yes', 'No; being kept means when I fall I am picked up again: he knows how many times I will fall, and still died for me', 'Falling loses salvation', 'I must avoid falling by effort'], 1,
     'Luke 22:32: I have prayed for you that your faith may not fail.'),
    ('What is the use of warning passages (Heb 3:12-13)?', ['To inspect whether others are saved', '"Exhort one another daily," not examine one another', 'To frighten', 'To condemn'], 1,
     'Warnings are a tool of love, not of classification.'),
], ('Have I feared that someday I will leave God? To whom do I say this fear?',
    'Do I use warning passages to inspect people rather than exhort one another?',
    'The one thing I will do this week (for example: read John 10:27-29 and say aloud "no one can snatch me from his hand"):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
