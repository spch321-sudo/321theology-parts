# 第四部「聖約神學」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L20', [
    ('本課說「約」與一般「契約」最大的差別是什麼？', ['約是交換服務、對等談判', '約是神主動設立、建立關係，靠神的信實存續', '約一方違約就失效', '約的目的是保護各自利益'], 1,
     '聖約是神把自己給出去：「作你的神」；詩89:34「我必不背棄我的約」。'),
    ('創15 的立約儀式中，從肉塊中間走過的是誰？', ['亞伯蘭', '亞伯蘭與神一起', '只有神——冒煙的爐與火把', '天使'], 2,
     '亞伯蘭沉沉睡了（15:12）；神獨自走過，替雙方起了誓。古代走過肉塊的意思是「我若違約，願我如此」（耶34:18）。'),
    ('本課說「當人違約的時候，被劈開的是立約的神」，指向什麼？', ['教會歷史', '十字架', '以色列被擄', '末日審判'], 1,
     '路22:20 主用祂的血立約；我的確據在祂的誓言（來6:17-18），不在我的感覺或表現。'),
    ('出20:2 十誡的開頭說明了什麼次序？', ['先守誡命，才得拯救', '先說「我是領你出埃及的耶和華」，救恩在先，誡命在後', '誡命與救恩無關', '先獻祭再得赦免'], 1,
     '神先拯救，再頒布規條；關係在先，要求在後。'),
], ('我的確據是掛在祂的誓言上，還是掛在我的感覺與表現上？',
    '我是否曾覺得自己的約「被我弄壞了」？',
    '這週我要做的一件事（例如：每天讀詩89:34 或來6:17-18，並說「約是祂立的」）：'), [
    ('What is the biggest difference between a covenant and an ordinary contract in this lesson?', ['A covenant is an exchange of services between equals', 'A covenant is initiated by God to build a relationship and sustained by his faithfulness', 'A covenant lapses when one side breaks it', 'A covenant protects each party\'s interests'], 1,
     'A covenant is God giving himself: "I will be your God"; Ps 89:34, "I will not break my covenant."'),
    ('In the covenant ceremony of Gen 15, who passed between the pieces?', ['Abram', 'Abram together with God', 'God alone: the smoking furnace and flaming torch', 'An angel'], 2,
     'Abram was in a deep sleep (15:12); God passed alone and swore for both parties. In ancient practice it meant "if I break the covenant, may it be done to me" (Jer 34:18).'),
    ('The lesson says "when man breaks the covenant, the one split open is the God who made it." What does this point to?', ['Church history', 'The cross', 'Israel\'s exile', 'The last judgment'], 1,
     'The Lord made the covenant in his blood (Luke 22:20); my assurance rests on his oath (Heb 6:17-18), not on my feelings or performance.'),
    ('What order does the opening of the Ten Commandments (Exod 20:2) show?', ['Keep the commandments first, then be rescued', 'First "I am the Lord who brought you out of Egypt": rescue first, commandments after', 'Commandments are unrelated to rescue', 'Sacrifice first, then forgiveness'], 1,
     'God rescues first and then gives the rules; relationship first, demand after.'),
], ('Is my assurance hung on his oath, or on my feelings and performance?',
    'Have I ever felt I had "broken" my covenant?',
    'The one thing I will do this week (for example: read Ps 89:34 or Heb 6:17-18 daily and say "the covenant is his"):'))

mk('L21', [
    ('創9:16 說彩虹是給誰看的？', ['給人看，提醒不再有洪水', '給神自己看，「我看見，就要記念」', '給天使看', '給亞伯拉罕看'], 1,
     '記號是神給自己的提醒；祂掛在那裡，也是為了讓你看見：祂記得。'),
    ('創15:6 到創17（割禮）、創22（獻以撒）的次序，說明什麼？', ['順服在先，稱義在後', '信→被算為義→割禮（記號）→順服（果子）', '割禮在稱義之前', '稱義靠獻以撒'], 1,
     '羅4:10 保羅追究時間點：不是在受割禮的時候；亞伯拉罕被算為義時還沒受割禮、沒獻以撒。'),
    ('創12:3 神揀選亞伯拉罕的目的是什麼？', ['排除其他民族', '藉他祝福地上萬族，方式是一個後裔——基督', '建立強大的國家', '給他特權'], 1,
     '加3:8,29；揀選是為了差遣，不是為了資格。'),
    ('創22:8「神必自己預備作燔祭的羊羔」，本課怎麼讀？', ['神要我獻上最愛的', '神不要求我付祂已經付過的代價——祂自己預備', '獻祭是義務', '以撒是替罪羊'], 1,
     '神從來沒有要求我付祂已經付過的代價。'),
], ('我是不是常把「稱義」與「順服」的次序顛倒？',
    '我是否把神的揀選讀成特權，而不是差遣？',
    '這週我要做的一件事（例如：讀創15:1-6 與羅4，寫下「我被算為義，不是因為……」）：'), [
    ('For whom does Gen 9:16 say the rainbow is?', ['For people, reminding them there will be no more flood', 'For God himself: "I will see it and remember"', 'For angels', 'For Abraham'], 1,
     'The sign is God\'s own reminder; he hangs it there also so that you may see that he remembers.'),
    ('What does the order from Gen 15:6 to Gen 17 (circumcision) and Gen 22 (Isaac) show?', ['Obedience first, justification after', 'Faith → counted righteous → circumcision (sign) → obedience (fruit)', 'Circumcision came before justification', 'Justification came by offering Isaac'], 1,
     'In Rom 4:10 Paul traces the timing: not when he was circumcised; when counted righteous Abraham had neither been circumcised nor offered Isaac.'),
    ('What was the purpose of God choosing Abraham in Gen 12:3?', ['To exclude other peoples', 'To bless all the families of the earth through him, by means of a descendant, Christ', 'To establish a great nation', 'To give him privilege'], 1,
     'Gal 3:8, 29; election is for sending, not for status.'),
    ('How does the lesson read Gen 22:8, "God will provide for himself the lamb for a burnt offering"?', ['God wants me to offer what I love most', 'God never asks me to pay a price he has already paid: he provides himself', 'Sacrifice is a duty', 'Isaac is a scapegoat'], 1,
     'God has never asked me to pay what he has already paid.'),
], ('Do I often reverse the order of justification and obedience?',
    'Do I read God\'s election as privilege rather than sending?',
    'The one thing I will do this week (for example: read Gen 15:1-6 and Rom 4 and write "I am counted righteous, not because..."):'))

mk('L22', [
    ('出19:4-5 的次序說明什麼？', ['先守律法，才被拯救', '神先把他們「如鷹背出來」，然後才說「若聽從我的話」', '律法與拯救無關', '拯救是對守律法的獎賞'], 1,
     '他們不是走出埃及的，是被背出來的；律法是給一群被背出來的人的。'),
    ('本課說律法的三重功用是什麼？', ['約束、定罪、指引', '救贖、成聖、榮耀', '教導、鼓勵、安慰', '獻祭、潔淨、祝福'], 0,
     '約束（全社會）、定罪（罪人，把人送到基督那裡）、指引（已得救的人）；像X光：能照出骨折，不能接骨。'),
    ('加3:24「訓蒙的師傅」是什麼意思？', ['律法是壞東西', '律法是護送我們到基督那裡的師傅，任務完成就不在師傅手下', '律法永遠管制信徒', '律法與基督無關'], 1,
     '加3:19,24-25；問題從來不在律法，在用法（羅7:12；提前1:8）。'),
    ('「我守不住律法」，本課怎麼看？', ['這表示我不屬神', '這正是律法要告訴我的事，它的工作完成了', '我要更努力', '律法錯了'], 1,
     '失敗的時候，我要回來，不要躲起來（羅8:1）。'),
], ('我是在「靠律法」還是「順服神」？我失敗時的第一個反應是回來還是躲起來？',
    '我是否曾把律法當成階梯，想用行為換取神的接納？',
    '這週我要做的一件事（例如：讀出19:4 與羅3:20，用律法三功用檢查自己的一條「應該」）：'), [
    ('What does the order in Exod 19:4-5 show?', ['Keep the law first, then be rescued', 'God first carried them "on eagles\' wings," and only then said "if you will obey my voice"', 'Law is unrelated to rescue', 'Rescue is a reward for keeping the law'], 1,
     'They did not walk out of Egypt; they were carried out. The law was given to a people who had been carried.'),
    ('What are the three uses of the law in this lesson?', ['Restraint, conviction, guidance', 'Redemption, sanctification, glory', 'Teaching, encouragement, comfort', 'Sacrifice, cleansing, blessing'], 0,
     'Restraint (for society), conviction (for sinners, sending them to Christ), guidance (for the saved); like an X-ray: it shows the fracture but cannot set the bone.'),
    ('What does "tutor" in Gal 3:24 mean?', ['The law is bad', 'The law is a tutor escorting us to Christ, and once that task is done we are no longer under the tutor', 'The law governs believers forever', 'The law has nothing to do with Christ'], 1,
     'Gal 3:19, 24-25; the problem was never the law but its use (Rom 7:12; 1 Tim 1:8).'),
    ('"I cannot keep the law." How does the lesson see this?', ['It means I do not belong to God', 'This is exactly what the law is meant to tell me; its work is done', 'I must try harder', 'The law is wrong'], 1,
     'When I fail, I should come back, not hide (Rom 8:1).'),
], ('Am I "relying on the law" or "obeying God"? When I fail, is my first reaction to come back or to hide?',
    'Have I treated the law as a ladder, trying to earn God\'s acceptance by deeds?',
    'The one thing I will do this week (for example: read Exod 19:4 and Rom 3:20 and check one of my "shoulds" by the three uses):'))

mk('L23', [
    ('撒下7 的「逆轉」是什麼？', ['神要大衛建殿，大衛拒絕', '大衛要為神蓋殿，神說「不，我要為你建立家室」——同一個字 bayit，主詞對調', '大衛要立約', '神要大衛的兒子作祭司'], 1,
     '大衛的反應：「主耶和華啊，我是誰？我的家算甚麼？」（7:18）。體系的主詞是神。'),
    ('神對大衛應許的「永遠的王位」，最終在誰身上應驗？', ['所羅門', '耶穌基督', '以色列的每一位王', '大衛的曾孫'], 1,
     '大衛的家族後來滅亡，四百年後天使對馬利亞說「主神要把他祖大衛的位給他」（路1:32-33；啟22:16）。'),
    ('撒下7:14-15 說王犯罪時神怎麼處理？', ['廢棄他的約', '用人的杖責打，但慈愛仍不離開他', '立刻換人', '不聞不問'], 1,
     '管教是家裡的事；祂責打我，正因我是祂的。'),
    ('「不可難為受膏者」可以用來拒絕任何對牧者的質疑嗎？', ['可以', '不可以；拿單對大衛說「你就是那人」，提前5:19-20 也有查證與公開責備的程序', '只有教會外的人不能', '只有長老不能'], 1,
     '一個不能被責備的受膏者，聖經裡沒有這種東西。'),
], ('我服事時，是在「為神建體系」，還是讓神把我建進祂的家？',
    '我是否曾用「不可難為受膏者」來堵住提問或責備？',
    '這週我要做的一件事（例如：讀撒下7:1-17，改寫成「神要為我建立的是……」一句話）：'), [
    ('What is the "reversal" in 2 Samuel 7?', ['God asked David to build a temple and David refused', 'David wanted to build God a house; God said "No, I will build you a house": the same word bayit, the subject reversed', 'David wanted to make a covenant', 'God wanted David\'s son as priest'], 1,
     'David\'s response: "Who am I, Lord God, and what is my house?" (7:18). The subject of the system is God.'),
    ('In whom is the "eternal throne" promised to David finally fulfilled?', ['Solomon', 'Jesus Christ', 'Every king of Israel', 'David\'s great-grandson'], 1,
     'David\'s house later fell; four hundred years on the angel told Mary "the Lord God will give him the throne of his father David" (Luke 1:32-33; Rev 22:16).'),
    ('According to 2 Sam 7:14-15, how does God treat the king who sins?', ['Cancels his covenant', 'Disciplines him with the rod of men but his steadfast love does not leave him', 'Replaces him at once', 'Ignores him'], 1,
     'Discipline is a family matter; he disciplines me precisely because I am his.'),
    ('Can "do not touch the Lord\'s anointed" be used to refuse any questioning of a pastor?', ['Yes', 'No; Nathan told David "You are the man," and 1 Tim 5:19-20 has procedures for verification and public rebuke', 'Only outsiders may not', 'Only elders may not'], 1,
     'An anointed one who cannot be rebuked does not exist in Scripture.'),
], ('In ministry, am I "building a system for God" or letting God build me into his house?',
    'Have I used "do not touch the Lord\'s anointed" to silence questions or rebuke?',
    'The one thing I will do this week (for example: read 2 Sam 7:1-17 and write one sentence: "What God is building for me is..."):'))

mk('L24', [
    ('本課說新約的「新」不是什麼？', ['換了一顆心', '換了一套規矩', '律法放在心上', '神的靈住在裡面'], 1,
     '耶31:33；結36:26-27——不是換了一套規矩，是換了一顆心，而換心的是神。'),
    ('本課列出的「四個新」不包括哪一項？', ['位置：由石版到心版', '動力：由人的意志到神放在裡面的靈', '赦罪：由年年獻祭到一次獻上、不再記念', '對象：只限猶太人'], 3,
     '四個新：位置、動力、範圍（從最小到至大都認識祂）、赦罪。差別是程度、確定性與普及性，不是有無。'),
    ('來10:14「叫那得以成聖的人永遠完全」，本課怎麼回答「為什麼我還是犯罪」？', ['因為我不是新約的人', '地位是完成式，生命是進行式，兩個都是真的', '因為我不夠努力', '因為罪已經消失'], 1,
     '「不再記念」是祂完全知道，卻選擇不再據此對待我。'),
    ('耶31:34「從最小的到至大的都必認識我」帶給我什麼？', ['必須經過教師才能親近神', '可以坦然無懼地來，不需要經過任何人', '不再需要教導', '只有領袖能認識神'], 1,
     '新約仍有教師（弗4:11），但沒有誰是通往神的必經中介（來4:16）。'),
], ('我是活在「新約的心」裡，還是仍在靠規矩管自己？',
    '我犯罪後，是活在「完成式的地位」還是「定罪的感覺」？',
    '這週我要做的一件事（例如：每天讀來10:14 並說「我的地位是完成式，我的生命是進行式」）：'), [
    ('What does the lesson say the "newness" of the new covenant is NOT?', ['A new heart', 'A new set of rules', 'The law on the heart', 'God\'s Spirit within'], 1,
     'Jer 31:33; Ezek 36:26-27: not a new set of rules but a new heart, and it is God who gives it.'),
    ('Which is NOT one of the "four news" the lesson lists?', ['Location: from stone tablets to the heart', 'Power: from the human will to the Spirit placed within', 'Forgiveness: from yearly sacrifices to one offering, remembered no more', 'Scope: for the Jews only'], 3,
     'Four news: location, power, scope (from the least to the greatest know him), forgiveness. The difference is of degree, certainty and universality, not presence or absence.'),
    ('Heb 10:14 says "he has perfected for all time those who are being sanctified." How does the lesson answer "why do I still sin?"', ['Because I am not in the new covenant', 'My standing is complete, my life is ongoing; both are true', 'Because I am not trying hard enough', 'Because sin has disappeared'], 1,
     '"Remember no more" means he knows fully and chooses not to treat me accordingly.'),
    ('What does Jer 31:34, "from the least to the greatest they shall know me," give me?', ['I must go through a teacher to approach God', 'I may come boldly, without going through anyone', 'Teaching is no longer needed', 'Only leaders can know God'], 1,
     'The new covenant still has teachers (Eph 4:11), but no one is the necessary mediator to God (Heb 4:16).'),
], ('Do I live from the new covenant heart, or still manage myself by rules?',
    'After I sin, do I live in a "completed standing" or in the feeling of condemnation?',
    'The one thing I will do this week (for example: read Heb 10:14 daily and say "my standing is complete, my life is ongoing"):'))

mk('L25', [
    ('洗禮與聖餐的分工，本課怎麼說？', ['都是一次的', '洗禮一次，說「你屬於我」；聖餐反覆，說「我為你捨了」', '洗禮反覆，聖餐一次', '兩者都是自己的功勞'], 1,
     '洗禮標示開始，聖餐因為我們一直會忘記；它們的可靠性在祂那天的血。'),
    ('聖餐的三個方向是什麼？', ['向內、向外、向上', '向後（記念）、向上（同領）、向前（直等到他來）', '悔改、禱告、感恩', '過去、現在、將來的罪'], 1,
     '林前11:26；聖餐是一頓吃到一半的飯，因為那頓真正的筵席還沒開始。'),
    ('確據的「三重見證」中，哪一個是根據，其他是印證？', ['聖靈的內證', '神的話與誓言', '生命的果子', '教會的認可'], 1,
     '來6:18；約壹5:13。若把內證與果子當根據，感覺低落的日子就沒有確據了。'),
    ('我覺得自己不配領聖餐，本課怎麼說？', ['那就不要領', '那張桌子不是給配得的人，是給屬祂的人的', '要先禁食三天', '只有牧者可以決定'], 1,
     '林前11 責備的是輕慢弟兄的吃法（11:20-22），不是在責備軟弱的人。'),
], ('我的確據目前是根據什麼：感覺、表現，還是祂的話與誓言？',
    '我領聖餐時，是向後、向上，還是也向前看？',
    '這週我要做的一件事（例如：寫下洗禮或得救的日子，並用約壹5:13 為自己寫一句確據宣告）：'), [
    ('How does the lesson describe the division of labour between baptism and the Lord\'s Supper?', ['Both are once-for-all', 'Baptism once, saying "you belong to me"; the Supper repeated, saying "I gave myself for you"', 'Baptism repeated, the Supper once', 'Both are my own merit'], 1,
     'Baptism marks the beginning, and the Supper is because we keep forgetting; their reliability lies in his blood on that day.'),
    ('What are the three directions of the Lord\'s Supper?', ['Inward, outward, upward', 'Backward (remembering), upward (communion), forward (until he comes)', 'Repentance, prayer, thanksgiving', 'Past, present and future sins'], 1,
     '1 Cor 11:26; the Supper is a meal eaten half-way, because the true feast has not yet begun.'),
    ('Of the "threefold witness" of assurance, which is the ground and which are confirmations?', ['The Spirit\'s inner witness', 'God\'s word and oath', 'The fruit of a life', 'The church\'s recognition'], 1,
     'Heb 6:18; 1 John 5:13. If the inner witness and fruit are made the ground, on low days there is no assurance.'),
    ('"I feel unworthy to take the Supper." What does the lesson say?', ['Then do not take it', 'The table is not for the worthy but for those who belong to him', 'Fast three days first', 'Only the pastor may decide'], 1,
     '1 Cor 11 rebukes a way of eating that despises brothers (11:20-22), not the weak.'),
], ('What is my assurance currently based on: feeling, performance, or his word and oath?',
    'When I take the Supper, do I look backward, upward, and also forward?',
    'The one thing I will do this week (for example: write down the day of my baptism or salvation and write one assurance statement from 1 John 5:13):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
