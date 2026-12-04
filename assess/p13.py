# 第十三部「屬靈操練」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L86', [
    ('本課說「操練」是什麼？', ['賺恩典的階梯', '把自己放在能看見祂的位置上——恩典的管道，不是功德的階梯', '可有可無的活動', '比稱義更重要的事'], 1,
     '林後3:18 敞著臉看主的榮光，變成主的形狀；提前4:7-8 在敬虔上操練。'),
    ('我的地位與操練的關係是什麼？', ['操練多就地位高', '地位在稱義那天就完成了；操練不加一分，漏掉也不減一分——而我仍要操練，因為我想看見祂', '不操練就失去救恩', '操練取代稱義'], 1,
     '加3:3 你們既靠聖靈開始，如今還靠肉體成全嗎？'),
    ('「水管不是水源」說明什麼？', ['讀經禱告給我生命', '讀經禱告是管道，生命來自在裡面的那一位', '水管比水源重要', '不需要水管'], 1,
     '約15:4-5 離了我，你們就不能做什麼。'),
    ('我靈修斷了、禱告不出來時，神會離我遠一點嗎？', ['會', '不會；操練不是交換條件，祂的同在不靠我的連續紀錄', '要補回進度', '要加倍操練'], 1,
     '路10:41-42 馬利亞選擇了那上好的福分；腓2:12-13 我做成，因為祂在我裡面運行。'),
], ('我的操練，是在「賺」，還是在「看見祂」？',
    '我靈修斷了，是否覺得神離我遠了？',
    '這週我要做的一件事（例如：每天花十分鐘，只問「我今天看見祂什麼」，不記進度）：'), [
    ('What does the lesson say "discipline" is?', ['A ladder to earn grace', 'Placing myself where I can see him: a channel of grace, not a ladder of merit', 'An optional activity', 'More important than justification'], 1,
     '2 Cor 3:18: beholding the glory of the Lord with unveiled face, being changed into his image; 1 Tim 4:7-8: train yourself for godliness.'),
    ('What is the relation of my standing and discipline?', ['More discipline, higher standing', 'Standing was completed the day of justification; discipline adds nothing and omitting it subtracts nothing, yet I still train because I want to see him', 'No discipline loses salvation', 'Discipline replaces justification'], 1,
     'Gal 3:3: having begun by the Spirit, are you now being perfected by the flesh?'),
    ('What does "the pipe is not the spring" show?', ['Reading and prayer give me life', 'Reading and prayer are channels; life comes from the One within', 'The pipe is more important than the spring', 'No pipe is needed'], 1,
     'John 15:4-5: apart from me you can do nothing.'),
    ('When my devotion lapses and I cannot pray, does God draw away?', ['Yes', 'No; discipline is not a bargaining chip, and his presence does not depend on my unbroken record', 'I must make up the progress', 'I must double up'], 1,
     'Luke 10:41-42: Mary chose the good portion; Phil 2:12-13: I work because he works in me.'),
], ('Is my discipline "earning" or "seeing him"?',
    'When my devotion lapsed, did I feel God had drawn away?',
    'The one thing I will do this week (for example: spend ten minutes a day asking only "what did I see of him today," with no progress record):'))

mk('L87', [
    ('禱告是什麼？', ['說服神改變心意的技巧', '兒子向父說話——父早已知道我的需要，卻仍要我開口', '只有被聽見才算', '一種交易'], 1,
     '太6:8-9；羅8:15。'),
    ('羅8:26 說我禱告不出來、只會哭，這樣算禱告嗎？', ['不算', '算——聖靈親自用說不出來的歎息替我禱告', '要找牧師代禱', '要念固定的詞'], 1,
     '羅8:26-27。'),
    ('神說「不」的時候，本課怎麼看？', ['我信心不夠', '祂仍是我的父；保羅三次求，得到的是「我的恩典夠你用的」（林後12:8-9）', '禱告無效', '要加倍禱告'], 1,
     '太26:39 耶穌也說「不要照我的意思，只要照你的意思」。'),
    ('路11:11-13 的「父不給石頭」說明什麼？', ['禱告是交換條件', '父給的是祂自己——聖靈', '求什麼都給', '父不管小事'], 1,
     '禱告不是交換條件；來4:16 坦然無懼地來。'),
], ('我現在向神說話，是用「兒子」的口氣，還是「說服者」的口氣？',
    '我有沒有一件事求了很久沒有得到，並以為是自己不夠格？',
    '這週我要做的一件事（例如：用「阿爸，父」開頭，直接說出我最重的一件事，不修飾）：'), [
    ('What is prayer?', ['A technique to persuade God to change his mind', 'A son speaking to the Father: the Father already knows my need, yet wants me to speak', 'Only counts if heard', 'A trade'], 1,
     'Matt 6:8-9; Rom 8:15.'),
    ('When I cannot pray and can only weep (Rom 8:26), does it count as prayer?', ['No', 'Yes: the Spirit himself intercedes with groanings too deep for words', 'Ask a pastor to pray', 'Recite fixed words'], 1,
     'Rom 8:26-27.'),
    ('How does the lesson see God saying "no"?', ['My faith is insufficient', 'He is still my Father; Paul asked three times and received "my grace is sufficient for you" (2 Cor 12:8-9)', 'Prayer is ineffective', 'Pray twice as hard'], 1,
     'Matt 26:39: Jesus also said "not as I will, but as you will."'),
    ('What does "the Father does not give a stone" (Luke 11:11-13) show?', ['Prayer is a bargaining chip', 'What the Father gives is himself: the Holy Spirit', 'He gives whatever is asked', 'The Father ignores small things'], 1,
     'Prayer is not a bargaining chip; Heb 4:16: draw near with confidence.'),
], ('When I speak to God now, is it in the tone of a "son" or of a "persuader"?',
    'Is there something I have asked long without receiving that I assumed meant I was unworthy?',
    'The one thing I will do this week (for example: begin "Abba, Father" and say my heaviest matter directly, unpolished):'))

mk('L88', [
    ('耶15:16 把神的話比作什麼？', ['進度', '食物——我得著你的言語就當食物吃了', '武器', '合約'], 1,
     '神的話不是要讀完的進度，是要吃進去的食物。'),
    ('聖經的「默想」與東方的「冥想」差別是什麼？', ['沒有差別', '默想是咀嚼、是充滿，不是清空——把神的話放在口中反覆說，直到進到心裡', '默想是靜坐發呆', '默想是不用聖經'], 1,
     '書1:8 這律法書不可離開你的口，總要晝夜思想；詩1:2 hagah。'),
    ('本課建議用什麼代替「讀了幾章」作為量尺？', ['讀了幾遍', '今天哪一句留在我嘴裡？', '讀了幾小時', '背了幾節'], 1,
     '雅1:22 要行道，不要單單聽道。'),
    ('約5:39-40 的警告是什麼？', ['不要查考', '查考聖經是為了到祂那裡去得生命；整本聖經指向基督', '只讀福音書', '只讀舊約'], 1,
     '路24:27；我查考聖經，是為了到祂那裡去。'),
], ('今天哪一句經文留在我嘴裡？',
    '我讀經是為了「讀完」，還是為了「吃進去」？',
    '這週我要做的一件事（例如：選一節經文，今天出聲唸十遍，並在一天中重複它）：'), [
    ('What does Jer 15:16 compare God\'s words to?', ['Progress', 'Food: "your words were found, and I ate them"', 'A weapon', 'A contract'], 1,
     'God\'s word is not progress to finish but food to eat.'),
    ('How does biblical "meditation" differ from Eastern "meditation"?', ['No difference', 'Meditation is chewing and filling, not emptying: keeping God\'s word in the mouth and repeating until it enters the heart', 'Sitting still and zoning out', 'Without the Bible'], 1,
     'Josh 1:8: the book of the law shall not depart from your mouth; meditate on it day and night; Ps 1:2 hagah.'),
    ('What does the lesson suggest as a measure in place of "how many chapters I read"?', ['How many times through', 'Which sentence stayed in my mouth today?', 'How many hours', 'How many verses memorised'], 1,
     'James 1:22: be doers of the word, not hearers only.'),
    ('What is the warning of John 5:39-40?', ['Do not search', 'Search the Scriptures to come to him for life; the whole Bible points to Christ', 'Read only the Gospels', 'Read only the Old Testament'], 1,
     'Luke 24:27; I search the Scriptures in order to go to him.'),
], ('Which verse stayed in my mouth today?',
    'Do I read in order to "finish" or to "take in"?',
    'The one thing I will do this week (for example: choose one verse, say it aloud ten times today, and repeat it through the day):'))

mk('L89', [
    ('禁食的「賞賜」，主詞是誰？（太6:18）', ['我的禁食', '父——祂在暗中察看，必然報答', '教會', '我的功德'], 1,
     '禁食不是我付出去的代價，是我騰出來的空間。'),
    ('賽58:6-7 神所揀選的禁食，騰出來的餅流向哪裡？', ['留給自己', '流向飢餓的人——騰出來的餅，有它該去的地方', '獻給教會', '倒掉'], 1,
     '賽58:3-4 他們禁食仍求利益，勒逼人。'),
    ('耶穌退到曠野（可1:35；路5:16），本課怎麼說？', ['逃避事工', '祂退到曠野是為了再往別處去——我獨處，是為了回到人中間', '祂不負責任', '祂更愛獨處'], 1,
     '獨處不是孤僻。'),
    ('以利亞（王上19:4-7）神先做了什麼，才對他說話？', ['責備他', '先叫他吃了兩次——我的身體是祂造的，不是我獻上的祭', '要他禁食', '要他離開'], 1,
     '誰不該禁食？本課提醒要顧念身體，不可用禁食傷害自己。'),
], ('我禁食或獨處，是在「付代價」，還是在「騰出空間」？',
    '我騰出來的，有沒有流向一位需要的人？',
    '這週我要做的一件事（例如：騰出一餐或一小時，把省下的餅或時間，送給一位需要的人）：'), [
    ('Who is the subject of the "reward" for fasting (Matt 6:18)?', ['My fasting', 'The Father: he sees in secret and will repay', 'The church', 'My merit'], 1,
     'Fasting is not a price I pay but a space I make.'),
    ('In the fast God chooses (Isa 58:6-7), where does the freed-up bread go?', ['Kept for myself', 'To the hungry: the bread made free has somewhere to go', 'Given to the church', 'Thrown out'], 1,
     'Isa 58:3-4: they fasted yet sought their own interest and oppressed workers.'),
    ('What does the lesson say about Jesus withdrawing to the wilderness (Mark 1:35; Luke 5:16)?', ['Escaping ministry', 'He withdrew in order to go elsewhere again: I am alone in order to return among people', 'He was irresponsible', 'He loved solitude more'], 1,
     'Solitude is not eccentricity.'),
    ('What did God do for Elijah (1 Kings 19:4-7) before speaking to him?', ['Rebuked him', 'First had him eat twice: my body is his creation, not a sacrifice I offer', 'Told him to fast', 'Told him to leave'], 1,
     'Who should not fast? The lesson reminds us to care for the body and not harm ourselves by fasting.'),
], ('Is my fasting or solitude "paying a price" or "making space"?',
    'Does what I free up flow toward someone in need?',
    'The one thing I will do this week (for example: free up a meal or an hour and give the saved bread or time to someone in need):'))

mk('L90', [
    ('本課說安息是什麼？', ['懶惰', '命令，不是懶惰：我停下來，因為神在作王，而我不是', '星期天專屬的事', '賺來的獎賞'], 1,
     '創2:2-3；出20:8-11。'),
    ('神為什麼在第七日歇了工？', ['因為祂累了', '祂的工已經完畢；那是祂先做給我看的', '要人效法偷懶', '要人拜祂'], 1,
     '我歇了自己的工，因為祂的工已經完成——「成了」是祂說的，不是我。'),
    ('申5:14-15 與出20 安息日誡命的對象特別提到誰？', ['只有主人', '僕婢也可以和你一樣安息——我不讓事工吃掉任何人的安息', '只有祭司', '只有猶太人'], 1,
     '安息是給僕婢的；也不讓任何人用事工吃掉我的。'),
    ('太11:28-30 耶穌的軛是什麼樣的？', ['沉重的', '容易的，擔子是輕省的——我的軛不是我自己扛的', '與我的軛一樣', '沒有軛'], 1,
     '詩127:1-2 祂賜給所愛的，必叫他安然睡覺。'),
], ('我一停下來就有罪惡感，這個罪惡感是誰說的？',
    '我的事工，是否吃掉了誰的安息（包括我自己的）？',
    '這週我要做的一件事（例如：安排一段不做事的時間，讀太11:28-30，說「成了是祢說的」）：'), [
    ('What does the lesson say rest is?', ['Laziness', 'A command, not laziness: I stop because God is king and I am not', 'Something exclusive to Sunday', 'A reward earned'], 1,
     'Gen 2:2-3; Exod 20:8-11.'),
    ('Why did God rest on the seventh day?', ['Because he was tired', 'His work was finished; he showed it to me first', 'To teach people to be idle', 'To be worshipped'], 1,
     'I rest from my work because his work is finished: "It is finished" was said by him, not by me.'),
    ('Whom do the Sabbath commands of Deut 5:14-15 and Exod 20 particularly mention?', ['Only the master', 'Servants may rest as you do: I do not let ministry eat anyone\'s rest', 'Only priests', 'Only Jews'], 1,
     'Rest is for servants too; and I do not let anyone use ministry to eat mine.'),
    ('What is Jesus\' yoke like (Matt 11:28-30)?', ['Heavy', 'Easy, with a light burden: my yoke is not one I carry by myself', 'The same as mine', 'There is no yoke'], 1,
     'Ps 127:1-2: he gives to his beloved sleep.'),
], ('When I stop I feel guilty. Whose voice is that guilt?',
    'Has my ministry eaten anyone\'s rest (including my own)?',
    'The one thing I will do this week (for example: schedule a time of doing nothing, read Matt 11:28-30, and say "\'it is finished\' was said by you"):'))

mk('L91', [
    ('創2:18 的「獨居不好」是什麼時候說的？', ['犯罪之後', '墮落之前——操練不是一個人的事，神把我放進身體裡', '洪水之後', '新約時代'], 1,
     '傳4:10 若是孤身跌倒，沒有別人扶起他來，這人就有禍了。'),
    ('雅5:16「彼此認罪」，本課怎麼說對象與範圍？', ['向全教會公開', '認罪是向神，也向一位可信的人——不是向全教會', '只向牧者', '不必向人'], 1,
     '約壹1:7,9 在光明中行；讓一個人知道我的罪。'),
    ('「問責」與「被管」的差別是什麼？', ['沒有差別', '問責不等於控制；沒有人可以轄管我的信心（林後1:24），我也不轄管任何人', '問責是牧者的權力', '問責是公開羞辱'], 1,
     '加6:1-2 以溫柔的心把他挽回；太18:15 私下、對等。'),
    ('群體操練的最終目的是什麼？', ['群體本身', '基督——有兩三個人奉祂的名聚會，那裡就有祂（太18:20）', '組織的規模', '紀律'], 1,
     '來3:13 天天彼此相勸，趁著還有今日；來10:24-25。'),
], ('我現在有沒有一位可以說真話、讓他知道我的罪的人？',
    '我是否曾把「問責」變成了控制，或把「隱惡揚善」變成了迴避？',
    '這週我要做的一件事（例如：向一位可信的弟兄或姊妹，說出一件我一直藏著的事，並請他為我代求）：'), [
    ('When was "it is not good to be alone" (Gen 2:18) said?', ['After the fall', 'Before the fall: discipline is not a solitary matter; God placed me in a body', 'After the flood', 'In the New Testament age'], 1,
     'Eccl 4:10: woe to him who is alone when he falls and has no one to lift him up.'),
    ('James 5:16, "confess your sins to one another": what does the lesson say about the audience and scope?', ['Publicly to the whole church', 'Confession is to God and also to one trusted person, not to the whole church', 'Only to the pastor', 'Not to people at all'], 1,
     '1 John 1:7, 9: walk in the light; let one person know my sin.'),
    ('How do "accountability" and "being controlled" differ?', ['No difference', 'Accountability is not control; no one may lord it over my faith (2 Cor 1:24), and I lord it over no one', 'Accountability is the pastor\'s power', 'Accountability is public shaming'], 1,
     'Gal 6:1-2: restore him in a spirit of gentleness; Matt 18:15: privately, as equals.'),
    ('What is the final purpose of community discipline?', ['The group itself', 'Christ: where two or three gather in his name, he is there (Matt 18:20)', 'The size of the organisation', 'Discipline'], 1,
     'Heb 3:13: exhort one another daily, as long as it is called "today"; Heb 10:24-25.'),
], ('Do I now have someone to whom I can tell the truth and let know my sin?',
    'Have I turned "accountability" into control, or "hiding evil and praising good" into avoidance?',
    'The one thing I will do this week (for example: tell a trusted brother or sister one thing I have kept hidden and ask them to pray for me):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
