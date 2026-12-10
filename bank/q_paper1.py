"""9CN0 Paper 1 practice helpers and Section C (translation into English).
Listening is in bank/q_listen.py (transcripts read aloud on the site by the browser's Mandarin voice), reading in bank/q_read.py.
Answers to listening and reading are given in Chinese, as Pearson's mark schemes do; simplified or traditional characters both
score, and any wording that conveys the point scores."""
from gen.model import Q, P


def mc(text, options, right, why="", d=2):
    """A '在正确的答案旁边打✓' item: four options, one mark.  The options are shuffled (seeded by the question text, so the
    order is stable between builds) and the key follows the right answer."""
    import random, zlib
    good = options["ABCD".index(right)]
    options = options[:]
    random.Random(zlib.crc32(text.encode("utf-8"))).shuffle(options)
    right = "ABCD"[options.index(good)]
    opts = "<br>".join(f"<b>{l}</b> {o}" for l, o in zip("ABCD", options))
    return P(f"{text}<br>{opts}", 1, [f"{right}" + (f" – {why}" if why else "")], d=d, lines=1)


def S(text, marks, pts, d=3, lines=None):
    return P(text, marks, pts, d=d, lines=lines if lines is not None else 2 * marks)


def TR(id, topic, also, intro, sections, d=4, into="en"):
    """A points-based translation: `sections` are (source text, accepted rendering) pairs, one mark each."""
    src = ("" if into == "en" else " ").join(a for a, _ in sections) if into == "en" else " ".join(a for a, _ in sections)
    pts = [f"{a.strip()} → {b}" for a, b in sections]
    note = ("Note: one mark for each correct section. Every word must be rendered; tense and meaning must be kept. Accept any natural "
            "alternative that conveys the same meaning.") if into == "en" else \
           ("Note: one mark for each correct section. Characters, measure words and word order must be correct; simplified or traditional "
            "characters both score. A slip that leaves the character recognisable (a missing stroke) is tolerated; a wrong character that "
            "changes the meaning (在/再, 做/作) loses the mark.")
    return Q(id, topic, [P(f"{intro}<br><br>{src}", len(sections), pts + [note], d=d, lines=16)], also=also, kind="trans_" + into,
             title="Translation into English" if into == "en" else "Translation into Chinese")


TE = "Translate the following text into English."

QUESTIONS = [
    TR("TE-01", "trans-en", ["family"], "Translate the following text about family life into English.", [
        ("在过去，", "In the past"), ("中国人习惯", "Chinese people were used to"), ("三代人住在一起，", "three generations living together"),
        ("爷爷奶奶", "grandparents"), ("帮忙照顾孙子孙女。", "helped to look after their grandchildren."), ("现在，", "Now"),
        ("越来越多的年轻夫妇", "more and more young couples"), ("搬到大城市工作，", "move to big cities to work"), ("只能在春节的时候", "and can only at Spring Festival"),
        ("回家看望父母。", "go home to visit their parents."), ("有些老人", "Some elderly people"), ("觉得很孤单，", "feel very lonely"),
        ("但是也有不少老人", "but there are also many elderly people"), ("参加社区活动，", "who take part in community activities"),
        ("比如跳广场舞", "such as square dancing"), ("或者学书法。", "or learning calligraphy."), ("专家认为，", "Experts believe that"),
        ("政府应该", "the government should"), ("建更多的养老院，", "build more care homes"), ("帮助这些家庭。", "to help these families.")], d=3),
    TR("TE-02", "trans-en", ["education-work"], "Translate the following text about school life into English.", [
        ("每年六月，", "Every June"), ("一千多万名中国学生", "more than ten million Chinese students"), ("参加高考。", "take the gaokao (university entrance exam)."),
        ("为了考上好大学，", "In order to get into a good university"), ("很多高中生", "many senior high school students"), ("每天学习十几个小时，", "study for over ten hours a day"),
        ("连周末也不休息。", "and do not rest even at weekends."), ("一些家长", "Some parents"), ("花很多钱", "spend a lot of money"), ("请家教，", "on private tutors"),
        ("希望孩子的成绩", "hoping that their child's results"), ("能提高。", "will improve."), ("不过，", "However"), ("近年来", "in recent years"),
        ("教育部", "the Ministry of Education"), ("出台了新的政策，", "has introduced new policies"), ("要求学校", "requiring schools"),
        ("减少作业，", "to reduce homework"), ("让学生有更多时间", "so that students have more time"), ("锻炼身体。", "to exercise / for physical exercise.")], d=3),
    TR("TE-03", "trans-en", ["traditions"], "Translate the following text about the Spring Festival into English.", [
        ("春节是中国", "The Spring Festival is China's"), ("最重要的传统节日。", "most important traditional festival."), ("除夕晚上，", "On New Year's Eve"),
        ("全家人", "the whole family"), ("一边吃年夜饭，", "eats the New Year's Eve dinner"), ("一边看电视上的", "while watching on television"),
        ("春节联欢晚会。", "the Spring Festival Gala."), ("孩子们最高兴的是", "What makes children happiest is"), ("收到长辈给的红包。", "receiving red envelopes from their elders."),
        ("如今，", "Nowadays"), ("很多人", "many people"), ("用手机发电子红包，", "send electronic red envelopes by mobile phone"),
        ("所以", "so"), ("即使不能回家，", "even if they cannot go home"), ("也能和家人", "they can still with their families"), ("分享节日的快乐。", "share the joy of the festival."),
        ("不过，", "However"), ("有些老人认为", "some elderly people think"), ("这样做", "doing this"), ("少了一点年味。", "takes away some of the festive atmosphere.")], d=3),
    TR("TE-04", "trans-en", ["culture"], "Translate the following text about Chinese cinema into English.", [
        ("近十年来，", "Over the last ten years"), ("中国电影市场", "the Chinese film market"), ("发展得非常快。", "has developed very quickly."),
        ("二零二五年春节期间，", "During the 2025 Spring Festival"), ("一部动画片", "an animated film"), ("打破了票房纪录，", "broke the box-office record"),
        ("成为全球", "becoming the world's"), ("票房最高的动画电影。", "highest-grossing animated film."), ("导演说，", "The director said that"),
        ("他花了五年时间", "he spent five years"), ("完成这部作品。", "completing this work."), ("很多观众", "Many viewers"), ("被电影里的", "were moved by the film's"),
        ("中国传统文化", "traditional Chinese culture"), ("深深地感动了。", "deeply moved."), ("评论家认为，", "Critics believe that"), ("这说明", "this shows that"),
        ("中国观众", "Chinese audiences"), ("越来越喜欢", "increasingly like"), ("国产电影。", "home-made (domestic) films.")], d=4),
    TR("TE-05", "trans-en", ["technology"], "Translate the following text about mobile payment into English.", [
        ("在中国的大城市，", "In China's big cities"), ("人们出门", "when people go out"), ("几乎不用带钱包，", "they hardly need to take a wallet"),
        ("因为", "because"), ("用手机", "with a mobile phone"), ("就可以付钱。", "they can pay."), ("无论是在超市买东西，", "Whether buying things in a supermarket"),
        ("还是坐地铁，", "or taking the underground"), ("只要扫一下二维码", "you only need to scan a QR code"), ("就行了。", "and that's it."),
        ("但是对一些老年人来说，", "But for some elderly people"), ("这种变化", "this change"), ("带来了不少麻烦。", "has brought quite a lot of trouble."),
        ("他们不会使用智能手机，", "They cannot use smartphones"), ("有时候", "and sometimes"), ("连菜都买不了。", "cannot even buy vegetables."),
        ("为了解决这个问题，", "To solve this problem"), ("有些社区", "some communities"), ("开设了免费课程，", "have set up free classes"),
        ("教老人上网。", "to teach the elderly to use the internet.")], d=3),
    TR("TE-06", "trans-en", ["economy-environment"], "Translate the following text about the environment into English.", [
        ("十年前，", "Ten years ago"), ("北京的冬天", "winters in Beijing"), ("经常有严重的雾霾，", "often had severe smog"), ("很多人", "and many people"),
        ("出门都要戴口罩。", "had to wear masks when they went out."), ("后来，", "Later"), ("政府关闭了", "the government closed"), ("一些污染严重的工厂，", "some heavily polluting factories"),
        ("还鼓励市民", "and also encouraged residents"), ("坐公共交通", "to take public transport"), ("或者开电动汽车。", "or drive electric cars."),
        ("现在，", "Now"), ("蓝天的日子", "the number of blue-sky days"), ("比以前多了很多。", "is much higher than before."), ("不过，", "However"),
        ("专家提醒我们，", "experts remind us that"), ("保护环境", "protecting the environment"), ("不仅是政府的责任，", "is not only the government's responsibility"),
        ("每个人", "everyone"), ("都应该从小事做起。", "should start with small things.")], d=3),
    TR("TE-07", "trans-en", ["reform"], "Translate the following text about migrant workers into English.", [
        ("改革开放以后，", "After reform and opening up"), ("数以亿计的农民", "hundreds of millions of farmers"), ("离开家乡，", "left their home towns"),
        ("到城市打工。", "to work in the cities."), ("他们建造了", "They built"), ("高楼和地铁，", "tall buildings and underground railways"),
        ("为城市的发展", "for the development of the cities"), ("作出了巨大的贡献。", "and made a huge contribution."), ("可是，", "However"),
        ("由于没有城市户口，", "because they do not have urban household registration (hukou)"), ("他们的孩子", "their children"),
        ("往往不能在城里上学，", "often cannot go to school in the city"), ("只好留在农村", "and have to stay in the countryside"), ("和爷爷奶奶一起生活。", "living with their grandparents."),
        ("近年来，", "In recent years"), ("越来越多的农民工", "more and more migrant workers"), ("选择回到家乡", "have chosen to return to their home towns"),
        ("开网店", "to open online shops"), ("或者办工厂，", "or set up factories"), ("家乡也因此变得更富裕了。", "and their home towns have become richer as a result.")], d=4),
    TR("TE-08", "trans-en", ["china-uk"], "Translate the following text about studying abroad into English.", [
        ("目前", "At present"), ("大约有十五万名中国学生", "there are about 150,000 Chinese students"), ("在英国留学，", "studying in Britain"),
        ("是英国大学里", "and they are, in British universities,"), ("人数最多的国际学生。", "the largest group of international students."),
        ("很多人选择英国", "Many people choose Britain"), ("是因为", "because"), ("硕士课程只需要一年，", "master's courses only take one year"),
        ("比其他国家短。", "which is shorter than in other countries."), ("小王去年", "Last year Xiao Wang"), ("在曼彻斯特读完了硕士。", "finished a master's degree in Manchester."),
        ("她说，", "She said"), ("刚到的时候", "when she first arrived"), ("她不习惯", "she was not used to"), ("英国的天气和饮食，", "the British weather and food"),
        ("但是", "but"), ("这段经历", "this experience"), ("让她变得更独立了。", "made her more independent."), ("回国以后，", "After returning to China"),
        ("她很快就找到了工作。", "she quickly found a job.")], d=3),
    TR("TE-09", "trans-en", ["family"], "Translate the following text about the three-child policy into English.", [
        ("为了应对", "In order to deal with"), ("人口老龄化的问题，", "the problem of an ageing population"), ("中国政府", "the Chinese government"),
        ("二零二一年", "in 2021"), ("开始允许", "began to allow"), ("每对夫妇", "each couple"), ("生三个孩子。", "to have three children."),
        ("然而，", "However"), ("出生率", "the birth rate"), ("并没有明显提高。", "has not risen noticeably."), ("很多年轻人说，", "Many young people say that"),
        ("养孩子的费用", "the cost of raising children"), ("太高了，", "is too high"), ("房子也太贵，", "and housing is too expensive too"),
        ("他们连一个孩子", "they cannot even afford one child"), ("都养不起。", "(cannot afford to raise even one child)."),
        ("一些城市", "Some cities"), ("开始给有孩子的家庭", "have begun to give families with children"), ("发放补贴，", "subsidies"),
        ("但效果还有待观察。", "but the effect remains to be seen.")], d=4),
    TR("TE-10", "trans-en", ["traditions"], "Translate the following text about the Qingming Festival into English.", [
        ("每年四月初", "At the beginning of April every year"), ("是清明节。", "is the Qingming Festival."), ("这一天，", "On this day"),
        ("人们去墓地", "people go to the cemeteries"), ("打扫祖先的坟墓，", "to sweep their ancestors' graves"), ("献上鲜花，", "offer fresh flowers"),
        ("表达对亲人的思念。", "and express how they miss their relatives."), ("清明节也是", "Qingming is also"), ("踏青的好时候，", "a good time for a spring outing"),
        ("很多家庭", "and many families"), ("会去郊外", "go out to the countryside"), ("放风筝。", "to fly kites."), ("这几年，", "In the last few years"),
        ("网上祭扫", "online grave-sweeping"), ("越来越流行，", "has become more and more popular"), ("住在国外的人", "and people living abroad"),
        ("也可以通过网络", "can also through the internet"), ("纪念去世的亲人。", "remember relatives who have died."), ("有人觉得这很方便，", "Some people find this very convenient"),
        ("也有人认为不够真诚。", "while others think it is not sincere enough.")], d=4),
    TR("TE-11", "trans-en", ["technology"], "Translate the following text about young people and the internet into English.", [
        ("据调查，", "According to a survey"), ("中国的青少年", "Chinese teenagers"), ("平均每天上网", "spend on average every day online"),
        ("三个多小时。", "more than three hours."), ("他们最喜欢", "What they like most is"), ("看短视频", "watching short videos"), ("和玩游戏。", "and playing games."),
        ("有些家长担心", "Some parents worry that"), ("孩子会上瘾，", "their children will become addicted"), ("影响学习。", "which will affect their studies."),
        ("为了保护未成年人，", "To protect minors"), ("政府规定", "the government has ruled that"), ("游戏公司", "game companies"),
        ("只能在周末和节假日", "may only at weekends and on public holidays"), ("为他们提供服务。", "provide services to them."), ("另一方面，", "On the other hand"),
        ("网络也给学生", "the internet also gives students"), ("带来了很多方便，", "a lot of convenience"), ("比如", "for example"), ("在网上查资料。", "looking up information online.")], d=4),
    TR("TE-12", "trans-en", ["china-uk"], "Translate the following text about trade into English.", [
        ("中国是英国", "China is one of Britain's"), ("最大的贸易伙伴之一。", "largest trading partners."), ("每年，", "Every year"),
        ("英国向中国出口", "Britain exports to China"), ("大量的汽车、药品", "large quantities of cars and medicines"), ("和威士忌。", "and whisky."),
        ("苏格兰三文鱼", "Scottish salmon"), ("在中国也很受欢迎，", "is also very popular in China"), ("很多高级餐厅", "and many high-class restaurants"),
        ("都用它做菜。", "use it in their dishes."), ("同时，", "At the same time"), ("英国人用的", "the things British people use"),
        ("手机、电脑和衣服，", "mobile phones, computers and clothes"), ("很多都是", "are often"), ("中国制造的。", "made in China."),
        ("此外，", "In addition"), ("越来越多的中国企业", "more and more Chinese companies"), ("在英国投资，", "are investing in Britain"),
        ("为当地人", "for local people"), ("创造了就业机会。", "creating job opportunities.")], d=3),
]
