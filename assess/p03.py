# 第三部「釋經學」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L16', [
    ('本課說「解經」與「讀入」（Exegesis 與 Eisegesis）的差別是什麼？', ['沒有差別', '解經是從經文讀出來；讀入是把我的想法讀進去', '解經用希臘文，讀入用希伯來文', '解經給牧者，讀入給信徒'], 1,
     'ἐξ（出來）與 εἰς（進去）只差一個字母；沒有人會承認自己在讀入，這正是需要方法的原因。'),
    ('「這段對我的意思是……」為什麼有問題？', ['因為太謙虛', '因為若意思由我決定，聖經就不能糾正我，只能反映我', '因為聖經與我無關', '因為這樣說不禮貌'], 1,
     '正確說法：「這段的意思是……，對我的應用是……」。一個意思，多重應用。'),
    ('以腓4:13 為例，「凡事都能做」的原意是什麼？', ['我一定考得上', '保羅學會在豐富與缺乏中都知足，靠基督能面對任何處境', '基督會保證我成功', '我什麼都能做'], 1,
     '看上下文4:11-12；不能把「凡事都能做」抽離「知足」的處境。'),
    ('本課六步驟中，前五步與第六步的關係是什麼？', ['前五步找意思，第六步才談應用', '第一步就談應用', '六步同時進行', '應用在第三步'], 0,
     '多數人的問題是直接跳到第六步。骨架三問：它說了什麼？它對誰說？它怎麼說？'),
], ('我平常讀經，是在找「這段對我的意思」，還是「這段的意思」？',
    '我是否曾經把自己的想法讀進經文，而不自知？',
    '這週我要做的一件事（例如：挑一段經文，先走觀察、上下文、文體三步，再寫應用）：'), [
    ('What is the difference between exegesis and eisegesis in this lesson?', ['No difference', 'Exegesis reads out of the text; eisegesis reads my own ideas into it', 'Exegesis uses Greek, eisegesis Hebrew', 'Exegesis is for pastors, eisegesis for believers'], 1,
     'ἐξ (out of) and εἰς (into) differ by one letter; no one admits to eisegesis, which is exactly why method is needed.'),
    ('Why is "what this passage means to me is..." a problem?', ['It is too humble', 'If meaning is decided by me, Scripture cannot correct me, only reflect me', 'Scripture is unrelated to me', 'It is impolite'], 1,
     'The right way: "This passage means..., and its application to me is..." One meaning, many applications.'),
    ('Taking Phil 4:13 as an example, what does "I can do all things" originally mean?', ['I will certainly pass the exam', 'Paul learned contentment in both plenty and want, and by Christ can face any circumstance', 'Christ guarantees my success', 'I can do anything'], 1,
     'See the context in 4:11-12; "all things" cannot be torn from the setting of contentment.'),
    ('What is the relation between the first five steps and the sixth of the six-step method?', ['The first five find the meaning; only the sixth turns to application', 'Application is the first step', 'All six happen at once', 'Application is the third step'], 0,
     'Most people jump straight to step six. The skeleton is three questions: what does it say, to whom, and how?'),
], ('When I read, am I looking for "what it means to me" or "what it means"?',
    'Have I read my own ideas into a text without knowing it?',
    'The one thing I will do this week (for example: take a passage through observation, context and genre first, then write the application):'))

mk('L17', [
    ('本課說讀敘事的原則，下列哪一項正確？', ['記載等於認可', '描述不等於規範；主角是神，不是那個人', '可單從一段敘事建立教義', '敘事常直接說教'], 1,
     '四條規則：描述≠規範；主角是神；敘事藉「怎麼講」說話；不可單從敘事建立教義。'),
    ('基甸求羊毛的段落，本課怎麼讀？', ['這是尋求神旨意的方法', '文本沒有稱讚他，真正信息是神對軟弱的人多麼耐心', '這是不信的罪', '這是祭司的程序'], 1,
     '他已領受清楚呼召還在求記號，還說「求你不要向我發怒」；把它讀成方法，等於把神的寬容讀成操作手冊。'),
    ('箴22:6 在本課是怎麼理解的？', ['神給家長的保證', '智慧文學的通則，不是合約', '一條律法', '預言'], 1,
     '把箴言當應許，會在孩子離開的那天以為神騙了你；也不能用它解釋別人的苦難或定自己的罪。'),
    ('希伯來詩的「平行體」是什麼意思？', ['押韻', '它「押意思」：同義、反義、遞進', '字數相同', '每行都是問句'], 1,
     '如詩19:1 同義，箴10:1 反義，詩1:1 遞進；讀不懂一行時，看它的平行行。'),
], ('我是否曾經把舊約人物的行動當成「照著做」的範例？',
    '我是否把箴言當成合約，用來解釋別人的苦難或定自己的罪？',
    '這週我要做的一件事（例如：讀一個敘事，只問「這裡神是怎樣的神」，不問「我該怎麼學他」）：'), [
    ('Which of the lesson\'s principles for reading narrative is correct?', ['Recording equals approving', 'Description is not prescription; the hero is God, not the person', 'Doctrine can be built from a single narrative', 'Narrative often preaches directly'], 1,
     'Four rules: description is not prescription; the hero is God; narrative speaks by how it tells; never build doctrine from narrative alone.'),
    ('How does the lesson read Gideon\'s fleece?', ['A method for seeking God\'s will', 'The text does not praise him; the real message is how patient God is with the weak', 'A sin of unbelief', 'A priestly procedure'], 1,
     'He had a clear call yet still asked for signs, even saying "do not be angry with me"; reading it as a method turns God\'s tolerance into an operating manual.'),
    ('How does the lesson understand Prov 22:6?', ['A guarantee to parents', 'A general truth of wisdom literature, not a contract', 'A law', 'A prophecy'], 1,
     'Treating a proverb as a promise makes you think God lied on the day your child leaves; nor may it explain others\' suffering or condemn myself.'),
    ('What does "parallelism" in Hebrew poetry mean?', ['Rhyme', 'It "rhymes in meaning": synonymous, antithetical, climactic', 'Equal word counts', 'Every line is a question'], 1,
     'Ps 19:1 synonymous, Prov 10:1 antithetical, Ps 1:1 climactic; when one line is unclear, look at its parallel line.'),
], ('Have I treated Old Testament characters\' actions as examples to copy?',
    'Do I treat proverbs as contracts, using them to explain others\' suffering or condemn myself?',
    'The one thing I will do this week (for example: read a narrative asking only "what kind of God is here", not "how should I imitate him"):'))

mk('L18', [
    ('本課說先知書主要在做什麼？', ['預測我們這個時代', '向當代講神的話；先知是約的檢察官，不是算命的', '只談審判', '只談未來'], 1,
     '讀先知第一個要問：神在對誰生氣？為什麼？'),
    ('耶29:11 的完整處境是什麼？', ['給順利之人的保證', '寫給已被擄到巴比倫的人，說他們要在異鄉住七十年，神仍沒有忘記', '給所有基督徒的承諾', '給以色列君王的警告'], 1,
     '耶29:1,5-6,10；它不是「你會順利」，而是「即使要在異鄉住七十年，我沒有忘記你」。'),
    ('本課說讀書信的第一個問題是什麼？', ['他的結論是什麼', '他在回應什麼具體事件', '他用什麼修辭', '他是不是使徒'], 1,
     '書信不是寫給我的信，是我讀到的信（如林前1:11）。'),
    ('啟1:3 要人對啟示錄怎樣？', ['破解密碼', '遵守其中所記載的', '預測日期', '避免閱讀'], 1,
     '啟示錄是給受逼迫教會的安慰書；患難、國度、忍耐是同一句話裡的三個詞（啟1:9），最後一句話是「來」。'),
], ('我是否曾抽掉處境，把一節應許用在自己身上？',
    '我是否曾用主的再來去恐嚇人，或熱衷於破解日期？',
    '這週我要做的一件事（例如：把耶29:1-14 整段讀完，再回頭讀29:11）：'), [
    ('What does the lesson say the prophets mainly do?', ['Predict our age', 'Speak God\'s word to their own generation; prophets are the covenant\'s prosecutors, not fortune-tellers', 'Speak only judgment', 'Speak only of the future'], 1,
     'The first question in reading a prophet: with whom is God angry, and why?'),
    ('What is the full context of Jer 29:11?', ['An assurance to the prosperous', 'A letter to those already exiled in Babylon, telling them they will live in exile seventy years and God has not forgotten them', 'A promise to all Christians', 'A warning to Israel\'s kings'], 1,
     'Jer 29:1, 5-6, 10; it is not "you will do well" but "even if you must live seventy years in exile, I have not forgotten you."'),
    ('What does the lesson say is the first question in reading an epistle?', ['What is his conclusion', 'What specific situation is he responding to', 'What rhetoric does he use', 'Is he an apostle'], 1,
     'An epistle is not a letter written to me but a letter I read (for example 1 Cor 1:11).'),
    ('What does Rev 1:3 call readers to do with Revelation?', ['Decode it', 'Keep what is written in it', 'Predict dates', 'Avoid reading it'], 1,
     'Revelation is a comfort book for a persecuted church; tribulation, kingdom and patience are three words in one sentence (Rev 1:9), and the last word is "Come."'),
], ('Have I ever stripped a promise of its context to apply it to myself?',
    'Have I used the Lord\'s return to frighten people, or been eager to decode dates?',
    'The one thing I will do this week (for example: read all of Jer 29:1-14, then go back to 29:11):'))

mk('L19', [
    ('本課的「救贖歷史六幕」依序是什麼？', ['創造、墮落、應許、基督、教會、新天新地', '創造、應許、墮落、教會、基督、新天新地', '墮落、創造、基督、應許、教會、新天新地', '應許、創造、墮落、基督、新天新地、教會'], 0,
     '讀任何一段先問：我站在第幾幕？'),
    ('本課最實用的判準「可複製性」說明什麼？', ['只有有亮光的人才看得出連結', '別人照同樣步驟能自己得到的才是解經；需要只有你有的洞見，不是屬靈而是裝飾', '連結越新奇越好', '聖靈不需要方法'], 1,
     '救贖歷史式從救贖歷史位置出發；靈意解經式從表面相似出發、自創對應。'),
    ('路24:27 的「從摩西和眾先知起」給我們什麼提醒？', ['不必讀舊約', '通往基督的路，必須經過經文本身', '基督只在福音書', '只讀預言'], 1,
     '說得出是哪一種正當方式（直接預言、預表、軌跡、對比成全、神的品格）就是解經；說不出來就是裝飾。'),
    ('我的解經結論要達到什麼要求，才能傳到第三代？', ['有個人獨特的洞見', '別人可以自己走到', '越屬靈越好', '越簡短越好'], 1,
     '不可複製的看見傳不到第三代；我先被經文打到，才把它講給別人。'),
], ('我現在讀的一段經文，站在救贖歷史第幾幕？它怎樣指向基督？',
    '我是否曾因為「表面相似」就連結兩處經文？',
    '這週我要做的一件事（例如：選一段經文，說出它屬於五種指向基督方式中的哪一種，並寫下別人如何照步驟重走）：'), [
    ('What are the lesson\'s six acts of redemptive history, in order?', ['Creation, fall, promise, Christ, church, new heaven and earth', 'Creation, promise, fall, church, Christ, new heaven and earth', 'Fall, creation, Christ, promise, church, new heaven and earth', 'Promise, creation, fall, Christ, new heaven and earth, church'], 0,
     'Before reading any passage ask: which act am I standing in?'),
    ('What does the most practical test, "reproducibility," say?', ['Only the enlightened can see the link', 'What others can reach by the same steps is exegesis; needing an insight only you have is decoration, not spirituality', 'The more novel the link the better', 'The Spirit needs no method'], 1,
     'The redemptive-historical way starts from a place in redemptive history; the allegorical way starts from surface similarity and invents correspondences.'),
    ('What does "beginning from Moses and all the prophets" (Luke 24:27) remind us?', ['No need to read the Old Testament', 'The road to Christ must pass through the text itself', 'Christ is only in the Gospels', 'Read only prophecy'], 1,
     'If you can name which legitimate way (direct prophecy, type, trajectory, contrast/fulfilment, God\'s character) it is, that is exegesis; if not, it is decoration.'),
    ('What must my interpretive conclusion meet in order to pass to a third generation?', ['A uniquely personal insight', 'Others can reach it themselves', 'The more spiritual the better', 'The shorter the better'], 1,
     'An unreproducible insight does not reach the third generation; I am struck by the text first, then tell it to others.'),
], ('Which act of redemptive history is my current passage in? How does it point to Christ?',
    'Have I ever linked two passages merely because of surface similarity?',
    'The one thing I will do this week (for example: choose a passage, name which of the five ways it points to Christ, and write how others could retrace the steps):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
