# 第九部「罪論」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L54', [
    ('本課說罪的本質最先是什麼？', ['做了壞事', '不信神的良善', '違反規則', '軟弱'], 1,
     '罪不是先做錯事，是先不信神的良善（羅1:21；約16:9「為罪，是因他們不信我」）。'),
    ('蛇的第一步（創3:1）是怎麼開始的？', ['直接叫人吃果子', '先讓人覺得神很吝嗇：「神豈是真說不許你們吃園中所有樹上的果子嗎？」', '威脅人', '否認神存在'], 1,
     '園中各樣樹上的果子都可以吃（創2:16-17），蛇卻把神說成只有禁止。'),
    ('驕傲、恐懼、羞恥、自我保護四張臉底下是什麼？', ['四種不同的罪', '同一件事：我不相信祂是好的', '性格的差異', '外在環境'], 1,
     '所以要問的不只是「我做錯了什麼」，更是「我不相信祂的哪一件事」。'),
    ('創3 的咒詛中間，神給了什麼？', ['沒有任何話', '應許——女人的後裔要傷蛇的頭（創3:15）', '赦免所有人', '新的律法'], 1,
     '羅5:8 在我還作罪人的時候，基督為我死了。'),
], ('我現在不相信神的哪一件事？在這件事上，我心裡的「蛇的話」是什麼？',
    '我的驕傲、恐懼、羞恥或自我保護，哪一張臉最常出現？',
    '這週我要做的一件事（例如：把「我不相信祂是好的」的一件事寫下來，對照創2:16 讀一遍）：'), [
    ('What does the lesson say is first in the nature of sin?', ['Doing wrong', 'Not believing God is good', 'Breaking rules', 'Weakness'], 1,
     'Sin is not first doing wrong but first not believing God\'s goodness (Rom 1:21; John 16:9, "because they do not believe in me").'),
    ('How does the serpent\'s first step (Gen 3:1) begin?', ['Tells them directly to eat the fruit', 'First makes them feel God is stingy: "Did God really say you shall not eat from any tree?"', 'Threatens them', 'Denies God exists'], 1,
     'They could eat from every tree in the garden (Gen 2:16-17); the serpent made God sound only prohibiting.'),
    ('What lies beneath the four faces of pride, fear, shame and self-protection?', ['Four different sins', 'One thing: I do not believe he is good', 'Differences of temperament', 'Outside circumstances'], 1,
     'So the question is not only "what did I do wrong" but "what about him do I not believe."'),
    ('What does God give in the midst of the curse in Gen 3?', ['No word at all', 'A promise: the woman\'s offspring will bruise the serpent\'s head (Gen 3:15)', 'Forgiveness for all', 'A new law'], 1,
     'Rom 5:8: while I was still a sinner, Christ died for me.'),
], ('What is the one thing about God I do not now believe? What is the "serpent\'s word" in my heart about it?',
    'Which face appears most in me: pride, fear, shame or self-protection?',
    'The one thing I will do this week (for example: write down one thing about which I do not believe he is good and read Gen 2:16 against it):'))

mk('L55', [
    ('本課說人的問題不只是什麼？', ['做錯了事', '不只是我做了什麼，是我是什麼——所以需要的不是更好的資訊，是新的生命', '知識不夠', '環境不好'], 1,
     '弗2:1「你們死在過犯罪惡之中，他叫你們活過來」——第一節不是句號，是逗號。'),
    ('「江山易改，本性難移」，本課怎麼回應？', ['對，我就是這樣了', '本性難移是真的，所以神沒有叫我移，祂要給我一顆新的心（結36:26）', '只要努力就能改', '本性不重要'], 1,
     '約3:3 人若不重生，就不能見神的國；「我就是這種人」不是我的結論。'),
    ('「大家都有罪」可以怎麼用？', ['用來抵銷具體的惡', '永遠不能用來抵銷任何一件具體的惡', '用來安慰加害者', '用來要求別人原諒'], 1,
     '原罪說明人的處境，不取消具體罪行的責任（出34:7）。'),
    ('羅5:12,18-19 的亞當與基督，說明什麼？', ['只有亞當重要', '因一人的悖逆眾人成為罪人，因一人的順從眾人成為義——我們都在其中，也都有出路', '罪不是遺傳', '基督不能代表人'], 1,
     '詩51:5 「我是在罪孽裡生的」；詩51:10「為我造清潔的心」。'),
], ('我心裡有哪一句「我就是這種人」，是我以為改不了的？',
    '我是否曾用「大家都一樣」替自己或別人的具體過錯開脫？',
    '這週我要做的一件事（例如：把那句「我就是這種人」改寫成「這是我的老毛病，而我還在被醫治」）：'), [
    ('What does the lesson say the human problem is not only?', ['Doing wrong', 'Not only what I have done but what I am; so what I need is not better information but new life', 'Insufficient knowledge', 'A bad environment'], 1,
     'Eph 2:1, "you were dead in trespasses and sins... but God made us alive": the first verse is not a full stop but a comma.'),
    ('How does the lesson respond to "a leopard cannot change its spots"?', ['True, I am just like this', 'It is true that nature is hard to change, so God did not tell me to change it; he will give me a new heart (Ezek 36:26)', 'Just try harder', 'Nature does not matter'], 1,
     'John 3:3: unless one is born again he cannot see the kingdom; "I am just this kind of person" is not my conclusion.'),
    ('How may "everyone has sin" be used?', ['To cancel a specific wrong', 'It may never be used to cancel any specific wrong', 'To comfort the wrongdoer', 'To demand others forgive'], 1,
     'Original sin describes the human condition; it does not cancel responsibility for specific acts (Exod 34:7).'),
    ('What do Adam and Christ in Rom 5:12, 18-19 show?', ['Only Adam matters', 'Through one man\'s disobedience many were made sinners, through one man\'s obedience many made righteous: we are all in it, and all have a way out', 'Sin is not inherited', 'Christ cannot represent people'], 1,
     'Ps 51:5 "I was brought forth in iniquity"; Ps 51:10 "create in me a clean heart."'),
], ('Which "I am just this kind of person" do I believe cannot change?',
    'Have I used "everyone is the same" to excuse a specific wrong of mine or another\'s?',
    'The one thing I will do this week (for example: rewrite that sentence as "this is my old weakness, and I am still being healed"):'))

mk('L56', [
    ('「全然敗壞」說的是什麼？', ['程度——人壞到不能再壞', '範圍——罪影響了我的每一部分，但不表示每一部分都壞到極點', '只影響意志', '只影響行為'], 1,
     '它說的是範圍，不是程度。'),
    ('未信主的人做的善事，本課怎麼看？', ['都是假的', '是真的善，只是它救不了人；神的形像沒有從任何人身上被取消', '比信徒的更好', '與神無關'], 1,
     '太7:11 「你們雖然不好，尚且知道拿好東西給兒女」；太5:45 日頭照好人也照歹人。'),
    ('約6:44 說人到基督這裡來，需要什麼？', ['自己的努力', '父的吸引', '好的行為', '教會的邀請'], 1,
     '羅8:7；林前2:14——人靠自己不能；所以全然敗壞不會養出對非信徒的優越感。'),
    ('「我需要救主，但我不是垃圾」，這兩句話的關係是？', ['互相矛盾', '兩句都是真的', '只有第一句真', '只有第二句真'], 1,
     '我不是不夠好，我是方向錯了；而我沒有比任何人強——「本為可怒之子，和別人一樣」（弗2:3）。'),
], ('我對未信主的親友，有沒有一種「我比他們好」的優越感？',
    '我是否把自己的善行當成可以救我的東西？',
    '這週我要做的一件事（例如：肯定一位未信主的人身上一個真實的善，並感謝神）：'), [
    ('What does "total depravity" speak of?', ['Degree: people are as bad as can be', 'Extent: sin affects every part of me, but not that every part is utterly bad', 'Only the will', 'Only behaviour'], 1,
     'It speaks of extent, not degree.'),
    ('How does the lesson see the good deeds of unbelievers?', ['All fake', 'Real goodness, only it cannot save; God\'s image has not been removed from anyone', 'Better than believers\'', 'Unrelated to God'], 1,
     'Matt 7:11, "you, being evil, know how to give good gifts"; Matt 5:45: the sun rises on the evil and the good.'),
    ('What does John 6:44 say is needed for a person to come to Christ?', ['His own effort', 'The Father\'s drawing', 'Good deeds', 'The church\'s invitation'], 1,
     'Rom 8:7; 1 Cor 2:14: people cannot by themselves; so total depravity does not breed superiority over unbelievers.'),
    ('What is the relation of "I need a Saviour" and "I am not trash"?', ['They contradict', 'Both are true', 'Only the first is true', 'Only the second is true'], 1,
     'I am not not-good-enough; I am facing the wrong way; and I am no better than anyone, "by nature children of wrath, like the rest" (Eph 2:3).'),
], ('Do I feel "I am better than they" toward unbelieving relatives and friends?',
    'Do I treat my good deeds as something that can save me?',
    'The one thing I will do this week (for example: affirm one real good in an unbeliever and thank God for it):'))

mk('L57', [
    ('耶2:13 說百姓做了「兩件」惡事是什麼？', ['拜偶像與不守安息日', '離棄活水的泉源，為自己鑿出破裂不能存水的池子', '背叛君王與背叛祭司', '不奉獻與不禱告'], 1,
     '離開泉源，而且自己挖了一個池子；池子最大的問題不是它是假的，是它裝不住。'),
    ('本課怎麼定義偶像？', ['廟裡的神像', '把生命的重量放錯了地方——被我當作安全、價值或意義來源的東西', '任何我喜歡的東西', '只有金錢'], 1,
     '西3:5「貪婪就與拜偶像一樣」；結14:3「將假神接到心裡」。'),
    ('詩115:8「造他的要和他一樣」的提醒是什麼？', ['偶像不會改變人', '我會變得像我所敬拜的，所以改變不靠咬牙，靠轉向', '要避免看偶像', '偶像有能力'], 1,
     '轉向那活水的泉源。'),
    ('「愛我的家人」與「偶像」的界線在哪？', ['愛家人就是偶像', '愛家人不是偶像；把我的價值放在他們身上才是', '不可以愛家人', '家人比神重要'], 1,
     '我不需要任何人成為我的神；太6:24 不能又事奉神又事奉瑪門。'),
], ('我的安全感、價值或意義，現在掛在哪些「池子」上？',
    '我已經不拜廟裡的神像了，但我的心還把什麼接到心裡？',
    '這週我要做的一件事（例如：寫下三個我最怕失去的東西，問「它是我的泉源，還是池子？」）：'), [
    ('What are the "two evils" in Jer 2:13?', ['Idolatry and breaking the Sabbath', 'Forsaking the spring of living water and cutting out broken cisterns that cannot hold water', 'Betraying the king and the priests', 'Not giving and not praying'], 1,
     'They left the spring and dug a cistern of their own; the cistern\'s biggest problem is not that it is fake but that it cannot hold.'),
    ('How does the lesson define an idol?', ['A statue in a temple', 'Putting life\'s weight in the wrong place: whatever I treat as the source of security, worth or meaning', 'Anything I like', 'Only money'], 1,
     'Col 3:5, "covetousness is idolatry"; Ezek 14:3, "taken their idols into their hearts."'),
    ('What does Ps 115:8, "those who make them become like them," remind us?', ['Idols do not change people', 'I become like what I worship, so change comes by turning, not by gritting teeth', 'Avoid looking at idols', 'Idols have power'], 1,
     'Turn to the spring of living water.'),
    ('Where is the line between "loving my family" and "idol"?', ['Loving family is idolatry', 'Loving family is not an idol; placing my worth on them is', 'Do not love family', 'Family is more important than God'], 1,
     'I need no one to be my god; Matt 6:24: you cannot serve God and money.'),
], ('On which "cisterns" do my security, worth or meaning now hang?',
    'I no longer bow to temple statues, but what do I still take into my heart?',
    'The one thing I will do this week (for example: write down the three things I most fear losing and ask "is it my spring or a cistern?"):'))

mk('L58', [
    ('罪咎與羞恥的差別是什麼？', ['沒有差別', '罪咎說「我做錯了」，需要赦免；羞恥說「我就是錯的」，需要被遮蓋、被穿上', '羞恥是罪，罪咎不是', '罪咎是情緒，羞恥是事實'], 1,
     '福音兩樣都要處理，順序、語氣、處方都不同。'),
    ('創3 中羞恥與認罪的先後是什麼？', ['先認罪，後羞恥', '羞恥先於認罪——人先躲藏，神先呼喚「你在哪裡？」', '兩者同時', '神先責備'], 1,
     '創3:7-10。'),
    ('創3:21 神為亞當夏娃做皮子衣服，意義是什麼？', ['要他們自己縫衣', '神親自遮蓋他們的羞恥——我不必再自己想辦法躲藏', '是懲罰', '只是保暖'], 1,
     '加3:27 受洗歸入基督的，都是披戴基督了；路15:22 父命人拿出最好的袍子給他穿上。'),
    ('對背負羞恥的人說「你要謙卑」，可能造成什麼？', ['一定有幫助', '對有些人造成更深的傷害；他需要的是被穿上，不是被指責', '沒有影響', '使他更屬靈'], 1,
     '來12:2 耶穌輕看羞辱，忍受了十字架。'),
], ('我心裡「我就是不好」的聲音，是罪咎，還是羞恥？',
    '我是否曾用公開指出別人的錯，來顯得屬靈？',
    '這週我要做的一件事（例如：讀創3:21 與路15:22，讓神穿上我的羞恥，並對一位可信的人說出來）：'), [
    ('What is the difference between guilt and shame?', ['No difference', 'Guilt says "I did wrong" and needs forgiveness; shame says "I am wrong" and needs to be covered and clothed', 'Shame is sin, guilt is not', 'Guilt is emotion, shame is fact'], 1,
     'The gospel must address both, with different order, tone and remedy.'),
    ('What is the order of shame and confession in Gen 3?', ['Confession first, then shame', 'Shame precedes confession: people hide first, God calls first, "Where are you?"', 'At the same time', 'God rebukes first'], 1,
     'Gen 3:7-10.'),
    ('What does God making garments of skin for Adam and Eve (Gen 3:21) mean?', ['They had to sew their own clothes', 'God himself covers their shame: I need no longer find ways to hide', 'A punishment', 'Just for warmth'], 1,
     'Gal 3:27: all baptised into Christ have put on Christ; Luke 15:22: the father has the best robe put on him.'),
    ('What may "you must be humble" cause when said to someone carrying shame?', ['Surely help', 'Deeper wounding for some; he needs to be clothed, not accused', 'No effect', 'Make him more spiritual'], 1,
     'Heb 12:2: Jesus despised the shame and endured the cross.'),
], ('Is the "I am just bad" voice in me guilt or shame?',
    'Have I pointed out others\' faults publicly to look spiritual?',
    'The one thing I will do this week (for example: read Gen 3:21 and Luke 15:22, let God clothe my shame, and tell one trusted person):'))

mk('L59', [
    ('「結構性的罪」是什麼意思？', ['沒有人需要負責的罪', '沒有一個人動手，但所有人都在裡面；它不取消任何一個人的責任', '只是別人的罪', '社會的錯，與我無關'], 1,
     '罪不只長在心裡，也會被寫進制度、習慣與文化裡（賽10:1-2；摩5:11-12）。'),
    ('但以理沒犯大罪，為什麼禱告說「我們犯罪作孽」（但9:5）？', ['他不誠實', '他與百姓認同——「我是嘴唇不潔的人，又住在嘴唇不潔的民中」', '他在替別人頂罪', '這是禮儀'], 1,
     '賽6:5 同樣。'),
    ('結18:20「兒子必不擔當父親的罪孽」，對「世代咒詛」說明什麼？', ['祖先的罪責由我擔', '家族的模式是真的需要面對，但那個罪責不是我的', '祖先沒有影響', '要為祖先認罪才得自由'], 1,
     '出20:5-6 與結18:20 要並讀；彼前1:18-19 我們被贖，脫離祖宗傳下來的虛妄。'),
    ('面對結構的問題，本課的次序是什麼？', ['先責怪體制', '先問「我這裡有沒有需要悔改的」，再問「這裡面有沒有結構的問題」', '先沉默', '先逃離'], 1,
     '沉默不是中立，沉默是參與；結構的罪不取消我的責任。'),
], ('我有沒有一件事，我沒有動手，卻一直在裡面得好處？',
    '我是否曾用「這是制度的問題」來躲開自己的責任？',
    '這週我要做的一件事（例如：讀彌6:8，寫下我能在自己的位置上行公義的一件具體事）：'), [
    ('What does "structural sin" mean?', ['Sin no one is responsible for', 'Sin no single person commits but everyone is in; it does not cancel anyone\'s responsibility', 'Only others\' sin', 'Society\'s fault, nothing to do with me'], 1,
     'Sin does not live only in the heart but is written into systems, habits and culture (Isa 10:1-2; Amos 5:11-12).'),
    ('Daniel committed no great sin, so why does he pray "we have sinned and done wrong" (Dan 9:5)?', ['He was dishonest', 'He identifies with his people: "I am a man of unclean lips, and I live among a people of unclean lips"', 'He was taking the blame for others', 'It was ritual'], 1,
     'Isa 6:5 says the same.'),
    ('What does Ezek 18:20, "the son shall not suffer for the iniquity of the father," say about "generational curses"?', ['Ancestors\' guilt is mine to bear', 'Family patterns are real and must be faced, but the guilt is not mine', 'Ancestors have no influence', 'I must repent for ancestors to be free'], 1,
     'Read Exod 20:5-6 together with Ezek 18:20; 1 Pet 1:18-19: we were ransomed from the futile ways inherited from our forefathers.'),
    ('In facing structural problems, what is the lesson\'s order?', ['Blame the system first', 'First ask "is there something here I need to repent of," then ask "is there a structural problem in it"', 'Stay silent first', 'Flee first'], 1,
     'Silence is not neutral, silence is participation; structural sin does not cancel my responsibility.'),
], ('Is there something I did not do with my own hands yet keep benefiting from?',
    'Have I used "it is the system\'s problem" to dodge my own responsibility?',
    'The one thing I will do this week (for example: read Mic 6:8 and write one concrete way to act justly where I am):'))

mk('L60', [
    ('羅6:23 為什麼刻意沒寫「義的工價乃是永生」？', ['作者疏忽', '對稱被打破的地方，就是福音在的地方——罪有工價，義沒有工價，只有恩賜', '義沒有結果', '永生要賺取'], 1,
     '惟有神的恩賜，在我們的主基督耶穌裡，乃是永生。'),
    ('「積陰德、一直做好事」夠嗎？', ['夠', '我心裡那本帳算不完，且方向錯了；我付不起，而帳單已經有人付了', '只要比別人多就夠', '要看神的心情'], 1,
     '羅3:23-24 白白地稱義；來9:27-28 基督一次被獻，擔當了多人的罪。'),
    ('結33:11 神對審判的心意是什麼？', ['喜悅惡人死亡', '斷不喜悅惡人死亡', '無所謂', '只審判不信的人'], 1,
     '審判是真的，而神親自說這話；彼後3:9 不願有一人沉淪。'),
    ('約5:24「已經出死入生了」是什麼時態？', ['未來式：將來會沒事', '完成式：那件事已經發生了', '祈使句', '假設語氣'], 1,
     '不是將來會沒事，是已經發生；羅5:8 在我們還作罪人的時候，基督為我們死了。'),
], ('我心裡那本帳，我是否還在偷偷計算自己「欠多少、還了多少」？',
    '我是否在說「神是愛」的同時，迴避了審判是真的？',
    '這週我要做的一件事（例如：讀約5:24 與羅6:23，寫一句「我已經出死入生了，因為……」）：'), [
    ('Why does Rom 6:23 deliberately not write "the wages of righteousness is eternal life"?', ['The author forgot', 'Where symmetry breaks is where the gospel is: sin has wages, righteousness has none, only a gift', 'Righteousness bears no result', 'Eternal life must be earned'], 1,
     '"But the free gift of God is eternal life in Christ Jesus our Lord."'),
    ('Are "accumulating merit and always doing good" enough?', ['Enough', 'The ledger in my heart cannot be balanced and runs the wrong way; I cannot pay, and the bill has already been paid by another', 'Enough if I do more than others', 'Depends on God\'s mood'], 1,
     'Rom 3:23-24: justified freely; Heb 9:27-28: Christ was offered once to bear the sins of many.'),
    ('What is God\'s heart toward judgment in Ezek 33:11?', ['Delights in the death of the wicked', 'Has no pleasure in the death of the wicked', 'Indifferent', 'Judges only unbelievers'], 1,
     'Judgment is real, and God himself says this; 2 Pet 3:9: not wishing that any should perish.'),
    ('What tense is "has passed from death to life" in John 5:24?', ['Future: I will be fine someday', 'Perfect: it has already happened', 'Imperative', 'Subjunctive'], 1,
     'It is not that I will be fine but that it has happened; Rom 5:8: while we were still sinners, Christ died for us.'),
], ('Am I still secretly keeping the ledger in my heart of "how much I owe and how much I have repaid"?',
    'While saying "God is love," do I avoid the reality of judgment?',
    'The one thing I will do this week (for example: read John 5:24 and Rom 6:23 and write one sentence "I have passed from death to life because..."):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
