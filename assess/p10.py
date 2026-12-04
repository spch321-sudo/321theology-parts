# 第十部「苦難論」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L61', [
    ('面對「全能又良善的神為什麼有苦難」，本課說聖經給了什麼？', ['一套完整的解釋', '沒有給一套解釋，給了一位同在的神與一個確定的結局', '只給勸人忍耐', '只給審判'], 1,
     '聖經沒有宣稱解決了神義論；它給的是同在與結局（羅8:18；啟21:4）。'),
    ('約9:3 與路13:2-3，耶穌怎麼回答「受苦是不是因為罪重」？', ['是的，罪重才受苦', '不是——受苦不等於罪重；我遇到的事不是我活該的', '要看個人', '耶穌沒有回答'], 1,
     '「也不是這人犯了罪，也不是他父母犯了罪」；「我告訴你們，不是的！」'),
    ('詩73:16-17 的作者怎麼站住的？', ['想通了所有道理', '進了神的聖所，思想他們的結局——有些事不是想通的，是進了聖所才站得住的', '離開了信仰', '把問題忘記'], 1,
     '申29:29 隱祕的事是屬耶和華的；我可以說「我不知道」。'),
    ('「一定是有原因的」「上輩子欠的」，本課對受苦者說這類話的看法是？', ['很有安慰', '不是聖經的做法，不要替他的苦下解釋', '要常說', '可以代替陪伴'], 1,
     '羅8:18 現在的苦楚與將來的榮耀不成比例；啟21:4 神要擦去眼淚，表示我的眼淚是真的。'),
], ('我心裡有哪一個「為什麼」是一直沒有答案的？我是否仍相信祂同在？',
    '我是否曾經對自己或別人的苦難，說過一句「一定是有原因的」？',
    '這週我要做的一件事（例如：把一個沒有答案的「為什麼」寫下，然後讀詩73:16-17，把它帶進聖所般地禱告）：'), [
    ('Facing "why suffering if God is almighty and good," what does the lesson say Scripture gives?', ['A complete explanation', 'No full explanation, but a present God and a certain end', 'Only advice to endure', 'Only judgment'], 1,
     'Scripture does not claim to have solved theodicy; it gives presence and an ending (Rom 8:18; Rev 21:4).'),
    ('In John 9:3 and Luke 13:2-3, how does Jesus answer "is suffering because of greater sin?"', ['Yes, greater sin means suffering', 'No: suffering does not mean greater sin; what happened to me is not what I deserved', 'Depends on the person', 'Jesus did not answer'], 1,
     '"Neither this man nor his parents sinned"; "I tell you, no!"'),
    ('How did the author of Ps 73:16-17 stand firm?', ['Figured out every reason', 'Entered God\'s sanctuary and considered their end: some things are not solved by thinking but stood through in the sanctuary', 'Left the faith', 'Forgot the problem'], 1,
     'Deut 29:29: secret things belong to the Lord; I can say "I do not know."'),
    ('"There must be a reason" or "debts from a past life": how does the lesson see saying such things to a sufferer?', ['Very comforting', 'Not Scripture\'s way; do not explain his suffering for him', 'Say it often', 'It can replace presence'], 1,
     'Rom 8:18: present sufferings are not comparable to coming glory; Rev 21:4: God will wipe away tears, which means my tears are real.'),
], ('Which "why" in my heart has had no answer? Do I still believe he is present?',
    'Have I ever said "there must be a reason" about my own or another\'s suffering?',
    'The one thing I will do this week (for example: write down one unanswered "why," then read Ps 73:16-17 and bring it to him as if into the sanctuary):'))

mk('L62', [
    ('約伯記全書真正的問題是什麼？（伯1:9）', ['約伯有沒有犯罪', '「約伯敬畏神，豈是無故呢？」——人敬畏神是不是只因為有好處', '神為什麼創造人', '撒但從哪裡來'], 1,
     '這是撒但的問題，也是全書的問題。'),
    ('神最後的回答，給了約伯什麼？', ['苦難的完整解釋', '祂自己——「我從前風聞有你，現在親眼看見你」', '十倍的財產', '責備'], 1,
     '約伯要了一輩子的解釋，神給的是祂自己（伯42:5）。'),
    ('三友的神學，神怎麼評價？（伯42:7）', ['完全正確', '不是異端，是主流；神說他們說錯了——一句正確的話用在錯的位置上，就是錯的話', '部分正確', '神沒有評價'], 1,
     '三友做對的是那七天（伯2:13）；錯的是第八天開口之後。'),
    ('結局約伯得回加倍財產，這說明什麼？', ['受苦後必有補償', '加倍的牛羊可以補回來，人不行；完全的答案在復活裡，不在第四十二章', '財產是信心的證據', '苦難是有價值的交易'], 1,
     '約伯被稱為「我的僕人」，抱怨沒有把他從神的僕人中開除。'),
], ('我是否曾對受苦的朋友，說過「三友式」的話？',
    '我自己的抱怨，是否讓我懷疑自己還是不是神的僕人？',
    '這週我要做的一件事（例如：讀伯38-42，用一句話寫下「神給了我祂自己」的一個證據）：'), [
    ('What is the real question of the whole Book of Job (Job 1:9)?', ['Whether Job sinned', '"Does Job fear God for nothing?": do people fear God only for the benefits', 'Why God created people', 'Where Satan came from'], 1,
     'It is Satan\'s question and the book\'s question.'),
    ('What does God give Job in his final answer?', ['A full explanation of suffering', 'Himself: "I had heard of you by the hearing of the ear, but now my eye sees you"', 'Ten times the property', 'A rebuke'], 1,
     'Job asked a lifetime for an explanation; God gave him himself (Job 42:5).'),
    ('How does God assess the friends\' theology (Job 42:7)?', ['Entirely correct', 'Not heresy but mainstream; God said they were wrong: a right sentence used in the wrong place is a wrong word', 'Partly correct', 'God did not assess'], 1,
     'What the friends did right was the seven days (Job 2:13); they erred after they spoke on the eighth.'),
    ('Job gets back double his property at the end. What does it show?', ['Suffering is always compensated', 'Doubled flocks can be replaced, people cannot; the full answer is in resurrection, not in chapter 42', 'Property is the proof of faith', 'Suffering is a valuable trade'], 1,
     'Job is called "my servant"; complaining did not remove him from being God\'s servant.'),
], ('Have I said "friends-of-Job" kind of words to a suffering friend?',
    'Does my own complaining make me doubt whether I am still God\'s servant?',
    'The one thing I will do this week (for example: read Job 38-42 and write one sentence of evidence that "God gave me himself"):'))

mk('L63', [
    ('「哀歌」在聖經中的地位，本課怎麼說？', ['是不信的表現', '抱怨、質問、催促神都在聖經裡，且被收在詩篇供人吟唱', '只屬舊約', '只有先知可用'], 1,
     '哀歌是對著神喊，不是在祂背後說祂；真的不信的人不會對著神喊。'),
    ('詩88 沒有轉折，說明什麼？', ['作者不信', '我的難過不需要先夠格才可以說出來', '詩篇不完整', '要補一段盼望'], 1,
     '全篇最後一句是「進入黑暗裡」（詩88:18），而它在聖經裡。'),
    ('哀3 在盼望出現前用了多少節？這對走不出悲傷的人有何提醒？', ['不用等，馬上有盼望', '二十節之後盼望才出現——我可以慢慢來', '永遠沒有盼望', '盼望是人自己造的'], 1,
     '哀3:18「毫無指望」，哀3:21-23 才轉向「每早晨這都是新的」。'),
    ('耶穌在十字架上說「為甚麼離棄我」（可15:34），表示什麼？', ['祂不信', '如果祂用了那句話，那句話就不是不信', '祂被誤解', '祂軟弱'], 1,
     '來5:7 基督在肉體的時候，大聲哀哭，流淚禱告。'),
], ('我有沒有哪一件難過，是我一直不敢對神直接說出來的？',
    '我是否曾用「宣告正面的話」去堵住自己或別人的哀哭？',
    '這週我要做的一件事（例如：讀詩13，把「要到幾時呢」直接對神說出來）：'), [
    ('What does the lesson say about the place of "lament" in Scripture?', ['A sign of unbelief', 'Complaint, questioning and urging God are all in Scripture and gathered into the Psalms to be sung', 'Only for the Old Testament', 'Only prophets may use it'], 1,
     'Lament is cried to God, not said behind his back; a truly unbelieving person does not cry out to God.'),
    ('What does the absence of a turn in Psalm 88 show?', ['The author did not believe', 'My grief need not qualify before it may be spoken', 'The Psalter is incomplete', 'A hopeful part must be added'], 1,
     'The last line of the psalm is "darkness" (Ps 88:18), and it is in Scripture.'),
    ('How many verses does Lam 3 take before hope appears, and what does this remind someone who cannot get past grief?', ['No waiting; hope comes at once', 'Hope appears after twenty verses: I may take my time', 'Never any hope', 'Hope is man-made'], 1,
     'Lam 3:18 "my hope has perished"; only Lam 3:21-23 turns to "his mercies are new every morning."'),
    ('What does Jesus saying "why have you forsaken me" (Mark 15:34) on the cross show?', ['He did not believe', 'If he used that sentence, that sentence is not unbelief', 'He was misunderstood', 'He was weak'], 1,
     'Heb 5:7: in the days of his flesh, Christ offered up prayers with loud cries and tears.'),
], ('Is there a grief I have never dared to say directly to God?',
    'Have I used "declare positive words" to stifle my own or others\' weeping?',
    'The one thing I will do this week (for example: read Psalm 13 and say "how long" to God directly):'))

mk('L64', [
    ('哈巴谷質問神，神的反應是什麼？', ['責備他不信', '沒有責備；祂給的不是解釋，是時間表的保證', '沉默不語', '收回啟示'], 1,
     '哈2:3「雖然遲延，還要等候；因為必然臨到。」'),
    ('哈3:17-18 的「然而」，本課怎麼理解？', ['他想通了', '「然而」出現在「什麼都沒有了」之後，不是之前；他說的時候身體還在戰兢——喜樂不等於情緒平穩', '喜樂取消了哀傷', '這是公式'], 1,
     '沒有經過3:17 的3:18，是假的。'),
    ('「認命」與「等候」的差別是什麼？', ['外表一樣就沒差別', '哈巴谷站上守望所繼續看、繼續等候（哈2:1）；認命是不再看', '等候是被動，認命是主動', '沒有分別'], 1,
     '外表很像，內裡不同：等候是仍望著神。'),
    ('傳3:11 「將永生安置在人心裡」，帶來什麼張力？', ['沒有張力', '我渴望明白是神放在我裡面的，而我不能參透也是祂定的——兩件事寫在同一節', '人可以完全參透', '渴望是罪'], 1,
     '傳1:2 虛空的虛空；傳12:13 結論是敬畏神、謹守誡命。'),
], ('我現在在「認命」，還是在「等候」？',
    '我是否把「喜樂」誤解成情緒平穩，而不敢承認我還在戰兢？',
    '這週我要做的一件事（例如：讀哈3:16-19，寫一句以「然而」開頭的話，把我現在的處境放在「雖然」之後）：'), [
    ('Habakkuk questions God. What is God\'s reaction?', ['Rebukes him for unbelief', 'Does not rebuke; he gives not an explanation but an assurance about the timetable', 'Silence', 'Withdraws revelation'], 1,
     'Hab 2:3, "if it seems slow, wait for it; it will surely come."'),
    ('How does the lesson understand the "yet" of Hab 3:17-18?', ['He figured it out', '"Yet" comes after "nothing is left," not before; when he said it his body was still trembling: joy is not emotional calm', 'Joy cancelled grief', 'It is a formula'], 1,
     'A 3:18 that has not passed through 3:17 is false.'),
    ('What is the difference between "resignation" and "waiting"?', ['No difference if they look alike', 'Habakkuk stands on the watchtower and keeps looking and waiting (Hab 2:1); resignation stops looking', 'Waiting is passive, resignation active', 'No difference'], 1,
     'They look alike outwardly but differ inwardly: waiting still looks to God.'),
    ('What tension does Eccl 3:11, "he has put eternity into man\'s heart," bring?', ['No tension', 'My longing to understand is placed in me by God, and my inability to fathom is also set by him: two things in one verse', 'People can fully fathom', 'Longing is sin'], 1,
     'Eccl 1:2 vanity of vanities; Eccl 12:13 concludes fear God and keep his commandments.'),
], ('Am I now "resigned" or "waiting"?',
    'Do I mistake "joy" for emotional calm and dare not admit I am still trembling?',
    'The one thing I will do this week (for example: read Hab 3:16-19 and write a sentence beginning "Yet," placing my situation after the "though"):'))

mk('L65', [
    ('本課說神怎麼回應苦難？', ['從外面解釋苦難', '祂從裡面進來了', '遠遠旁觀', '把苦難取消'], 1,
     '神沒有從外面解釋苦難，祂從裡面進來了（腓2:6-8；賽53:3-4）。'),
    ('來4:15「體恤」原文的意思是什麼？', ['知道你很難', '一同受苦——祂受過', '同情', '勸告'], 1,
     '所以我們只管坦然無懼地來到施恩的寶座前（來4:16）。'),
    ('耶穌喊「為甚麼離棄我」，對我們說明什麼？', ['質問就是不信', '神的兒子喊出了「為甚麼」，所以質問不是不信；詩22 同一篇也說祂沒有向受苦的人掩面', '父真的永遠離棄了祂', '祂軟弱'], 1,
     '詩22:24。'),
    ('復活的主身上還有釘痕（約20:27），給我什麼安慰？', ['我身上的痕跡證明我信心不足', '我身上的痕跡不是我沒有得醫治的證據——祂身上也有', '痕跡會立即消失', '痕跡不重要'], 1,
     '啟5:6 羔羊站立，像是被殺過的。'),
], ('我是否曾覺得神「又沒有經歷過」我的苦？',
    '我身上的傷痕或限制，是否讓我覺得自己「沒有得醫治」就是信心不足？',
    '這週我要做的一件事（例如：讀來4:15-16，把我最重的苦直接帶到寶座前說出來）：'), [
    ('How does the lesson say God responds to suffering?', ['Explains it from the outside', 'He entered it from the inside', 'Watches from afar', 'Cancels suffering'], 1,
     'God did not explain suffering from outside; he came in from inside (Phil 2:6-8; Isa 53:3-4).'),
    ('What does "sympathise" in Heb 4:15 mean in the original?', ['Know it is hard for you', 'Suffer with: he has suffered', 'Pity', 'Advise'], 1,
     'So let us draw near with confidence to the throne of grace (Heb 4:16).'),
    ('What does Jesus crying "why have you forsaken me" show us?', ['Questioning is unbelief', 'The Son of God cried "why," so questioning is not unbelief; the same Psalm 22 says he did not hide his face from the afflicted', 'The Father truly forsook him forever', 'He was weak'], 1,
     'Ps 22:24.'),
    ('What comfort does the risen Lord still bearing the nail marks (John 20:27) give?', ['My marks prove my faith is deficient', 'My marks are not evidence I was not healed: he has them too', 'Marks disappear at once', 'Marks do not matter'], 1,
     'Rev 5:6: the Lamb standing, as though slain.'),
], ('Have I felt that God "has not been through" my suffering?',
    'Do my scars or limits make me feel that not being healed means lacking faith?',
    'The one thing I will do this week (for example: read Heb 4:15-16 and bring my heaviest pain directly to the throne):'))

mk('L66', [
    ('「陪伴不是教導的機會」，三友做對的與做錯的分別是什麼？', ['七天前說錯，七天後說對', '做對的是那七天坐在地上不說話；錯的是第八天開口之後', '他們一直做對', '他們一直做錯'], 1,
     '伯2:13。'),
    ('「安慰」原文是「呼召到身邊來」，它的第一個動作是什麼？', ['講道理', '靠近，不是講話', '給建議', '禱告三小時'], 1,
     '羅12:15 與哀哭的人要同哭；約11:33-35 耶穌自己哭了。'),
    ('本課說陪伴的次序是什麼？', ['真理、建議、同在', '身體（在場）、聆聽，然後很久以後才是真理', '真理在先', '建議在先'], 1,
     '路24:15-17 耶穌知道答案，而祂先問「你們走路彼此談論的是甚麼事呢？」'),
    ('我怕說錯話，所以乾脆不去，本課怎麼看？', ['這樣最安全', '我不必找到那句對的話，我只要在那裡', '不去更好', '要先學好再去'], 1,
     '箴25:20 對傷心的人唱歌，如鹼上倒醋——所以少說，多在場。'),
], ('我上一次面對受苦的朋友，是急著說話，還是先靠近？',
    '我是否曾用「勸」來表達關心，而傷了對方？',
    '這週我要做的一件事（例如：去陪一位正在受苦的人，只坐著，不給建議）：'), [
    ('"Presence is not a teaching opportunity." What did the three friends do right and wrong?', ['Wrong before seven days, right after', 'Right in the seven days of sitting silently on the ground; wrong after they opened their mouths on the eighth', 'Always right', 'Always wrong'], 1,
     'Job 2:13.'),
    ('"Comfort" in the original means "called to one\'s side." What is its first movement?', ['Reasoning', 'Drawing near, not speaking', 'Giving advice', 'Praying for three hours'], 1,
     'Rom 12:15 weep with those who weep; John 11:33-35: Jesus himself wept.'),
    ('What does the lesson say is the order of accompanying?', ['Truth, advice, presence', 'Body (being there), listening, and only much later truth', 'Truth first', 'Advice first'], 1,
     'Luke 24:15-17: Jesus knew the answer and first asked, "What are these things you are discussing as you walk?"'),
    ('I fear saying the wrong thing so I do not go at all. What does the lesson say?', ['That is safest', 'I need not find the right sentence; I only need to be there', 'Not going is better', 'Learn first, then go'], 1,
     'Prov 25:20: singing to a heavy heart is like vinegar on soda; so say less and be there more.'),
], ('The last time I faced a suffering friend, did I rush to speak or first draw near?',
    'Have I used "advising" to show care and hurt the person?',
    'The one thing I will do this week (for example: go to be with someone suffering, just sit, and give no advice):'))

mk('L67', [
    ('羅8 的嘆息有哪三方？', ['只有我們', '受造之物、我們、聖靈都嘆息', '只有受造之物', '只有聖靈'], 1,
     '羅8:22,23,26；所以我的嘆息不是屬靈失敗的證據。'),
    ('羅8:28-29「益處」的意思是什麼？', ['事情會變好', '效法祂兒子的模樣；沒有一件事會被浪費——包括永遠不會好轉的事', '一切順利', '財富'], 1,
     '益處的定義在8:29。'),
    ('「得勝有餘」（羅8:37）的意思是？', ['苦難會離開我', '「在這一切的事上」得勝，不是「脫離這一切」；前一節引用的是一首哀歌', '我不再受苦', '我要打敗苦難'], 1,
     '8:36 引用詩44 的哀歌：「我們為你的緣故終日被殺」。'),
    ('羅8:38-39 的「不能隔絕」清單裡有什麼特別之處？', ['只有過去的事', '包含「將來的事」——我還沒遇到的那件事，已被寫進不能隔絕的名單', '只有天使', '只有死亡'], 1,
     '這愛是在我們的主基督耶穌裡的。'),
], ('我現在的嘆息，我是否還把它當成「屬靈失敗」？',
    '我是否把「得勝有餘」誤解成「苦難會離開」？',
    '這週我要做的一件事（例如：一天讀羅8:31-39 一遍，把我最怕的一件「將來的事」放進「不能隔絕」的名單）：'), [
    ('Who are the three parties groaning in Romans 8?', ['Only we', 'Creation, we ourselves and the Spirit all groan', 'Only creation', 'Only the Spirit'], 1,
     'Rom 8:22, 23, 26; so my groaning is not evidence of spiritual failure.'),
    ('What does "good" in Rom 8:28-29 mean?', ['Things will turn out well', 'Conformity to the image of his Son; nothing is wasted, including what never gets better', 'Everything goes smoothly', 'Wealth'], 1,
     'The definition of "good" is in 8:29.'),
    ('What does "more than conquerors" (Rom 8:37) mean?', ['Suffering will leave me', 'Conquering "in all these things," not "away from all these things"; the preceding verse quotes a lament', 'I will no longer suffer', 'I must defeat suffering'], 1,
     '8:36 quotes the lament of Psalm 44: "for your sake we are killed all the day long."'),
    ('What is special about the "cannot separate" list in Rom 8:38-39?', ['Only past things', 'It includes "things to come": the thing I have not yet met is already written into the list of what cannot separate', 'Only angels', 'Only death'], 1,
     'This love is in Christ Jesus our Lord.'),
], ('Do I still treat my present groaning as "spiritual failure"?',
    'Do I misread "more than conquerors" as "suffering will leave"?',
    'The one thing I will do this week (for example: read Rom 8:31-39 once a day and put the "thing to come" I fear most into the "cannot separate" list):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
