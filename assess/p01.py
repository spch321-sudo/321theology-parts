# 第一部「神學導論」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))


mk('L01', [
    ('本課怎麼說「神學」是誰的事？', ['神學院教授與牧者的專利', '每一位蒙神啟示、想認識神的人都蒙召去做', '只有讀過原文的人才能做', '只適合在教會裡的人'], 1,
     '認識神不是少數人的專利，是蒙召一生要做的事（約17:3）；上班族、主婦、學生都在其中。'),
    ('約17:3 的「認識」（現在式）在本課怎麼理解？', ['一次考試就能通過的資料', '持續展開的、在關係中的親密經歷', '背熟神的屬性', '只是一種感覺'], 1,
     '希伯來文 yada’ 是關係中的認識，約17:3 的動詞是現在式——永生是一段永遠展開的認識，不是資料累積。'),
    ('林前8:1 說「知識叫人自高自大」，本課給的解藥是什麼？', ['少讀書', '讓知識帶我去敬拜，並生出愛心', '只讀不講', '把神學留給專家'], 1,
     '神學從敬拜開始，也在敬拜結束；若所知道的沒有帶我去敬拜，就還沒有真的知道（林前8:1-3）。'),
    ('下列哪一項是本課「基督教神學」的三個關鍵之一？', ['準則是感覺與傳統', '起點是神說話了', '終點是辯論得勝', '起點是人的猜測'], 1,
     '起點是神說話了（不是人猜測），準則是聖經，終點是敬拜與像基督。'),
], ('本週，我看見自己讀經時是在「支持自己的想法」，還是「讓神改變我的想法」？',
    '我的哪一型聲音（驕傲、恐懼、羞恥、受傷）最常攔阻我認識神？',
    '這週我要做的一件事（例如：每天讀經後寫一句「今天我認識了神的什麼」）：'), [
    ('According to this lesson, whose business is theology?', ['Seminary professors and pastors only', 'Everyone whom God has enlightened and who wants to know him is called to it', 'Only people who read the original languages', 'Only people inside the church'], 1,
     'Knowing God is not a privilege of the few but a lifelong calling (John 17:3); office workers, homemakers and students are all included.'),
    ('How does the lesson understand "know" in John 17:3 (present tense)?', ['A body of facts to pass an exam on', 'A continually unfolding, relational, intimate experience', 'Memorising the attributes of God', 'Merely a feeling'], 1,
     'Hebrew yada’ is relational knowing, and the verb in John 17:3 is present tense: eternal life is a knowing that unfolds forever, not an accumulation of data.'),
    ('1 Cor 8:1 says "knowledge puffs up." What is the lesson\'s remedy?', ['Read less', 'Let knowledge lead me to worship and produce love', 'Read but never share', 'Leave theology to experts'], 1,
     'Theology begins in worship and ends in worship; if what I know does not lead me to worship, I do not yet truly know (1 Cor 8:1-3).'),
    ('Which is one of the lesson\'s three keys to Christian theology?', ['The standard is feelings and tradition', 'The starting point is that God has spoken', 'The goal is winning debates', 'The starting point is human guesswork'], 1,
     'The starting point is that God has spoken (not human speculation), the standard is Scripture, and the goal is worship and likeness to Christ.'),
], ('This week, do I see myself reading to support my own ideas, or letting God change my ideas?',
    'Which of the four voices (pride, fear, shame, hurt) most often keeps me from knowing God?',
    'The one thing I will do this week (for example: write one line after each reading, "Today I came to know this of God"):'))

mk('L02', [
    ('本課說，為什麼「讀聖經就好」其實也需要系統？', ['因為聖經不夠完整', '因為你不可能沒有系統，問題只是你的系統是聖經給的還是別人給的', '因為系統比聖經更權威', '因為系統能代替讀經'], 1,
     '聖經不是按主題編排的；每個人讀經都有自己的整理。系統神學是把整本聖經對某主題所說的話收齊、對齊、擺正（徒20:27）。'),
    ('太4:6-7 魔鬼引用詩91，耶穌怎麼回應？', ['不再引用聖經', '「經上又記著說」，用整本聖經來解經', '直接駁斥魔鬼的原文', '沉默不答'], 1,
     '魔鬼引的一字不差，但用錯了；斷章取義的解藥是整本聖經（太4:7）。'),
    ('提後1:13「規模」（G5296）給我們什麼提醒？', ['有規模就足夠', '規模必須配上信心和愛心；沒有愛的正確不是保羅交託的規模', '規模只屬於牧者', '規模就是教會傳統'], 1,
     'ὑποτύπωσις 是草圖、範本；保羅同一句話要求配上「信心和愛心」。'),
    ('下列哪一個是本課五步驟的正確開頭？', ['先找支持自己的經文', '收齊經文，不挑順眼的', '先看註釋的結論', '先定結論再查經'], 1,
     '五步驟：收齊經文→按上下文解對→注意救贖歷史階段→整合並誠實面對張力→用今天的話應用。'),
], ('我平常讀經，是不是只挑自己喜歡的經文？我看見哪一個主題我只讀了一半？',
    '我是否曾被「一節經文」壓過，或用一節經文去壓別人？',
    '這週我要做的一件事（例如：挑一個主題走一遍五步驟，找五處經文，並養成說「又記著說」的習慣）：'), [
    ('Why does even "just reading the Bible" need a system, according to this lesson?', ['Because Scripture is incomplete', 'Because no one reads without one; the question is whether your system comes from Scripture or from others', 'Because the system outranks Scripture', 'Because a system can replace Bible reading'], 1,
     'Scripture is not arranged by topic, and everyone organises what they read. Systematic theology gathers, aligns and sets right all that the whole Bible says on a subject (Acts 20:27).'),
    ('In Matt 4:6-7 Satan quotes Psalm 91. How does Jesus respond?', ['Stops quoting Scripture', '"Again it is written," interpreting Scripture by the whole Bible', 'Refutes the Hebrew text', 'Stays silent'], 1,
     'Satan quoted word for word but used it wrongly; the cure for proof-texting is the whole Bible (Matt 4:7).'),
    ('What reminder does "pattern" (G5296) in 2 Tim 1:13 give us?', ['Having the pattern is enough', 'The pattern must go with faith and love; accuracy without love is not what Paul entrusted', 'Patterns belong to pastors only', 'The pattern is church tradition'], 1,
     'ὑποτύπωσις means an outline or model; in the same sentence Paul requires it be held "in faith and love."'),
    ('Which is the correct first step of the lesson\'s five-step method?', ['Find verses that support my view', 'Gather all the texts, not only the ones I like', 'Check the commentary\'s conclusion first', 'Fix the conclusion, then search'], 1,
     'Five steps: gather the texts, interpret in context, note the stage of redemptive history, integrate and face the tensions honestly, apply in today\'s words.'),
], ('When I read, do I only choose the verses I like? On which topic have I read only half?',
    'Have I ever been pressed by a single verse, or pressed someone else with one?',
    'The one thing I will do this week (for example: take one topic through the five steps, find five passages, and practise saying "Again it is written"):'))

mk('L03', [
    ('本課說「啟示」的核心是什麼？', ['人努力爬上去找到神', '神主動掀開遮蓋，把自己顯明——是恩典，不是成就', '人的宗教經驗累積', '只有先知才有的特權'], 1,
     '啟示（ἀποκάλυψις）是把遮蓋掀開，像掀起新娘的頭紗；是神走下來說話（來1:1-2；創3:9）。'),
    ('啟示、默示、光照三者，今天天天發生的是哪一個？', ['啟示', '默示', '光照', '三者都在發生'], 2,
     '啟示與默示在正典意義上已完成；今天神主要是用「光照」說話——內容早在聖經裡，聖靈讓你看懂了（詩119:18）。'),
    ('我心裡有個「感動」，本課怎麼說？', ['那就是神的話，不必察驗', '感動不可與聖經衝突、不具正典權威，要凡事察驗', '感動都不可信', '只要別人沒有意見就可以'], 1,
     '三條線：感動不可與聖經衝突；感動不具正典權威；「神告訴我」不能終結討論（帖前5:21；林前14:29）。'),
    ('太16:17 彼得得啟示，六節後（16:23）被稱「撒但」，說明什麼？', ['彼得本來就不可信', '領受過啟示不等於之後每句話都是啟示', '啟示是會收回的', '耶穌脾氣不好'], 1,
     '這提醒我們不要用「神告訴我」替自己的話背書。'),
], ('我是否常說「神告訴我」？我看見這句話在我口中有時是在邀請討論，還是在結束討論？',
    '有哪些神已經說清楚、我卻還沒做的事？',
    '這週我要做的一件事（例如：寫下五件神已清楚說過、我還沒做的事，先做其中一件）：'), [
    ('What is the heart of "revelation" in this lesson?', ['Humans climbing up to find God', 'God actively lifting the covering and disclosing himself: grace, not achievement', 'An accumulation of religious experience', 'A privilege of prophets only'], 1,
     'Revelation (ἀποκάλυψις) means lifting the cover, like lifting a bride\'s veil; God came down and spoke (Heb 1:1-2; Gen 3:9).'),
    ('Of revelation, inspiration and illumination, which happens every day today?', ['Revelation', 'Inspiration', 'Illumination', 'All three'], 2,
     'Revelation and inspiration are complete in the canonical sense; today God speaks mainly by illumination: the content is already in Scripture and the Spirit makes it clear (Ps 119:18).'),
    ('I have an inner "leading." What does the lesson say?', ['It is God\'s word and needs no testing', 'It must not contradict Scripture, has no canonical authority, and must be tested', 'Inner leadings are never trustworthy', 'It is fine as long as nobody objects'], 1,
     'Three lines: no conflict with Scripture; no canonical authority; "God told me" cannot end the discussion (1 Thess 5:21; 1 Cor 14:29).'),
    ('Peter receives revelation in Matt 16:17 and is called "Satan" six verses later (16:23). What does this show?', ['Peter was never trustworthy', 'Having received revelation does not make everything said afterward revelation', 'Revelation can be taken back', 'Jesus was short-tempered'], 1,
     'It warns us not to endorse our own words with "God told me."'),
], ('Do I often say "God told me"? In my mouth, does it invite discussion or end it?',
    'What has God already said clearly that I have not yet done?',
    'The one thing I will do this week (for example: list five things God has clearly said that I have not done, and do one of them):'))

mk('L04', [
    ('「普遍啟示」是對誰作的自我顯明？', ['只對教會', '對所有人，藉受造界、歷史護理、良心與永恆感', '只對以色列人', '只對信主的人'], 1,
     '四個管道：受造界（詩19）、歷史護理（徒14:17）、良心（羅2:15）、永恆感（傳3:11）。'),
    ('普遍啟示「足以」使人怎樣、「不足以」使人怎樣？', ['足以得救；不足以敬拜', '足以使人無可推諉；不足以使人得救', '足以認識耶穌；不足以認識父', '足以免審判；不足以進天國'], 1,
     '它告訴人「有一位神」，卻不告訴人祂的名字、三一、十架與赦免的路（羅1:20；羅10:14）。'),
    ('羅1:19「顯明」（φανερόω）的主詞是誰？', ['人的哲學', '神——是神主動把自己擺在人眼前', '大自然本身', '傳道人'], 1,
     '不是人發現了神，是神主動顯明；神沒有躲，是人不看（羅1:21）。'),
    ('保羅在雅典（徒17:23）對敬拜未知之神的人怎麼開口？', ['你們拜錯了', '你們所不認識而敬拜的，我現在告訴你們', '你們都要被審判', '你們要先拆毀偶像'], 1,
     '可借來對未信家人說：「你敬天敬了一輩子，這件事你是對的；我只是後來知道了祂的名字。」'),
], ('我看見神在哪些日常的事上（日出、良心、渴望）向未信的家人簽了名？',
    '我對未信家人的態度，是驕傲、恐懼、羞恥，還是受傷？',
    '這週我要做的一件事（例如：寫下家人三個真實的美德，見面時說出其中一個）：'), [
    ('To whom does "general revelation" disclose God?', ['The church only', 'All people, through creation, providence, conscience and the sense of eternity', 'Israel only', 'Believers only'], 1,
     'Four channels: creation (Ps 19), providence (Acts 14:17), conscience (Rom 2:15), eternity in the heart (Eccl 3:11).'),
    ('General revelation is enough to do what, and not enough to do what?', ['Enough to save; not enough to worship', 'Enough to leave people without excuse; not enough to save', 'Enough to know Jesus; not enough to know the Father', 'Enough to escape judgment; not enough to enter heaven'], 1,
     'It tells people there is a God, but not his name, the Trinity, the cross or the way of forgiveness (Rom 1:20; Rom 10:14).'),
    ('Who is the subject of "revealed" (φανερόω) in Rom 1:19?', ['Human philosophy', 'God: he himself set himself before human eyes', 'Nature itself', 'The preacher'], 1,
     'People did not discover God; God made himself plain. He did not hide; people would not look (Rom 1:21).'),
    ('How does Paul begin in Athens (Acts 17:23) with people who worship an unknown god?', ['You worship wrongly', 'What you worship as unknown, I now proclaim to you', 'You will all be judged', 'First tear down your idols'], 1,
     'This can be borrowed for unbelieving family: "You have revered Heaven all your life, and you were right; I only learned his name later."'),
], ('Where do I see God having signed his name for my unbelieving family (a sunrise, conscience, longing)?',
    'Is my attitude toward unbelieving family pride, fear, shame, or hurt?',
    'The one thing I will do this week (for example: write three real virtues of a family member and say one of them to them):'))

mk('L05', [
    ('本課說，神「最後要說的那句話」是什麼？', ['一本更大的書', '一個人——耶穌；看祂的臉就是看見神的樣子', '一個新的律法', '一種神祕經歷'], 1,
     '來1:1-2 從前藉先知，末世藉著兒子；約14:9「人看見了我，就是看見了父」。'),
    ('本課說基督在啟示中有哪三重地位？', ['頂點、內容、檢驗標準', '起點、過程、結果', '先知、祭司、君王', '創造、護理、救贖'], 0,
     '基督是啟示的頂點（來1:1-2）、內容（路24:27；約5:39）、檢驗標準（太17:5「你們要聽他」）。'),
    ('約5:39-40 對「很會查考聖經」的人是什麼警告？', ['查考越多越好', '查考聖經是為了到祂那裡得生命，不肯到祂這裡來，查考就失去目的', '聖經不必查考', '只要查考舊約'], 1,
     '「你們查考聖經……然而，你們不肯到我這裡來得生命。」'),
    ('耶穌與一般宗教導師最大的不同在哪裡？', ['祂更有學問', '導師說「照我說的做」，耶穌說「到我這裡來」', '祂教導更多規條', '祂不談道德'], 1,
     '約14:6「我就是道路」；太11:28「到我這裡來」。恩典是由外向內來的。'),
], ('我心中的耶穌，是聖經裡的耶穌，還是我喜歡的那一位？我在哪個地方一直在「編輯」祂？',
    '我是否查考聖經很多，卻離祂更遠？',
    '這週我要做的一件事（例如：讀完馬可福音，不做筆記，只認識這個人）：'), [
    ('What does the lesson say is God\'s "last word"?', ['A bigger book', 'A person, Jesus; to see his face is to see what God is like', 'A new law', 'A mystical experience'], 1,
     'Heb 1:1-2: formerly by the prophets, in these last days by the Son; John 14:9: "He who has seen me has seen the Father."'),
    ('What three roles does Christ have in revelation, according to the lesson?', ['Summit, content and test', 'Start, process and result', 'Prophet, priest and king', 'Creation, providence and redemption'], 0,
     'Christ is the summit (Heb 1:1-2), the content (Luke 24:27; John 5:39), and the test of revelation (Matt 17:5, "Listen to him").'),
    ('What warning does John 5:39-40 give to those who search the Scriptures diligently?', ['The more searching the better', 'Scripture is searched to come to him for life; refusing to come empties the searching of its purpose', 'Scripture need not be searched', 'Search only the Old Testament'], 1,
     '"You search the Scriptures... yet you refuse to come to me that you may have life."'),
    ('What is the biggest difference between Jesus and other religious teachers?', ['He was more learned', 'Teachers say "do as I say"; Jesus says "come to me"', 'He taught more rules', 'He did not speak about morality'], 1,
     'John 14:6 "I am the way"; Matt 11:28 "Come to me." Grace comes from outside in.'),
], ('Is the Jesus in my mind the Jesus of Scripture, or the one I prefer? Where do I keep "editing" him?',
    'Do I study Scripture a great deal and yet grow further from him?',
    'The one thing I will do this week (for example: read all of Mark without notes, just to know this person):'))

mk('L06', [
    ('本課怎麼說聖經、傳統、理性、經驗的關係？', ['四者平等，投票決定', '都是神給的僕人，唯獨聖經有最終否決權', '經驗最重要', '傳統高於聖經'], 1,
     '傳統是集體智慧，理性幫助理解，經驗印證與應用，但唯獨聖經是規範一切的規範（賽8:20）。'),
    ('「唯獨聖經」（Sola）與「唯我聖經」（Solo）的差別是什麼？', ['沒有差別', '前者承認聖經是唯一無誤且最終的權威，並接受教師與群體的檢驗；後者每個人是自己的教皇', '前者不讀註釋', '後者更尊重傳統'], 1,
     '「唯我聖經」是「我只聽聖經，不聽人」；箴12:15 與弗4:11 提醒神賜下教師。'),
    ('意見衝突時，本課五步驟的第一步是什麼？', ['先指出對方錯誤', '先懷疑自己的解釋（查上下文、另一譯本、註釋）', '訴諸傳統', '訴諸感覺'], 1,
     '第三步「帶著問題，不帶結論」去請教；第五步按層級處理：A聖經明確堅持、B神學結論並存、C應用不必爭。'),
    ('徒17:11 稱讚庇哩亞人做了哪兩件事？', ['辯論與驅逐', '甘心領受、天天考查', '背誦與傳講', '禁食與禱告'], 1,
     '考查是神稱讚的，而且不需要學歷。'),
], ('我對信仰的認識主要來自哪裡？我上次因為經文而改變立場是什麼時候？',
    '我是否常把B層或C層的事，當成A層的事在爭？',
    '這週我要做的一件事（例如：挑一句常聽到的屬靈說法，自己查它的出處與上下文）：'), [
    ('How does the lesson describe the relationship among Scripture, tradition, reason and experience?', ['All equal, decided by vote', 'All are servants God gave; only Scripture holds the final veto', 'Experience is most important', 'Tradition outranks Scripture'], 1,
     'Tradition is collective wisdom, reason helps understanding, experience confirms and applies, but Scripture alone is the norm that norms all (Isa 8:20).'),
    ('What is the difference between Sola and Solo Scriptura?', ['No difference', 'The first holds Scripture is the only inerrant and final authority and welcomes testing by teachers and community; the second makes everyone his own pope', 'The first avoids commentaries', 'The second respects tradition more'], 1,
     '"Solo" says "I listen to Scripture alone, not to people"; Prov 12:15 and Eph 4:11 remind us God gave teachers.'),
    ('In a disagreement, what is the first of the lesson\'s five steps?', ['Point out the other\'s error', 'Doubt my own interpretation first (context, another translation, commentary)', 'Appeal to tradition', 'Appeal to feeling'], 1,
     'Step three: bring a question, not a conclusion; step five: handle by level: A clear Scripture hold, B theological conclusion coexist, C application need not be fought over.'),
    ('Which two things does Acts 17:11 commend in the Bereans?', ['Debating and expelling', 'Receiving readily and examining daily', 'Memorising and preaching', 'Fasting and praying'], 1,
     'Examining is commended by God and requires no degree.'),
], ('Where does my knowledge of the faith mainly come from? When did I last change my position because of Scripture?',
    'Do I often fight over B-level or C-level matters as though they were A-level?',
    'The one thing I will do this week (for example: pick a common spiritual saying and look up its source and context):'))

mk('L07', [
    ('本課怎麼說「懷疑」？', ['懷疑就是罪，必須壓下去', '懷疑的相反不是確定，是把懷疑帶到神面前', '懷疑代表沒得救', '有懷疑就不能服事'], 1,
     '可9:24「我信！但我信不足，求主幫助」——同一句話裡有信也有不信，耶穌接受了他。'),
    ('信心的三要素依序是什麼？', ['知識、同意、信靠', '感動、決心、行動', '聽、讀、背', '禱告、禁食、奉獻'], 0,
     '比喻：知道有椅子、認為它承受得住、坐下去。鬼魔有前兩項，沒有第三項（雅2:19）。'),
    ('下列哪一種懷疑不是罪、需要答案與時間？', ['抗拒性懷疑', '尋求性懷疑（想信但卡住）', '拒絕悔改的懷疑', '三種都是罪'], 1,
     '尋求性（如可9:24 的父親）與痛苦性（如詩88）不是罪；抗拒性（約3:19-20）需要悔改。教會最大的失誤，是把前兩種當成第三種。'),
    ('提後2:13 帶給有疑惑的人什麼安慰？', ['只要信心夠強就得救', '我們縱然失信，他仍是可信的——救恩掛在祂的信實上', '懷疑會使神離開', '信心要先達標'], 1,
     '信心的有效性不在強度，在對象的可靠。'),
], ('我心裡有哪一個不敢說出口的問題？它是尋求性、痛苦性，還是抗拒性的？',
    '我是否曾假裝沒有懷疑，或曾用「被撒但攻擊」堵住別人的提問？',
    '這週我要做的一件事（例如：把三個問題寫在紙上，每天禱告「我信；求祢幫助我的不信」）：'), [
    ('What does the lesson say about doubt?', ['Doubt is sin and must be suppressed', 'The opposite of doubt is not certainty but bringing doubt to God', 'Doubt means I am not saved', 'Doubters cannot serve'], 1,
     'Mark 9:24, "I believe; help my unbelief": belief and unbelief in one sentence, and Jesus accepted him.'),
    ('What are the three elements of faith, in order?', ['Knowledge, assent, trust', 'Feeling, resolve, action', 'Hearing, reading, memorising', 'Prayer, fasting, giving'], 0,
     'Picture a chair: knowing it exists, judging it will hold, sitting down. Demons have the first two but not the third (James 2:19).'),
    ('Which kind of doubt is not sin and needs answers and time?', ['Resistant doubt', 'Seeking doubt (wanting to believe but stuck)', 'Doubt that refuses repentance', 'All three are sin'], 1,
     'Seeking doubt (the father in Mark 9:24) and painful doubt (Psalm 88) are not sin; resistant doubt (John 3:19-20) needs repentance. The church\'s biggest mistake is treating the first two as the third.'),
    ('What comfort does 2 Tim 2:13 give those who doubt?', ['Salvation holds if faith is strong enough', 'If we are faithless he remains faithful: salvation hangs on his faithfulness', 'Doubt makes God leave', 'Faith must first reach a standard'], 1,
     'The validity of faith lies not in its strength but in the reliability of its object.'),
], ('Which question am I afraid to say aloud? Is it seeking, painful, or resistant?',
    'Have I pretended not to doubt, or silenced someone\'s question by calling it "spiritual attack"?',
    'The one thing I will do this week (for example: write my three questions on paper and pray daily, "I believe; help my unbelief"):'))

mk('L08', [
    ('耶22:16 說「認識我不在乎此嗎」，意思是什麼？', ['認識神就是背熟教義', '為困苦窮乏人伸冤這件事本身就是認識神', '認識神與行為無關', '只有王才能認識神'], 1,
     '希伯來文 yada’ 是關係中的經歷；「我認識神但沒有改變」在聖經語言裡是一句不通的話。'),
    ('約壹4:8 說「沒有愛心的，就不認識神」，這對「知識」的提醒是什麼？', ['知識越多越屬靈', '不愛就是不認識，不能用知識衡量屬靈程度', '愛心比神學更不重要', '愛只是情緒'], 1,
     '認識神若沒有生出愛，那就還不是認識。'),
    ('本課診斷「卡在哪一步」，多數華人基督徒卡在哪裡？', ['資訊→啟示', '信服→實踐（信但沒做）', '反覆→繁殖', '啟示→信服'], 1,
     '多數認真的基督徒卡在「檢討→修正」；而卡在這裡的人需要的不是更嚴厲的責備，是更深的恩典（羅8:1）。'),
    ('腓2:13 對「我做不到改變」的人說什麼？', ['你要更努力', '立志行事都是神在你心裡運行——改變是被改變', '改變不重要', '先改好再來見神'], 1,
     '羅12:2「心意更新而變化」是被動語態；改變的速度不是得救的證據，方向才是。'),
], ('這一部學完，我看見自己最大的改變是什麼？我最卡在八步驟中的哪一步？',
    '我是否曾用知識衡量自己或別人的屬靈程度？',
    '這週我要做的一件事（例如：選一件讀得懂卻沒順服的事，做一個最小的具體動作）：'), [
    ('What does Jer 22:16, "Is not this to know me?", mean?', ['Knowing God is memorising doctrine', 'Defending the poor and needy is itself knowing God', 'Knowing God has nothing to do with deeds', 'Only kings can know God'], 1,
     'Hebrew yada’ is relational experience; "I know God but have not changed" is a sentence that makes no sense in biblical language.'),
    ('1 John 4:8 says "whoever does not love does not know God." What does this remind us about knowledge?', ['More knowledge means more spiritual', 'No love means no knowing; knowledge cannot measure spirituality', 'Love matters less than theology', 'Love is only emotion'], 1,
     'If knowing God does not produce love, it is not yet knowing.'),
    ('In the "where are you stuck" diagnosis, where do most Chinese Christians get stuck?', ['Information to revelation', 'Conviction to practice (believing but not doing)', 'Repetition to reproduction', 'Revelation to conviction'], 1,
     'Most earnest Christians get stuck at review to correction, and such people need not harsher rebuke but deeper grace (Rom 8:1).'),
    ('What does Phil 2:13 say to someone who says "I cannot change"?', ['Try harder', 'It is God who works in you to will and to do: change is being changed', 'Change is unimportant', 'Fix yourself first, then come to God'], 1,
     'Rom 12:2 "be transformed" is passive; the speed of change is not the proof of salvation, direction is.'),
], ('Having finished this part, what is my biggest change? At which of the eight steps am I most stuck?',
    'Have I ever measured myself or others\' spirituality by knowledge?',
    'The one thing I will do this week (for example: pick one thing I understood but did not obey, and take the smallest concrete step):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
