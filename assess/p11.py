# 第十一部「基督論」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L68', [
    ('腓2:7「虛己」，本課怎麼說祂的方式？', ['去掉神性', '「取了」奴僕的形像，不是「去掉」——祂沒有變少，祂加上了', '變成天使', '假裝成人'], 1,
     '所以捨己不是把自己拿掉，是把自己放到僕人的位置上。'),
    ('約1:14「住在我們中間」原文的意思是什麼？', ['路過', '支搭帳棚——祂沒有要我爬上去，祂搬過來了', '短暫探訪', '住在殿裡'], 1,
     '呼應會幕；神不是搬到人的隔壁，是搬進人的中間。'),
    ('「神明下凡」與「道成肉身」最大的差別在哪？', ['沒有差別', '道成肉身是神真實地成為人，永遠保有人性，復活的祂有骨有肉，現今坐在父右邊的是一位受過傷的人', '神明下凡更真實', '道成肉身只是象徵'], 1,
     '來2:14,17 祂親自成了血肉之體，凡事與弟兄相同。'),
    ('為什麼不能只差一位天使來？', ['天使不夠有力', '因為要救人，救主必須真正成為人（來2:17）；天使不是人的代表', '天使不願意', '沒有天使'], 1,
     '提前3:16 敬虔的奧祕：神在肉身顯現。'),
], ('我心中的神，是遠遠的，還是「搬過來」的？',
    '我是否把「捨己」理解成「把自己拿掉」？',
    '這週我要做的一件事（例如：讀約1:14 與腓2:5-8，用一句話寫下「祂搬過來了，所以我……」）：'), [
    ('"Emptied himself" (Phil 2:7): how does the lesson describe his way?', ['Removed his deity', '"Took" the form of a servant, not "removed" anything: he did not become less, he added', 'Became an angel', 'Pretended to be human'], 1,
     'So self-denial is not removing myself but placing myself in the servant\'s position.'),
    ('What does "dwelt among us" (John 1:14) mean in the original?', ['Passed by', 'Pitched his tent: he did not ask me to climb up, he moved over', 'A brief visit', 'Lived in the temple'], 1,
     'It echoes the tabernacle; God did not move next door but into the middle of us.'),
    ('What is the biggest difference between "a god descending" and "the Word became flesh"?', ['No difference', 'The Incarnation is God truly becoming man and keeping humanity forever; the risen Lord has flesh and bones, and the one now at the Father\'s right hand is a wounded man', 'A god descending is more real', 'The Incarnation is only symbolic'], 1,
     'Heb 2:14, 17: he himself took flesh and blood and was made like his brothers in every way.'),
    ('Why could God not just send an angel?', ['Angels are not strong enough', 'To save people, the Saviour must truly become human (Heb 2:17); angels do not represent humanity', 'Angels were unwilling', 'There are no angels'], 1,
     '1 Tim 3:16: the mystery of godliness: God manifested in the flesh.'),
], ('Is the God in my mind far away, or one who "moved over"?',
    'Do I understand "self-denial" as "removing myself"?',
    'The one thing I will do this week (for example: read John 1:14 and Phil 2:5-8 and write one sentence "He moved over, so I..."):'))

mk('L69', [
    ('童女懷孕的根據是什麼？', ['賽7:14 的一個有爭議的字', '太1 與路1 的敘述明說——不是一個有爭議的字，這讓教義更穩', '傳說', '教會傳統'], 1,
     '太1:18,20；路1:34-35「我沒有出嫁，怎麼有這事呢」。'),
    ('耶穌「無罪」的意思是什麼？', ['祂對試探免疫', '祂在真實的試探中站住，不是免疫；祂在曠野餓了四十天，真的餓', '祂沒有人性', '祂沒有被試探'], 1,
     '來4:15；太4:1-4。'),
    ('「被試探」與「犯罪」的關係？', ['被試探就是罪', '被試探不是罪；成熟不是不再被試探，是在試探中站住', '成熟的人不被試探', '試探來自神'], 1,
     '耶穌凡事受過試探，與我們一樣，只是沒有犯罪。'),
    ('林後5:21 說祂的無罪帶給我們什麼？', ['祂的無罪只留在祂身上', '祂的無罪不留在自己身上：那無罪的替我成為罪，好叫我在祂裡面成為神的義', '我們也變得無罪可以自誇', '只是象徵'], 1,
     '「聖人無過」與「基督無罪」不同：祂的無罪是為我們。'),
], ('我是否把「被試探」當成「我已經犯罪」？',
    '當我被試探時，我知道可以向一位「也曾被試探」的大祭司求助嗎？',
    '這週我要做的一件事（例如：下次被試探時，讀來4:15-16 並向祂說出來）：'), [
    ('What is the basis of the virgin conception?', ['A disputed word in Isa 7:14', 'The explicit narratives of Matt 1 and Luke 1, not a disputed word: this makes the doctrine steadier', 'Legend', 'Church tradition'], 1,
     'Matt 1:18, 20; Luke 1:34-35, "how will this be, since I am a virgin?"'),
    ('What does "sinless" mean for Jesus?', ['He was immune to temptation', 'He stood firm in real temptation, not immune: he fasted forty days in the wilderness and was truly hungry', 'He had no humanity', 'He was not tempted'], 1,
     'Heb 4:15; Matt 4:1-4.'),
    ('What is the relation between being tempted and sinning?', ['Being tempted is sin', 'Being tempted is not sin; maturity is not no longer being tempted but standing in temptation', 'Mature people are not tempted', 'Temptation comes from God'], 1,
     'Jesus was tempted in every way as we are, yet without sin.'),
    ('What does 2 Cor 5:21 say his sinlessness gives us?', ['His sinlessness stays with him alone', 'His sinlessness does not stay with himself: the sinless one became sin for me, that in him I might become the righteousness of God', 'We too become sinless and can boast', 'Merely symbolic'], 1,
     '"A sage without fault" is different from "Christ sinless": his sinlessness is for us.'),
], ('Do I treat "being tempted" as "I have already sinned"?',
    'When I am tempted, do I know I can ask for help from a high priest who "was also tempted"?',
    'The one thing I will do this week (for example: next time I am tempted, read Heb 4:15-16 and tell him):'))

mk('L70', [
    ('本課說耶穌的位格是什麼？', ['半神半人', '完全的神與完全的人，在一個位格裡——不混亂、不改變、不分開、不離散', '神多一點', '人多一點'], 1,
     '迦克墩（451年）；西2:9；提前2:5。'),
    ('為什麼這條界線必須守住？', ['神學家喜歡精確', '若少了任何一半，祂就救不了你：不是神，沒有能力救贖；不是人，不能代表人', '為了辯論得勝', '為了傳統'], 1,
     '教義的精確是為了保護「祂真的救得了我」。'),
    ('路2:52「耶穌的智慧身量漸漸增長」與可13:32「子也不知道」，說明什麼？', ['祂不是神', '祂真實的人性有成長與限制，而不減損祂完全的神性', '經文互相矛盾', '祂在假裝'], 1,
     '約19:28「我渴了」——祂真的是人；約20:28 多馬說「我的主！我的神！」。'),
    ('面對「不完全懂的奧祕」，本課建議的態度是？', ['強作解釋', '學習迦克墩的誠實——劃出界線，而不強作解釋', '放棄相信', '用教義壓別人'], 1,
     '我要用教義去保護每一個人來到這位又是神、又是人的救主面前。'),
], ('我心中的耶穌，是不是偏向「像神」或「像人」其中一半？',
    '我是否曾用教義的知識壓過別人，而不是保護人來到祂面前？',
    '這週我要做的一件事（例如：讀約20:28 與約19:28，各寫一句「祂是神」與「祂是人」的見證）：'), [
    ('What does the lesson say is the person of Jesus?', ['Half God, half man', 'Fully God and fully man in one person: without confusion, change, division or separation', 'More God', 'More man'], 1,
     'Chalcedon (AD 451); Col 2:9; 1 Tim 2:5.'),
    ('Why must this boundary be held?', ['Theologians like precision', 'If either half were missing he could not save you: not God, no power to redeem; not man, cannot represent people', 'To win debates', 'For tradition'], 1,
     'Doctrinal precision protects "he truly can save me."'),
    ('What do Luke 2:52, "Jesus increased in wisdom," and Mark 13:32, "nor the Son," show?', ['He is not God', 'His real humanity had growth and limits, without diminishing his full deity', 'The texts contradict', 'He was pretending'], 1,
     'John 19:28 "I thirst": he is truly human; John 20:28 Thomas says "My Lord and my God."'),
    ('What attitude does the lesson recommend toward mysteries I do not fully understand?', ['Force an explanation', 'Learn Chalcedon\'s honesty: draw the boundaries without forcing an explanation', 'Give up believing', 'Use doctrine to press others'], 1,
     'I use doctrine to protect everyone coming to this Saviour who is both God and man.'),
], ('Does the Jesus in my mind lean toward being only "like God" or only "like man"?',
    'Have I used doctrinal knowledge to press others instead of protecting them in coming to him?',
    'The one thing I will do this week (for example: read John 20:28 and John 19:28 and write one sentence each of "he is God" and "he is man"):'))

mk('L71', [
    ('耶穌作為「先知」與舊約先知的差別是什麼？', ['沒有差別', '祂不是最新的一句，是最終的一句', '祂的預言更準', '祂只重複先知的話'], 1,
     '來1:1-2；那最重要的一句話有名字。'),
    ('「我告訴你們」（太5:21-22）說明什麼？', ['耶穌在引用別人', '是只有祂能說的話；一切屬靈權柄都是傳話的權柄，不是說話的權柄', '這是修辭', '只是個人意見'], 1,
     '太7:28-29 他教訓人正像有權柄的人；約12:49 我沒有憑著自己講。'),
    ('申13:2-3 說應驗了就是出於神嗎？', ['是', '不是——應驗不等於出於神；判準不是「準不準」，是「它把人帶向誰」', '看對方的職分', '看人數'], 1,
     '凡是不能被檢驗的「神告訴我」，都不必聽。'),
    ('我期待神說新的話，本課怎麼提醒？', ['要多求新話', '我期待的不是新的話，是更深地認識那最後的話', '新話更重要', '已經不需要聽'], 1,
     '來2:1 所以我們當越發鄭重所聽見的道。'),
], ('我平常聽「神告訴我」，是不是有檢驗的標準？',
    '我是否更想要「新的話」，勝過深入認識「那最後的話」？',
    '這週我要做的一件事（例如：讀來1:1-2 與路4:18-21，寫一句「祂是最終的一句，所以我……」）：'), [
    ('What is the difference between Jesus as "prophet" and the Old Testament prophets?', ['No difference', 'He is not the newest word but the final word', 'His prophecies are more accurate', 'He only repeats the prophets'], 1,
     'Heb 1:1-2; the most important sentence has a name.'),
    ('What does "but I say to you" (Matt 5:21-22) show?', ['Jesus is quoting others', 'Words only he can say; all spiritual authority is authority to pass on a word, not to speak one', 'A rhetorical device', 'Just personal opinion'], 1,
     'Matt 7:28-29: he taught as one with authority; John 12:49: I have not spoken on my own.'),
    ('Does Deut 13:2-3 say fulfilment means it is from God?', ['Yes', 'No: fulfilment does not mean it is from God; the test is not "accuracy" but "whom it leads people to"', 'Depends on the speaker\'s office', 'Depends on numbers'], 1,
     'Any "God told me" that cannot be tested need not be heeded.'),
    ('I long for God to speak new words. What does the lesson remind?', ['Pray for more new words', 'What I look for is not new words but a deeper knowledge of that last word', 'New words matter more', 'No need to listen now'], 1,
     'Heb 2:1: we must pay much closer attention to what we have heard.'),
], ('When I hear "God told me," do I have a standard for testing it?',
    'Do I want "new words" more than deeper knowledge of "that last word"?',
    'The one thing I will do this week (for example: read Heb 1:1-2 and Luke 4:18-21 and write one sentence "He is the final word, so I..."):'))

mk('L72', [
    ('本課說耶穌作祭司的特別之處是什麼？', ['祂天天獻祭', '祂既是祭司，也是祭物；一次獻上，永遠完成', '祂不獻祭', '祂只是祭司'], 1,
     '來10:11-14；來7:26-27。'),
    ('祭司「天天站著」，而基督「坐下」說明什麼？', ['基督偷懶', '祭司站著因為工作做不完；基督獻了一次就坐下，因為工作完成了', '基督不做事', '坐下表示休息'], 1,
     '我還站著，是因為我以為還有一份沒交；而那份已經交了。'),
    ('「父很憤怒，子攔在中間求情」這個說法，本課怎麼看？', ['完全正確', '不是——十字架不是耶穌保護我不被父打，是父自己差祂來的（約壹4:10；約3:16）', '部分正確', '聖經這樣說'], 1,
     '賽53:6,10 是耶和華定意；不是我們愛神，乃是神愛我們。'),
    ('「贖價」已經付了，付的人是誰？', ['我自己', '不是我——是祂；可10:45 人子來是要捨命，作多人的贖價', '教會', '天使'], 1,
     '所以我可以不再用表現去補上一份已經付清的帳。'),
], ('我是否仍覺得「還有一份沒交」，所以站著不敢坐下？',
    '我心裡的父，是不是那位「需要被說服」的父？',
    '這週我要做的一件事（例如：讀來10:12-14，在「坐下」一詞旁寫下我今天可以放下的一件功課）：'), [
    ('What is special about Jesus as priest in this lesson?', ['He offers sacrifices daily', 'He is both priest and sacrifice; offered once, finished for ever', 'He does not offer sacrifice', 'He is only a priest'], 1,
     'Heb 10:11-14; Heb 7:26-27.'),
    ('Priests "stand daily" while Christ "sat down." What does this show?', ['Christ was lazy', 'Priests stand because the work is never done; Christ sat down after one offering because the work is finished', 'Christ does nothing', 'Sitting means rest'], 1,
     'I am still standing because I think one portion is unpaid; and that portion has been paid.'),
    ('"The Father is furious and the Son stands between pleading." How does the lesson see this?', ['Entirely right', 'No: the cross is not Jesus protecting me from being struck by the Father; the Father himself sent him (1 John 4:10; John 3:16)', 'Partly right', 'The Bible says so'], 1,
     'Isa 53:6, 10: it was the Lord\'s will; not that we loved God but that he loved us.'),
    ('The "ransom" has been paid. Who paid it?', ['I did', 'Not I: he did; Mark 10:45, the Son of Man came to give his life as a ransom for many', 'The church', 'Angels'], 1,
     'So I need not make up by performance a bill already paid.'),
], ('Do I still feel "one part is unpaid" so I stand and dare not sit?',
    'Is the Father in my heart the one who "needs to be persuaded"?',
    'The one thing I will do this week (for example: read Heb 10:12-14 and beside "sat down" write one task I can lay down today):'))

mk('L73', [
    ('本課說基督作王的「已然與未然」是什麼？', ['只是已然', '祂已經作王，而祂的仇敵尚未全被踐踏——兩句都是聖經說的', '只是未然', '祂還要等人封王'], 1,
     '太28:18；林前15:25-26；來2:8「只是如今我們還不見萬物都服他」。'),
    ('「讓耶穌作王」是我把王位給祂嗎？', ['是', '不是——是我認出祂本來就是王；祂的王權不因我的承認而增減', '只有我決定', '要先投票'], 1,
     '西1:13 我已經被遷到祂愛子的國裡了，不是在申請入境。'),
    ('林前15:26「儘末了所毀滅的仇敵就是死」說明什麼？', ['死已經消失', '死還在，所以仗還沒打完；我現在的處境不是信心的失敗', '死是友', '死不重要'], 1,
     '已然與未然並存。'),
    ('神的國怎麼擴張？（啟5:5-6）', ['靠壓過別人', '約翰聽見的是獅子，看見的是被殺的羔羊——不是靠掌握權力', '靠人數', '靠影響力'], 1,
     '約18:36 我的國不屬這世界。'),
], ('我是在「申請入境」，還是活在已被遷入的國裡？',
    '當世界還亂著時，我是否把它當成我信心的失敗？',
    '這週我要做的一件事（例如：讀西1:13 與林前15:25-26，說「祢已經作王」，並交出一件我還想掌控的事）：'), [
    ('What does the lesson mean by Christ\'s kingship "already and not yet"?', ['Only already', 'He already reigns and his enemies are not yet all under his feet: both are what Scripture says', 'Only not yet', 'He still waits to be crowned'], 1,
     'Matt 28:18; 1 Cor 15:25-26; Heb 2:8, "at present we do not yet see everything in subjection to him."'),
    ('Is "letting Jesus be king" me giving him the throne?', ['Yes', 'No: I recognise that he is already king; his kingship is not increased or decreased by my acknowledgment', 'Only I decide', 'We must vote first'], 1,
     'Col 1:13: I have already been transferred into his beloved Son\'s kingdom; I am not applying for entry.'),
    ('What does 1 Cor 15:26, "the last enemy to be destroyed is death," show?', ['Death has vanished', 'Death is still here, so the battle is not over; my present situation is not a failure of faith', 'Death is a friend', 'Death does not matter'], 1,
     'Already and not yet coexist.'),
    ('How does God\'s kingdom expand (Rev 5:5-6)?', ['By overpowering others', 'John heard a lion and saw a slain lamb: not by seizing power', 'By numbers', 'By influence'], 1,
     'John 18:36: my kingdom is not of this world.'),
], ('Am I "applying for entry," or living in the kingdom I have already been moved into?',
    'When the world is still in chaos, do I treat it as a failure of my faith?',
    'The one thing I will do this week (for example: read Col 1:13 and 1 Cor 15:25-26, say "you already reign," and hand over one thing I still want to control):'))

mk('L74', [
    ('林前15:14,17 說若基督沒有復活，結果是什麼？', ['沒有影響', '我們所信的便是徒然，我們仍在罪裡', '只是失去盼望', '教會會更好'], 1,
     '林前15:19 若只在今生有指望，就比眾人更可憐。'),
    ('「十字架付了帳，復活是那張收據」是什麼意思？', ['復活與十字架無關', '若祂還在墳墓裡，就不知道那筆帳有沒有被接受——祂出來了（羅4:25）', '復活是獎賞', '復活是象徵'], 1,
     '羅1:4；徒17:31。'),
    ('「靈性的身體」（林前15:44）的中心詞是什麼？', ['靈', '身體——聖經沒有說我會變成沒有身體的靈，它說我會站起來', '性', '靈魂不滅'], 1,
     '路24:39 摸我看看！魂無骨無肉，你們看，我是有的。'),
    ('我感覺不到「新生命」，本課怎麼說？', ['我沒有重生', '新生命的根據是一件發生過的事，不是我的感受；感覺會上上下下，墳墓一直是空的', '要更努力感受', '重生是情緒'], 1,
     '羅6:4 使我們藉著洗禮歸入死，和祂一同埋葬，叫我們行事為人有新生的樣式。'),
], ('我的信心，是建立在「感覺」，還是「一個空墳墓」上？',
    '我對「身體復活」的盼望，是否被「靈魂上天堂」的想法取代了？',
    '這週我要做的一件事（例如：讀林前15:3-8，把「見證人名單」抄一遍，為「空墳墓」感謝神）：'), [
    ('1 Cor 15:14, 17 say that if Christ has not been raised, what follows?', ['No effect', 'Our faith is in vain and we are still in our sins', 'Only hope is lost', 'The church would be better'], 1,
     '1 Cor 15:19: if in this life only we hope, we are of all people most to be pitied.'),
    ('What does "the cross paid the bill; the resurrection is the receipt" mean?', ['The resurrection is unrelated to the cross', 'If he were still in the tomb we would not know whether the payment was accepted: he came out (Rom 4:25)', 'The resurrection is a reward', 'The resurrection is a symbol'], 1,
     'Rom 1:4; Acts 17:31.'),
    ('What is the key word in "spiritual body" (1 Cor 15:44)?', ['Spiritual', 'Body: Scripture does not say I become a bodiless spirit; it says I will stand up', 'Nature', 'Immortality of the soul'], 1,
     'Luke 24:39: touch me and see; a spirit does not have flesh and bones as you see that I have.'),
    ('I cannot feel "new life." What does the lesson say?', ['I am not born again', 'The ground of new life is an event that happened, not my feelings; feelings rise and fall, and the tomb has always been empty', 'Try harder to feel', 'Rebirth is emotion'], 1,
     'Rom 6:4: we were buried with him by baptism into death so that we too might walk in newness of life.'),
], ('Is my faith built on "feelings" or on "an empty tomb"?',
    'Has my hope of "bodily resurrection" been replaced by the idea of "souls going to heaven"?',
    'The one thing I will do this week (for example: read 1 Cor 15:3-8, copy the list of witnesses, and thank God for the empty tomb):'))

mk('L75', [
    ('升天是不是「祂走了」？', ['是', '不是，祂換了位置；祂在那個位置上做的第一件事是替我禱告', '祂離開了世界', '祂不再管我們'], 1,
     '來7:25；羅8:34。'),
    ('來7:25「他都能拯救到底」的理由是什麼？', ['因為我持守得好', '「因為他是長遠活著，替他們祈求」——保證不在我的持守能力上', '因為我禱告多', '因為教會代禱'], 1,
     '我禱告不出來的時候，上面有人替我說，裡面也有人替我嘆息。'),
    ('約16:7「我去是與你們有益的」指什麼？', ['祂離開對我們有益，因為聖靈要來', '祂不關心我們', '祂不喜歡門徒', '祂要隱藏'], 0,
     '祂升天、聖靈降臨（徒2:33），祂的同在藉聖靈臨到每一個人；徒1:8 要得著能力作見證。'),
    ('「祖先在天上看顧」與「基督現今代求」差在哪？', ['沒有差別', '基督現今活著、坐在父右邊，替我們祈求，身上有釘痕；那是一位為我死、為我祈求的救主', '祖先更近', '兩者一樣'], 1,
     '來4:14-16；那位替我祈求的，身上有釘痕。'),
], ('我的時間軸上，是否還有「祂不在」的空白？',
    '我禱告不出來時，我是否忘了上面有人替我祈求？',
    '這週我要做的一件事（例如：讀羅8:34 與來7:25，睡前說「祢現今替我祈求」）：'), [
    ('Is the ascension "he has left"?', ['Yes', 'No, he changed position; the first thing he does there is pray for me', 'He left the world', 'He no longer cares'], 1,
     'Heb 7:25; Rom 8:34.'),
    ('What is the reason for "he is able to save to the uttermost" (Heb 7:25)?', ['Because I hold on well', '"Because he always lives to make intercession for them": the guarantee is not in my ability to hold on', 'Because I pray a lot', 'Because the church intercedes'], 1,
     'When I cannot pray, someone above speaks for me and someone within groans for me.'),
    ('What does John 16:7, "it is to your advantage that I go away," refer to?', ['His leaving is to our advantage because the Spirit will come', 'He does not care about us', 'He does not like the disciples', 'He will hide'], 0,
     'His ascension and the Spirit\'s coming (Acts 2:33): his presence reaches every person by the Spirit; Acts 1:8: power to witness.'),
    ('How do "ancestors watching over us from heaven" and "Christ interceding now" differ?', ['No difference', 'Christ now lives, seated at the Father\'s right hand, interceding for us, with the nail marks on him: a Saviour who died for me and pleads for me', 'Ancestors are nearer', 'The two are the same'], 1,
     'Heb 4:14-16; the one who pleads for me bears the nail marks.'),
], ('On my timeline, is there still an empty gap where "he is absent"?',
    'When I cannot pray, do I forget someone above is interceding for me?',
    'The one thing I will do this week (for example: read Rom 8:34 and Heb 7:25 and say at bedtime "you are interceding for me now"):'))

mk('L76', [
    ('徒1:11 說耶穌怎樣再來？', ['隱祕地', '怎樣往天上去，還要怎樣來', '在人心裡', '只是比喻'], 1,
     '那位曾經來過的，還要再來。'),
    ('本課對「主再來的時間表」是什麼態度？', ['推算日期', '沒有人知道，連子也不知道，聖經給的不是時間表，是姿態：警醒、預備、忠心', '不必談', '用來嚇人'], 1,
     '太24:36,42,44；講再來的目的是安慰與聖潔（帖前4:18；約壹3:3）。'),
    ('帖前4:13,16-18 為什麼要講再來？', ['嚇唬不信的人', '為了安慰一群剛失去親人的人', '預測日期', '分別真假信徒'], 1,
     '所以你們當用這些話彼此勸慰。'),
    ('加2:20「現在活著的不再是我」，我到哪裡去了？', ['我消失了', '「不再是我」是指主權，不是指存在；我如今在肉身活著，我還在相信，我還在被愛', '我變成基督', '我不再有感覺'], 1,
     '跟隨祂不是把自己弄不見，是換一個人作主，而我還在那裡。'),
], ('主再來這件事，在我心裡主要是恐嚇，還是安慰？',
    '我是否把「不再是我」誤解成「我消失了」？',
    '這週我要做的一件事（例如：讀帖前4:13-18，用這段話安慰一位正在哀傷的人）：'), [
    ('How does Acts 1:11 say Jesus will return?', ['Secretly', 'In the same way as he went into heaven', 'In people\'s hearts', 'Only a metaphor'], 1,
     'The one who came will come again.'),
    ('What is the lesson\'s attitude toward a timetable for the Lord\'s return?', ['Calculate dates', 'No one knows, not even the Son; Scripture gives not a timetable but a posture: watch, be ready, be faithful', 'No need to speak of it', 'Use it to frighten'], 1,
     'Matt 24:36, 42, 44; the purpose of speaking of the return is comfort and holiness (1 Thess 4:18; 1 John 3:3).'),
    ('Why does 1 Thess 4:13, 16-18 speak of the return?', ['To frighten unbelievers', 'To comfort people who had just lost loved ones', 'To predict dates', 'To separate true and false believers'], 1,
     '"Therefore encourage one another with these words."'),
    ('"It is no longer I who live" (Gal 2:20): where did I go?', ['I disappeared', '"No longer I" refers to lordship, not existence; I now live in the flesh, I still believe, I am still loved', 'I became Christ', 'I no longer feel'], 1,
     'Following him is not making myself vanish but changing who is Lord, and I am still there.'),
], ('Is the Lord\'s return in my heart mainly a threat or a comfort?',
    'Do I misread "no longer I" as "I disappear"?',
    'The one thing I will do this week (for example: read 1 Thess 4:13-18 and use it to comfort someone grieving):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
