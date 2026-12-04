# 第十五部「教會論」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L98', [
    ('教會是什麼？', ['我加入的組織', '祂建造的身體——我信主那天就已被放進去了', '一棟建築', '牧師的團隊'], 1,
     '太16:18；林前12:13。'),
    ('「我要建造我的教會」，誰是建造者？', ['牧師', '耶穌；我是活石、是同工，不是建造者', '長老會', '我自己'], 1,
     '彼前2:4-5；撒下7:11 耶和華必為你建立家室。'),
    ('聖經用身體、家、聖殿來講教會，說明什麼？', ['只是比喻', '我是身上的肢體：我不能說「我用不著你」，也沒人能對我說「用不著你」', '教會是建築', '教會是公司'], 1,
     '林前12:21-27；弗2:19-22。'),
    ('教會的頭是誰？', ['牧師', '基督——直到祂來', '長老', '我'], 1,
     '弗1:22-23；西1:18。'),
], ('我是否把教會當成「我去的地方」，而不是「我所屬的身體」？',
    '我被教會傷過的經驗，如何影響我看「基督的身體」？',
    '這週我要做的一件事（例如：主動問候一位弟兄或姊妹，並為他代禱）：'), [
    ('What is the church?', ['An organisation I join', 'His body that he builds: I was placed in it the day I believed', 'A building', 'The pastor\'s team'], 1,
     'Matt 16:18; 1 Cor 12:13.'),
    ('"I will build my church": who is the builder?', ['The pastor', 'Jesus; I am a living stone and co-worker, not the builder', 'The elders', 'Myself'], 1,
     '1 Pet 2:4-5; 2 Sam 7:11: the Lord will make you a house.'),
    ('What do the images of body, family and temple show?', ['Mere metaphors', 'I am a member of the body: I cannot say "I have no need of you," nor can anyone say it to me', 'The church is a building', 'The church is a company'], 1,
     '1 Cor 12:21-27; Eph 2:19-22.'),
    ('Who is the head of the church?', ['The pastor', 'Christ, until he comes', 'The elders', 'Me'], 1,
     'Eph 1:22-23; Col 1:18.'),
], ('Do I treat the church as "a place I go" rather than "a body I belong to"?',
    'How does my being hurt by a church affect how I see "the body of Christ"?',
    'The one thing I will do this week (for example: greet a brother or sister and pray for them):'))

mk('L99', [
    ('真教會在哪裡？', ['在最大的宗派', '在基督作頭的地方——祂在燈臺中間行走', '在最古老的', '在最純正的組織'], 1,
     '啟2:1,5；提前3:15。'),
    ('合一是誰做出來的？', ['我們努力的成果', '聖靈所賜的；我不製造它，我竭力保守它', '制度', '大家一樣'], 1,
     '弗4:3；約17:21。'),
    ('合一的根據是什麼？', ['制度或大家一樣', '一主、一信、一洗、一神', '共同的活動', '同一個領袖'], 1,
     '弗4:4-6。'),
    ('合一等於沉默嗎？', ['是', '不——保羅當面抵擋磯法，是為了福音的真理，也是為了合一', '是，要避免衝突', '是，只講愛'], 1,
     '加2:11,14；弗4:15 在愛中說誠實話。'),
], ('我是否把「合一」當成「大家一樣」或「不要講」？',
    '我在所屬的地方，是否「連於元首」並守住真道與愛？',
    '這週我要做的一件事（例如：為另一個宗派的一位基督徒代禱，並讚賞他們的一件事）：'), [
    ('Where is the true church?', ['In the largest denomination', 'Where Christ is head: he walks among the lampstands', 'In the oldest', 'In the purest organisation'], 1,
     'Rev 2:1, 5; 1 Tim 3:15.'),
    ('Who produces unity?', ['The fruit of our effort', 'The Spirit gives it; I do not make it, I eagerly keep it', 'Institutions', 'Everyone being alike'], 1,
     'Eph 4:3; John 17:21.'),
    ('What is the ground of unity?', ['Institution or sameness', 'One Lord, one faith, one baptism, one God', 'Shared activities', 'One leader'], 1,
     'Eph 4:4-6.'),
    ('Is unity the same as silence?', ['Yes', 'No: Paul opposed Cephas to his face for the truth of the gospel, and for unity', 'Yes, avoid conflict', 'Yes, speak only of love'], 1,
     'Gal 2:11, 14; Eph 4:15: speaking the truth in love.'),
], ('Do I treat "unity" as "sameness" or "do not speak"?',
    'Where I am, do I "hold fast to the Head" and keep truth and love?',
    'The one thing I will do this week (for example: pray for a Christian of another denomination and appreciate one thing about them):'))

mk('L100', [
    ('洗禮使人得救嗎？', ['是', '不是——信靠基督使人得救，洗禮是歸入基督的記號與印證', '是，沒洗就不得救', '洗禮取代信心'], 1,
     '加3:26-27；彼前3:21 良心無虧。'),
    ('洗禮的意義是什麼？', ['會員入會', '與基督同死同埋葬同復活，活出新生的樣式', '洗去舊習', '家族儀式'], 1,
     '羅6:4；西2:12。'),
    ('我受洗多年，生命沒有什麼不同，是白受了嗎？', ['是', '不是——洗禮是記號，我仍要「披戴基督」，並活出新生的樣式', '要重洗', '要求更多經驗'], 1,
     '加3:27；羅6:4。'),
    ('受洗是「背祖」嗎？', ['是', '不是——洗禮是歸入基督，我仍以愛與孝敬待家人', '是，所以要等父母過世', '是，要拒絕'], 1,
     '太28:19-20；弗6:2 孝敬父母。'),
], ('我是把洗禮當成「得救的條件」，還是「歸入基督的記號」？',
    '我的生活，有沒有「新生的樣式」可見？',
    '這週我要做的一件事（例如：回想受洗的日子，讀羅6:4，寫下我今天如何「向罪死、向神活」）：'), [
    ('Does baptism save?', ['Yes', 'No: trusting Christ saves; baptism is the sign and seal of entry into Christ', 'Yes, no baptism no salvation', 'Baptism replaces faith'], 1,
     'Gal 3:26-27; 1 Pet 3:21: a good conscience.'),
    ('What does baptism mean?', ['Church membership', 'Dying, being buried and rising with Christ and walking in newness of life', 'Washing off old habits', 'A family ritual'], 1,
     'Rom 6:4; Col 2:12.'),
    ('I was baptised years ago and see no difference; was it in vain?', ['Yes', 'No: baptism is a sign; I still "put on Christ" and walk in newness of life', 'Be baptised again', 'Demand more experiences'], 1,
     'Gal 3:27; Rom 6:4.'),
    ('Is being baptised "betraying ancestors"?', ['Yes', 'No: baptism is entry into Christ; I still honour and love my family', 'Yes, so wait until parents die', 'Yes, so refuse'], 1,
     'Matt 28:19-20; Eph 6:2: honour your father and mother.'),
], ('Do I treat baptism as "a condition of salvation" or "a sign of entry into Christ"?',
    'Is "newness of life" visible in my life?',
    'The one thing I will do this week (for example: recall my baptism day, read Rom 6:4, and write how I "die to sin and live to God" today):'))

mk('L101', [
    ('聖餐是誰的桌子？', ['我的成績單', '主的桌子——擺桌子的是祂，請我來的也是祂', '牧師的桌子', '教會的桌子'], 1,
     '路22:19-20。'),
    ('「記念」是什麼意思？', ['只在腦裡想', '記念祂為我捨的身體、為我流的血——已經成了', '重新獻祭', '重複祭祀'], 1,
     '路22:19；林前11:26。'),
    ('「不按理吃喝」指什麼？', ['罪人不配', '輕看身體——主的懲治是為了免得定罪，不是定罪', '沒受洗', '沒禁食'], 1,
     '林前11:27-29,32-33。'),
    ('每一次擘餅，我在做什麼？', ['重複儀式', '表明祂的死，直等到祂來——這桌子是筵席的預嚐', '獻祭', '贖罪'], 1,
     '林前11:26；路22:16。'),
], ('我來領聖餐時，是帶著「成績單」，還是帶著「祂的邀請」？',
    '我們雖多仍是一個餅——我有沒有輕看哪位弟兄姊妹？',
    '這週我要做的一件事（例如：領聖餐前，先與一位有嫌隙的人和好）：'), [
    ('Whose table is the Lord\'s Supper?', ['My report card', 'The Lord\'s table: he sets it and he invites me', 'The pastor\'s table', 'The church\'s table'], 1,
     'Luke 22:19-20.'),
    ('What does "remembrance" mean?', ['Merely thinking', 'Remembering his body given and blood shed for me: it is finished', 'Offering a new sacrifice', 'Repeating a sacrifice'], 1,
     'Luke 22:19; 1 Cor 11:26.'),
    ('What is "eating in an unworthy manner"?', ['Sinners are unworthy', 'Despising the body: the Lord\'s discipline is so we are not condemned', 'Not baptised', 'Not fasting'], 1,
     '1 Cor 11:27-29, 32-33.'),
    ('What am I doing each time we break bread?', ['Repeating a ritual', 'Proclaiming his death until he comes: this table is a foretaste of the feast', 'Sacrificing', 'Atoning'], 1,
     '1 Cor 11:26; Luke 22:16.'),
], ('When I come to the Supper, do I bring a "report card" or "his invitation"?',
    'We are many yet one bread: have I despised any brother or sister?',
    'The one thing I will do this week (for example: before the Supper, reconcile with someone I am estranged from):'))

mk('L102', [
    ('職分的目的是什麼？', ['成為階層', '為要成全聖徒各盡其職，建立基督的身體', '管理群羊', '賺取地位'], 1,
     '弗4:11-12。'),
    ('「全體祭司」說明什麼？', ['只有牧師是祭司', '我是有君尊的祭司；中保只有一位，我不需要別人替我去到神面前', '祭司要按立', '祭司只在聖殿'], 1,
     '彼前2:9；提前2:5。'),
    ('牧者與群羊的關係是什麼？', ['牧者是主人', '牧者是群羊的榜樣，不是主人；群羊是神用自己的血所買來的', '牧者是中保', '牧者決定一切'], 1,
     '彼前5:2-3；徒20:28。'),
    ('在你們中間要怎樣才為大？', ['有權柄', '誰願為首，就必作眾人的僕人', '擁有職位', '奉獻多'], 1,
     '可10:42-45；太23:8 你們只有一位師傅。'),
], ('我是否把牧者看成「比較屬靈」的階層？',
    '我是否曾因「順服」而放棄保護自己的界限？',
    '這週我要做的一件事（例如：為我的牧者代禱，並問他「我可以怎樣幫助你」）：'), [
    ('What is the purpose of the offices?', ['To become a hierarchy', 'To equip the saints for the work of ministry and build up Christ\'s body', 'To manage the flock', 'To earn status'], 1,
     'Eph 4:11-12.'),
    ('What does the "priesthood of all believers" show?', ['Only pastors are priests', 'I am a royal priest; there is one Mediator and I need none to bring me to God', 'Priests must be ordained', 'Priests only in the temple'], 1,
     '1 Pet 2:9; 1 Tim 2:5.'),
    ('What is the relation of pastor and flock?', ['The pastor is master', 'The pastor is an example, not master; the flock was bought with God\'s own blood', 'The pastor is mediator', 'The pastor decides all'], 1,
     '1 Pet 5:2-3; Acts 20:28.'),
    ('How does one become great among you?', ['Having authority', 'Whoever wants to be first must be servant of all', 'Holding an office', 'Giving much'], 1,
     'Mark 10:42-45; Matt 23:8: you have one teacher.'),
], ('Do I see the pastor as a "more spiritual" class?',
    'Have I given up my protective boundaries in the name of "submission"?',
    'The one thing I will do this week (for example: pray for my pastor and ask "how can I help you?"):'))

mk('L103', [
    ('使命的主詞是誰？', ['教會', '神：權柄是祂的，生長是祂的，同在是祂的', '宣教士', '牧師'], 1,
     '太28:18-20；林前3:6-7。'),
    ('大使命的主動詞是什麼？', ['去', '使人作門徒——作祂的門徒，不是我的門徒', '施洗', '教導'], 1,
     '太28:19。'),
    ('「作見證」該怎麼做？', ['完成配額', '講我所看見所聽見的；口才不好也可以', '要有完美生命', '要等到有能力'], 1,
     '徒1:8；約13:34-35。'),
    ('敬拜、造就、宣教，三個向度的中心是什麼？', ['教會', '基督', '宣教', '牧師'], 1,
     '弗3:10,21；弗4:15-16。'),
], ('我是否把「人」當成「專案」或「數字」？',
    '我是否因為口才不好或生命不夠好而不敢作見證？',
    '這週我要做的一件事（例如：向一位朋友說「我看見的、聽見的、耶穌為我做的一件事」）：'), [
    ('Who is the subject of the mission?', ['The church', 'God: authority is his, growth is his, presence is his', 'The missionary', 'The pastor'], 1,
     'Matt 28:18-20; 1 Cor 3:6-7.'),
    ('What is the main verb of the Great Commission?', ['Go', 'Make disciples: his disciples, not mine', 'Baptise', 'Teach'], 1,
     'Matt 28:19.'),
    ('How should I "witness"?', ['Fulfil a quota', 'Tell what I have seen and heard; poor eloquence is fine', 'Have a perfect life', 'Wait until I have power'], 1,
     'Acts 1:8; John 13:34-35.'),
    ('What is the centre of the three dimensions of worship, edification and mission?', ['The church', 'Christ', 'Mission', 'The pastor'], 1,
     'Eph 3:10, 21; Eph 4:15-16.'),
], ('Do I treat people as "projects" or "numbers"?',
    'Do I dare not witness because I am not eloquent or not good enough?',
    'The one thing I will do this week (for example: tell a friend one thing I have seen and heard that Jesus did for me):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
