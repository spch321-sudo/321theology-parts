# 第七部「創造與護理」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L40', [
    ('「從無創造」（創1:1；來11:3）想說的核心是什麼？', ['神用現有的材料加工世界', '萬有的存在不是必然的，是被賜下的；世界不是從顯然之物造出來的', '世界是自己產生的', '世界與神同等永恆'], 1,
     '羅4:17「使無變為有的神」；包括我在內，我的存在是被賜下的，不是我爭來的。'),
    ('「誰造了神？」本課怎麼回應？', ['神也是被造的', '神是自存的，不是被造者；這個問題把創造者與受造者放在同一層', '這問題不能問', '神是宇宙的一部分'], 1,
     '祂不需要我，因為祂裡面本來就有愛的關係；而祂仍然造了我——純粹的恩典（徒17:24-25）。'),
    ('西1:16-17「萬有也靠他而立」對我有什麼安慰？', ['我必須撐住世界', '托住萬有的不是我的手，我可以休息', '世界會自己運轉', '神離開了'], 1,
     '這個世界從來不是我撐起來的，我可以鬆手、睡覺、休息。'),
    ('「無極生太極」與聖經的創造是同一件事嗎？', ['是同一件事', '不同——聖經的創造是位格的神以話語從無造有，不是非位格的原理自行演化', '一樣，只是名字不同', '聖經沒有創造論'], 1,
     '詩33:6,9；啟4:11 創造出於神的旨意與話語。'),
], ('我的價值是從哪裡來的？我是否常覺得世界要靠我撐住？',
    '在我做出任何一件事以前，神已經說「好」——我相信嗎？',
    '這週我要做的一件事（例如：睡前讀來11:3 或啟4:11，並說「我不是自己來的」）：'), [
    ('What is the core of "creation out of nothing" (Gen 1:1; Heb 11:3)?', ['God worked existing materials into a world', 'The existence of all things is not necessary but given; the world was not made from visible things', 'The world arose by itself', 'The world is co-eternal with God'], 1,
     'Rom 4:17, "calls into being the things that were not"; my existence, too, is given, not seized.'),
    ('How does the lesson respond to "who made God?"', ['God was also made', 'God is self-existent, not a creature; the question puts Creator and creature on the same level', 'The question may not be asked', 'God is part of the universe'], 1,
     'He does not need me because love already exists within him; yet he made me: pure grace (Acts 17:24-25).'),
    ('What comfort does Col 1:16-17, "in him all things hold together," give?', ['I must hold up the world', 'It is not my hand that holds all things; I can rest', 'The world runs itself', 'God has left'], 1,
     'The world was never held up by me; I can let go, sleep and rest.'),
    ('Is "from Wuji comes Taiji" the same as the biblical creation?', ['The same thing', 'Different: biblical creation is a personal God making from nothing by his word, not an impersonal principle evolving itself', 'The same with a different name', 'The Bible has no doctrine of creation'], 1,
     'Ps 33:6, 9; Rev 4:11: creation comes from God\'s will and word.'),
], ('Where does my worth come from? Do I often feel the world depends on me to hold it up?',
    'Before I did anything, God said "good." Do I believe it?',
    'The one thing I will do this week (for example: read Heb 11:3 or Rev 4:11 at bedtime and say "I did not come from myself"):'))

mk('L41', [
    ('神第七日「安息」，本課怎麼看？', ['因為祂累了', '祂的工完畢；人被造的第一個整天是安息，不是工作', '安息是人的懲罰', '安息只屬猶太人'], 1,
     '我不是先做工才被接納的；停下來的時候，有一位沒有停。'),
    ('提前4:4 對「身體、金錢、食物、休閒算不算屬靈」給什麼答案？', ['都屬世，不屬靈', '凡神所造的物都是好的，若感謝著領受，就沒有一樣可棄', '只有禱告才屬靈', '要禁絕這些'], 1,
     '神所造的本是好的，包括我的身體、工作、飯桌與睡眠。'),
    ('可2:27「安息日是為人設立的」提醒什麼？', ['人要服事安息日', '界線與安息是神為人的益處而設，我可以停下來、可以說「不」', '安息日已廢除', '安息是義務'], 1,
     '申5:15 守安息是因為記念從奴僕得釋放。'),
    ('創1:31 神說「甚好」，我如何面對自己的評語？', ['用自己的評語蓋過祂的', '不再用我自己那一句蓋過祂那一句', '等有成就再相信', '只相信別人的評語'], 1,
     '整體的評語，神已經先說了。'),
], ('我一停下來就有罪惡感嗎？這句罪惡感是誰說的？',
    '我是否把身體、工作、休閒，劃為「不屬靈」的？',
    '這週我要做的一件事（例如：安排一段真正的安息時間，並在其中讀創2:1-3，感謝祂「甚好」）：'), [
    ('How does the lesson see God resting on the seventh day?', ['Because he was tired', 'His work was finished; the first full day of humanity was rest, not work', 'Rest is a punishment', 'Rest belongs only to Jews'], 1,
     'I am not accepted because I worked first; when I stop, there is One who has not stopped.'),
    ('What answer does 1 Tim 4:4 give to "are body, money, food and leisure spiritual?"', ['All worldly, not spiritual', 'Everything God created is good, and nothing is to be rejected if received with thanksgiving', 'Only prayer is spiritual', 'Abstain from them'], 1,
     'What God made is good, including my body, work, table and sleep.'),
    ('What does Mark 2:27, "the Sabbath was made for man," remind us?', ['People serve the Sabbath', 'Limits and rest are for human good; I can stop, and I can say "no"', 'The Sabbath is abolished', 'Rest is a duty'], 1,
     'Deut 5:15: keeping the Sabbath remembers being freed from slavery.'),
    ('God says "very good" in Gen 1:31. How should I treat my own verdict?', ['Overrule his with mine', 'No longer cover his word with my own', 'Believe it after I achieve something', 'Trust only others\' verdicts'], 1,
     'The overall verdict God has already spoken.'),
], ('Do I feel guilty when I stop? Whose voice is that guilt?',
    'Do I label body, work and leisure as "unspiritual"?',
    'The one thing I will do this week (for example: schedule real rest, read Gen 2:1-3 in it, and thank him for "very good"):'))

mk('L42', [
    ('本課說聖經要回答的是什麼問題？', ['地球幾歲、怎麼造的', '「誰造的」與「為什麼」；「怎麼造的、花多久」不是它承諾要回答的', '只回答科學問題', '不回答任何起源問題'], 1,
     '一鍋水為什麼會滾——「為了泡茶」與「因為熱」不矛盾；兩個答案回答不同層次的問題。'),
    ('本課對「創造年代」的態度是什麼？', ['指定唯一正確立場', '不指定立場，持守底線；教師個人立場須標為C級個人觀點，並主動介紹其他立場最強的論點', '禁止討論', '只介紹一種立場'], 1,
     '羅14:5「各人心裡要意見堅定」。'),
    ('以年代立場判斷他人得救、屬靈或可否事奉，本課怎麼看？', ['合理', '違反防護原則第6條', '看情況', '是教會的標準'], 1,
     '兩邊都有驕傲：「那些人太天真」和「那些人妥協了」是同一種（林前8:1）。'),
    ('我最怕的那個關於信仰與科學的問題，本課建議怎麼做？', ['隱藏起來', '寫下來交給可信任的人看，不必先解決', '不再想', '當作異端'], 1,
     '寫下來，它就從怪物變成一個題目；神不怕你的問題（賽1:18；徒17:11）。'),
], ('我是否把「創造年代」與「福音」綁在一起，說成缺一不可？',
    '我最怕的問題是什麼？我敢不敢說「這個我不知道，我回去查查看」？',
    '這週我要做的一件事（例如：寫下最怕的那個問題，交給一位可信任的人看）：'), [
    ('What question does the lesson say Scripture answers?', ['How old the earth is and how it was made', '"Who made it" and "why"; "how and how long" is not what it promises to answer', 'Only scientific questions', 'No origin questions'], 1,
     'Why does a pot of water boil: "to make tea" and "because of heat" do not conflict; two answers address different levels of question.'),
    ('What is the lesson\'s attitude toward the age of creation?', ['Prescribes one correct position', 'Prescribes no position but holds the bottom lines; a teacher\'s personal view must be labelled C-level and the strongest arguments of other positions presented', 'Forbids discussion', 'Presents only one position'], 1,
     'Rom 14:5, "let each be fully convinced in his own mind."'),
    ('How does the lesson see judging others\' salvation, spirituality or fitness for ministry by their position on age?', ['Reasonable', 'It violates safeguard principle 6', 'Depends', 'The church\'s standard'], 1,
     'Both sides have pride: "those people are naive" and "those people compromised" are the same thing (1 Cor 8:1).'),
    ('What does the lesson suggest doing with the question I fear most about faith and science?', ['Hide it', 'Write it down and show a trusted person; no need to solve it first', 'Stop thinking about it', 'Treat it as heresy'], 1,
     'Written down, it turns from a monster into a topic; God does not fear your questions (Isa 1:18; Acts 17:11).'),
], ('Do I bind the age of creation to the gospel as a must-have?',
    'What is the question I fear most? Do I dare to say "I do not know; I will go and look it up"?',
    'The one thing I will do this week (for example: write down the question I fear most and show it to a trusted person):'))

mk('L43', [
    ('天使是什麼？', ['神的一部分', '受造的服役的靈，奉差遣為承受救恩的人效力', '死人變成的', '與神對等的勢力'], 1,
     '來1:14；詩103:20-21。他們的存在提醒我們神的世界比我們看見的大，敬拜只歸一位。'),
    ('啟22:8-9 天使對敬拜他的約翰說什麼？', ['接受敬拜', '千萬不可！我與你同是作僕人的，你要敬拜神', '你要禁食', '你要向我禱告'], 1,
     '西2:18 也警告不可敬拜天使；我的安慰在差他們的那一位身上。'),
    ('有人說看見天使、聽見天使說話，怎麼分辨？', ['只要感覺很棒就是', '都要在聖經面前受檢驗，因為連天上來的使者也不例外（加1:8）；撒但也裝作光明的天使（林後11:14）', '一律不信', '看對方的職分'], 1,
     '不用超自然的程度衡量屬靈的程度。'),
    ('彼前1:12 說天使對福音的態度是什麼？', ['不感興趣', '這些事連天使也願意詳細察看', '完全明白', '嫉妒人'], 1,
     '天使想要看明白的，正是我所領受的福音。'),
], ('我的安慰在天使、異象，還是在差他們的那位身上？',
    '我是否用「超自然經歷」的多少，衡量屬靈的程度？',
    '這週我要做的一件事（例如：讀來1:14，並為一個我看不見的保護感謝神）：'), [
    ('What are angels?', ['Part of God', 'Created serving spirits sent to serve those who will inherit salvation', 'Dead people turned angels', 'A force equal to God'], 1,
     'Heb 1:14; Ps 103:20-21. Their existence reminds us God\'s world is larger than what we see, and worship belongs to One.'),
    ('What does the angel say to John, who falls to worship him, in Rev 22:8-9?', ['Accepts the worship', '"Do not! I am a fellow servant with you. Worship God"', 'You should fast', 'You should pray to me'], 1,
     'Col 2:18 also warns against worshipping angels; my comfort is in the One who sends them.'),
    ('Someone says they saw an angel or heard one speak. How can it be discerned?', ['If it feels great it is real', 'All must be tested by Scripture, since even an angel from heaven is no exception (Gal 1:8); Satan disguises himself as an angel of light (2 Cor 11:14)', 'Never believe it', 'Judge by the person\'s office'], 1,
     'I must not measure spirituality by the degree of the supernatural.'),
    ('What attitude toward the gospel does 1 Peter 1:12 attribute to angels?', ['Uninterested', 'Things into which even angels long to look', 'They understand fully', 'They envy people'], 1,
     'What angels long to see clearly is the very gospel I have received.'),
], ('Is my comfort in angels and visions, or in the One who sends them?',
    'Do I measure spirituality by how much supernatural experience I have?',
    'The one thing I will do this week (for example: read Heb 1:14 and thank God for one protection I cannot see):'))

mk('L44', [
    ('本課怎麼描述撒但？', ['與神對等的另一股勢力', '受造的、有限的、已經被公開得勝的仇敵；主要武器是謊言與控告，不是能力', '神的另一面', '只是一個比喻'], 1,
     '約8:44；西2:15；約壹3:8。'),
    ('西2:15「仗著十字架誇勝」說明什麼？', ['撒但仍然掌權', '基督已在十字架上公開擊敗一切執政掌權的，我站在得勝者的隊伍裡', '得勝要靠我的無己', '爭戰尚未開始'], 1,
     '我得勝的根據不是我夠不夠無己，是羔羊的血（啟12:11）。'),
    ('那個晝夜對我說「你不配」的聲音，神說的那一句是什麼？', ['你確實不配', '不定罪（羅8:1）', '你要更努力', '等你改好了再來'], 1,
     '啟12:10 控告弟兄的已被摔下去；我不再接受他的指控。'),
    ('「每件壞事、每次生病都有鬼」，本課怎麼看？', ['完全正確', '不是；沖煞、犯太歲、不乾淨的東西不必怕；撒但的行動受限（伯1:12）', '都是神的懲罰', '都是自己的罪'], 1,
     '撒但是有限的；彼前5:8-9、雅4:7 要我們警醒、抵擋。'),
], ('我心裡那個說「你不配」的聲音，我能認出它的名字嗎？',
    '我是否曾因怕沖煞、日子、不乾淨的東西而行事？',
    '這週我要做的一件事（例如：下次聽到「你不配」時，大聲讀羅8:1）：'), [
    ('How does the lesson describe Satan?', ['Another power equal to God', 'A created, limited enemy already publicly defeated, whose main weapons are lies and accusation, not power', 'God\'s other side', 'Just a metaphor'], 1,
     'John 8:44; Col 2:15; 1 John 3:8.'),
    ('What does Col 2:15, "triumphing over them in the cross," show?', ['Satan still rules', 'Christ has publicly defeated all rulers and authorities at the cross, and I stand on the winning side', 'Victory depends on my selflessness', 'The battle has not begun'], 1,
     'My ground of victory is not whether I am selfless enough but the blood of the Lamb (Rev 12:11).'),
    ('The voice that says "you are not worthy" day and night: what is the sentence God says?', ['You really are not worthy', 'No condemnation (Rom 8:1)', 'Try harder', 'Come after you improve'], 1,
     'Rev 12:10: the accuser of the brothers has been thrown down; I no longer accept his accusation.'),
    ('"Every bad thing and every illness has a demon behind it." How does the lesson see this?', ['Entirely correct', 'No; there is no need to fear bad-luck days, taboo clashes or unclean things; Satan\'s action is limited (Job 1:12)', 'All are God\'s punishment', 'All are my own sin'], 1,
     'Satan is limited; 1 Pet 5:8-9 and James 4:7 call us to be alert and resist.'),
], ('Can I name the voice in my heart that says "you are not worthy"?',
    'Have I ever acted out of fear of lucky days, taboos or unclean things?',
    'The one thing I will do this week (for example: next time I hear "you are not worthy," read Rom 8:1 aloud):'))

mk('L45', [
    ('本課說屬靈爭戰的核心是什麼？', ['去攻下一座城', '在已經得勝的主裡面站住不倒', '學會某種宣告詞', '打贏每一場仗'], 1,
     '弗6:13 「還能站立得住」；西2:15 這場仗已經打完了，我站在已公開宣告的凱旋裡。'),
    ('弗6 的軍裝，本課怎麼理解？', ['我靠努力穿上', '每一件都是祂的——公義不是我的，救恩不是我掙來的，我披戴的是基督', '只有牧者需要', '只在特別禱告時穿'], 1,
     '賽59:17；弗6:14-18。'),
    ('雅4:7 的順序是什麼？', ['先抵擋，再順服', '先順服神，然後抵擋魔鬼', '只抵擋', '只順服'], 1,
     '「要順服神，務要抵擋魔鬼」；順服神，然後站著面對；不含怒到日落，不給仇敵留地步。'),
    ('我的戰場在哪裡？', ['在遠方的城市', '在我今天的舌頭、怒氣，與今天沒有處理的那一件事', '只在教會裡', '只在夢中'], 1,
     '我不需要打贏，我只要不倒。我的困難不一定都是仇敵攻擊，也要分辨是不是逃避該面對的責任。'),
], ('我現在要「站穩」的是哪一件具體的事？',
    '我是否把該面對的責任，說成了「屬靈攻擊」？',
    '這週我要做的一件事（例如：處理一件今天沒處理的事，在日落前和解）：'), [
    ('What does the lesson say is the core of spiritual warfare?', ['Taking a city', 'Standing firm in the Lord who has already won', 'Learning a declaration formula', 'Winning every battle'], 1,
     'Eph 6:13, "having done all, to stand"; Col 2:15: the battle has already been won and I stand in a triumph publicly proclaimed.'),
    ('How does the lesson understand the armour of Eph 6?', ['I put it on by effort', 'Every piece is his: the righteousness is not mine and salvation is not earned; what I put on is Christ', 'Only pastors need it', 'Worn only in special prayer'], 1,
     'Isa 59:17; Eph 6:14-18.'),
    ('What is the order in James 4:7?', ['Resist first, then submit', 'First submit to God, then resist the devil', 'Only resist', 'Only submit'], 1,
     '"Submit to God, resist the devil"; submit to God, then stand facing it; do not let the sun go down on anger or give the enemy a foothold.'),
    ('Where is my battlefield?', ['In a distant city', 'In my tongue today, my anger today, and the one thing I have not dealt with today', 'Only in church', 'Only in dreams'], 1,
     'I do not need to win, I only need to stand. Not every difficulty is an enemy attack; I must discern whether I am avoiding a responsibility.'),
], ('What concrete thing do I need to "stand firm" in right now?',
    'Have I called a responsibility I should face a "spiritual attack"?',
    'The one thing I will do this week (for example: deal with one thing I have not dealt with and reconcile before sunset):'))

mk('L46', [
    ('「護理」包括哪三項？', ['保守、同工、治理', '創造、救贖、成聖', '揀選、呼召、稱義', '啟示、默示、光照'], 0,
     '保守萬有的存在、與受造者真實的行動同工、治理萬事走向祂的目標。'),
    ('來1:3「托住萬有」的動詞形式，本課強調什麼？', ['過去完成', '現在分詞——此刻正承載', '未來式', '祈使句'], 1,
     '「神使我有」不是過去式，是現在進行式；我的下一口呼吸是祂正在給的。'),
    ('「神掌權」是說壞事不會發生嗎？', ['是', '不是；是說壞事發生的時候，我不在祂的手外', '神不管壞事', '壞事是神造的'], 1,
     '太10:29-31 麻雀若不是父許可也不能掉在地上；頭髮都被數過了。'),
    ('詩121:4「保護你的必不打盹」帶給我什麼？', ['我必須保持警醒', '我可以安然睡覺，因為托住世界的從來不是我', '神偶爾會睡', '要靠自己保護'], 1,
     '徒17:28 我們生活、動作、存留，都在乎祂。'),
], ('我是否常覺得一切要靠我撐住？',
    '壞事發生的時候，我如何看待「我在祂的手外」這個想法？',
    '這週我要做的一件事（例如：睡前讀西1:17 或來1:3，把一件放不下的事交給托住萬有的神）：'), [
    ('What three things does "providence" include?', ['Preservation, concurrence, government', 'Creation, redemption, sanctification', 'Election, calling, justification', 'Revelation, inspiration, illumination'], 0,
     'Preserving all things in being, working together with creatures\' real actions, and governing all events toward his goal.'),
    ('What does the lesson stress about the verb form of "upholding all things" in Heb 1:3?', ['Past perfect', 'Present participle: he is carrying them now', 'Future', 'Imperative'], 1,
     '"God gives me being" is not past tense but present continuous; my next breath is being given now.'),
    ('Does "God reigns" mean bad things will not happen?', ['Yes', 'No; it means when bad things happen I am not outside his hand', 'God does not care about bad things', 'God made bad things'], 1,
     'Matt 10:29-31: not a sparrow falls without the Father; the hairs of your head are numbered.'),
    ('What does Ps 121:4, "he who keeps you will not slumber," give me?', ['I must stay alert', 'I can sleep peacefully, since the one who holds up the world has never been me', 'God sometimes sleeps', 'I must protect myself'], 1,
     'Acts 17:28: in him we live and move and have our being.'),
], ('Do I often feel everything depends on me to hold it up?',
    'When bad things happen, how do I treat the thought that I am "outside his hand"?',
    'The one thing I will do this week (for example: at bedtime read Col 1:17 or Heb 1:3 and hand one burden to the One who holds all things):'))

mk('L47', [
    ('羅8:28 的「萬事互相效力」不等於什麼？', ['神使用萬事', '萬事本身都是好的', '愛神的人得益處', '神的旨意'], 1,
     '我不必假裝那件事是好的；「得益處」是像基督（羅8:29），不是一切順利。'),
    ('本課說基督徒面對哀傷可以怎樣？', ['不該哀傷', '可以哀傷：耶穌哭過，而祂知道結局；知道結局不取消哀傷', '要在三天內走出來', '哀傷表示沒信心'], 1,
     '約11:33,35；詩13:1-2 也記了向神質問的話；神最後說約伯所說的是對的（伯42:7）。'),
    ('羅8:26 當我禱告不出來時，本課說什麼？', ['我不夠屬靈', '聖靈用說不出來的嘆息替我禱告', '要先禁食', '那禱告無效'], 1,
     '羅8:22-23 連受造之物與我們自己都在嘆息。'),
    ('「吃苦是修來的福」「上輩子欠的」與聖經的不同在哪？', ['沒有不同', '聖經不說苦難是業報；神使萬事效力，目的是像基督；創50:20 惡仍是惡，神的意思原是好的', '聖經支持業報', '這些說法更接近聖經'], 1,
     '創50:20「從前你們的意思是要害我，但神的意思原是好的」——兩個「意思」並存。'),
], ('我現在有哪一件事，是我一直假裝它「其實是好事」的？',
    '我是否允許自己在神面前哀傷、質問，而不覺得有罪？',
    '這週我要做的一件事（例如：讀詩13，把一句真實的話對神說出來）：'), [
    ('"All things work together" in Rom 8:28 does NOT mean what?', ['God uses all things', 'All things are good in themselves', 'Those who love God benefit', 'God\'s purpose'], 1,
     'I need not pretend that thing is good; "good" is being conformed to Christ (Rom 8:29), not everything going smoothly.'),
    ('What may a Christian do with grief, according to the lesson?', ['Not grieve', 'Grieve: Jesus wept, and he knew the ending; knowing the ending does not cancel grief', 'Get over it in three days', 'Grief shows no faith'], 1,
     'John 11:33, 35; Ps 13:1-2 also records questions put to God; God finally said Job had spoken rightly (Job 42:7).'),
    ('What does the lesson say when I cannot pray (Rom 8:26)?', ['I am not spiritual enough', 'The Spirit intercedes for me with groanings too deep for words', 'Fast first', 'The prayer is invalid'], 1,
     'Rom 8:22-23: creation and we ourselves groan.'),
    ('How do "suffering is merit earned" and "debts from a past life" differ from Scripture?', ['No difference', 'Scripture does not call suffering karma; God works all things for good, aiming at Christlikeness; in Gen 50:20 evil is still evil and God\'s intention is good', 'Scripture supports karma', 'These are closer to Scripture'], 1,
     'Gen 50:20, "you meant evil against me, but God meant it for good": two intentions coexist.'),
], ('Which thing am I pretending "was really good"?',
    'Do I allow myself to grieve and question before God without feeling guilty?',
    'The one thing I will do this week (for example: read Psalm 13 and say one honest sentence to God):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
