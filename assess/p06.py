# 第六部「三一論」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L34', [
    ('本課說「獨一的主」（申6:4）最準確的意思是什麼？', ['神只有一個，這是數學題', '一份誓約：問的不是「你認為有幾位神」，是「你把心交給誰」', '只對以色列人有效', '只是教義名詞'], 1,
     '示瑪的下一句不是「你要記住」，而是「你要盡心愛祂」（申6:5）。'),
    ('獨一性的三個層次依序是？', ['存有上、敬拜上、忠誠上', '歷史上、教義上、禮儀上', '天上、地上、地底', '過去、現在、將來'], 0,
     '賽44:6；出20:3；申6:5。華人教會常只講第一層，而聖經最看重第三層。'),
    ('雅2:19「鬼魔也信，卻是戰驚」提醒我們什麼？', ['鬼魔比人更有信心', '教義上完全正確，在忠誠上可以完全不及格', '不要相信鬼魔', '信一位神就足夠'], 1,
     '檢驗方式：遇事時的第一個動作，心交給誰。'),
    ('「都拜一拜更保險」在本課為什麼不成立？', ['因為會被人批評', '祂要的不是名單上的一席之地，是唯一的位置', '因為其他神更厲害', '因為太花時間'], 1,
     '排他的要求配上完全的給予，才是完整的福音——祂把獨生子都給了。'),
], ('遇到難處時，我的第一個動作是向誰求？是祂，還是別的倚靠？',
    '我心裡有沒有一個「名單上的位置」，其實是替代神的倚靠？',
    '這週我要做的一件事（例如：每天讀申6:4-5，並在遇事時的第一個反應就先禱告）：'), [
    ('What is the most accurate meaning of "the Lord is one" (Deut 6:4) in this lesson?', ['God is numerically one, a math question', 'A covenant oath: it asks not "how many gods do you think there are" but "to whom do you give your heart"', 'Valid only for Israelites', 'Only a doctrinal term'], 1,
     'The line after the Shema is not "remember it" but "love him with all your heart" (Deut 6:5).'),
    ('What are the three levels of oneness, in order?', ['In being, in worship, in allegiance', 'In history, in doctrine, in ritual', 'Heaven, earth, underworld', 'Past, present, future'], 0,
     'Isa 44:6; Exod 20:3; Deut 6:5. Chinese churches often teach only the first, while Scripture most values the third.'),
    ('What does James 2:19, "even the demons believe, and shudder," remind us?', ['Demons have more faith than people', 'I can be doctrinally perfect and fail completely in allegiance', 'Do not trust demons', 'Believing in one God is enough'], 1,
     'The test: my first move when trouble comes, to whom I give my heart.'),
    ('Why does "worship them all, it is safer" fail in this lesson?', ['Because people would criticise', 'He wants not a seat on the list but the only place', 'Because other gods are stronger', 'Because it takes too long'], 1,
     'An exclusive demand joined to complete giving is the whole gospel: he gave his only Son.'),
], ('When trouble comes, to whom do I turn first: him, or something else I lean on?',
    'Is there a "seat on my list" that is really a substitute for God?',
    'The one thing I will do this week (for example: read Deut 6:4-5 daily and pray first at the first reaction to trouble):'))

mk('L35', [
    ('「三位一體」這個詞不在聖經裡，本課怎麼處理？', ['因此不可使用', '術語是為了不失去任何一段經文而造的圍籬，本課先把資料攤開，再給名字', '它就是聖經的額外啟示', '只有神學家需要'], 1,
     '術語不是額外的啟示，是圍籬。'),
    ('太28:19「奉父、子、聖靈的名」有什麼值得注意？', ['「名」是複數', '「名」是單數——一個名，三位共有', '只提到父', '次序無意義'], 1,
     '同一本書堅持只有一位神，卻把神的名分別歸給父、子、聖靈。'),
    ('弗4:30「不要叫神的聖靈擔憂」說明什麼？', ['聖靈是一種能力', '聖靈是一位，能力不會擔憂', '聖靈只是比喻', '聖靈與父無關'], 1,
     '徒5:3-4 欺哄聖靈就是欺哄神。'),
    ('約20:28 多馬說「我的主！我的神！」耶穌的反應是什麼？', ['立刻更正他', '沒有更正他', '指責他', '沉默離開'], 1,
     '耶穌接受了這個稱呼，沒有更正。'),
], ('我心中的聖靈，是一股力量，還是一位？',
    '我是否曾為了讓道理整齊，而跳過某一段經文？',
    '這週我要做的一件事（例如：用太28:19、約20:28、徒5:3-4 三處，寫下聖經如何說出三位）：'), [
    ('"Trinity" is not in the Bible. How does the lesson handle this?', ['So it must not be used', 'The term is a fence made so that no passage is lost; this lesson lays out the data first and names it afterward', 'It is an extra revelation', 'Only theologians need it'], 1,
     'The term is not an additional revelation but a fence.'),
    ('What is notable about "in the name of the Father, Son and Holy Spirit" in Matt 28:19?', ['"Name" is plural', '"Name" is singular: one name shared by three', 'Only the Father is mentioned', 'The order means nothing'], 1,
     'The same book insists there is one God yet ascribes God\'s name to Father, Son and Spirit.'),
    ('What does Eph 4:30, "do not grieve the Holy Spirit," show?', ['The Spirit is a power', 'The Spirit is a person; a power cannot be grieved', 'The Spirit is only a metaphor', 'The Spirit is unrelated to the Father'], 1,
     'Acts 5:3-4: lying to the Holy Spirit is lying to God.'),
    ('When Thomas says "My Lord and my God!" (John 20:28), how does Jesus respond?', ['Corrects him at once', 'Does not correct him', 'Rebukes him', 'Leaves in silence'], 1,
     'Jesus accepts the title without correcting it.'),
], ('Is the Holy Spirit in my mind a force, or a person?',
    'Have I ever skipped a passage to make the doctrine tidy?',
    'The one thing I will do this week (for example: using Matt 28:19, John 20:28, Acts 5:3-4, write how Scripture says three):'))

mk('L36', [
    ('本課說「三位一體」是什麼？', ['額外的啟示', '一道圍籬——為了用最少的話同時守住所有的經文', '教會的發明', '一道數學題'], 1,
     '每一次有人把它拆掉，就會有一段經文掉出去。'),
    ('「是什麼」與「是誰」分別對應什麼？', ['位格與本質', '本質（what）與位格（who）', '位格與位格', '本質與本質'], 1,
     '在受造界這兩個答案永遠一比一；聖經呈現的是一個本質、三個位格，不在同一個意義上，所以不是矛盾。'),
    ('來1:3「本體的真像」（印章壓出的印痕）顯示什麼？', ['子比父小', '子與父同質，彼此有別', '子是父的另一個名字', '子是受造者'], 1,
     '約1:1「道與神同在，道就是神」，一句話裡有區別也有同一。'),
    ('本課對「A級」與「次要」的原則是什麼？', ['都不可通融', 'A級不可通融，次要不可分裂', '都可以改', '次要的更重要'], 1,
     '猶3 要竭力爭辯的是一次交付聖徒的真道，而不是每個說法。'),
], ('「一加一加一不等於三」這個問題，我現在能用「本質」與「位格」解釋嗎？',
    '我是否曾因為次要的說法，與弟兄姊妹爭吵？',
    '這週我要做的一件事（例如：讀約1:1 與來1:3，寫出「區別」與「同一」各一句）：'), [
    ('What does the lesson say "Trinity" is?', ['An additional revelation', 'A fence: using the fewest words to keep all the passages at once', 'An invention of the church', 'A math problem'], 1,
     'Every time someone tears it down, a passage falls out.'),
    ('What do "what" and "who" correspond to?', ['Person and essence', 'Essence (what) and person (who)', 'Person and person', 'Essence and essence'], 1,
     'In creation the two answers are always one to one; Scripture presents one essence and three persons, not in the same sense, so there is no contradiction.'),
    ('What does "exact imprint of his nature" (Heb 1:3, the mark pressed by a seal) show?', ['The Son is less than the Father', 'The Son shares the Father\'s nature and is distinct from him', 'The Son is another name for the Father', 'The Son is a creature'], 1,
     'John 1:1, "the Word was with God, and the Word was God": distinction and sameness in one sentence.'),
    ('What is the lesson\'s principle on "A-level" and "secondary" matters?', ['Neither may be compromised', 'A-level may not be compromised; secondary matters must not divide', 'Both may be changed', 'Secondary matters are more important'], 1,
     'Jude 3 calls us to contend for the faith once delivered, not for every formulation.'),
], ('Can I now explain "one plus one plus one is not three" with "essence" and "person"?',
    'Have I quarrelled with brothers and sisters over secondary formulations?',
    'The one thing I will do this week (for example: read John 1:1 and Heb 1:3 and write one sentence each for "distinction" and "sameness"):'))

mk('L37', [
    ('「神造人以前，祂愛誰？」本課的回答是什麼？', ['祂還沒有愛', '創立世界以前，父就愛子（約17:24）', '愛天使', '愛自己的屬性'], 1,
     '神不是造了人以後才開始愛的。'),
    ('為什麼「神就是愛」只有三一講得通？', ['因為三一是傳統', '若神只有一個位格，造人以前祂沒有愛的對象，愛就成了造人後的活動，神需要受造界才能成為愛，違反祂的自存', '因為神有三個形象', '因為愛有三種'], 1,
     '祂不需要我，因為祂裡面本來就有愛的關係；而祂仍然要我——這是純粹的恩典。'),
    ('約17:26「使你所愛我的愛在他們裡面」意思是什麼？', ['神愛耶穌，不愛我', '父愛子的那份愛，也被帶進我們裡面', '只是禮貌的祝福', '愛是我的成就'], 1,
     '約15:9 耶穌愛我們，正如父愛祂一樣。'),
    ('我與那份愛的關係是什麼？', ['我是那份愛的原因', '我是神的豐盛被分享，不是神的空缺被填滿；我不是那份愛的原因，也不會是它停止的原因', '我要配得它', '我要靠表現維持'], 1,
     '羅5:5 神的愛已經被聖靈澆灌在我們心裡。'),
], ('我是否曾覺得神的愛要靠我的表現維持？',
    '我是否把「神就是愛」當成一句形容，而不是一句關於祂本體的話？',
    '這週我要做的一件事（例如：讀約17:24-26，用「創立世界以前」開頭，寫一句感謝）：'), [
    ('"Before creating people, whom did God love?" What is the lesson\'s answer?', ['He had not yet loved', 'Before the foundation of the world the Father loved the Son (John 17:24)', 'Angels', 'His own attributes'], 1,
     'God did not begin to love only after creating people.'),
    ('Why does "God is love" make sense only with the Trinity?', ['Because the Trinity is tradition', 'If God were one person, before creation he had no one to love; love would become an activity after creation, God would need creation to become love, contradicting his self-existence', 'Because God has three images', 'Because love has three kinds'], 1,
     'He does not need me because love already exists within him; yet he still wants me: pure grace.'),
    ('What does John 17:26, "that the love with which you have loved me may be in them," mean?', ['God loves Jesus, not me', 'The love the Father has for the Son is brought into us', 'Only a polite blessing', 'Love is my achievement'], 1,
     'John 15:9: Jesus loves us just as the Father loved him.'),
    ('What is my relation to that love?', ['I am its cause', 'I am God\'s fullness shared, not God\'s emptiness filled; I am not the cause of that love, so I cannot be the cause of its stopping', 'I must deserve it', 'I maintain it by performance'], 1,
     'Rom 5:5: God\'s love has been poured into our hearts by the Holy Spirit.'),
], ('Have I felt that God\'s love is maintained by my performance?',
    'Do I treat "God is love" as a description, not a statement about his being?',
    'The one thing I will do this week (for example: read John 17:24-26 and write one thanksgiving beginning "before the foundation of the world"):'))

mk('L38', [
    ('本課說必須拆掉的流行說法是什麼？', ['三位一起救我', '父很生氣要處罰，耶穌跳出來求情，父看在兒子面子上才勉強放過', '耶穌是神', '聖靈是印記'], 1,
     '十字架不是子改變了父的心意；十字架是父的心意（約3:16；約16:27）。'),
    ('弗1:3-14 的三段分別是什麼？', ['父揀選、子救贖、聖靈為印記', '子揀選、父救贖、聖靈為印記', '聖靈揀選、子救贖、父為印記', '三位都只有一個作用'], 0,
     '三段都以「使他的榮耀得著稱讚」作結；救恩是三位從頭到尾一起做的一件事。'),
    ('加4:6 我能叫「阿爸，父」，是誰叫的？', ['我自己的信心', '聖靈在我裡面叫的', '教會代禱', '耶穌代替我說'], 1,
     '羅8:15-16；聖靈是印記與憑據，訂金的性質決定了餘款一定會來。'),
    ('來9:14「基督藉著永遠的靈，將自己獻給神」說明什麼？', ['十字架上只有子', '十字架上三位都在', '聖靈缺席', '父不在場'], 1,
     '救恩不是耶穌說服了一位不情願的父。'),
], ('我心中的父，是嚴厲的，還是「父自己愛你們」的那一位？',
    '我是否把耶穌當成「保護我免於父」的角色？',
    '這週我要做的一件事（例如：讀約16:27 並說「父自己愛我」，再向父禱告）：'), [
    ('What popular saying does the lesson say must be dismantled?', ['The three together save me', 'The Father is angry and wants to punish, Jesus steps in to plead, and the Father reluctantly relents for the Son\'s sake', 'Jesus is God', 'The Spirit is a seal'], 1,
     'The cross is not the Son changing the Father\'s mind; the cross is the Father\'s mind (John 3:16; John 16:27).'),
    ('What are the three sections of Eph 1:3-14?', ['Father chooses, Son redeems, Spirit seals', 'Son chooses, Father redeems, Spirit seals', 'Spirit chooses, Son redeems, Father seals', 'Each of the three has only one role'], 0,
     'All three end "to the praise of his glory"; salvation is one work done by all three from start to finish.'),
    ('Who cries "Abba, Father" in Gal 4:6?', ['My own faith', 'The Spirit in me', 'The church\'s intercession', 'Jesus on my behalf'], 1,
     'Rom 8:15-16; the Spirit is seal and guarantee, and the nature of a deposit guarantees the balance will come.'),
    ('What does Heb 9:14, "through the eternal Spirit offered himself to God," show?', ['Only the Son was at the cross', 'All three persons were at the cross', 'The Spirit was absent', 'The Father was absent'], 1,
     'Salvation is not Jesus persuading an unwilling Father.'),
], ('Is the Father in my mind stern, or the one of "the Father himself loves you"?',
    'Do I treat Jesus as one who protects me from the Father?',
    'The one thing I will do this week (for example: read John 16:27, say "the Father himself loves me," and then pray to the Father):'))

mk('L39', [
    ('本課說合一的標準是什麼？', ['大家都一樣', '「正如我們一樣」——以三一為標準', '沒有不同意見', '組織上的整齊'], 1,
     '約17:21「正如你父在我裡面，我在你裡面」；位格從未消失，而彼此完全敞開。'),
    ('弗4:3 說合一是「保守」而不是什麼？', ['維持', '製造', '尋找', '等待'], 1,
     '合一是聖靈所賜的，我的工作是保守，不是製造。'),
    ('加2:11 保羅「當面抵擋」彼得，對合一的啟示是什麼？', ['保羅破壞了合一', '說出不同意見不是破壞合一——合一不等於沉默', '合一要求服從領袖', '不要公開說出分歧'], 1,
     '一個要求我消失才能達成的合一，模型錯了。'),
    ('約17:21 說合一的驗收在哪裡？', ['在裡面的感覺', '在圈外的人是否因此相信', '在教會的人數', '在規定的整齊'], 1,
     '約13:35 眾人因彼此相愛就認出門徒。'),
], ('我是否曾因為怕「破壞合一」而不敢說出不同意見？',
    '我是否曾用「為了合一」壓過別人？',
    '這週我要做的一件事（例如：用愛心說出一個一直不敢說的不同看法，內容堅持、態度尊重）：'), [
    ('What does the lesson say is the standard of unity?', ['Everyone alike', '"Just as we are": the Trinity as standard', 'No differing opinions', 'Organisational uniformity'], 1,
     'John 17:21, "just as you, Father, are in me and I in you"; the persons never disappear, and are completely open to each other.'),
    ('Eph 4:3 says unity is to be "kept," not what?', ['Maintained', 'Manufactured', 'Searched for', 'Waited for'], 1,
     'Unity is given by the Spirit; my work is to keep it, not make it.'),
    ('Paul "opposed Peter to his face" in Gal 2:11. What does it show about unity?', ['Paul broke unity', 'Voicing disagreement does not break unity: unity is not silence', 'Unity requires obeying the leader', 'Never voice disagreement publicly'], 1,
     'A unity that requires me to disappear has the wrong model.'),
    ('Where does John 17:21 say unity is verified?', ['In inner feeling', 'In whether outsiders believe because of it', 'In the size of the church', 'In uniform rules'], 1,
     'John 13:35: all will know we are disciples by our love for one another.'),
], ('Have I ever been afraid to voice disagreement for fear of "breaking unity"?',
    'Have I used "for the sake of unity" to override someone?',
    'The one thing I will do this week (for example: say in love a disagreement I have kept back, firm in content, respectful in manner):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
