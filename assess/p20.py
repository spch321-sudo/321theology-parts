# 第二十部「無己」自我評量題庫（作者：依各課學員本教義內容出題，答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動各一句提示）。zh 與 en 各一份。
# 格式：{'q':題目, 'o':[選項...], 'a':正確選項索引(0起), 'e':解釋}；選項順序由 build 依固定種子重排
import json, sys

D = {}

D['L125'] = dict(
 zh=dict(
  quiz=[
   dict(q='本課說，「有己」最準確的意思是什麼？', o=['有想法、有個性的自己', '自己要作王——離開人的本位，伸手抓神的位子', '看重自己的健康與界線', '不夠謙虛的外在表現'], a=1,
        e='有己不是「有一個自己」；己是神造的，而且「都甚好」（創1:31）。神要拿回的是那張椅子，不是你。'),
   dict(q='本課說驕傲抓的是神的哪三個位子？', o=['定善惡、審判人、領榮耀', '施恩典、賜智慧、行神蹟', '作王、作祭司、作先知', '創造、保守、更新'], a=0,
        e='定義善惡（創3:5）、審判人（雅4:12）、領受榮耀（但4:30）。'),
   dict(q='有人說「你設界線、照顧自己就是有己」。本課怎麼看？', o=['對，保護自己就是驕傲', '不對；判準是：我是在保護神託付的生命，還是在搶神的寶座', '只有在教會裡才算有己', '界線不重要，順從就好'], a=1,
        e='有想法、有界線、會照顧自己、逃離危險，都不是有己（弗5:29；撒上19:10-12）。逃命不是抓神的位子，伸手報復才是。'),
   dict(q='雅4:6 說「阻擋」驕傲的人，主詞是誰？這帶來什麼提醒？', o=['對方——所以我要打敗驕傲的人', '神——我的謙卑不是打敗對方的武器，第一個問句是問自己', '教會——所以要靠管教', '魔鬼——所以要爭戰'], a=1,
        e='阻擋驕傲的是神；所以遇到爭執，先問「我現在想坐哪一個位子？」——問自己，不問對方（太7:3-5）。'),
  ],
  hw=dict(see='這一週，我看見自己最想坐上去的是哪一張椅子（定對錯的、判別人的，還是領功勞的）？',
          prob='我在哪一件事上，不相信神是良善的，所以想自己抓住？',
          act='這週我要做的一件事（例如：每晚問一次並讀雅4:6，或補一句「那句話我收回」）：')),
 en=dict(
  quiz=[
   dict(q='According to this lesson, what does "self-rule" most accurately mean?', o=['Having opinions and a personality', 'The self wanting to be king: leaving the human place and grabbing God\'s seat', 'Caring for your health and boundaries', 'An outward show of pride'], a=1,
        e='Self-rule is not "having a self"; the self is God\'s creation and "very good" (Gen 1:31). God wants the chair back, not you.'),
   dict(q='Which three seats of God does pride grab, according to the lesson?', o=['Defining good and evil, judging people, taking glory', 'Giving grace, giving wisdom, working miracles', 'King, priest, prophet', 'Creating, sustaining, renewing'], a=0,
        e='Defining good and evil (Gen 3:5), judging others (James 4:12), receiving glory (Dan 4:30).'),
   dict(q='Someone says, "Setting boundaries and caring for yourself is self-rule." What does the lesson say?', o=['Right: protecting yourself is pride', 'Wrong; the test is whether I am guarding the life God entrusted to me or seizing his throne', 'It only counts inside the church', 'Boundaries do not matter; just submit'], a=1,
        e='Having views, boundaries, self-care and fleeing danger are not self-rule (Eph 5:29; 1 Sam 19:10-12). Fleeing is not grabbing God\'s seat; taking revenge is.'),
   dict(q='In James 4:6, who "opposes" the proud, and what does that mean for me?', o=['The other person, so I should defeat the proud', 'God; my humility is no weapon against others, and the first question is for myself', 'The church, through discipline', 'The devil, so I must fight'], a=1,
        e='It is God who opposes the proud. In a quarrel, first ask yourself, "Which seat do I want right now?" (Matt 7:3-5).'),
  ],
  hw=dict(see='This week, which chair did I most want to sit in: deciding right and wrong, judging others, or taking the credit?',
          prob='In what matter do I not trust that God is good, so I try to grab control myself?',
          act='The one thing I will do this week (for example, ask the question each night and read James 4:6, or say "I take that back"):')))

D['L126'] = dict(
 zh=dict(
  quiz=[
   dict(q='本課說，捨己的第一個畫面是什麼？', o=['把自己消滅、什麼都不要', '換位置：從前面替主定路線，回到祂後面跟從', '忍受一切痛苦', '犧牲小我完成大我'], a=1,
        e='彼得拉著耶穌勸阻，耶穌說「退我後邊去吧」，接著說「若有人要跟從我」——捨己是換邊、換王，終點是「跟從我」（太16:22-24）。'),
   dict(q='別人的惡行加在我身上的傷害，算是「我的十字架」嗎？', o=['算，要甘心忍受', '不算；十字架是為主的緣故自願背起的代價，別人的罪造成的不公要尋求安全與公義', '只要是苦就算', '不算，所以完全不必管'], a=1,
        e='三種分辨：為主受的——是；別人的罪造成的不公——不是，尋求安全、保護與公義；自己犯罪的後果——不是，要悔改。'),
   dict(q='「捨己」和「不顧自己」的差別是什麼？', o=['沒有差別', '捨己是不再為自己活，不是不顧自己；休息與照顧身體不是有己（弗5:29；可6:31）', '捨己要放棄休息', '捨己就是不說「不」'], a=1,
        e='「不為自己」是「不再為自己活」（林後5:15）；為主失去自己的，反而得著自己（路9:25）。'),
   dict(q='曾經三次不認主的彼得，還能跟從主嗎？', o=['不能，失敗過就沒資格', '能；主問了三次「你愛我嗎」，然後說「你跟從我吧」', '要先做滿補贖才可以', '只能在後面看'], a=1,
        e='跟從的資格不是我從沒失敗，是祂又叫了我一次（約21:15-19）。'),
  ],
  hw=dict(see='這一週，我是走在耶穌前面替祂定路，還是跟在祂後面？',
          prob='我現在背著的一件苦，屬於哪一種：為主受的、別人的罪造成的、還是自己犯罪的後果？',
          act='這週我要做的一件事（例如：每天先讀加2:20再讀太16:24，或對曾要他「忍耐」的人補一句「那句話我收回」）：')),
 en=dict(
  quiz=[
   dict(q='What is the first picture of "denying oneself" in this lesson?', o=['Wiping myself out and wanting nothing', 'Changing position: from setting the route in front of the Lord to following behind him', 'Enduring all suffering', 'Sacrificing the small self for the greater self'], a=1,
        e='Peter held Jesus back; Jesus said "Get behind me," then "If anyone wants to follow me." Self-denial is changing sides, changing kings; the end is "follow me" (Matt 16:22-24).'),
   dict(q='Is harm done to me by someone else\'s wrongdoing "my cross"?', o=['Yes, I should bear it willingly', 'No; the cross is the cost willingly taken up for the Lord; injustice caused by others\' sin calls for safety and justice', 'Any suffering counts', 'No, so I need not care at all'], a=1,
        e='Three distinctions: suffering for the Lord, yes; injustice caused by others\' sin, no (seek safety, protection, justice); consequences of my own sin, no (repent).'),
   dict(q='What is the difference between denying oneself and neglecting oneself?', o=['No difference', 'Self-denial is no longer living for myself; it is not neglect; rest and care of the body are not self-rule (Eph 5:29; Mark 6:31)', 'Self-denial means giving up rest', 'Self-denial means never saying no'], a=1,
        e='"Not for myself" means "no longer live for themselves" (2 Cor 5:15); whoever loses self for Christ gains it (Luke 9:25).'),
   dict(q='Peter denied the Lord three times. Can he still follow?', o=['No; once failed, never qualified', 'Yes; the Lord asked three times "Do you love me?" and then said "Follow me"', 'Only after completing penance', 'Only from a distance'], a=1,
        e='The qualification is not that I never failed, but that he called me again (John 21:15-19).'),
  ],
  hw=dict(see='This week, was I walking ahead of Jesus setting the route, or behind him?',
          prob='The burden I carry now: is it suffering for the Lord, injustice caused by another\'s sin, or the result of my own sin?',
          act='The one thing I will do this week (for example, read Gal 2:20 then Matt 16:24 each day, or tell someone I once told to "endure," "I take that back"):')))

D['L127'] = dict(
 zh=dict(
  quiz=[
   dict(q='羅馬書六章裡，「知道、看、獻上」的次序說明什麼？', o=['無己是我要努力做到的功課', '無己先是福音已成的事實（直說），才是天天的回應（命令）', '先獻上，才能知道', '知道就夠了，不必獻上'], a=1,
        e='羅6:3-10 沒有命令，只有「豈不知」；羅6:11-13 的命令建立在已成事實上——成為你已經是的。'),
   dict(q='羅6:11 的「看」（logizomai）是什麼意思？', o=['自我催眠，假裝自己死了', '記帳——照已經真的事來記帳，與羅4:3「算為義」同一個字', '用力想像', '憑感覺判斷'], a=1,
        e='不是催眠，是承認已經真的事（承 L83 修正二）。'),
   dict(q='有人說「死人不會痛，你會受傷就表示你還沒死透」。本課怎麼回應？', o=['說得對，要努力麻木', '不對；同釘死掉的是「自己作王」，不是感覺與眼淚——耶穌也哭了（約11:35）', '只有不信的人才會痛', '受傷時不要表達'], a=1,
        e='失敗不證明舊人沒死，只證明我還在成聖的路上（腓3:12；羅8:1）。對受傷的人，這句話特別有害。'),
   dict(q='321「無己不是沒有，乃是進入無限」，本課怎麼界定？', o=['人可以變成無限', '我不是變成無限，是被那位無限者充滿；聯合不是融合', '無己就是消失', '這句話應刪掉'], a=1,
        e='弗3:19 的語法是「充滿了你們」；約12:24：麥子死了沒有消失，它成了許多——終點是繁殖，榮耀歸給神。'),
  ],
  hw=dict(see='我平常先讀羅馬書六章的哪一半——直說（已成的事實），還是命令（我該做的）？',
          prob='哪一次跌倒，讓我說了「我果然還沒死」？我要換成哪一句話？',
          act='這週我要做的一件事（例如：早上照羅6:13 獻上一次，或對說過「你還沒死透」的人補一句「那句話我收回」）：')),
 en=dict(
  quiz=[
   dict(q='What does the order "know, reckon, present" in Romans 6 teach?', o=['Selflessness is a task I must achieve', 'Selflessness is first the finished fact of the gospel (indicative), then my daily response (imperative)', 'Present first, then know', 'Knowing is enough; no need to present'], a=1,
        e='Rom 6:3-10 has no command, only "Do you not know"; the commands of 6:11-13 rest on the fact: become what you already are.'),
   dict(q='What does "reckon" (logizomai) in Romans 6:11 mean?', o=['Self-hypnosis, pretending to be dead', 'Bookkeeping: counting according to what is already true, the same word as "counted as righteousness" in Rom 4:3', 'Trying hard to imagine', 'Judging by feeling'], a=1,
        e='It is not hypnosis but acknowledging what is already real (following L83, Correction 2).'),
   dict(q='Someone says, "The dead don\'t feel pain; if you are hurt, you are not dead enough." How does the lesson respond?', o=['True; I must work at going numb', 'Wrong; what died with Christ is self as king, not feelings or tears; Jesus wept (John 11:35)', 'Only unbelievers feel pain', 'Never express hurt'], a=1,
        e='Failure does not prove the old self is not dead; it shows I am still on the road of sanctification (Phil 3:12; Rom 8:1). This saying is especially harmful to the wounded.'),
   dict(q='How does the lesson define 321\'s "Selflessness is not nothingness but entering the infinite"?', o=['People can become infinite', 'I do not become infinite; I am filled by the Infinite One; union is not fusion', 'Selflessness means disappearing', 'The phrase should be dropped'], a=1,
        e='Eph 3:19 says "filled with all the fullness of God"; John 12:24: the grain that dies does not vanish but becomes many; the end is multiplication, with glory to God.'),
  ],
  hw=dict(see='Which half of Romans 6 do I usually read first: the indicative (what is done) or the imperative (what I must do)?',
          prob='After which failure did I say, "I guess I am not dead yet"? What will I say instead?',
          act='The one thing I will do this week (for example, present myself once each morning per Rom 6:13, or tell someone I told "you are not dead yet," "I take that back"):')))

D['L128'] = dict(
 zh=dict(
  quiz=[
   dict(q='本課說聖經的終點是什麼？', o=['「無」——把自己清空', '「新」——脫去舊人，穿上照著神形像造的新人', '「忍」——忍耐到底', '「靜」——不作任何事'], a=1,
        e='脫去之後一定有穿上；新人不是被清空的空位，是被穿上的人（弗4:22-24）。'),
   dict(q='成為新人，我的個性、文化、恩賜與名字怎麼了？', o=['全部要拿掉', '都還在；換的是王，不是人', '只保留名字', '要換成別人的'], a=1,
        e='分辨問句：「這是我的樣子，還是我作王的方式？」保羅仍說「我也是以色列人」（羅11:1）。'),
   dict(q='「漸漸更新」（西3:10）這個動作的主詞是誰？', o=['我，靠自己努力', '神——更新天天在進行，更新的是祂', '教會', '時間'], a=1,
        e='「漸漸更新」是現在式、被動；「新造」的主詞也是神，不是我「重新做人」。'),
   dict(q='新人是什麼？', o=['演出來的成績，要靠表現維持', '穿上的身分——先是「已經」，才是「所以要」', '只是心理感覺', '少數屬靈人才有的狀態'], a=1,
        e='「都是披戴基督了」（加3:27）→「總要披戴主耶穌基督」（羅13:14）：先是已經披戴，才是所以要披戴；身分不靠表現，但表現不是不重要（弗2:10）。'),
  ],
  hw=dict(see='有哪一件「舊衣服」（舊的說話、反應或習慣），我看見自己已經可以脫下？',
          prob='我是否把「新人」當成要演出來的成績？是在哪個時刻？',
          act='這週我要做的一件事（例如：每個「不要」後面，補上一個「要」，如弗4:25-32）：')),
 en=dict(
  quiz=[
   dict(q='According to this lesson, what is the destination of Scripture?', o=['"Nothing": emptying myself', '"New": putting off the old self and putting on the new self created in God\'s likeness', '"Endure": suffering to the end', '"Stillness": doing nothing'], a=1,
        e='After putting off there is always putting on; the new self is not an emptied vacancy but a person clothed (Eph 4:22-24).'),
   dict(q='When I become the new self, what happens to my personality, culture, gifts and name?', o=['All must be removed', 'They remain; the king is changed, not the person', 'Only my name remains', 'They are replaced by someone else\'s'], a=1,
        e='Test question: "Is this my way of being, or my way of ruling?" Paul still says "I also am an Israelite" (Rom 11:1).'),
   dict(q='Who is the subject of being "renewed" (Col 3:10)?', o=['I, by my own effort', 'God; renewal goes on daily, and it is he who renews', 'The church', 'Time'], a=1,
        e='"Being renewed" is present and passive; the subject of "new creation" is also God, not me "turning over a new leaf."'),
   dict(q='What is the new self?', o=['A performance to be kept up by effort', 'A clothed identity: first "already," then "therefore"', 'Only a feeling', 'A state for a few spiritual people'], a=1,
        e='"Clothed with Christ" (Gal 3:27) leads to "put on the Lord Jesus Christ" (Rom 13:14): first already, then therefore. Identity does not depend on performance, yet performance is not unimportant (Eph 2:10).'),
  ],
  hw=dict(see='Which "old garment" (a way of speaking, reacting, or a habit) can I see I am ready to take off?',
          prob='Have I treated the "new self" as a performance? At what moment?',
          act='The one thing I will do this week (for example, add a "do" after every "don\'t," as in Eph 4:25-32):')))

D['L129'] = dict(
 zh=dict(
  quiz=[
   dict(q='本課說，謙卑最準確的描述是什麼？', o=['把自己看得很低', '回到本位：放下神的權力，連審判別人、審判自己的位子都還給神', '凡事退讓', '比別人更少說話'], a=1,
        e='謙卑的人不是比較低的人，是不再比較的人；是把評分表交回去（林前4:3）。'),
   dict(q='彼得拒絕讓主洗腳（約13:8），本課怎麼看？', o=['這是很謙卑的表現', '仍是在決定主可以做什麼；讓祂洗，也是謙卑', '因為彼得不夠愛主', '與謙卑無關'], a=1,
        e='本位不是低位：往下離開本位，是連人的位子都不敢站；領受者的本位就是接受（林前4:7）。'),
   dict(q='本課對「謙卑是復興的鑰匙」怎麼調整？', o=['刪掉這句話', '謙卑是看見祂的結果、領受者的姿勢；復興若來，是祂賜的，不是謙卑換來的價錢', '謙卑一定保證復興', '只有領袖需要謙卑'], a=1,
        e='代下7:14 要連同7:12-13 讀；復興是祂的作為（哈3:2）。'),
   dict(q='「謙卑帶動謙卑」，本課怎麼說？', o=['保證對方一定回應', '是智慧不是保證（羅12:18「若是能行」）；謙卑的價值不取決於對方的回應', '不可能發生', '要等對方先低頭'], a=1,
        e='雙贏是兩人都不再單顧自己（腓2:4），不是我輸你贏；有暴力的地方先求安全。'),
  ],
  hw=dict(see='這一週，我在哪裡不自覺地拿別人當尺，或用分數審判自己？',
          prob='有沒有哪件事，我拒絕「被服事、被幫助」？為什麼？',
          act='這週我要做的一件事（例如：讀路18:9-14，禱告「神啊，開恩可憐我這個罪人」，並讓一個人幫我）：')),
 en=dict(
  quiz=[
   dict(q='What is the most accurate description of humility in this lesson?', o=['Thinking very little of myself', 'Returning to my place: laying down God\'s authority, including the seat of judging others and judging myself', 'Giving way in everything', 'Speaking less than others'], a=1,
        e='The humble person is not lower; he has stopped comparing. He hands the scorecard back (1 Cor 4:3).'),
   dict(q='Peter refused to let the Lord wash his feet (John 13:8). How does the lesson see it?', o=['A sign of great humility', 'Still deciding what the Lord may do; letting him wash me is also humility', 'Peter did not love the Lord enough', 'Unrelated to humility'], a=1,
        e='My place is not a low place: going down means not even daring to stand in the human place; a receiver\'s place is to receive (1 Cor 4:7).'),
   dict(q='How does the lesson adjust "humility is the key to revival"?', o=['Drop the phrase', 'Humility is the result of seeing God and the posture of a receiver; if revival comes, he gives it; it is not a price paid by humility', 'Humility guarantees revival', 'Only leaders need humility'], a=1,
        e='Read 2 Chron 7:14 together with 7:12-13; revival is his work (Hab 3:2).'),
   dict(q='"Humility leads to humility": what does the lesson say?', o=['It guarantees the other will respond', 'It is wisdom, not a guarantee (Rom 12:18 "if possible"); its worth does not depend on the other\'s response', 'It cannot happen', 'Wait for the other to bow first'], a=1,
        e='Win-win means both stop looking only to their own interests (Phil 2:4), not "I lose, you win." Where there is violence, seek safety first.'),
  ],
  hw=dict(see='This week, where did I unconsciously use others as a ruler, or judge myself with a score?',
          prob='Is there something where I refuse to be served or helped? Why?',
          act='The one thing I will do this week (for example, read Luke 18:9-14, pray "God, be merciful to me, a sinner," and let one person help me):')))

D['L130'] = dict(
 zh=dict(
  quiz=[
   dict(q='本課說，無己的關係，改變的是什麼？', o=['凡事都讓', '中心換了——不再把自己放在唯一的中心，但也不是從此不讓', '不再有界線', '只服從屬靈權柄'], a=1,
        e='一直讓與一直贏的人，中心常常都還是自己；腓2:4「也要顧別人的事」——自己沒有被取消，只是不再是唯一。'),
   dict(q='920 的「2」與 235 的「2」有什麼不同？', o=['完全一樣', '920 的 2 是每個跟我有關係的人，不經挑選；235 的 2 是我邀請的屬靈同伴', '920 的 2 是屬靈同伴', '235 的 2 是家人'], a=1,
        e='屬靈同伴是 235 的「2」，不是 920 的「2」。920 的 2 是我要愛的人，不是我要完成的人。'),
   dict(q='「人比事重要」要怎麼落實？', o=['為了關係，凡事不說實話', '不為事傷人，也不為關係對人說假話——用愛心說誠實話', '為了完成事工，可以犧牲人', '事和人都不重要'], a=1,
        e='根據耶穌的話：「安息日是為人設立的」（可2:27）；正因為人重要，所以說實話（弗4:25）。'),
   dict(q='「合一」是誰做成的？', o=['我們無己做出來的', '聖靈所賜的；無己的關係是保守它的方式', '領袖要求的', '大家妥協的結果'], a=1,
        e='腓2:1 列出已領受的四件事在前；弗4:3 說「竭力保守聖靈所賜合而為一的心」。'),
  ],
  hw=dict(see='我最近一次「一直讓」或「一直贏」，是出於怕什麼？',
          prob='跟我有關係的人裡，誰是我最難愛的 2？我卡在哪裡？',
          act='這週我要做的一件事（例如：為一位難相處的人禱告，並對一個人用愛心說一句誠實話）：')),
 en=dict(
  quiz=[
   dict(q='In a selfless relationship, what changes?', o=['I give way in everything', 'The center changes: I am no longer the only center, but I also do not stop giving way altogether', 'I no longer have boundaries', 'I only obey spiritual authority'], a=1,
        e='Those who always yield and those who always win often still have themselves at the center; Phil 2:4 "also the interests of others": the self is not cancelled, just no longer the only one.'),
   dict(q='What is the difference between the "2" of 920 and the "2" of 235?', o=['No difference', 'The 2 of 920 is everyone in relationship with me, unchosen; the 2 of 235 is the spiritual companion I invite', 'The 2 of 920 is the spiritual companion', 'The 2 of 235 is family'], a=1,
        e='The spiritual companion is the "2" of 235, not of 920. The 2 of 920 is a person to love, not a project to complete.'),
   dict(q='How is "people matter more than tasks" lived out?', o=['Never tell the truth, for the sake of the relationship', 'Do not hurt people for tasks, and do not lie for relationships: speak truth in love', 'People may be sacrificed to finish ministry', 'Neither people nor tasks matter'], a=1,
        e='Jesus: "The Sabbath was made for man" (Mark 2:27); because people matter, we speak truth (Eph 4:25).'),
   dict(q='Who produces "unity"?', o=['We do, by being selfless', 'The Spirit gives it; selfless relationships are the way to keep it', 'Leaders demand it', 'It is the result of compromise'], a=1,
        e='Phil 2:1 lists four things already received; Eph 4:3 says "keep the unity of the Spirit."'),
  ],
  hw=dict(see='My most recent time of "always giving way" or "always winning": what was I afraid of?',
          prob='Among the people in my life, who is the hardest "2" for me to love? Where am I stuck?',
          act='The one thing I will do this week (for example, pray for a difficult person and tell one person one honest word in love):')))

D['L131'] = dict(
 zh=dict(
  quiz=[
   dict(q='本課把 321 的七個「才能」改成七個「所以」，意思是什麼？', o=['無己是得勝的價錢，要先付', '無己是得勝者的樣子，不是得勝的價錢——得勝靠羔羊的血', '無己可有可無', '得勝不需要任何行動'], a=1,
        e='結果不是可有可無：羅6:13、加5:25 是真實的命令；但根據是基督已在我裡面活著，不是我賺來的。'),
   dict(q='啟3:21「同坐寶座」的應許，本課怎麼說？', o=['是無己的報酬', '是祂要賜的恩典應許，說給那間困苦、可憐的老底嘉教會', '只給殉道者', '只給領袖'], a=1,
        e='動詞是「賜」；冠冕是真的，而它的終點是放在寶座前，說「你是配得」（啟4:4, 10-11）。'),
   dict(q='約3:30「他必興旺，我必衰微」，本課怎麼理解？', o=['要自貶、閉嘴', '不再爭位置也不再收榮耀；說這話的人站著、聽見、喜樂，而且還在', '要消失', '不要作任何事奉'], a=1,
        e='兩個核心在無己裡合而為一：讓耶穌作王，讓耶穌得到一切的榮耀；榮耀神不等於閉嘴。'),
   dict(q='本課「全課程最後的話」是什麼？', o=['我要更努力無己', '不是我，乃是基督——而我還在', '無己才能得勝', '一切都靠我的行為'], a=1,
        e='根據加2:20；並以羅11:36「願榮耀歸給他，直到永遠」與啟22:20「主耶穌啊，我願你來」作結。'),
  ],
  hw=dict(see='回顧整部「無己」，我最大的一個看見是什麼？',
          prob='還有哪一個地方，我仍把無己當成得勝的價錢？',
          act='這週我要做的一件事，把「不是我，乃是基督——而我還在」帶給一個人，用三句話告訴他：')),
 en=dict(
  quiz=[
   dict(q='The lesson changes 321\'s seven "only if" into seven "therefore." What does this mean?', o=['Selflessness is the price of victory, to be paid first', 'Selflessness is the look of a victor, not the price of victory; victory rests on the blood of the Lamb', 'Selflessness is optional', 'Victory needs no action'], a=1,
        e='The result is not optional: Rom 6:13 and Gal 5:25 are real commands; but the ground is that Christ already lives in me, not something I earn.'),
   dict(q='What does the lesson say about the promise of sitting on the throne (Rev 3:21)?', o=['A reward for selflessness', 'A promise of grace he gives, spoken to the wretched, poor Laodicean church', 'Only for martyrs', 'Only for leaders'], a=1,
        e='The verb is "give"; the crowns are real, and their end is to be cast before the throne, saying "You are worthy" (Rev 4:4, 10-11).'),
   dict(q='How does the lesson read John 3:30, "He must increase, I must decrease"?', o=['Put myself down and be silent', 'No longer contend for the position or take the glory; the one who says this stands, hears, rejoices, and still exists', 'Disappear', 'Do no ministry'], a=1,
        e='The two cores meet in selflessness: Let Jesus be King, Let Jesus receive all the glory; glorifying God does not mean keeping silent.'),
   dict(q='What are the "last words" of the whole course?', o=['I must try harder to be selfless', 'Not I, but Christ; and I am still here', 'Only selflessness can win', 'Everything depends on my deeds'], a=1,
        e='Based on Gal 2:20, closing with Rom 11:36 "to him be the glory forever" and Rev 22:20 "Come, Lord Jesus."'),
  ],
  hw=dict(see='Looking back over the whole part, what is my biggest insight?',
          prob='Where do I still treat selflessness as the price of victory?',
          act='The one thing I will do this week: tell one person "Not I, but Christ; and I am still here" in three sentences:')))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
