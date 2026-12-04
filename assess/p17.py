# 第十七部「文化與福音」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L109', [
    ('「不可跪拜」與「當孝敬父母」是什麼關係？', ['互相衝突，要二選一', '同一位神說的——敬而不拜，不是二選一', '孝道已被廢', '只有孝是誡命'], 1,
     '出20:5,12；弗6:1-3。'),
    ('祖先能賜福降禍嗎？', ['能', '不能——賜福的那一位，正是吩咐我孝敬父母的那一位', '要看祭拜', '只能降禍'], 1,
     '徒17:29；林前10:19-21。'),
    ('我不上香，如何表現孝？', ['不必表現', '回家、端飯、陪病、接電話——用活著的時候的孝', '多燒紙', '付錢請人代拜'], 1,
     '提前5:4,8；太15:3-6。'),
    ('我是全家第一個信主的人，是背祖嗎？', ['是', '不是——我是第一個回到造我們祖先的那位神那裡的人', '是，要補償', '是，要等父母過世'], 1,
     '啟22:8-9；徒17:30-31。'),
], ('我的「不上香」，是否被我當成了「不照顧父母」的藉口？',
    '父母的哪一件事，我今天可以用行動去孝敬？',
    '這週我要做的一件事（例如：打電話給父母，問他們需要什麼，並實際幫一件事）：'), [
    ('How do "do not bow down" and "honour your father and mother" relate?', ['They conflict; pick one', 'Spoken by the same God: honour without worship, not either-or', 'Filial piety is abolished', 'Only honour is a command'], 1,
     'Exod 20:5, 12; Eph 6:1-3.'),
    ('Can ancestors bless or curse?', ['Yes', 'No: the One who blesses is the One who told me to honour my parents', 'Depends on the offerings', 'They can only curse'], 1,
     'Acts 17:29; 1 Cor 10:19-21.'),
    ('If I do not burn incense, how do I show filial piety?', ['No need', 'Go home, serve meals, accompany them in illness, answer calls: honour them while they live', 'Burn more paper', 'Pay someone to bow for me'], 1,
     '1 Tim 5:4, 8; Matt 15:3-6.'),
    ('I am the first believer in my family; am I betraying ancestors?', ['Yes', 'No: I am the first to return to the God who made our ancestors', 'Yes, must make amends', 'Yes, wait until parents die'], 1,
     'Rev 22:8-9; Acts 17:30-31.'),
], ('Have I used "not burning incense" as an excuse not to care for my parents?',
    'What can I do today to honour my parents in action?',
    'The one thing I will do this week (for example: phone my parents, ask what they need, and actually help with one thing):'))

mk('L110', [
    ('「愛主勝過愛父母」是什麼意思？', ['要與家人切割', '是次序：先有對的王，才有真正看顧家的兒女', '父母不重要', '要少愛父母'], 1,
     '路14:26；太10:37。'),
    ('路14:26 的「恨」是什麼？', ['真的恨', '比較語，不是切割令；耶穌在十字架上還在安排祂的母親', '要離家', '要斷絕關係'], 1,
     '約19:26-27；創29:30-31。'),
    ('看顧家人與真道的關係是什麼？', ['無關', '看顧家裡的人是真道的一部分——不看顧的，是背了真道', '服事比家重要', '家人排第二'], 1,
     '提前5:8；弗6:4。'),
    ('家人用「孝順」「你不是說要無己嗎」向我索取，我要照做嗎？', ['要', '不必——捨己是我自願向神交出的，沒有人可以向我索取', '要，為了和睦', '要，這是無己'], 1,
     '路15:20 那位父親跑去抱著他。'),
], ('我是否曾用「服事很忙」當作不照顧家人的理由？',
    '家人的哪句「無己」要求，是我需要誠實與神分辨的？',
    '這週我要做的一件事（例如：留一段不被打擾的時間給家人，並先聽他們說話）：'), [
    ('What does "love the Lord more than parents" mean?', ['Cut off the family', 'An order: first the right King, then children who truly care for the family', 'Parents don\'t matter', 'Love parents less'], 1,
     'Luke 14:26; Matt 10:37.'),
    ('What is the "hate" of Luke 14:26?', ['Literal hatred', 'A comparative term, not a command to cut off; Jesus on the cross still arranged for his mother', 'Leave home', 'Sever relations'], 1,
     'John 19:26-27; Gen 29:30-31.'),
    ('How do caring for family and the true faith relate?', ['Unrelated', 'Caring for one\'s own is part of the true faith; whoever does not has denied it', 'Ministry is more important than home', 'Family is second'], 1,
     '1 Tim 5:8; Eph 6:4.'),
    ('If family demands "filial piety" or "you said self-denial" of me, must I comply?', ['Yes', 'No: self-denial is voluntarily surrendered to God; no one may demand it of me', 'Yes, for peace', 'Yes, that is self-denial'], 1,
     'Luke 15:20: the father ran and embraced him.'),
], ('Have I used "ministry is busy" as a reason not to care for my family?',
    'Which "self-denial" demand from family do I need to discern honestly before God?',
    'The one thing I will do this week (for example: set aside uninterrupted time for family and listen first):'))

mk('L111', [
    ('恐懼的出路是什麼？', ['換一個更靈的保護', '認識那位已在十字架上公開誇勝、又數過我頭髮的父', '多拜幾位', '避開禁忌'], 1,
     '西2:15；太10:29-31。'),
    ('聖經禁止占卜，是因為什麼？', ['那些都不靈', '百姓不當求問自己的神嗎？不求問別的聲音', '怕被傳染', '怕鬼'], 1,
     '申18:10-12；賽8:19-20。'),
    ('平安符能降禍或降福嗎？', ['能降禍', '不能降禍也無力降福；我的平安是一位活著的主', '能降福', '要看靈不靈'], 1,
     '耶10:5；詩91:1-2。'),
    ('「愛裡沒有懼怕」說明什麼？', ['不要害怕', '我不是被抓在誰的手裡，我是被抱在父的懷裡', '要更努力', '要禁食'], 1,
     '約壹4:18；來2:14-15。'),
], ('我最怕的是什麼？我是向誰求平安？',
    '過去算命的話，我是否還受綑綁？',
    '這週我要做的一件事（例如：讀西2:15，把一個我害怕的話對耶穌說，宣告「祢已誇勝」）：'), [
    ('What is the way out of fear?', ['A more effective protection', 'Knowing the Father who triumphed openly on the cross and numbers my hairs', 'Worship more gods', 'Avoid taboos'], 1,
     'Col 2:15; Matt 10:29-31.'),
    ('Why does Scripture forbid divination?', ['They do not work', 'Should not a people consult their God? No other voice', 'Fear of contagion', 'Fear of ghosts'], 1,
     'Deut 18:10-12; Isa 8:19-20.'),
    ('Can a peace charm bring harm or blessing?', ['Harm', 'It cannot harm and has no power to bless; my peace is a living Lord', 'Blessing', 'Depends on potency'], 1,
     'Jer 10:5; Ps 91:1-2.'),
    ('What does "perfect love casts out fear" show?', ['Do not be afraid', 'I am not held in anyone\'s grip; I am held in the Father\'s arms', 'Try harder', 'Fast'], 1,
     '1 John 4:18; Heb 2:14-15.'),
], ('What do I fear most? From whom do I seek peace?',
    'Am I still bound by words once spoken in fortune-telling?',
    'The one thing I will do this week (for example: read Col 2:15, tell Jesus one fear, and declare "you have triumphed"):'))

mk('L112', [
    ('約翰的「道」與老子的「道」是同一個嗎？', ['是', '老子說道不可道；約翰說道成了肉身——那不可名的道有了名字：耶穌', '約翰借用老子', '無關但相似'], 1,
     '約1:1-4,14。'),
    ('捨己是無為或無我嗎？', ['是', '都不是——是換王：我還在，只是不再作主', '是無我', '是修養'], 1,
     '西2:8-10。'),
    ('長輩心裡的尋求，神看不看？', ['不看', '神將永遠安置在世人心裡；祂離我們各人不遠', '都是錯的', '只有基督徒才有'], 1,
     '傳3:11；徒17:27-28；羅1:19-21。'),
    ('「耶穌也是聖人之一」錯在哪裡？', ['沒有錯', '神本性一切的豐盛都居住在基督裡面——祂不是聖人之一', '耶穌不是人', '聖人都是假的'], 1,
     '西2:9；林前1:22-24。'),
], ('我與學佛或讀國學的人談福音時，是貶抑他們，還是講成「都一樣」？',
    '我是否仍有「補一塊」的想法？',
    '這週我要做的一件事（例如：問一位朋友「你的信仰裡，你最珍惜的是什麼」，並真誠地聽）：'), [
    ('Is John\'s "Word" the same as Laozi\'s "Dao"?', ['Yes', 'Laozi says the Dao cannot be named; John says the Word became flesh: the unnameable has a name, Jesus', 'John borrowed from Laozi', 'Unrelated but similar'], 1,
     'John 1:1-4, 14.'),
    ('Is self-denial "non-action" or "no-self"?', ['Yes', 'Neither: it is a change of king: I remain, but no longer rule', 'It is no-self', 'It is cultivation'], 1,
     'Col 2:8-10.'),
    ('Does God see my elders\' seeking?', ['No', 'God set eternity in human hearts; he is not far from each of us', 'All is wrong', 'Only Christians seek'], 1,
     'Eccl 3:11; Acts 17:27-28; Rom 1:19-21.'),
    ('What is wrong with "Jesus is one sage among others"?', ['Nothing', 'All the fullness of deity dwells in Christ: he is not one of the sages', 'Jesus is not human', 'Sages are all false'], 1,
     'Col 2:9; 1 Cor 1:22-24.'),
], ('When I talk with those who follow Buddhism or Chinese classics, do I belittle them or say "it is all the same"?',
    'Do I still think I need to "add a piece"?',
    'The one thing I will do this week (for example: ask a friend "what do you treasure most in your faith?" and listen sincerely):'))

mk('L113', [
    ('福音與文化的關係是什麼？', ['屬於某一種文化', '進入每一種文化，卻不屬於任何一種——不是華人的基督，是萬民的基督', '應該消除文化', '只有西方文化是福音'], 1,
     '啟7:9-10；徒2:8,11。'),
    ('處境化的準則是什麼？', ['教會習慣', '聖經；聖靈和使徒定意不將別的重擔放在人身上', '多數人意見', '傳統'], 1,
     '徒15:10-11,28-29。'),
    ('「向甚麼樣的人就作甚麼樣的人」是誰彎腰？', ['別人向我彎腰', '我——我甘心作眾人的僕人', '福音彎腰', '文化彎腰'], 1,
     '林前9:19,22-23。'),
    ('我的下一代是什麼？', ['我的產業', '應許的對象，不是我的產業', '教會的資源', '我的延續'], 1,
     '徒15:14；彼前1:1-2。'),
], ('我是否把自己習慣的方式，當成了福音「不可少」的？',
    '我對下一代，有沒有把「我的方式」當成他們的重擔？',
    '這週我要做的一件事（例如：問一位年輕人「你覺得教會裡哪件事讓你難以進來」，並先聽）：'), [
    ('How do the gospel and culture relate?', ['The gospel belongs to one culture', 'It enters every culture yet belongs to none: not the Christ of the Chinese, but of all peoples', 'Culture should be eliminated', 'Only Western culture is the gospel'], 1,
     'Rev 7:9-10; Acts 2:8, 11.'),
    ('What is the standard of contextualisation?', ['Church habits', 'Scripture; the Spirit and the apostles resolved to lay no further burden', 'Majority opinion', 'Tradition'], 1,
     'Acts 15:10-11, 28-29.'),
    ('"To all people I became all things": who bends down?', ['Others bend to me', 'I do: I gladly make myself a servant to all', 'The gospel bends', 'Culture bends'], 1,
     '1 Cor 9:19, 22-23.'),
    ('What is my next generation?', ['My inheritance', 'The people of promise, not my inheritance', 'A church resource', 'My continuation'], 1,
     'Acts 15:14; 1 Pet 1:1-2.'),
], ('Have I taken my own habits as "essential" to the gospel?',
    'Have I made "my way" a burden for the next generation?',
    'The one thing I will do this week (for example: ask a young person "what makes church hard to enter?" and listen first):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
