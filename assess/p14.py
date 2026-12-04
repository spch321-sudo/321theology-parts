# 第十四部「聖靈論」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L92', [
    ('聖靈是一股能力，還是一位？', ['一股力量', '一位——祂會說話、會禁止、會擔憂；祂是「祂」，不是「它」', '我心裡的感覺', '天使的一種'], 1,
     '徒13:2 聖靈說；弗4:30 不要叫神的聖靈擔憂。'),
    ('聖經如何顯明聖靈是神？', ['聖經從未暗示', '欺哄聖靈就是欺哄神（徒5:3-4）；並與父、子同列（太28:19；林後13:14）', '只因教會規定', '因為祂是最大的天使'], 1,
     '林前2:10-11 惟有神的靈知道神的事。'),
    ('我怎樣認識聖靈，而不以感覺定義祂？', ['憑感覺', '用聖經認識祂；我的感覺會變，祂不會變', '憑別人的見證', '憑異象'], 1,
     '約16:13-14 祂不是憑自己說的。'),
    ('聖靈來是為了什麼？如何分辨「感動」？', ['為了顯揚自己', '為了榮耀基督；凡叫我離開基督的「感動」，都不是祂', '為了滿足我的願望', '為了叫我與人比較'], 1,
     '約16:14 他要榮耀我；約壹4:1-2 試驗那些靈。'),
], ('我平時把聖靈當作「一股力量」，還是「一位」可以向祂說話的神？',
    '我是否用感覺來定義聖靈？有沒有不經察驗就把某個感動當作祂？',
    '這週我要做的一件事（例如：每天用一分鐘，直接對聖靈說話，並問「祢要我看見基督的什麼？」）：'), [
    ('Is the Holy Spirit a force, or a Person?', ['A force', 'A Person: he speaks, forbids and grieves; he is "he", not "it"', 'A feeling in my heart', 'A kind of angel'], 1,
     'Acts 13:2: the Holy Spirit said; Eph 4:30: do not grieve the Holy Spirit of God.'),
    ('How does Scripture show that the Spirit is God?', ['It never hints at it', 'Lying to the Spirit is lying to God (Acts 5:3-4); he is named with Father and Son (Matt 28:19; 2 Cor 13:14)', 'Only because the church decreed it', 'Because he is the greatest angel'], 1,
     '1 Cor 2:10-11: no one comprehends the thoughts of God except the Spirit of God.'),
    ('How do I know the Spirit without defining him by feeling?', ['By feeling', 'By Scripture; my feelings change, he does not', 'By others\' testimonies', 'By visions'], 1,
     'John 16:13-14: he will not speak on his own.'),
    ('Why does the Spirit come, and how do I discern a "prompting"?', ['To exalt himself', 'To glorify Christ; any "prompting" that draws me from Christ is not him', 'To satisfy my wishes', 'To make me compare with others'], 1,
     'John 16:14: he will glorify me; 1 John 4:1-2: test the spirits.'),
], ('Do I treat the Spirit as a "force" or as a "Person" I can speak to?',
    'Do I define the Spirit by feeling? Have I taken a prompting as his without testing?',
    'The one thing I will do this week (for example: speak to the Spirit for one minute each day and ask "what do you want me to see of Christ?"):'))

mk('L93', [
    ('舊約的「耶和華的靈」與新約的聖靈是什麼關係？', ['是兩位不同的靈', '同一位——運行在水面的靈、臨到大衛的靈、住在耶穌身上的靈', '舊約只是能力', '舊約人沒有靈'], 1,
     '創1:2；賽11:2；路4:18-19。'),
    ('耶穌為何需要「被聖靈充滿」？', ['祂不夠神', '祂以人子的身分得勝；祂沒有走一條我走不了的路', '祂需要補充力量', '那只是象徵'], 1,
     '路4:1,14；徒10:38 神怎樣以聖靈與能力膏拿撒勒人耶穌。'),
    ('摩西說「惟願耶和華的百姓都受感說話」，如何實現？', ['沒有實現', '在基督裡成就——包括我', '只實現在先知身上', '只實現在使徒身上'], 1,
     '民11:29；珥2:28-29。'),
    ('聖靈的澆灌是給誰的？', ['屬靈階層', '僕人和使女，凡有血氣的', '只給祭司', '只給最敬虔的人'], 1,
     '珥2:28-29 我要將我的靈澆灌凡有血氣的。'),
], ('我是否把聖靈的工作想成只屬於「特別的人」？',
    '耶穌在曠野得勝是靠聖靈，我是否因此看見自己也有出路？',
    '這週我要做的一件事（例如：讀路4:1-14，寫下耶穌是如何靠聖靈與話語得勝，並用在我最近的試探上）：'), [
    ('How are the "Spirit of the Lord" in the OT and the Holy Spirit in the NT related?', ['Two different spirits', 'The same Spirit: who hovered over the waters, came on David, rested on Jesus', 'In the OT he was only a power', 'OT people had no Spirit'], 1,
     'Gen 1:2; Isa 11:2; Luke 4:18-19.'),
    ('Why did Jesus need to be "filled with the Spirit"?', ['He was not God enough', 'He triumphed as the Son of Man; he walked no road I cannot walk', 'He needed recharging', 'It was only symbolic'], 1,
     'Luke 4:1, 14; Acts 10:38: God anointed Jesus of Nazareth with the Holy Spirit and power.'),
    ('How is Moses\' wish "that all the Lord\'s people were prophets" fulfilled?', ['Not fulfilled', 'Fulfilled in Christ, including me', 'Only in prophets', 'Only in apostles'], 1,
     'Num 11:29; Joel 2:28-29.'),
    ('For whom is the outpouring of the Spirit?', ['A spiritual elite', 'Servants and maidservants, all flesh', 'Priests only', 'The most devout only'], 1,
     'Joel 2:28-29: I will pour out my Spirit on all flesh.'),
], ('Do I think the Spirit\'s work belongs only to "special people"?',
    'Seeing that Jesus triumphed in the wilderness by the Spirit, do I see a way out for myself?',
    'The one thing I will do this week (for example: read Luke 4:1-14, write how Jesus overcame by the Spirit and the word, and apply it to my recent temptation):'))

mk('L94', [
    ('我信主的時候，聖靈已經住在我裡面了嗎？', ['還要另外求才會來', '是——祂是印記，不是進階裝備', '要等受洗後', '要有特別感覺'], 1,
     '羅8:9；弗1:13-14。'),
    ('判斷「我有沒有聖靈」的標準是什麼？', ['某種感覺', '我屬不屬基督（羅8:9）', '說方言', '行神蹟'], 1,
     '人若沒有基督的靈，就不是屬基督的。'),
    ('五旬節的經歷，我要複製嗎？', ['每個人都要', '不用——那是被高舉的基督完成的事，祂澆灌下來的我已經領受了', '只有使徒才有', '要禁食等候'], 1,
     '徒2:33；林前12:13 我們都從一位聖靈受洗。'),
    ('我受洗時沒有感覺，聖靈真的在嗎？', ['不在', '在——祂的內住靠基督的應許，不靠感覺', '要再受一次', '要重新悔改'], 1,
     '徒2:38-39；加4:6 神差他兒子的靈進入你們的心。'),
], ('我是否一直在等聖靈「搬進來」，而不是學習與祂同住？',
    '我是否曾把「有沒有感覺」當作「有沒有聖靈」？',
    '這週我要做的一件事（例如：讀林前6:19-20，每天對祂說「謝謝你住在我裡面」，並在做決定前停一停問祂）：'), [
    ('When I believed, was the Holy Spirit already dwelling in me?', ['I must ask separately for him to come', 'Yes: he is a seal, not an upgrade', 'Only after baptism', 'Only with a special feeling'], 1,
     'Rom 8:9; Eph 1:13-14.'),
    ('What is the test of "whether I have the Spirit"?', ['A feeling', 'Whether I belong to Christ (Rom 8:9)', 'Speaking in tongues', 'Working miracles'], 1,
     'Anyone who does not have the Spirit of Christ does not belong to him.'),
    ('Must I reproduce Pentecost?', ['Everyone must', 'No: it is what the exalted Christ accomplished, and I have already received what he poured out', 'Only apostles had it', 'I must fast and wait'], 1,
     'Acts 2:33; 1 Cor 12:13: we were all baptised in one Spirit.'),
    ('I felt nothing at baptism; is the Spirit really in me?', ['No', 'Yes: his indwelling rests on Christ\'s promise, not on feeling', 'I must be baptised again', 'I must repent again'], 1,
     'Acts 2:38-39; Gal 4:6: God sent the Spirit of his Son into our hearts.'),
], ('Am I waiting for the Spirit to "move in" instead of learning to live with him?',
    'Have I ever taken "whether I feel something" as "whether I have the Spirit"?',
    'The one thing I will do this week (for example: read 1 Cor 6:19-20, say each day "thank you for dwelling in me," and pause to ask him before decisions):'))

mk('L95', [
    ('聖靈引導的方向永遠是什麼？', ['我的成功', '榮耀基督，所以祂的聲音經得起察驗', '我的舒適', '別人的期待'], 1,
     '約16:13-14；帖前5:21 凡事察驗。'),
    ('「察驗」是不信、是銷滅聖靈的感動嗎？', ['是', '不是——察驗是尊重；不銷滅感動，也不照單全收', '是，應該照單全收', '是，要靠理性取代'], 1,
     '帖前5:19-21；約壹4:1。'),
    ('「神告訴我」這句話該怎麼用？', ['用來結束討論', '是一句要被察驗的話；對別人的人生，我不替神說話', '用來要求別人順服', '不要用'], 1,
     '徒15:28 聖靈和我們定意——主詞是「聖靈和我們」。'),
    ('被聖靈引導的第一件事是什麼？', ['替我選路', '治死我的罪、結出祂的果子', '給我異象', '讓我得財富'], 1,
     '羅8:13-14；加5:16-18。'),
], ('我曾把「神告訴我」當成沒有人可以質疑的話嗎？',
    '我是否因為怕「銷滅聖靈」，不敢察驗任何感動？',
    '這週我要做的一件事（例如：在一個感動上，用聖經、群體、動機三方面察驗並寫下來）：'), [
    ('What is the Spirit\'s guidance always aimed at?', ['My success', 'Glorifying Christ, so his voice can stand testing', 'My comfort', 'Others\' expectations'], 1,
     'John 16:13-14; 1 Thess 5:21: test everything.'),
    ('Is "testing" unbelief or quenching the Spirit?', ['Yes', 'No: testing is respect; do not quench, and do not swallow everything', 'Yes, accept everything', 'Yes, reason must replace him'], 1,
     '1 Thess 5:19-21; 1 John 4:1.'),
    ('How should "God told me" be used?', ['To end discussion', 'As a statement to be tested; I do not speak for God over another\'s life', 'To demand others\' obedience', 'Never use it'], 1,
     'Acts 15:28: it seemed good to the Holy Spirit and to us: the subject is "the Spirit and us."'),
    ('What is the first thing being led by the Spirit does?', ['Chooses my path', 'Puts my sin to death and bears his fruit', 'Gives me visions', 'Gives me wealth'], 1,
     'Rom 8:13-14; Gal 5:16-18.'),
], ('Have I used "God told me" as something no one may question?',
    'Do I fear "quenching the Spirit" so much that I dare not test any prompting?',
    'The one thing I will do this week (for example: test one prompting by Scripture, community and motive, and write it down):'))

mk('L96', [
    ('恩賜是怎麼來的？', ['我掙來的', '聖靈隨己意分給各人', '靠操練換來', '靠按立得到'], 1,
     '林前12:11。'),
    ('聖靈顯在各人身上是為了什麼？', ['證明我屬靈', '叫人得益處——恩賜的方向是身體，不是我', '排名', '榮耀自己'], 1,
     '林前12:7；彼前4:10-11。'),
    ('沒有明顯恩賜的人，是不是不屬靈？', ['是', '不是——沒有肢體可以說「我不屬乎身子」，也沒有肢體可以說「我用不著你」', '是，要補求', '是，要降級'], 1,
     '林前12:15,21,22。'),
    ('恩賜若沒有愛呢？', ['仍然很好', '就算不得甚麼——愛是更妙的道', '更有效', '不重要'], 1,
     '林前13:1-2,13。'),
], ('我有沒有用恩賜來排名，自己或別人？',
    '我有沒有把自己的恩賜看成是「我的」，而不是「為身體的」？',
    '這週我要做的一件事（例如：問一位弟兄姊妹「你覺得我哪方面幫助了你？」，並用同樣的話祝福他）：'), [
    ('Where do gifts come from?', ['I earn them', 'The Spirit distributes them to each as he wills', 'Exchanged for training', 'Gained by ordination'], 1,
     '1 Cor 12:11.'),
    ('Why is the manifestation of the Spirit given to each?', ['To prove I am spiritual', 'For the common good: gifts are aimed at the body, not me', 'To rank', 'To glorify myself'], 1,
     '1 Cor 12:7; 1 Pet 4:10-11.'),
    ('Is one without a visible gift unspiritual?', ['Yes', 'No: no member can say "I do not belong to the body," nor "I have no need of you"', 'Yes, and must ask more', 'Yes, and demoted'], 1,
     '1 Cor 12:15, 21, 22.'),
    ('What of gifts without love?', ['Still fine', 'I am nothing: love is the more excellent way', 'More effective', 'Unimportant'], 1,
     '1 Cor 13:1-2, 13.'),
], ('Do I rank people, myself or others, by gifts?',
    'Do I see my gift as "mine" rather than "for the body"?',
    'The one thing I will do this week (for example: ask a brother or sister "where have I helped you?" and bless them in the same way):'))

mk('L97', [
    ('「被聖靈充滿」是什麼？', ['一種感覺', '給全教會的、現在式的、被動的命令——讓祂充滿', '只給領袖', '一次性經驗'], 1,
     '弗5:18。'),
    ('充滿的結果在哪裡？', ['只在我裡面', '在我們中間——彼此對說、常常感謝、彼此順服', '只在聚會中', '在神蹟上'], 1,
     '弗5:19-21。'),
    ('聖靈的果子是單數，說明什麼？', ['九項作業要逐一練', '九樣是一串，是長出來的，不是做出來的', '只有愛是果子', '果子靠修養'], 1,
     '加5:22-23；約15:4-5。'),
    ('枝子的工作是什麼？', ['努力結果子', '常在葡萄樹上；結果子是祂的事，榮耀是父的', '修剪自己', '比較別的枝子'], 1,
     '約15:4-5,8。'),
], ('我是在努力「練」忍耐，還是在學習「常在」祂裡面？',
    '我的「彼此順服」，有沒有變成「你要順服」？',
    '這週我要做的一件事（例如：每天讀約15:4-5，說「我常在你裡面，結果子是祢的事」，並在一件事上先順服別人）：'), [
    ('What is "being filled with the Spirit"?', ['A feeling', 'A command to the whole church, present tense and passive: let him fill you', 'Only for leaders', 'A one-time experience'], 1,
     'Eph 5:18.'),
    ('Where is the result of being filled?', ['Only inside me', 'Among us: speaking to one another, giving thanks always, submitting to one another', 'Only in meetings', 'In miracles'], 1,
     'Eph 5:19-21.'),
    ('What does "fruit" being singular show?', ['Nine assignments to practise one by one', 'The nine are one cluster, grown not made', 'Only love is fruit', 'Fruit comes by self-cultivation'], 1,
     'Gal 5:22-23; John 15:4-5.'),
    ('What is the branch\'s work?', ['Strive to bear fruit', 'Abide in the vine; fruit is his work, glory is the Father\'s', 'Prune itself', 'Compare with other branches'], 1,
     'John 15:4-5, 8.'),
], ('Am I striving to "practise" patience, or learning to "abide" in him?',
    'Has my "submitting to one another" turned into "you must submit"?',
    'The one thing I will do this week (for example: read John 15:4-5 daily, say "I abide in you; fruit is your work," and yield first to someone in one matter):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
