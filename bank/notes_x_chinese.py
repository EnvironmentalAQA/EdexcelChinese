"""Fuller exam-focused notes for every 9CN0 topic: how each paper rewards the content, extra facts and vocabulary for the themes,
essay-planning angles for every set work, and where marks are lost.  These extend notes_chinese.py (build.py appends sections,
keys and mistakes to the existing notes for each topic)."""
from gen.model import Note

THEME_USE = ("Using this theme in the exam", [
    "**Paper 1 (listening, reading, translation):** knowing the facts and vocabulary helps you predict answers and rule out distractors.",
    "**Paper 3 Task 1:** the knowledge grid (AO4) rewards **specific facts, figures and examples** from China or Chinese-speaking communities, used to justify opinions.",
    "Have an opinion on each sub-theme and a counter-argument ready – the examiner will challenge you.",
    "Useful structures on any theme: 虽然……但是……, 不但……而且……, 如果……就……, 之所以……是因为……, 一方面……另一方面……, 对……来说."])
WORK_USE = ("Writing the essay for the top level (50 marks)", [
    "The essay is marked on three grids: **critical and analytical response (AO4, 20)**, range of language (AO3, 20) and accuracy (AO3, 10).",
    "The top level needs a **perceptive argument that answers the title throughout** – introduction with a clear view, three or four argued paragraphs, a justified conclusion.",
    "Each paragraph: point → precise example (a scene, episode or detail) → analysis of the writer's or director's technique → link back to the title.",
    "Aim for 250–350 characters, as the paper recommends; accuracy matters more than extra length.",
    "Use analytical vocabulary: 象征 (symbolise), 对比 (contrast), 反映 (reflect), 刻画 (portray), 主题 (theme), 镜头 (shot), 细节描写 (detailed description)."])
FILMS = {"not-one-less", "vote-for-me", "beijing-bicycle", "tin-shui-wai"}
FILM_KEYS = [("镜头 / 特写", "shot / close-up"), ("长镜头", "long take"), ("纪录片风格", "documentary style")]
LIT_KEYS = [("叙述者", "narrator"), ("第一人称", "first person"), ("象征", "symbol / to symbolise")]


def T(topic, facts, keys, mistakes):
    return Note(topic, [THEME_USE, ("More facts and examples to use", facts)], keys=keys, mistakes=mistakes)


def W(topic, angles, keys, mistakes):
    return Note(topic, [WORK_USE, ("Essay angles and evidence", angles)], keys=list(keys) + (FILM_KEYS if topic in FILMS else LIT_KEYS), mistakes=mistakes)


NOTES = [
    T("family", ["Marriage numbers fell from about 13 million couples (2013) to about 6 million (2024); average age at first marriage has passed 28.",
                 "Bride price (彩礼) and housing costs are cited as barriers to marriage in rural areas.",
                 "Grandparents look after many children while parents work (隔代教育); left-behind children (留守儿童) in rural areas."],
      [("彩礼", "bride price"), ("隔代教育", "grandparent upbringing"), ("留守儿童", "left-behind children")],
      ["Talking about family in general without Chinese figures or examples."]),
    T("education-work", ["The gaokao (高考) is taken by over 13 million students a year; the 'double reduction' policy (双减, 2021) restricted private tutoring.",
                         "Youth unemployment (16–24) was over 20% in 2023 before the method changed; 'lying flat' (躺平) and 'involution' (内卷) entered everyday speech.",
                         "Vocational education reform aims to raise its status."],
      [("内卷", "involution / excessive competition"), ("躺平", "lying flat"), ("双减", "double reduction")],
      ["Using 工作 for every work-related idea – learn 就业 (employment), 失业 (unemployment), 职业 (career)."]),
    T("traditions", ["Spring Festival travel (春运) involves billions of trips; red envelopes are now often sent on WeChat.",
                     "Mid-Autumn Festival (中秋节): mooncakes, family reunion; Dragon Boat Festival (端午节): Qu Yuan, zongzi.",
                     "Intangible cultural heritage (非物质文化遗产): paper cutting, Peking opera, tea culture (UNESCO 2022)."],
      [("春运", "Spring Festival travel rush"), ("非物质文化遗产", "intangible cultural heritage"), ("团圆", "reunion")],
      ["Only describing customs without analysing how they are changing."]),
    T("culture", ["Chinese cinema: Ne Zha 2 (2025) became the highest-grossing animated film in the world.",
                  "Square dancing (广场舞) among older women; online literature and short-video culture.",
                  "Cultural confidence: 'guochao' (国潮) – young people choosing Chinese brands and traditional styles (汉服)."],
      [("广场舞", "square dancing"), ("国潮", "national trend / China chic"), ("汉服", "traditional Han clothing")],
      ["Naming only Western cultural examples."]),
    T("technology", ["Over 1 billion internet users; mobile payment (WeChat Pay, Alipay) is used for most purchases.",
                     "Short-video platforms (抖音 Douyin) and live-stream selling (直播带货).",
                     "Concerns: screen addiction, privacy, limits on minors' online gaming (2021)."],
      [("移动支付", "mobile payment"), ("直播带货", "live-stream selling"), ("网瘾", "internet addiction")],
      ["Saying technology is simply good or bad without balance."]),
    T("economy-environment", ["China is the world's largest producer of solar panels and electric vehicles (BYD).",
                              "Target: carbon peak before 2030, carbon neutrality by 2060.",
                              "Air quality in Beijing improved greatly since 2013 after coal controls."],
      [("碳中和", "carbon neutrality"), ("新能源汽车", "new-energy vehicles"), ("雾霾", "smog")],
      ["Ignoring the tension between growth and environmental protection."]),
    T("reform", ["Deng Xiaoping's reform and opening up (改革开放) began in December 1978.",
                 "Shenzhen became the first Special Economic Zone (1980), growing from a small town to a city of over 17 million.",
                 "Hundreds of millions lifted out of extreme poverty; rising inequality between city and countryside."],
      [("改革开放", "reform and opening up"), ("经济特区", "special economic zone"), ("贫富差距", "wealth gap")],
      ["Describing 1978 without explaining its impact today."]),
    T("china-uk", ["Hong Kong returned to China in 1997 under 'one country, two systems'.",
                   "About 150,000 Chinese students study in the UK – the largest group of international students.",
                   "Trade links and cultural exchange (Confucius Institutes; Chinese New Year in London's Trafalgar Square)."],
      [("一国两制", "one country, two systems"), ("留学生", "overseas students"), ("文化交流", "cultural exchange")],
      ["Making political claims without facts."]),
    Note("trans-en", [("Translation technique (into English)", [
        "Read the whole passage first; Chinese often omits subjects and tense markers, so supply them from context.",
        "了, 过 and 着 signal completed, experienced and ongoing actions – render them with the right English tense.",
        "Measure words and topic–comment order need natural English word order.",
        "Every section carries a mark – do not omit small details such as numbers or adverbs."])],
        keys=[("了", "completed action"), ("过", "past experience")], mistakes=["Leaving the English in Chinese word order."]),
    Note("trans-cn", [("Translation technique (into Chinese)", [
        "Time and place come before the verb: 我昨天在学校见到了他.",
        "Check measure words (一本书, 一位老师), 的/得/地, and comparatives with 比.",
        "Use structures that score range: 把 and 被 sentences, 虽然……但是……, 越来越.",
        "Write characters you are sure of; a wrong character can cost the section."])],
        keys=[("把字句", "bǎ construction"), ("被字句", "passive with bèi")], mistakes=["Putting time phrases at the end of the sentence as in English."]),
    Note("grammar", [("Grammar that earns marks", [
        "Range of language rewards complex structures used accurately: 把/被 sentences, resultative and directional complements, 是……的, conjunction pairs.",
        "的 (before nouns), 得 (after verbs, describing degree), 地 (before verbs, adverbial) – a common accuracy test.",
        "Comparisons: A 比 B + adj (+ 得多 / 一点儿); A 没有 B 那么 + adj.",
        "Aspect: 了 (completion), 过 (experience), 着 (continuing state), 在/正在 (in progress)."])],
        keys=[("结果补语", "resultative complement"), ("趋向补语", "directional complement"), ("是……的", "emphasising when/where/how")],
        mistakes=["Using 很 with 比 (✗ 他比我很高) – use 他比我高得多."]),
    Note("speaking-task1", [("Scoring well in Task 1", [
        "Use the 5 minutes' preparation to plan an opinion, two facts and a question to ask the examiner.",
        "Develop every answer: opinion → reason → example → counter-argument.",
        "Interaction is assessed: ask 你觉得呢？ and respond to the examiner's views."])],
        mistakes=["Reciting learnt paragraphs that do not answer the question."]),
    Note("irp", [("Scoring well in Task 2", [
        "Summarise at least two written sources and your key findings clearly in two minutes.",
        "In discussion, show evaluation: compare sources, explain causes and consequences, give your conclusion.",
        "Choose a focused topic, for example one city, one tradition, one person or one policy."])],
        mistakes=["Choosing a topic so broad that you only give general facts."]),

    W("folding-beijing", ["Inequality made spatial and temporal: who gets daylight and how many hours of life.",
                          "Lao Dao's quiet endurance – he accepts the system to give his daughter a future.",
                          "Science fiction as social criticism: the folding city as a metaphor for modern Chinese cities.",
                          "Ending: Lao Dao returns with money, but nothing changes – an understated, open ending. Hugo Award for best novelette (2016)."],
      [("科幻小说", "science fiction"), ("不平等", "inequality")], ["Describing the three spaces without linking them to the question."]),
    W("pigeon", ["The pigeon as a symbol of freedom, hope and Qiu Hu's dignity.",
                 "Friendship across class: Xia Wang's change from rivalry to sympathy.",
                 "Poverty shown through concrete detail of Qiu Hu's home life.",
                 "Cao Wenxuan's lyrical, gentle style: suffering told with warmth."],
      [("友谊", "friendship"), ("尊严", "dignity")], ["Ignoring how the narrative style shapes the reader's sympathy."]),
    W("chengnan", ["The child's viewpoint: Yingzi does not understand adult prejudice, which lets the reader see it more clearly.",
                   "Women's fate: Xiuzhen and Niu'er as victims of tradition and social judgement.",
                   "Memory and nostalgia: the adult narrator's sense of loss.",
                   "Growing up: the father's death marks Yingzi's entry into adulthood ('我已经不是小孩子了')."],
      [("童年视角", "child's perspective"), ("怀旧", "nostalgia")], ["Writing about only one of the two stories when the title covers both."]),
    W("guxiang", ["Memory against reality: the bright childhood scene with Runtu contrasted with the grey present.",
                  "Class barriers: Runtu's '老爷' shows the 'thick wall' (厚障壁) between them.",
                  "Social criticism of 1920s China: poverty, superstition, heavy taxes.",
                  "Hope and the road: 'where many walk, a road is made' – Lu Xun's cautious optimism."],
      [("对比", "contrast"), ("社会批判", "social criticism")], ["Forgetting the historical context of early Republican China (1921)."]),
    W("not-one-less", ["Wei Minzhi's growth from a girl doing a job for money to someone who cares for her pupils.",
                       "Rural education: lack of chalk, teachers and money.",
                       "The city: indifference and bureaucracy until television intervenes.",
                       "Documentary style: non-professional actors playing versions of themselves."],
      [("农村教育", "rural education"), ("坚持", "persistence")], ["Ignoring the ending's statistics about school drop-outs."]),
    W("vote-for-me", ["Adult values shape children: parents coach, bribe and manipulate.",
                      "Democracy questioned: the election rewards manipulation and gifts.",
                      "Xiaofei's vulnerability shows who loses in competition.",
                      "Observational documentary: the camera does not comment, the audience judges."],
      [("民主", "democracy"), ("竞选", "election campaign")], ["Treating it as a fiction film – it is documentary."]),
    W("beijing-bicycle", ["The bicycle means survival for Guei and status for Jian.",
                          "Migration and the city: Guei's alienation in modern Beijing.",
                          "Youth and violence: both boys' pride leads to conflict.",
                          "Final image: Guei carrying the broken bike through traffic."],
      [("农民工", "migrant worker"), ("城乡差距", "urban–rural gap")], ["Forgetting the parallel structure of the two boys' stories."]),
    W("tin-shui-wai", ["Everyday life without melodrama: meals, shopping, work.",
                       "Neighbourliness creates a new kind of family with Grandma Leung.",
                       "Ka-on's change from passive teenager to caring young man.",
                       "Ann Hui's realist style: long takes, natural light, little music."],
      [("平凡", "ordinary"), ("邻里关系", "neighbourly relations")], ["Saying 'nothing happens' without explaining why that is the point."]),
]
MCQS = []
