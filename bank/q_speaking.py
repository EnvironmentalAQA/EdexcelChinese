"""9CN0 Paper 3 practice: Task 1 stimulus cards (two per sub-theme, set out like Pearson's) and Task 2 research-project prompts.
The test is taken in Mandarin (03M) or Cantonese (03C); the cards are the same."""
from gen.model import Q, P

T1 = ["Level 5 (25–30): Takes the lead throughout; detailed, well-developed and justified opinions; perceptive analysis with precise facts, figures "
      "and examples from China or the Chinese-speaking world; a wide range of complex language, highly accurate; fluent and spontaneous.",
      "Level 4 (19–24): Develops most answers with relevant examples and some analysis; frequent complex language with mostly accurate grammar and "
      "tones; interaction sustained with occasional hesitation.",
      "Level 3 (13–18): Some developed answers, some analysis but often general knowledge; some variation of language; errors sometimes hinder; "
      "relies on the examiner to move on.",
      "Level 2 (7–12): Short, mostly descriptive answers with limited justification; repetitive language and frequent errors; limited interaction.",
      "Level 1 (1–6): Very limited, often irrelevant responses; minimal language.",
      "Note: Pearson marks Task 1 on three grids – knowledge and understanding of society and culture (AO4), accuracy and range of language (AO3) and "
      "interaction (AO1). The combined bands above summarise them; 0 marks for no rewardable language.",
      "Note: the candidate must say which statement they have chosen, answer the two printed questions and then discuss the wider sub-theme, asking "
      "for the examiner's opinion and checking understanding."]
T2 = ["Level 6 (36–42): A clear, well-structured presentation that summarises at least two written sources and the key findings; discussion shows "
      "detailed, analytical and evaluative knowledge of the research; wide range of complex language, highly accurate; takes the lead and "
      "interacts naturally.",
      "Level 5 (29–35): Clear presentation with relevant findings; answers mostly developed with analysis; frequent complex language; good interaction.",
      "Level 4 (22–28): Presentation covers the sources with some findings; some analysis and justification; some complex language; errors occasionally hinder.",
      "Level 3 (15–21): Presentation mostly descriptive; knowledge of the research general; limited variation of language.",
      "Level 2 (8–14): Brief or poorly organised presentation; limited knowledge; frequent errors.",
      "Level 1 (1–7): Very limited presentation and responses.",
      "Note: Pearson marks Task 2 on four grids – independent research presentation (AO2), knowledge and understanding of society and culture (AO4), "
      "accuracy and range of language (AO3) and interaction (AO1). The combined bands above summarise them.",
      "Note: the research must relate to the culture or society of the Chinese-speaking world; it may relate to a theme but must not be based on a "
      "set work studied for Paper 2. The candidate gives the examiner the RP3 form (title, key findings, sources) beforehand."]


def card(id, topic, theme, sub, a, a_cons, b, b_cons, qa, qb, content, d=4):
    text = (f"<b>主题：{theme}</b><br><i>{sub}</i><br>选择下面<b>一个</b>说法（A或B），准备讨论这个主题。<br><br>"
            f"<b>A.</b> {a}<br>你需要考虑：<br>• {a_cons[0]}<br>• {a_cons[1]}<br><br>"
            f"<b>B.</b> {b}<br>你需要考虑：<br>• {b_cons[0]}<br>• {b_cons[1]}")
    ms = T1 + [f"Note: teacher-examiner questions for A – 1 {qa[0]} 2 {qa[1]}", f"Note: teacher-examiner questions for B – 1 {qb[0]} 2 {qb[1]}"] + \
        [f"AO4: {c}" for c in content]
    return Q(id, topic, [P(text, 30, ms, d=d, lines=8)], also=["speaking-task1"], kind="card", title="Stimulus card")


def irp(id, title, ideas, sources, content, d=4):
    text = (f"<b>{title}</b><br>Prepare a two-minute presentation of your independent research project, referring to at least two written "
            "sources you have used. Then answer follow-up questions and discuss your research as a whole.<br><br>Ideas the examiner may raise:<br>"
            + "<br>".join(f"• {x}" for x in ideas) + "<br><br>Possible written sources: " + "; ".join(sources))
    return Q(id, "irp", [P(text, 42, T2 + [f"AO4: {c}" for c in content], d=d, lines=8)], kind="irp", title="Independent research project")


TH = {1: "当代华人社会变迁", 2: "中国文化", 3: "演变中的华人社会", 4: "1978年改革开放对中国的影响"}

QUESTIONS = [
    card("SP-01", "family", TH[1], "家庭：家庭结构和代沟",
         "三代同堂对年轻人有好处。", ["和祖父母住在一起的好处和坏处。", "现代家庭结构的变化。"],
         "父母和孩子之间的代沟越来越大。", ["代沟产生的原因。", "怎样减少代沟。"],
         ["你觉得和祖父母住在一起有什么好处？", "为什么现在核心家庭越来越多？"], ["你和父母有代沟吗？举个例子。", "科技让代沟变大还是变小？"],
         ["Nuclear families now the norm in cities; 4-2-1 structure after the one-child policy.", "Grandparents care for nearly half of urban children (隔代教育).",
          "Generation gap: values about work, marriage (相亲, 晚婚), technology use.", "Filial piety (孝顺) still important; Elderly Rights Law requires visits."]),
    card("SP-02", "family", TH[1], "家庭：家庭计划和人口老龄化",
         "取消独生子女政策太晚了。", ["独生子女政策的影响。", "现在的生育政策。"],
         "人口老龄化是中国最大的挑战。", ["老龄化带来的问题。", "政府和社会的对策。"],
         ["独生子女政策给中国带来了什么问题？", "为什么三孩政策没有提高出生率？"], ["老龄化对经济有什么影响？", "你认为谁应该照顾老人？"],
         ["One-child policy 1980–2015; two-child 2016; three-child 2021.", "Population fell in 2022 for the first time in 60 years; births about 9 million.",
          "Over 300 million people over 60; retirement age being raised gradually from 2025.", "Community care, 'time bank', care homes; cost of raising children."]),
    card("SP-03", "education-work", TH[1], "教育与工作：学校生活和学生议题",
         "高考是最公平的选拔方式。", ["高考的优点。", "高考给学生带来的压力。"],
         "中国学生的学习压力太大了。", ["压力的来源。", "“双减”政策的效果。"],
         ["你认为高考公平吗？为什么？", "除了考试，还有什么方法选拔学生？"], ["学习压力对学生有什么影响？", "“双减”政策有用吗？"],
         ["Over 13 million gaokao candidates a year; regional quotas debated.", "'Double reduction' policy 2021: homework limits, curbs on tutoring.",
          "Mental-health concerns; 'involution' (内卷).", "Vocational education reform; phones restricted at school."]),
    card("SP-04", "education-work", TH[1], "教育与工作：工作机会；工作和生活的平衡",
         "年轻人应该追求稳定的工作。", ["“考公热”的原因。", "私人企业的机会。"],
         "“九九六”工作文化应该被取消。", ["长时间工作的影响。", "工作与生活的平衡。"],
         ["为什么那么多年轻人想当公务员？", "你将来想做什么工作？为什么？"], ["“九九六”对健康和家庭有什么影响？", "公司应该怎样帮助员工平衡工作和生活？"],
         ["Record 3 million+ civil-service applicants; youth unemployment high.", "Gig economy: 10 million+ delivery riders; flexible work.",
          "'996' and 'lying flat' (躺平); Labour Law limits overtime.", "12+ million graduates a year."]),
    card("SP-05", "traditions", TH[2], "传统：节日",
         "春节的传统正在消失。", ["春节的传统习俗。", "现代科技带来的变化。"],
         "传统节日对年轻人没有吸引力。", ["年轻人怎样过传统节日。", "保护传统节日的方法。"],
         ["你知道哪些春节习俗？", "电子红包是好事还是坏事？"], ["年轻人更喜欢中国节日还是西方节日？为什么？", "政府应该怎样保护传统节日？"],
         ["Spring Festival travel rush (春运) - billions of trips.", "Red envelopes on WeChat; Spring Festival Gala.", "Qingming, Dragon Boat, Mid-Autumn public holidays since 2008.",
          "Dragon Boat Festival on UNESCO intangible heritage list (2009); Spring Festival added 2024."]),
    card("SP-06", "traditions", TH[2], "传统：习俗",
         "传统习俗在现代社会仍然很重要。", ["婚礼、生日等习俗。", "习俗的变化。"],
         "汉服热只是一时的潮流。", ["年轻人为什么喜欢汉服。", "传统文化的复兴。"],
         ["你认为哪个中国习俗最有意思？", "现代婚礼和传统婚礼有什么不同？"], ["汉服热说明了什么？", "传统文化怎样吸引年轻人？"],
         ["Wedding customs: bride price, red colour, tea ceremony.", "Birthday longevity noodles; 抓周.", "Hanfu market over 10 billion yuan; 'guochao' trend.",
          "Tea culture, calligraphy in schools."]),
    card("SP-07", "culture", TH[2], "文化活动：电影和电视",
         "国产电影比好莱坞电影更受欢迎。", ["中国电影的发展。", "国产电影成功的原因。"],
         "电视已经被手机取代了。", ["人们看节目的方式的变化。", "短视频和微短剧。"],
         ["你看过哪部中国电影？", "中国电影怎样走向世界？"], ["你更喜欢在电视上还是手机上看节目？", "微短剧有什么好处和问题？"],
         ["Ne Zha 2 (2025): highest-grossing animated film worldwide, over 15 billion yuan.", "China one of the two biggest box-office markets.",
          "Short-video platforms (Douyin) and micro-dramas; regulation by NRTA.", "Costume dramas exported with subtitles."]),
    card("SP-08", "culture", TH[2], "文化活动：音乐和阅读",
         "年轻人不再阅读了。", ["阅读习惯的变化。", "网络文学。"],
         "传统音乐应该在学校里教。", ["国风音乐的流行。", "保护传统音乐。"],
         ["你喜欢读什么书？", "电子书会取代纸质书吗？"], ["你听过中国传统乐器吗？", "流行音乐和传统音乐可以结合吗？"],
         ["Adults read about 8 books a year; nearly half electronically.", "Online literature: 500 million+ readers; adaptations.",
          "Guofeng music mixing guzheng/pipa with pop.", "Peking opera in schools; bookshops as cultural spaces."]),
    card("SP-09", "technology", TH[3], "通讯与科技：互联网",
         "互联网让生活更方便了。", ["移动支付和网购。", "老人和数字鸿沟。"],
         "青少年上网时间应该受到限制。", ["网络游戏防沉迷规定。", "家长的作用。"],
         ["你觉得没有手机能生活吗？", "老人怎样适应数字化生活？"], ["政府限制游戏时间是对的吗？", "上网对学习有什么好处？"],
         ["1.1 billion internet users; mobile payment ubiquitous.", "Gaming rule 2021: minors 3 hours a week.",
          "Digital divide for elderly; community classes.", "AI in education; online learning."]),
    card("SP-10", "technology", TH[3], "通讯与科技：社交媒体",
         "社交媒体对年轻人弊大于利。", ["社交媒体的好处。", "社交媒体的问题。"],
         "网红是一种好职业。", ["直播带货。", "网红对社会的影响。"],
         ["你用哪些社交媒体？", "社交媒体怎样影响心理健康？"], ["你想当网红吗？为什么？", "直播带货对农村有什么帮助？"],
         ["WeChat 1.3 billion users; Weibo, Douyin, Xiaohongshu.", "Online rumours; real-name rules.", "Live-streaming e-commerce worth trillions of yuan.",
          "Influencers selling rural produce - poverty alleviation."]),
    card("SP-11", "economy-environment", TH[3], "经济与环境：经济发展",
         "经济发展比环境保护更重要。", ["中国经济的发展。", "发展带来的环境问题。"],
         "中国游客改变了世界旅游业。", ["出境游的发展。", "旅游对经济的作用。"],
         ["中国经济为什么发展得这么快？", "发展和保护可以同时进行吗？"], ["中国游客喜欢去哪些国家？", "旅游业对一个城市有什么影响？"],
         ["World's second-largest economy; growth slowing to about 5%.", "Night economy and consumption policy.", "Over 100 million outbound trips a year.",
          "Belt and Road Initiative."]),
    card("SP-12", "economy-environment", TH[3], "经济与环境：环境保护",
         "保护环境是每个人的责任。", ["个人可以做什么。", "垃圾分类。"],
         "中国在环保方面做得很好。", ["新能源汽车。", "空气污染的治理。"],
         ["你在生活中怎样保护环境？", "垃圾分类有用吗？"], ["中国为什么大力发展电动车？", "政府还应该做什么？"],
         ["Shanghai compulsory waste sorting 2019.", "China largest EV market - about half of new car sales.", "PM2.5 in Beijing more than halved since 2013.",
          "Carbon peak by 2030, neutrality by 2060; 'Clean Plate' campaign and anti-food-waste law 2021."]),
    card("SP-13", "reform", TH[4], "变革：贫富差距",
         "改革开放让所有人都富起来了。", ["改革开放的成就。", "贫富差距。"],
         "城乡差距是中国最大的问题。", ["农村的变化。", "缩小差距的办法。"],
         ["改革开放给中国带来了哪些变化？", "为什么会有贫富差距？"], ["农村和城市的生活有什么不同？", "你认为怎样才能缩小城乡差距？"],
         ["1978 reforms under Deng Xiaoping; special economic zones.", "Nearly 800 million lifted out of poverty; absolute poverty declared eliminated 2020.",
          "Rural incomes about half of urban.", "'Common prosperity' policy."]),
    card("SP-14", "reform", TH[4], "变革：超级大都市；城市移民",
         "农民工为城市作出了巨大贡献。", ["农民工的生活。", "户口制度。"],
         "超级大都市的问题多于好处。", ["大城市的吸引力。", "城市化的问题。"],
         ["农民工在城市里会遇到哪些困难？", "留守儿童问题怎样解决？"], ["你喜欢住在大城市还是小城市？为什么？", "城市群能解决大城市的问题吗？"],
         ["About 290 million migrant workers; hukou limits access to services.", "Millions of left-behind children.", "Shenzhen from fishing village to 17 million.",
          "Jing-Jin-Ji city cluster; hukou relaxed in smaller cities."]),
    card("SP-15", "china-uk", TH[4], "中英关系：贸易",
         "中英贸易对两国都很重要。", ["两国的进出口。", "投资和就业。"],
         "“中国制造”正在变成“中国创造”。", ["中国产品在英国。", "科技和创新。"],
         ["英国向中国出口哪些商品？", "中英贸易有什么问题？"], ["你用的东西有多少是中国制造的？", "中国品牌在英国受欢迎吗？"],
         ["China one of UK's biggest trading partners; UK exports cars, medicine, whisky, salmon.", "Chinese EVs, solar panels, phones in UK.",
          "Yiwu–London freight train (2017).", "Chinese investment in UK infrastructure."]),
    card("SP-16", "china-uk", TH[4], "中英关系：文化交流和教育交流",
         "留学是了解另一个国家最好的方法。", ["中国留学生在英国。", "英国学生在中国。"],
         "英国学生都应该学中文。", ["学中文的好处。", "学中文的困难。"],
         ["中国学生为什么喜欢来英国留学？", "留学有什么挑战？"], ["你为什么学中文？", "怎样让更多英国学生学中文？"],
         ["About 150,000 Chinese students in UK - largest international group.", "Mandarin Excellence Programme (from 2016) in English schools.",
          "Shanghai maths teacher exchange (mastery).", "London Chinese New Year; British Museum Chinese collection."]),
    # ------------------------------------------------------------------ Task 2
    irp("IRP-01", "研究题目：独生子女政策对中国家庭的长期影响",
        ["How did the policy change family size and structure?", "What is the 4-2-1 problem?", "Why have later policies not raised the birth rate?",
         "How do your sources differ in their views?"],
        ["government statistics on births", "news reports on the three-child policy", "a study of only children's attitudes"],
        ["One-child policy 1980–2015.", "Gender imbalance, ageing.", "Little emperors debate.", "Births fell below 10 million."]),
    irp("IRP-02", "研究题目：网络直播带货怎样改变中国农村的经济",
        ["How does live-streaming e-commerce work?", "Examples of villages helped.", "Problems: false advertising, quality.", "Government regulation."],
        ["a report on rural e-commerce", "an interview with a farmer streamer", "news about new rules for streamers"],
        ["Taobao villages.", "Poverty alleviation via e-commerce.", "Regulation 2022–23.", "Young people returning to villages."]),
    irp("IRP-03", "研究题目：中国的新能源汽车为什么发展得这么快",
        ["Government subsidies and policy.", "BYD and other brands.", "Environmental effects.", "Exports to Europe and the UK."],
        ["industry statistics", "articles on BYD", "reports on air quality"],
        ["About half of new car sales electric or hybrid.", "Charging infrastructure.", "Carbon goals 2030/2060.", "Trade tensions."]),
    irp("IRP-04", "研究题目：春节习俗在城市和农村的不同",
        ["Traditional customs.", "Urban changes: restaurants, e-red envelopes.", "Rural traditions continued.", "Effect of migration (春运)."],
        ["articles on Spring Festival", "survey of young people", "travel statistics"],
        ["Chunyun travel.", "Gala viewing.", "UNESCO listing 2024.", "Reverse chunyun."]),
    irp("IRP-05", "研究题目：中国电影产业的发展及其国际影响",
        ["Box office growth.", "Ne Zha 2 and animation.", "Censorship and co-productions.", "Chinese films abroad."],
        ["box-office data", "film reviews", "articles on co-productions"],
        ["Box office second largest.", "Domestic films' share rising.", "Soft power.", "Streaming."]),
    irp("IRP-06", "研究题目：留守儿童问题及解决办法",
        ["Causes: migration and hukou.", "Effects on children.", "Government and NGO programmes.", "Return migration."],
        ["statistics from the Ministry of Civil Affairs", "case studies", "news on hukou reform"],
        ["Millions of left-behind children.", "Psychological effects.", "Boarding schools.", "Hukou reform."]),
    irp("IRP-07", "研究题目：中国学生在英国留学的经历",
        ["Why choose the UK?", "Difficulties: language, culture.", "Economic impact on UK universities.", "Returning to China."],
        ["UCAS/HESA statistics", "interviews with students", "university reports"],
        ["About 150,000 Chinese students.", "One-year master's.", "Fees fund universities.", "Jobs after return."]),
    irp("IRP-08", "研究题目：深圳的发展是改革开放的缩影",
        ["From fishing town to tech hub.", "Special Economic Zone policies.", "Companies: Huawei, Tencent.", "Problems: housing, inequality."],
        ["histories of Shenzhen", "economic data", "articles on housing prices"],
        ["SEZ 1980.", "Population 17 million+.", "Average age young.", "High house prices."]),
]
