# 第五部「神論」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L26', [
    ('本課說神的「可知」與「不可測」是什麼關係？', ['只能擇一', '兩件同時成立：可以被真實地認識，卻永遠不能被窮盡地認識', '可知只對學者，不可測對一般人', '不可測所以不必認識'], 1,
     '否認前者，福音無法傳；否認後者，神被縮小成我腦中的偶像（約1:18；羅11:33）。'),
    ('詩50:21「你想我恰和你一樣」警告我們什麼？', ['神與人完全相同', '把神想像成跟我一樣，就是偶像；腦中的神若與耶穌不像，錯的是我腦中的神', '神不願被認識', '不要想像任何事'], 1,
     '神可以真實被認識，是因為祂主動開口，並在耶穌裡將祂表明出來。'),
    ('申29:29 給我們面對「隱祕的事」的態度是什麼？', ['一定要想通', '承認那是屬神的，回頭去做那件已經明顯、好叫我們遵行的事', '放棄讀經', '用推理填補'], 1,
     '我可以說「我不知道」，而仍然敬拜。'),
    ('下列哪一句最符合耶9:24 的誇口？', ['誇我的聰明', '誇我認識耶和華，知道祂喜悅施行慈愛、公平和公義', '誇我的財富', '誇我的神學'], 1,
     '認識神不是掌握資料，而是認識祂的性情。'),
], ('我腦中的神，與耶穌的樣子有哪些不同？',
    '我有哪一個不明白的事，其實是「隱祕的事」，我卻一直想用推理填滿？',
    '這週我要做的一件事（例如：把一個不明白的問題交給神，並做一件已經明顯的事）：'), [
    ('How does the lesson relate God\'s knowability and incomprehensibility?', ['Only one can be true', 'Both are true together: he can be truly known but never exhaustively known', 'Knowability is for scholars, incomprehensibility for ordinary people', 'Because he is incomprehensible there is no need to know him'], 1,
     'Deny the first and the gospel cannot be preached; deny the second and God is shrunk into an idol in my head (John 1:18; Rom 11:33).'),
    ('What does Ps 50:21, "you thought that I was just like you," warn us of?', ['God is exactly like humans', 'Imagining God as like me is idolatry; if the God in my head does not look like Jesus, the wrong one is the God in my head', 'God does not want to be known', 'Do not imagine anything'], 1,
     'God can be truly known because he spoke first and made himself known in Jesus.'),
    ('What attitude toward "secret things" does Deut 29:29 give us?', ['Figure them out at all costs', 'Admit they belong to God and return to doing what is already revealed, that we may obey', 'Give up reading Scripture', 'Fill the gaps with reasoning'], 1,
     'I can say "I do not know" and still worship.'),
    ('Which best matches the boasting of Jer 9:24?', ['Boasting of my intelligence', 'Boasting that I know the Lord, who delights in steadfast love, justice and righteousness', 'Boasting of my wealth', 'Boasting of my theology'], 1,
     'Knowing God is not mastering facts but knowing his character.'),
], ('In what ways does the God in my head differ from Jesus?',
    'Which question I do not understand is really a "secret thing" that I keep trying to fill with reasoning?',
    'The one thing I will do this week (for example: hand one unanswered question to God and do one thing already made plain):'))

mk('L27', [
    ('本課「神不需要你，而祂仍然要你」兩句話必須同時成立，為什麼？', ['兩句互相矛盾', '拿掉前一句，恩典變成交易；拿掉後一句，神變成冷漠', '只有第一句重要', '只有第二句重要'], 1,
     '徒17:24-25；羅11:35。我的事奉不是供應神，是回應神。'),
    ('瑪3:6「祂是不改變的，所以雅各之子沒有滅亡」說明不變性的意思是什麼？', ['神像石頭沒有反應', '神的本性不變質、應許不跳票、愛不忽冷忽熱——不變不是不動，是不會變質', '神不聽禱告', '神沒有情感'], 1,
     '太陽不會因為你今天心情不好就換一顆，這不叫太陽冷漠。'),
    ('「自有永有」（出3:14）首先告訴我們什麼？', ['神的名字不能念', '神的存在不倚靠任何人事物，祂是自存的', '神需要人敬拜才存在', '神隨著時代改變'], 1,
     '羅11:35「誰是先給了他，使他後來償還呢？」我手上一切可以拿出來的，都是先被給的。'),
    ('本課如何看待「我的價值」？', ['綁在我的產出上', '不綁在產出上；功能停止，位置不動', '看別人的評價', '看教會的職位'], 1,
     '我還在，不是因為我撐住了，是因為祂沒有改變。'),
], ('我是否常覺得「神需要我的服事」，或「我的價值要靠產出來證明」？',
    '當我功能停下來（生病、失業、退休）時，我怎麼看自己？',
    '這週我要做的一件事（例如：安靜十分鐘，對神說「我什麼也不做，祢仍然要我」）：'), [
    ('Why must "God does not need you, yet he still wants you" both be true?', ['They contradict each other', 'Remove the first and grace becomes a transaction; remove the second and God becomes cold', 'Only the first matters', 'Only the second matters'], 1,
     'Acts 17:24-25; Rom 11:35. My service does not supply God; it responds to him.'),
    ('Mal 3:6, "I do not change; therefore you are not consumed," shows what immutability means?', ['God is unresponsive like a stone', 'God\'s nature does not deteriorate, his promises do not default, his love is not hot and cold: unchanging is not motionless but undeteriorating', 'God does not hear prayer', 'God has no emotions'], 1,
     'The sun is not swapped for another because you are in a bad mood today; that is not coldness in the sun.'),
    ('What does "I AM WHO I AM" (Exod 3:14) first tell us?', ['His name must not be spoken', 'His existence depends on nothing and no one; he is self-existent', 'God needs worship in order to exist', 'God changes with the times'], 1,
     'Rom 11:35, "Who has first given to him that he might be repaid?" Whatever I can offer was first given to me.'),
    ('How does the lesson see "my worth"?', ['Tied to my output', 'Not tied to output; when function stops, position does not move', 'By others\' opinion', 'By my church position'], 1,
     'I am still here not because I held on but because he has not changed.'),
], ('Do I often feel "God needs my service" or that "my worth must be proven by output"?',
    'When my function stops (illness, job loss, retirement), how do I see myself?',
    'The one thing I will do this week (for example: sit ten quiet minutes and say to God "I do nothing, and you still want me"):'))

mk('L28', [
    ('來4:13 與 來4:16 為什麼必須連著讀？', ['它們說的是兩件不相干的事', '神完全知道我，結論不是「你逃不掉」，而是「所以可以坦然無懼地來」', '前者是警告，後者是撤回警告', '只有後者重要'], 1,
     '全知、全能、無所不在，聖經給的結論是坦然無懼。'),
    ('本課說「全知＝命定」是誤解，正解是？', ['神替我選', '神知道我會怎麼選，不等於祂替我選；知道不是原因', '神不知道未來', '人沒有選擇'], 1,
     '全能是「都隨自己的意旨行事」（詩115:3），不是「能實現任何用字組成的句子」；神在每一處，但每一處都不是神。'),
    ('詩139:23「求你鑒察我」說明什麼？', ['神的知道是監視', '祂的知道是認得，我可以主動邀請祂鑒察', '我應該隱藏', '禱告不需要誠實'], 1,
     '祂看見全部，然後叫我過來。'),
    ('神「凡事都能」，那我求的沒有成，本課怎麼看？', ['神不夠力', '祂能行祂一切所喜悅的；祂所喜悅的不一定是我所要的，這仍然是好的', '我信心不夠', '神忘記了'], 1,
     '只有神是全知的；我永遠不用「神告訴我」去指揮任何人的人生。'),
], ('神完全知道我最不堪的樣子，我是躲開，還是坦然來？',
    '我是否曾把「神知道」或「神允許」當成替別人受的苦下的結論？',
    '這週我要做的一件事（例如：用詩139:23-24 禱告，並把一件不敢說的事帶到施恩的寶座前）：'), [
    ('Why must Heb 4:13 and Heb 4:16 be read together?', ['They speak of two unrelated things', 'God knows me fully, and the conclusion is not "you cannot escape" but "so come boldly"', 'The first is a warning, the second withdraws it', 'Only the second matters'], 1,
     'Of omniscience, omnipotence and omnipresence, Scripture\'s conclusion is boldness.'),
    ('The lesson says "omniscience = predestination" is a misunderstanding. What is the correct view?', ['God chooses for me', 'God knowing what I will choose is not God choosing for me; knowing is not the cause', 'God does not know the future', 'People have no choice'], 1,
     'Omnipotence is "does whatever he pleases" (Ps 115:3), not "can do any sentence made of words"; God is in every place, but not every place is God.'),
    ('What does Ps 139:23, "search me," show?', ['God\'s knowing is surveillance', 'His knowing is acquaintance, and I may invite his searching', 'I should hide', 'Prayer need not be honest'], 1,
     'He sees everything, then calls me to come.'),
    ('God can do all things, yet what I asked did not come. How does the lesson see it?', ['God lacks power', 'He does all he pleases; what pleases him may not be what I want, and that is still good', 'My faith was too weak', 'God forgot'], 1,
     'Only God is omniscient; I must never use "God told me" to direct anyone\'s life.'),
], ('God knows me at my worst. Do I hide, or come boldly?',
    'Have I ever turned "God knows" or "God allowed it" into a verdict on someone else\'s suffering?',
    'The one thing I will do this week (for example: pray Ps 139:23-24 and bring one unspoken thing to the throne of grace):'))

mk('L29', [
    ('本課說「聖潔」的第一個意思是什麼？', ['祂很嚴格', '祂與我們不一樣', '祂的道德檢查表', '祂的懲罰'], 1,
     '次序不可顛倒：與眾不同在前，道德純潔在後。遇見聖潔的反應是俯伏（賽6:5）。'),
    ('何11:9「因我是神，並非世人，是你們中間的聖者」，這個「不一樣」的第一個表現是？', ['祂更嚴厲地懲罰', '祂不像人一樣，用毀滅來回應被辜負', '祂不再與人親近', '祂拒絕罪人'], 1,
     '聖潔的神願意與人有關係，正是因為祂是聖者（太9:13）。'),
    ('賽6:6-7 的炭怎麼到以賽亞口上？', ['以賽亞爬上去取', '從祭壇上被拿過來', '他自己燒的', '天使丟下'], 1,
     '潔淨是從祭壇來的，炭是被拿過來的，不是我爬上去拿的。'),
    ('「分別為聖」在約17:15,18 的方向是什麼？', ['被隔開、遠離世界', '被差進世界，不是被隔開來', '只留在教會', '拒絕與人往來'], 1,
     '分別是為了被差進去。我也永遠不用「你不夠聖潔」評斷任何人。'),
], ('「聖潔」二字讓我想到的是被控告，還是被接納？',
    '我是否曾用「你不夠聖潔」去要求或評斷別人？',
    '這週我要做的一件事（例如：讀賽6:1-8，在「禍哉」與「這炭沾了你的嘴」之間停一停）：'), [
    ('What does the lesson say is the first meaning of "holy"?', ['He is strict', 'He is not like us', 'His moral checklist', 'His punishment'], 1,
     'The order must not be reversed: set-apartness first, moral purity after. The response to meeting holiness is falling down (Isa 6:5).'),
    ('Hos 11:9, "for I am God and not man, the Holy One among you." What is the first expression of this "not like us"?', ['He punishes more severely', 'He does not respond to being betrayed with destruction as humans do', 'He no longer draws near', 'He rejects sinners'], 1,
     'The holy God is willing to be in relationship precisely because he is the Holy One (Matt 9:13).'),
    ('How did the coal get to Isaiah\'s lips in Isa 6:6-7?', ['Isaiah climbed up to take it', 'It was taken from the altar and brought to him', 'He burned it himself', 'An angel dropped it'], 1,
     'Cleansing comes from the altar; the coal was brought, not something I climb up to fetch.'),
    ('What is the direction of "set apart" in John 17:15, 18?', ['Separated and away from the world', 'Sent into the world, not shut off', 'Staying in the church', 'Refusing contact with people'], 1,
     'Set apart in order to be sent. And I must never judge anyone by "you are not holy enough."'),
], ('When I hear "holy," do I think of accusation or of acceptance?',
    'Have I used "you are not holy enough" to demand or judge others?',
    'The one thing I will do this week (for example: read Isa 6:1-8 and pause between "Woe is me" and "this has touched your lips"):'))

mk('L30', [
    ('本課說「一位從不發怒的神」是什麼樣的神？', ['比較有愛', '比較不在乎', '比較溫柔', '比較公平'], 1,
     '愛的相反詞不是忿怒，是冷漠。神的忿怒是對罪堅定的反對，不是情緒失控。'),
    ('出34:6-7 一句話裡的兩半是什麼？', ['憐憫恩典，與萬不以有罪的為無罪', '只有恩典', '只有審判', '憐憫給猶太人、審判給外邦人'], 0,
     '兩半在同一句裡；神不輕易發怒（34:6），也不以有罪的為無罪。'),
    ('神的忿怒最終落在哪裡？', ['在加害者身上', '在十字架上——不在信靠祂的人身上', '在教會身上', '在天使身上'], 1,
     '羅3:25-26 神自己為義，也稱信耶穌的人為義；我的罪沒有被輕輕放過，只是不由我付。'),
    ('羅12:19「不要自己伸冤」，本課說饒恕的意思是什麼？', ['取消加害者的責任', '把報復權交還給神，不是取消加害者的責任', '假裝沒有受傷', '要求加害者道歉'], 1,
     '出3:7 神說「我實在看見了」；我可以放手，因為有一位不會放手。'),
], ('我受過的那個冤，我是否相信神實在看見了？',
    '我是否曾把「和諧」當成指標，而不處理具體的罪？',
    '這週我要做的一件事（例如：把一個放不下的冤寫下來，交還給神，並讀羅12:19）：'), [
    ('What kind of God is "a God who never gets angry," according to the lesson?', ['More loving', 'More indifferent', 'More gentle', 'More fair'], 1,
     'The opposite of love is not wrath but indifference. God\'s wrath is firm opposition to sin, not loss of control.'),
    ('What are the two halves in one sentence in Exod 34:6-7?', ['Merciful and gracious, and by no means clearing the guilty', 'Only grace', 'Only judgment', 'Mercy for Jews, judgment for Gentiles'], 0,
     'Both halves are in one sentence; God is slow to anger (34:6) and does not clear the guilty.'),
    ('Where does God\'s wrath finally fall?', ['On the wrongdoer', 'On the cross, not on those who trust him', 'On the church', 'On the angels'], 1,
     'Rom 3:25-26: God is himself righteous and justifies those who believe in Jesus; my sin was not lightly passed over, only not paid by me.'),
    ('Rom 12:19, "do not take revenge." What does the lesson say forgiveness means?', ['Cancelling the wrongdoer\'s responsibility', 'Handing vengeance back to God, not cancelling the wrongdoer\'s responsibility', 'Pretending I was not hurt', 'Requiring an apology'], 1,
     'In Exod 3:7 God says "I have surely seen"; I can let go because there is One who does not let go.'),
], ('Do I believe God truly saw the wrong done to me?',
    'Have I made "harmony" the measure instead of dealing with specific sin?',
    'The one thing I will do this week (for example: write down one unresolved wrong, hand it back to God, and read Rom 12:19):'))

mk('L31', [
    ('本課說神最完整的自我介紹（出34:6）裡最多的字是什麼？', ['公義', '慈愛', '忿怒', '全能'], 1,
     '這是在金牛犢之後說的；哀3:22-23 是在耶路撒冷成為廢墟之後寫的。'),
    ('希伯來文 chesed（慈愛）在本課怎麼理解？', ['溫暖的感覺', '聖約詞彙——立約者的堅守，即使另一方違約仍守住自己那一邊', '短暫的同情', '只對好人的善意'], 1,
     '祂說了，就不改口；感覺會退潮，承諾不會。'),
    ('路15:20 浪子的父親怎麼做？', ['等兒子先認錯', '相離還遠就看見，動了慈心，跑去抱著他', '拒絕見他', '要他先還債'], 1,
     '接納在前，整理在後。'),
    ('約壹4:10「這就是愛了」，愛的定義在哪裡？', ['在我們對神的愛', '不是我們愛神，是神愛我們，差祂的兒子——十字架', '在傷害過我的人身上', '在我的感覺'], 1,
     '愛的定義在十字架上，不在傷害過我的人身上；這筆帳付清了，不由我付。'),
], ('我是否仍在用表現去爭取一個已經給了我的東西？',
    '我心中對神的愛，是承諾，還是感覺？',
    '這週我要做的一件事（例如：每天讀出34:6，並找出其中一個字對自己說）：'), [
    ('What does the lesson say is the most frequent word in God\'s fullest self-introduction (Exod 34:6)?', ['Justice', 'Loving kindness', 'Wrath', 'Almighty'], 1,
     'This was spoken after the golden calf; Lam 3:22-23 was written after Jerusalem became ruins.'),
    ('How is the Hebrew chesed (loving kindness) understood in this lesson?', ['A warm feeling', 'A covenant word: the covenant-maker\'s steadfastness, keeping his side even when the other party breaks it', 'Brief sympathy', 'Goodwill only toward good people'], 1,
     'He said it, and he does not take it back; feelings ebb, promises do not.'),
    ('What does the father do in Luke 15:20?', ['Waits for his son to confess first', 'Sees him while still far off, is moved with compassion, runs and embraces him', 'Refuses to see him', 'Demands he repay the debt first'], 1,
     'Acceptance first, sorting out after.'),
    ('1 John 4:10, "this is love." Where is love defined?', ['In our love for God', 'Not that we loved God but that he loved us and sent his Son: the cross', 'In the one who hurt me', 'In my feeling'], 1,
     'Love is defined at the cross, not in the one who hurt me; the debt is paid, though not by me.'),
], ('Am I still trying by performance to earn what has already been given to me?',
    'Is my picture of God\'s love a promise, or a feeling?',
    'The one thing I will do this week (for example: read Exod 34:6 daily and speak one of its words to myself):'))

mk('L32', [
    ('本課說聖經怎麼處理「神掌權」與「人負責」？', ['選擇其中一個', '兩條線並排放著，沒有試圖把兩隻手合成一隻，然後叫我們去傳福音', '用邏輯完全解決', '說兩者互相抵消'], 1,
     '徒2:23 一句話裡兩條線：神的定旨、無法之人的手。'),
    ('腓2:12-13 的「因為」說明什麼？', ['神替我做，我不必做', '神在我裡面運行，不是我鬆手的理由，是我出力的理由', '我做得不好神就放棄', '人的努力無用'], 1,
     '是「因為」，不是「雖然」。'),
    ('本課兩個必須守住的界線是什麼？', ['神是罪的作者；被使用就免責', '神絕不是罪的作者；被神使用不等於被神免責', '人是罪的作者；神被免責', '兩者都不必守'], 1,
     '雅1:13-14；賽10:5-15「斧豈可向用斧砍木的自誇呢」。'),
    ('別人對我的苦難說「這是神允許的」，本課的提醒是？', ['接受就好', '苦難的意義只能由當事人自己說；我不替任何人解釋他的傷', '要馬上感恩', '這證明我有罪'], 1,
     '神從來沒有站在傷我的人那一邊；人的惡毀不掉神的計畫（創50:20）。'),
], ('我是否曾為了先解決「掌權與負責」的矛盾，而遲遲不行動？',
    '我是否曾替別人的苦難下過「神的旨意」的結論？',
    '這週我要做的一件事（例如：讀腓2:12-13，做一件我一直推遲的事，並說「我出力，因為祂在運行」）：'), [
    ('How does Scripture handle "God reigns" and "man is responsible," according to the lesson?', ['Chooses one', 'Sets the two lines side by side without trying to merge the two hands into one, then tells us to preach the gospel', 'Resolves it completely by logic', 'Says the two cancel each other'], 1,
     'Acts 2:23 holds two lines in one sentence: God\'s determined plan, and the hands of lawless men.'),
    ('What does the "for" in Phil 2:12-13 show?', ['God does it, I need not', 'God working in me is not a reason to let go but a reason to work', 'If I do badly God gives up', 'Human effort is useless'], 1,
     'It is "for," not "although."'),
    ('What are the two boundaries to hold, in the lesson?', ['God is the author of sin; being used means exemption', 'God is never the author of sin; being used by God does not mean being excused by God', 'Humans are the author of sin; God is excused', 'Neither need be held'], 1,
     'James 1:13-14; Isa 10:5-15, "Shall the axe boast over the one who chops with it?"'),
    ('Someone says of my suffering "God allowed it." What does the lesson remind?', ['Just accept it', 'Only the sufferer can say what suffering means; I do not explain anyone\'s wound for them', 'Give thanks immediately', 'It proves I sinned'], 1,
     'God never stood on the side of the one who hurt me; human evil cannot destroy God\'s plan (Gen 50:20).'),
], ('Have I delayed acting while trying to resolve the contradiction between reigning and responsibility first?',
    'Have I ever drawn a "God\'s will" conclusion about someone else\'s suffering?',
    'The one thing I will do this week (for example: read Phil 2:12-13, do one thing I have put off, and say "I work because he works"):'))

mk('L33', [
    ('本課說神學讀到最後，抵達的是什麼？', ['一個更完整的系統', '一個更深的敬拜', '更多辯論的資料', '更高的職位'], 1,
     '保羅寫完最艱難的三章後，最後一個動作是趴下去（羅11:33-36）。'),
    ('詩73:16-17 的作者怎麼找到答案？', ['更努力思索', '進了神的聖所，思想他們的結局', '離開教會', '放棄信仰'], 1,
     '我可以帶著沒有答案的問題敬拜——詩篇的作者就是這樣做的。'),
    ('「讓神作神，讓人作人」的「讓人作人」是什麼意思？', ['人完全沒有責任', '我可以說「我不知道」而仍敬拜；價值不綁在產出；把我不該扛的放下', '人要掌控一切', '人要自立自強'], 1,
     '讓神作神是把祂該有的還給祂；讓人作人是把不該扛的放下。'),
    ('羅11:36 的三個介係詞「本於、倚靠、歸於」說明什麼？', ['神只是起點', '起點不是我，過程不是我，終點也不是我', '人是過程', '人是終點'], 1,
     '萬有本於祂、倚靠祂、歸於祂；願榮耀歸給祂。'),
], ('這八課裡，哪一個關於神的真理最讓我想俯伏？',
    '我是否曾把神學變成「掌握」，而不是「敬拜」？',
    '這週我要做的一件事（例如：安靜地唸羅11:33-36，然後跪下或俯伏，說「榮耀歸給祢」）：'), [
    ('What does the lesson say theology reaches at the end?', ['A more complete system', 'A deeper worship', 'More material for debate', 'A higher position'], 1,
     'After writing the hardest three chapters, Paul\'s last act was to fall down (Rom 11:33-36).'),
    ('How did the author of Ps 73:16-17 find the answer?', ['Thought harder', 'Entered God\'s sanctuary and considered their end', 'Left the church', 'Gave up the faith'], 1,
     'I can worship with questions that have no answer; that is what the psalmists did.'),
    ('What does "let man be man" mean in "let God be God, let man be man"?', ['Humans have no responsibility', 'I can say "I do not know" and still worship; my worth is not tied to output; I lay down what I should not carry', 'Humans must control everything', 'Humans must be self-reliant'], 1,
     'Letting God be God is giving him back what is his; letting man be man is laying down what I should not carry.'),
    ('What do the three prepositions "from, through, to" in Rom 11:36 show?', ['God is only the beginning', 'The start is not me, the process is not me, and the end is not me', 'Humans are the process', 'Humans are the end'], 1,
     'All things are from him, through him, and to him; to him be the glory.'),
], ('Of these eight lessons, which truth about God most makes me want to bow down?',
    'Have I turned theology into "mastering" rather than "worshipping"?',
    'The one thing I will do this week (for example: read Rom 11:33-36 quietly, then kneel or bow and say "glory to you"):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
