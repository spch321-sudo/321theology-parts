# 第十六部「倫理」自我評量題庫（逐課依課文內容出題；答案與解釋皆可在課文找到）
# 每課：quiz 4 題（單選）、hw 作業引導（看見／問題／行動）。zh 與 en 各一份。
import json, sys

D = {}


def mk(lid, zq, zh, eq, eh):
    f = lambda qs: [dict(q=q, o=o, a=a, e=e) for q, o, a, e in qs]
    D[lid] = dict(zh=dict(quiz=f(zq), hw=dict(zip(('see', 'prob', 'act'), zh))),
                  en=dict(quiz=f(eq), hw=dict(zip(('see', 'prob', 'act'), eh))))

mk('L104', [
    ('基督徒的對錯標準從哪裡來？', ['一張規條清單', '神的性情——祂是聖潔的，所以我要聖潔', '社會風俗', '我的良心感覺'], 1,
     '彼前1:15-16。'),
    ('「福音在先，命令在後」是什麼意思？', ['先守規矩才得福音', '祂先把我從為奴之家領出來，然後才說「你不可」', '命令可有可無', '福音取消命令'], 1,
     '出20:2-3；弗2:8-10。'),
    ('律法與基督的關係是什麼？', ['被廢掉了', '被成全了——成全它的是基督，不是我', '要全部照守才得救', '只有道德部分保留'], 1,
     '太5:17-18；羅13:8-10。'),
    ('我該怎樣活？', ['律法主義者', '蒙了慈悲的人，把身體獻上當作活祭', '反律主義者', '隨感覺行'], 1,
     '羅12:1-2；彌6:8。'),
], ('我的對錯標準是「一張清單」，還是「一位神的性情」？',
    '我有沒有因為怕律法主義，而不敢說「要」「不可」？',
    '這週我要做的一件事（例如：讀彼前1:15-16，問「這件事反映祂的哪一種性情？」）：'), [
    ('Where does a Christian\'s standard of right and wrong come from?', ['A list of rules', 'God\'s character: he is holy, so I am to be holy', 'Social custom', 'My feeling of conscience'], 1,
     '1 Pet 1:15-16.'),
    ('What does "gospel first, command after" mean?', ['Keep rules first to receive the gospel', 'He first brought me out of the house of slavery, then said "you shall not"', 'Commands are optional', 'The gospel cancels commands'], 1,
     'Exod 20:2-3; Eph 2:8-10.'),
    ('How do the law and Christ relate?', ['The law was abolished', 'It was fulfilled: Christ fulfilled it, not I', 'I must keep it all to be saved', 'Only the moral part remains'], 1,
     'Matt 5:17-18; Rom 13:8-10.'),
    ('How should I live?', ['As a legalist', 'As one shown mercy, offering my body as a living sacrifice', 'As an antinomian', 'By feeling'], 1,
     'Rom 12:1-2; Mic 6:8.'),
], ('Is my standard "a list" or "the character of God"?',
    'Do I fear legalism so much that I dare not say "must" or "must not"?',
    'The one thing I will do this week (for example: read 1 Pet 1:15-16 and ask "which part of his character does this reflect?"):'))

mk('L105', [
    ('聖經沒有明說的事，裁判是什麼？', ['我的良心就夠', '自由是真的，良心不可勉強，愛是裁判', '多數人的意見', '傳統'], 1,
     '羅14:3-4；林前10:23-24。'),
    ('對弟兄不同的選擇，我該如何？', ['論斷他', '不論斷也不輕看，因為神已經收納他了', '勉強他同意', '遠離他'], 1,
     '羅14:3-4,22-23。'),
    ('我的自由是為了什麼？', ['放縱', '愛；我甘心為弟兄放下，這是我自願交出的', '炫耀', '證明我成熟'], 1,
     '加5:13；林前8:9。'),
    ('缺少智慧怎麼辦？', ['自己想辦法', '求那厚賜與眾人、也不斥責人的神', '問最多人', '等一個異象'], 1,
     '雅1:5；林前10:31。'),
], ('我是否曾用自己的自由，絆倒了一位弟兄？',
    '我是否曾論斷或輕看一位在灰色地帶做不同選擇的人？',
    '這週我要做的一件事（例如：面對一個灰色議題，用「榮耀神、造就人、不絆倒人」三問自己）：'), [
    ('For matters Scripture does not address, what is the judge?', ['My conscience alone', 'Freedom is real, conscience must not be forced, and love is the judge', 'Majority opinion', 'Tradition'], 1,
     'Rom 14:3-4; 1 Cor 10:23-24.'),
    ('How do I treat a brother who chooses differently?', ['Judge him', 'Neither judge nor despise, for God has welcomed him', 'Force him to agree', 'Avoid him'], 1,
     'Rom 14:3-4, 22-23.'),
    ('What is my freedom for?', ['Indulgence', 'Love: I gladly lay aside for a brother, voluntarily', 'Showing off', 'Proving I am mature'], 1,
     'Gal 5:13; 1 Cor 8:9.'),
    ('What if I lack wisdom?', ['Work it out myself', 'Ask God who gives generously and without reproach', 'Ask the majority', 'Wait for a vision'], 1,
     'Jas 1:5; 1 Cor 10:31.'),
], ('Have I used my freedom to cause a brother to stumble?',
    'Have I judged or despised someone who made a different choice in a gray area?',
    'The one thing I will do this week (for example: put a gray issue to three questions: does it glorify God, build others up, avoid causing stumbling?):'))

mk('L106', [
    ('婚姻是什麼？', ['兩個人的合約', '神配合的盟約，神在中間作見證', '社會制度', '一種試驗'], 1,
     '太19:6；瑪2:14。'),
    ('「順服」「捨己」「饒恕」可以用來要求人留在危險裡嗎？', ['可以', '不可以——捨己是我自願向神交出的，沒有人可以如此要求我', '可以，為了家庭', '可以，這是神的旨意'], 1,
     '弗5:21,25；林前7:15。'),
    ('性在聖經裡是什麼？', ['罪惡', '盟約裡的禮物；我的身子是聖靈的殿', '壓抑的對象', '可隨意的事'], 1,
     '創2:24-25；來13:4。'),
    ('獨身與婚姻的關係是什麼？', ['獨身次一等', '獨身是恩賜，婚姻是記號——兩者都指向基督', '婚姻次一等', '都是成績'], 1,
     '林前7:7；弗5:31-32。'),
], ('我是否把婚姻當成「合約」，而不是「盟約」？',
    '我是否曾以為單身或離婚的人在神的家裡是次一等的？',
    '這週我要做的一件事（例如：用「祝福」而不是「建議」，對一位單身或婚姻中的朋友說話）：'), [
    ('What is marriage?', ['A contract between two people', 'A covenant God joins, with God as witness', 'A social institution', 'A trial'], 1,
     'Matt 19:6; Mal 2:14.'),
    ('Can "submission," "self-giving" or "forgiveness" be used to demand someone stay in danger?', ['Yes', 'No: self-giving is surrendered voluntarily to God; no one may demand it of me', 'Yes, for the family', 'Yes, it is God\'s will'], 1,
     'Eph 5:21, 25; 1 Cor 7:15.'),
    ('What is sex in Scripture?', ['Sin', 'A gift within the covenant; my body is the Spirit\'s temple', 'An object of suppression', 'Something optional'], 1,
     'Gen 2:24-25; Heb 13:4.'),
    ('How do singleness and marriage relate?', ['Singleness is second-class', 'Singleness is a gift, marriage a sign: both point to Christ', 'Marriage is second-class', 'Both are achievements'], 1,
     '1 Cor 7:7; Eph 5:31-32.'),
], ('Do I treat marriage as a "contract" rather than a "covenant"?',
    'Have I thought the single or divorced are second-class in God\'s house?',
    'The one thing I will do this week (for example: speak to a single or married friend with "blessing," not "advice"):'))

mk('L107', [
    ('我與錢的關係是什麼？', ['我是主人', '萬物從祂而來，我是管家——錢可以用，不可以事奉', '錢是罪', '錢是蒙福的證據'], 1,
     '詩24:1；太6:24。'),
    ('「有錢就是神的祝福」錯在哪裡？', ['沒有錯', '不以有錢為蒙福的證據，也不以沒錢為被棄的證據；敬虔加知足才是大利', '錢是罪', '貧窮才屬靈'], 1,
     '提前6:6-8；林後8:9。'),
    ('奉獻該怎樣？', ['被勉強', '隨本心所酌定，不作難，不勉強；因為祂為我成了貧窮', '一定要十分之一', '看收入'], 1,
     '林後9:7。'),
    ('神所要的公義是什麼？', ['只是慈善', '行公義、好憐憫、存謙卑的心，與神同行；為不能自辯的人張口', '只與政治有關', '教會不管'], 1,
     '彌6:8；箴31:8-9；雅5:4。'),
], ('我的財寶在哪裡，我的心就在哪裡——我現在的心在哪裡？',
    '我有沒有因為有錢或沒錢，而看輕自己或別人？',
    '這週我要做的一件事（例如：查看本月花費，找出一筆可以為神國或為窮人而用的錢）：'), [
    ('What is my relation to money?', ['I am the owner', 'Everything is from him and I am a steward: money may be used, not served', 'Money is sin', 'Money proves blessing'], 1,
     'Ps 24:1; Matt 6:24.'),
    ('What is wrong with "wealth is God\'s blessing"?', ['Nothing', 'Wealth is no proof of blessing and poverty no proof of rejection; godliness with contentment is great gain', 'Money is sin', 'Only the poor are spiritual'], 1,
     '1 Tim 6:6-8; 2 Cor 8:9.'),
    ('How should giving be?', ['Under compulsion', 'As each has decided in his heart, not reluctantly; because he became poor for me', 'Must be one tenth', 'By income'], 1,
     '2 Cor 9:7.'),
    ('What justice does God require?', ['Mere charity', 'Do justice, love mercy, walk humbly with God; speak for those who cannot speak', 'Only politics', 'The church ignores it'], 1,
     'Mic 6:8; Prov 31:8-9; Jas 5:4.'),
], ('Where my treasure is, there my heart is: where is my heart now?',
    'Have I looked down on myself or others because of having or lacking money?',
    'The one thing I will do this week (for example: review this month\'s spending and find one sum to use for God\'s kingdom or the poor):'))

mk('L108', [
    ('三件事（說實話、護生命、放下報復）的共同根據是什麼？', ['律法的要求', '正如神在基督裡饒恕了你們', '社會公德', '個人修養'], 1,
     '弗4:32。'),
    ('「用愛心說誠實話」說明什麼？', ['只說好聽的', '愛心是方式，誠實是內容，兩樣都不可少', '直話直說就好', '避免說真話'], 1,
     '弗4:15,25。'),
    ('「不可殺人」只是不動手嗎？', ['是', '不——耶穌連動怒、罵人都放在這條誡命下；也不用舌頭殺人', '是，其他不算', '是，但可以仇恨'], 1,
     '太5:21-22；出20:13。'),
    ('饒恕是什麼？', ['當作沒發生', '把報復的權交還給神，不是免除對方的責任', '立刻重新信任', '不報警'], 1,
     '羅12:19；西3:13。'),
], ('我是否因為「面子」而避開了該說的真話？',
    '我心裡還有沒有放不下的一個人？我能否把報復的權交還給神？',
    '這週我要做的一件事（例如：向神說出一個人的名字，說「我把報復交給你，我饒恕他」）：'), [
    ('What is the common ground of speaking truth, protecting life and laying down revenge?', ['The law\'s demand', 'Just as God in Christ forgave you', 'Social morality', 'Personal cultivation'], 1,
     'Eph 4:32.'),
    ('What does "speaking the truth in love" show?', ['Say only what is pleasant', 'Love is the manner, truth is the content: both needed', 'Bluntness is enough', 'Avoid saying the truth'], 1,
     'Eph 4:15, 25.'),
    ('Is "you shall not murder" only about not using the hand?', ['Yes', 'No: Jesus put anger and insult under it too; I do not kill with the tongue', 'Yes, nothing else counts', 'Yes, but hate is allowed'], 1,
     'Matt 5:21-22; Exod 20:13.'),
    ('What is forgiveness?', ['Pretending nothing happened', 'Handing revenge back to God, not dismissing the other\'s responsibility', 'Instantly trusting again', 'Not reporting'], 1,
     'Rom 12:19; Col 3:13.'),
], ('Have I avoided a needed truth because of "face"?',
    'Is there someone I cannot let go of? Can I hand revenge back to God?',
    'The one thing I will do this week (for example: say a person\'s name to God and say "I give you my revenge, and I forgive him"):'))

if __name__ == '__main__':
    json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('lessons', len(D), 'questions', sum(len(v['zh']['quiz']) + len(v['en']['quiz']) for v in D.values()))
