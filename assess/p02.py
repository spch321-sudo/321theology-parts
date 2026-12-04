# 第二部「聖經論」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L09', [
    ('提後3:16 的「神所呼出的」（θεόπνευστος），原文句子的主詞是誰？', ['作者', '聖經', '教會', '先知的感動'], 1,
     '經文沒有說「作者被默示」，是說「聖經是神呼出的」；所以權威在經文本身，不在誰講的，也不在我當下的感覺。'),
    ('彼後1:21「被聖靈感動」是航海用語，本課用來說明什麼？', ['作者像錄音筆被口述', '神使用作者而不取消作者——船還是船，方向是風定的', '作者並不知道自己在寫什麼', '只有部分經文是神所默示'], 1,
     '同一個字用在徒27:15,17 描寫被風帶著走的船。路加仍是做研究的醫生，保羅仍是句子很長的人。'),
    ('下列哪一個是本課列為「錯誤默示觀」的說法？', ['完全、逐字、有機的默示', '遭遇說：我有感動時它才「成為」神的話', '默示及於用詞', '神使用作者的個性與文風'], 1,
     '遭遇說把權威移到「我的經驗」；部分默示則是準則移到人手上（誰畫線？）。'),
    ('提後3:16 列了四個功能，驕傲型的人常犯什麼偏差？', ['四個都用', '只用「教訓」教別人，不用「督責」責自己', '只用「歸正」', '完全不讀'], 1,
     '聖經是神的話，也要先讓它讀我；神使用人而不取消人，也要這樣使用我。'),
], ('我平常是讓聖經「督責」我，還是只拿它「教訓」別人？',
    '有沒有哪一段經文，我暗中保留了「否決權」？',
    '這週我要做的一件事（例如：把聖經從架子上拿下來，挑一段「不順我意」的經文順服）：'), [
    ('In 2 Tim 3:16 "God-breathed" (θεόπνευστος), who is the subject of the original sentence?', ['The author', 'Scripture', 'The church', 'The prophet\'s inspiration'], 1,
     'The text does not say "the authors were inspired" but "Scripture is breathed out by God," so authority lies in the text itself, not in who speaks or in my feeling at the moment.'),
    ('2 Peter 1:21 "carried along" is a nautical term. What does the lesson use it to show?', ['Authors were dictation machines', 'God uses the authors without cancelling them: the ship is still a ship, but the wind sets the direction', 'Authors did not know what they were writing', 'Only parts of Scripture are inspired'], 1,
     'The same word describes the ship driven by the wind in Acts 27:15,17. Luke is still the researching physician and Paul is still the man of long sentences.'),
    ('Which is listed in the lesson as a wrong view of inspiration?', ['Plenary, verbal, organic inspiration', 'Encounter theory: it "becomes" God\'s word when I feel moved', 'Inspiration extends to wording', 'God uses the author\'s personality and style'], 1,
     'Encounter theory moves authority to "my experience"; partial inspiration moves the standard into human hands (who draws the line?).'),
    ('2 Tim 3:16 lists four uses. What error does the proud type often make?', ['Uses all four', 'Uses only "teaching" for others and not "reproof" for himself', 'Uses only "correction"', 'Never reads at all'], 1,
     'Scripture is God\'s word, and it must first read me; God uses people without cancelling them, and he will use me the same way.'),
], ('Do I let Scripture "reprove" me, or only "teach" others with it?',
    'Is there a passage on which I have secretly kept a "veto"?',
    'The one thing I will do this week (for example: take the Bible off the shelf and obey one passage that does not suit me):'))

mk('L10', [
    ('本課怎麼說「正典」是怎麼來的？', ['幾位主教開會投票創造的', '教會是「認出」正典，不是創造——像天文學家記下星星', '由皇帝下令決定', '後來才加上去的書單'], 1,
     '正典（κανών）是量桿、那把尺；被辨認而非被創造（羅3:2「交託」）。'),
    ('主後367年出現與今日相同的27卷名單時，這些書的情況是？', ['剛剛被寫成', '已在各教會被讀了將近三百年，才被正式寫下來', '還沒有人看過', '只有羅馬教會使用'], 1,
     '不是有人決定了大家才開始用，是大家早就在用了；會議是確認，不是授權。'),
    ('有人說「聖經被人改過、隱瞞了什麼」，本課建議怎麼反問？', ['承認可能被改', '如果要隱瞞，為什麼把彼得三次不認主、門徒爭大、多馬懷疑這些留在裡面', '拒絕回答', '說這是秘密'], 1,
     '要編故事的人不會這樣編；婦女最先發現空墳墓（當時婦女證詞不被法庭採信）也是一例。'),
    ('「正典」與「譯本」的區別是什麼？', ['沒有區別', '正典是哪些書算數（66卷）；譯本是怎麼譯成中文，不同譯本是同一本聖經的不同翻譯', '譯本決定正典', '和合本是唯一正確的聖經'], 1,
     '忠於聖經，不等於忠於某一個譯本。'),
], ('我是否曾期待一本「被藏起來」的書？我手上這本，我真的讀完了嗎？',
    '我的「正典」有多大？有哪幾卷我從沒讀過？',
    '這週我要做的一件事（例如：挑一卷我從沒讀過的書，開始讀第一章）：'), [
    ('How does the lesson say the canon came about?', ['Bishops created it by vote at a council', 'The church recognised the canon, not created it, as an astronomer records stars', 'The emperor decreed it', 'A reading list added later'], 1,
     'Canon (κανών) means a measuring rod, the standard; it was recognised, not created (Rom 3:2, "entrusted").'),
    ('When the 27-book list identical to today\'s appeared in AD 367, what was the situation of these books?', ['They had just been written', 'They had already been read in the churches for nearly three hundred years before being formally written down', 'No one had seen them', 'Only the church in Rome used them'], 1,
     'It was not that someone decided and then everyone began using them; they were already in use. Councils confirmed, they did not authorise.'),
    ('Someone says "the Bible was altered and things were hidden." How does the lesson suggest responding?', ['Admit it may have been altered', 'Ask: if they wanted to hide things, why leave in Peter denying the Lord three times, the disciples arguing who is greatest, Thomas doubting', 'Refuse to answer', 'Say it is a secret'], 1,
     'People who invent stories do not tell them this way; women being first at the empty tomb (women\'s testimony was not accepted in court then) is another example.'),
    ('What is the difference between "canon" and "translation"?', ['No difference', 'Canon is which books count (66); translation is how they are rendered, and different translations are the same Bible translated differently', 'Translation decides the canon', 'The Chinese Union Version is the only correct Bible'], 1,
     'Being faithful to Scripture is not the same as being faithful to one translation.'),
], ('Have I ever expected a hidden book? Have I truly read through the one in my hands?',
    'How large is my own canon? Which books have I never read?',
    'The one thing I will do this week (for example: pick a book I have never read and read its first chapter):'))

mk('L11', [
    ('本課說「聖經無誤」最根本的根據是什麼？', ['聖經資料很準', '神不能說謊，聖經是祂所呼出的，所以不會騙人', '抄本沒有差異', '科學已經證明'], 1,
     '次序：神不能說謊（多1:2）→聖經是神所呼出的（提後3:16）→所以聖經不會騙人；這是神論的推論，不是統計的結論。'),
    ('下列哪一項是無誤「不主張」的？', ['原稿在所肯定的事上真實', '抄本與譯本沒有任何差異', '按作者所欲表達的意思', '現象語言是真的'], 1,
     '無誤指原稿；也不要求現代科學式的精確度或逐字引用（古代不用引號）。'),
    ('遇到難處時，奧古斯丁式的順序是什麼？', ['先說經文錯了', '先問：抄本有異？翻譯有誤？我理解錯了？最後才是經文', '直接略過', '以感覺判斷'], 1,
     '「我理解錯了」排在「經文錯了」前面；「聖經無誤」是真的，「我的理解無誤」從來不是。'),
    ('關於新約抄本，下列哪一項正確？', ['只有數十份', '希臘文抄本5,800份以上，異文絕大多數是拼字與字序，沒有一條教義建立在爭議段落上', '最早殘片距原稿數百年', '異文都改變了教義'], 1,
     '抄本越多，統計的差異數字越大，但還原原貌的把握也越高。'),
], ('遇到解不開的難題時，我的信心是掛在「我能解釋」，還是「祂不會騙我」？',
    '我是否曾因為一個難題而動搖，或因為過度護衛而讓人覺得聖經經不起檢驗？',
    '這週我要做的一件事（例如：把一個難題寫下來，用「抄本、翻譯、我的理解」三步查一次）：'), [
    ('What does the lesson give as the most basic ground of inerrancy?', ['The Bible\'s data are accurate', 'God cannot lie and Scripture is breathed out by him, so it does not deceive', 'Manuscripts have no variants', 'Science has proved it'], 1,
     'The order: God cannot lie (Titus 1:2) → Scripture is God-breathed (2 Tim 3:16) → so Scripture does not deceive. It is an inference from the doctrine of God, not a statistical conclusion.'),
    ('Which does inerrancy NOT claim?', ['The autographs are true in what they affirm', 'Copies and translations have no differences at all', 'Truth according to the author\'s intended meaning', 'Phenomenal language is true'], 1,
     'It concerns the original writings; nor does it demand modern scientific precision or word-for-word quotation (the ancients had no quotation marks).'),
    ('When facing a difficulty, what is the Augustinian order?', ['Say the text is wrong', 'Ask: a manuscript variant? a mistranslation? did I misunderstand? only last the text', 'Skip it', 'Judge by feeling'], 1,
     '"I misunderstood" comes before "the text is wrong"; "Scripture is inerrant" is true, "my understanding is inerrant" never is.'),
    ('Which is correct about New Testament manuscripts?', ['Only a few dozen exist', 'Over 5,800 Greek manuscripts; most variants are spelling and word order, and no doctrine rests on a disputed passage', 'The earliest fragment is centuries after the originals', 'Variants all changed doctrine'], 1,
     'The more manuscripts, the larger the statistical number of differences, but the greater the confidence in recovering the original.'),
], ('When I meet an unsolvable difficulty, is my confidence hung on "I can explain it" or on "he will not deceive me"?',
    'Have I ever wavered over one difficulty, or defended so anxiously that people thought Scripture could not stand testing?',
    'The one thing I will do this week (for example: write down one difficulty and check it by manuscript, translation, my understanding):'))

mk('L12', [
    ('本課說，聖經「充分性」主張的是什麼？', ['聖經包含一切知識', '聖經包含得救與敬虔生活所需要的一切真理', '每個具體決定聖經都有答案', '不需要教師與專業'], 1,
     '提後3:17；彼後1:3。「最終權威」與「唯一資訊來源」是兩件不同的事。'),
    ('神旨意的三個層次中，聖經明說「神的旨意就是……」後面接的多是什麼？', ['你該選哪一個工作', '你要成為怎樣的人（聖潔、謝恩、行善）', '你該娶誰', '未來會發生什麼'], 1,
     '帖前4:3；5:18；彼前2:15。多數人焦慮第③層，卻從不執行第②層。'),
    ('本課決策五步驟中，第一步是什麼？', ['求神給訊號', '聖經有沒有明說？有就不必求問，去做', '先問朋友', '等心裡有平安'], 1,
     '接著：有沒有違反原則、尋求智慧（箴11:14）、檢查動機、在自由中選擇並信靠護理（羅8:28）。'),
    ('「屬靈的人不需要看醫生」的錯誤在哪裡？', ['沒有錯誤', '把「最終權威」與「唯一資訊來源」混淆；尋求勸告與專業協助是聖經自己教的', '醫生不可信', '聖經反對醫療'], 1,
     '聖經是最終權威，不是唯一資訊來源。'),
], ('我是否常等「訊號」，其實是在求許可？我焦慮的是第幾層的旨意？',
    '有哪一件聖經已經明說、我卻還沒做的事？',
    '這週我要做的一件事（例如：面對一個決定，照五步驟走一遍，並找一位謀士談）：'), [
    ('What does the lesson say "sufficiency" claims?', ['Scripture contains all knowledge', 'Scripture contains all the truth needed for salvation and godly living', 'Scripture has an answer for every specific decision', 'No teachers or professionals are needed'], 1,
     '2 Tim 3:17; 2 Peter 1:3. "Final authority" and "sole source of information" are two different things.'),
    ('Among the three levels of God\'s will, what usually follows "this is the will of God" in Scripture?', ['Which job to choose', 'Who you are to become (holy, thankful, doing good)', 'Whom to marry', 'What will happen'], 1,
     '1 Thess 4:3; 5:18; 1 Peter 2:15. Most people are anxious about level three while never carrying out level two.'),
    ('What is the first of the lesson\'s five decision steps?', ['Ask God for a sign', 'Has Scripture spoken plainly? If so, no need to ask, just do it', 'Ask a friend first', 'Wait for peace in the heart'], 1,
     'Then: does it violate principles, seek wisdom (Prov 11:14), check motives, choose in freedom trusting providence (Rom 8:28).'),
    ('What is wrong with "a spiritual person needs no doctor"?', ['Nothing', 'It confuses "final authority" with "sole source of information"; seeking counsel and professional help is taught by Scripture itself', 'Doctors are untrustworthy', 'Scripture opposes medicine'], 1,
     'Scripture is the final authority, not the only source of information.'),
], ('Do I often wait for a "sign" when I am really asking for permission? Which level of God\'s will am I anxious about?',
    'What has Scripture already said plainly that I have not yet done?',
    'The one thing I will do this week (for example: take a decision through the five steps and talk to a counsellor):'))

mk('L13', [
    ('本課說聖經的「清晰性」是指什麼？', ['每一節都一看就懂', '關乎救恩與敬虔的核心信息，清楚到一般人藉通常方法就能理解', '只有受過訓練的人能懂', '不需要教師'], 1,
     '三個限定：就核心信息而言；不排除教師與方法（徒8:31）；不保證人願意接受（約5:40）。'),
    ('下列哪一個是本課說的「光照」會做的事？', ['給經文沒有的新意思', '使人看見經文本來的意思，看見基督，願意順服', '取代讀經與研究', '保證我的解釋一定對'], 1,
     '光照的對象是「已經寫下的」；驗證在經文與群體——可驗證的亮光才是亮光。'),
    ('把第③層（預言細節等難解處）的爭議當成第①層的清楚來爭，會有什麼後果？', ['教會更合一', '為末世細節分裂教會', '更深入研讀', '沒有影響'], 1,
     '另一個極端是用第③層的困難，否認第①層的清楚（「聖經那麼難懂，誰知道呢」）。'),
    ('弗1:18 保羅為誰求照明？', ['只為牧者', '為全教會，包括奴僕、不識字的人', '只為門徒', '只為使徒'], 1,
     '照明不是屬靈階級的憑證。'),
], ('我讀不懂的時候，是怎麼看自己的？我有沒有把別人的「亮光」當作壓人的憑證？',
    '我是否曾因為第③層的爭議，傷了弟兄姊妹的關係？',
    '這週我要做的一件事（例如：讀經前禱告詩119:18，並把一個「亮光」寫出是哪一節）：'), [
    ('What does the lesson mean by the "clarity" of Scripture?', ['Every verse is clear at first reading', 'The core message of salvation and godliness is clear enough for ordinary people to grasp by ordinary means', 'Only trained people can understand it', 'Teachers are not needed'], 1,
     'Three limits: for the core message; not excluding teachers and method (Acts 8:31); not guaranteeing people will accept it (John 5:40).'),
    ('Which is something illumination does, according to the lesson?', ['Gives new meanings the text does not have', 'Lets people see the text\'s original meaning, see Christ, and be willing to obey', 'Replaces reading and study', 'Guarantees my interpretation is right'], 1,
     'Illumination concerns what has been written; verification lies in text and community: only verifiable light is light.'),
    ('What results from fighting over level-three disputes (prophecy details) as if they were level-one clarity?', ['The church is more united', 'Churches split over end-time details', 'Deeper study', 'No effect'], 1,
     'The opposite extreme is using level-three difficulty to deny level-one clarity ("the Bible is so hard, who knows?").'),
    ('For whom does Paul pray for illumination in Eph 1:18?', ['Pastors only', 'The whole church, including slaves and the illiterate', 'The disciples only', 'The apostles only'], 1,
     'Illumination is not a credential of spiritual rank.'),
], ('When I cannot understand, how do I see myself? Have I used someone\'s "light" as a credential to press others?',
    'Have I harmed relationships over a level-three dispute?',
    'The one thing I will do this week (for example: pray Ps 119:18 before reading, and name the verse behind any "light"):'))

mk('L14', [
    ('太5:17 說耶穌對舊約的態度是什麼？', ['廢掉', '成全', '忽略', '修改一部分'], 1,
     '問題不是「這一條還算不算數」，而是「這一條在基督裡如何成全，因此今天要求我什麼」。'),
    ('本課五步驟（保羅在林前9:9-10 示範）的順序是什麼？', ['原意、位置、原則、成全、應用', '應用、原意、原則、位置、成全', '原則、應用、原意、成全、位置', '成全、應用、位置、原意、原則'], 0,
     '「牛踹穀不可籠住嘴」→農業條例→「神所掛念的是牛嗎？」作工的當得工價→應用在傳道人的供養。'),
    ('羅14 在灰色地帶給的三條規則，不包括下列哪一項？', ['各人心裡要意見堅定', '不可彼此論斷', '不可絆倒弟兄', '堅持自己的做法一定正確'], 3,
     '在灰色地帶，神比較在意你們怎麼對待彼此，愛比自由重要（羅14:21）。'),
    ('教會有共同的生活約定，本課說必須誠實說哪一句？', ['這是聖經說的', '這是我們的約定', '這是傳統所以必須守', '不遵守的人不是基督徒'], 1,
     '把C層說成A層，不能認同的人會以為自己在違背神——而其實他沒有（可7:8）。'),
], ('我平常是怎樣處理舊約規條或教會規矩的？是照抄、丟掉，還是問「神在這條裡關切的是什麼」？',
    '我有沒有用規條建立自己的地位，或用自由掩飾自己的隨便？',
    '這週我要做的一件事（例如：挑一條規條，用五步驟走一遍；說話時分清「聖經說」與「我們約定」）：'), [
    ('What does Matt 5:17 say was Jesus\' attitude toward the Old Testament?', ['Abolish', 'Fulfil', 'Ignore', 'Revise part of it'], 1,
     'The question is not "does this still count?" but "how is this fulfilled in Christ, and so what does it require of me today?"'),
    ('What is the order of the five steps (Paul\'s example in 1 Cor 9:9-10)?', ['Original meaning, place, principle, fulfilment, application', 'Application, original meaning, principle, place, fulfilment', 'Principle, application, original meaning, fulfilment, place', 'Fulfilment, application, place, original meaning, principle'], 0,
     '"Do not muzzle the ox" → an agricultural law → "Is it for oxen that God is concerned?" the worker deserves his wage → applied to supporting ministers.'),
    ('Which is NOT one of the three rules for grey areas in Rom 14?', ['Be fully convinced in your own mind', 'Do not judge one another', 'Do not make a brother stumble', 'Insist your own practice is right'], 3,
     'In grey areas, God cares more how you treat one another than who is right; love outranks freedom (Rom 14:21).'),
    ('When a church has shared living agreements, what must be said honestly?', ['"This is what the Bible says"', '"This is our agreement"', '"This is tradition so it must be kept"', '"Those who do not keep it are not Christians"'], 1,
     'Calling a C-level matter A-level makes those who cannot agree think they are disobeying God, when they are not (Mark 7:8).'),
], ('How do I usually handle Old Testament rules or church customs: copy them, drop them, or ask what God is concerned about in them?',
    'Do I use rules to establish my standing, or freedom to cover my carelessness?',
    'The one thing I will do this week (for example: take one rule through the five steps; distinguish "the Bible says" from "we agreed"):'))

mk('L15', [
    ('本課說聖經論的「驗收」在哪裡？', ['能為聖經辯護多少', '今天早上有沒有打開它', '背了多少節', '讀完幾遍'], 1,
     '不是我把聖經讀完，是讓聖經讀我（詩1:2）。'),
    ('詩1:2「晝夜思想」（hagah）的意思是什麼？', ['一年讀完一遍', '低聲吟誦、反覆咀嚼，一句話在心裡滾一整天', '快速瀏覽', '只在安靜時間讀'], 1,
     '默想的相反不是不讀，是讀太快；要少而深。'),
    ('本課列出四種與聖經的關係，哪一種是目標？', ['陌生人', '學者', '消費者', '同伴——天天在一起，被它改變'], 3,
     '學者（約5:39-40 查考卻不肯來）與消費者（只讀安慰的、跳過責備的）都不是目標。'),
    ('耶15:16 把神的話比作什麼？', ['成績單', '食物與歡喜快樂', '法律條文', '歷史紀錄'], 1,
     '讀經是吃飯，不是繳費；不用進度衡量我與神的關係。'),
], ('我與聖經現在是哪一種關係（陌生人、學者、消費者、同伴）？我在哪裡讀得太快？',
    '我是否曾被讀經進度表傷過，或用讀教材代替讀經文？',
    '這週我要做的一件事（例如：每天讀少少幾節，讓一句話在心裡滾一整天）：'), [
    ('Where does the lesson say the "test" of the doctrine of Scripture lies?', ['How much I can defend it', 'Whether I opened it this morning', 'How many verses I memorised', 'How many times I read through'], 1,
     'It is not that I finish the Bible, but that the Bible reads me (Ps 1:2).'),
    ('What does "meditate day and night" (hagah) in Ps 1:2 mean?', ['Read through once a year', 'Murmur and chew over repeatedly, one sentence rolling in the heart all day', 'Skim quickly', 'Read only in quiet time'], 1,
     'The opposite of meditation is not not-reading but reading too fast; read less and deeper.'),
    ('Of the four relationships with Scripture, which is the goal?', ['Stranger', 'Scholar', 'Consumer', 'Companion: together every day, being changed by it'], 3,
     'The scholar (John 5:39-40: searching but unwilling to come) and the consumer (reading only comfort, skipping rebuke) are not the goal.'),
    ('What does Jer 15:16 compare God\'s words to?', ['A report card', 'Food and joy and delight', 'Legal statutes', 'Historical records'], 1,
     'Reading is eating, not paying a fee; I need not measure my relationship with God by progress.'),
], ('Which relationship do I have with Scripture now (stranger, scholar, consumer, companion)? Where do I read too fast?',
    'Have I been hurt by a reading plan, or used study material in place of the text?',
    'The one thing I will do this week (for example: read just a few verses each day and let one sentence roll in my heart all day):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
