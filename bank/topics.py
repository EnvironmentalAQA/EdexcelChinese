"""Pearson Edexcel A level Chinese (9CN0) topic tree, from the specification (Issue 5, 2026).

Papers:
  9CN0/01 Listening, reading and translation (80 marks, 2 hours, 40%): Section A listening 30 · Section B reading 30 ·
          Section C translation into English 20.  Themes 1-4.  Every text is printed in traditional and in simplified characters.
  9CN0/02 Written response to works and translation (120 marks, 2 h 40, 30%): Section A translation into Chinese 20 ·
          two 50-mark essays in Chinese - two literary texts, or one literary text and one film.
  9CN0/03 Speaking (72 marks, 21-23 minutes, 30%, Mandarin 03M or Cantonese 03C): Task 1 discussion on a theme from a stimulus
          card (30) · Task 2 independent research project presentation and discussion (42).
`kw` (regex, weight) pairs sort the real Pearson questions into topics within each section.
"""

import re

SECTIONS = [
    {"n": 1, "name": "主题一 · 当代华人社会变迁 (Changes in contemporary Chinese society)", "short": "Society", "papers": (1, 3), "letter": "1", "group": "Themes"},
    {"n": 2, "name": "主题二 · 中国文化 (Chinese culture)", "short": "Culture", "papers": (1, 3), "letter": "2", "group": "Themes"},
    {"n": 3, "name": "主题三 · 演变中的华人社会 (Evolving Chinese society)", "short": "Evolving society", "papers": (1, 3), "letter": "3", "group": "Themes"},
    {"n": 4, "name": "主题四 · 1978年改革开放对中国的影响 (The impact of the 1978 reforms)", "short": "Reform", "papers": (1, 3), "letter": "4", "group": "Themes"},
    {"n": 5, "name": "Translation and grammar", "short": "Translation", "papers": (1, 2), "letter": "T", "group": "Skills"},
    {"n": 6, "name": "Literary texts", "short": "Literary texts", "papers": (2,), "letter": "L", "group": "Set works"},
    {"n": 7, "name": "Films", "short": "Films", "papers": (2,), "letter": "F", "group": "Set works"},
    {"n": 8, "name": "Speaking", "short": "Speaking", "papers": (3,), "letter": "S", "group": "Skills"},
]
MODULES = SECTIONS
OPTIONS = {}
OPTION_NAME = {}
OPTION_GROUP = {}
HEADING = {}      # gen/pastidx.secs_of maps the printed section letter (A/B/C) instead

PAPERS = {
    1: {"code": "9CN0/01", "name": "Paper 1", "long": "Listening, reading and translation", "marks": 80, "time": "2 hours", "minutes": 120,
        "sections": (1, 2, 3, 4, 5), "layout": "Section A: listening (30 marks); Section B: reading (30 marks); Section C: translation into English (20 marks)."},
    2: {"code": "9CN0/02", "name": "Paper 2", "long": "Written response to works and translation", "marks": 120, "time": "2 hours 40 minutes", "minutes": 160,
        "sections": (5, 6, 7), "layout": "Section A: translation into Chinese (20 marks); Sections B and C: two 50-mark essays in Chinese "
                                         "(two literary texts, or one literary text and one film)."},
    3: {"code": "9CN0/03", "name": "Paper 3", "long": "Speaking", "marks": 72, "time": "21–23 minutes (+5 min preparation)", "minutes": 23,
        "sections": (1, 2, 3, 4, 8), "layout": "Task 1: discussion on a theme from a stimulus card (30 marks); Task 2: presentation and discussion of "
                                                "your independent research project (42 marks). Mandarin or Cantonese."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]
REQUIRED_PRACTICALS = []

LIT = [  # (slug, title, author) - the 9CN0 literary texts (specification Appendix 2)
    ("folding-beijing", "《北京折叠》", "郝景芳 Hao Jingfang"),
    ("pigeon", "《一只叫凤的鸽子》", "曹文轩 Cao Wenxuan"),
    ("chengnan", "《城南旧事》〈惠安馆〉〈爸爸的花儿落了〉", "林海音 Lin Haiyin"),
    ("guxiang", "《故乡》", "鲁迅 Lu Xun"),
]
FILMS = [
    ("not-one-less", "《一个都不能少》", "张艺谋 Zhang Yimou"),
    ("vote-for-me", "《请投我一票》", "陈为军 Chen Weijun"),
    ("beijing-bicycle", "《十七岁的单车》", "王小帅 Wang Xiaoshuai"),
    ("tin-shui-wai", "《天水围的日与夜》", "许鞍华 Ann Hui"),
]
WORKS = [s for s, _, _ in LIT + FILMS]
WORK_TITLE = {s: f"{t} ({a})" for s, t, a in LIT + FILMS}
# titles, authors and the main characters, which Pearson's questions name
WORK_KW = {"folding-beijing": r"北京折叠|郝景芳|老刀|第三空间|第一空间|依言|秦天",
           "pigeon": r"一只叫凤的鸽子|曹文轩|秋虎|夏望|鸽子|凤",
           "chengnan": r"城南旧事|林海音|惠安馆|爸爸的花儿落了|英子|秀贞|妞儿",
           "guxiang": r"故乡|鲁迅|闰土|杨二嫂|宏儿|水生",
           "not-one-less": r"一个都不能少|张艺谋|魏敏芝|张慧科|高老师",
           "vote-for-me": r"请投我一票|陈为军|成成|罗雷|晓菲|班长",
           "beijing-bicycle": r"十七岁的单车|王小帅|小贵|小坚|单车|潇潇",
           "tin-shui-wai": r"天水围|许鞍华|贵姐|梁欢|家安|阿婆"}

_T = [
    ("1.1", "family", "家庭 Family", 1,
     "家庭结构和代沟；家庭计划和人口老龄化. Changing family structures (nuclear and extended families, 4-2-1 families, left-behind children), "
     "the generation gap, family planning (the one-child policy 1980–2015, the two- and three-child policies) and the ageing population.",
     [(r"家庭|父母|爸爸|妈妈|孩子|子女|代沟|独生|二孩|三孩|计划生育|老龄|老人|养老|结婚|婚姻|离婚|爷爷|奶奶|留守|全职爸爸|生育", 5)]),
    ("1.2", "education-work", "教育与工作 Education and work", 1,
     "学校生活和学生议题；工作机会；工作和生活的平衡. School life and student issues (the gaokao, pressure, homework, tutoring), job "
     "opportunities and graduate unemployment, work–life balance and '996' culture.",
     [(r"学校|学生|老师|教育|考试|高考|作业|补习|大学|毕业|工作|就业|失业|工资|上班|加班|996|职业|求职|公司|校长", 5)]),
    ("2.1", "traditions", "传统 Traditions", 2,
     "节日（春节；端午节；中秋节；清明节）和习俗. The Spring Festival, Dragon Boat Festival, Mid-Autumn Festival and Qingming, and "
     "customs (red envelopes, food, weddings, birthdays, tea, calligraphy).",
     [(r"春节|端午|中秋|清明|节日|习俗|传统|红包|月饼|粽子|龙舟|扫墓|年夜饭|庆祝|过年|婚礼|生日|书法|茶", 6)]),
    ("2.2", "culture", "文化活动 Cultural activities", 2,
     "电影；电视；音乐和阅读（与中国文化有关）. Chinese film, television (dramas, variety shows), music (traditional and pop) and "
     "reading (online literature, bookshops, e-books).",
     [(r"电影|电视|音乐|歌|演唱|阅读|读书|书店|小说|导演|演员|节目|电视剧|乐器|京剧|文化活动|网络文学", 6)]),
    ("3.1", "technology", "通讯与科技 Communication and technology", 3,
     "互联网和社交媒体. The internet and social media in China (WeChat, Weibo, Douyin), mobile payment, online shopping, "
     "live-streaming, internet addiction and privacy.",
     [(r"互联网|网络|网上|上网|社交媒体|微信|微博|抖音|手机|智能|科技|电子|网购|直播|支付|app|电脑|数字", 6)]),
    ("3.2", "economy-environment", "经济与环境 Economy and environment", 3,
     "经济发展；环境保护. China's economic development (growth, consumption, tourism, the Belt and Road) and environmental protection "
     "(air pollution, recycling, renewable energy, carbon neutrality by 2060).",
     [(r"经济|发展|环境|环保|污染|空气|雾霾|垃圾|回收|绿色|能源|碳|气候|保护|消费|旅游", 6)]),
    ("4.1", "reform", "变革 Change", 4,
     "贫富差距；超级大都市；城市移民. Since 1978: the gap between rich and poor, megacities (Beijing, Shanghai, Shenzhen) and "
     "rural–urban migration (migrant workers, hukou, left-behind children), poverty alleviation.",
     [(r"改革开放|贫富|差距|农村|城市|城镇|大都市|农民工|移民|户口|深圳|扶贫|贫困|村|打工|1978|邓小平", 7)]),
    ("4.2", "china-uk", "中英关系 China–UK relations", 4,
     "贸易；文化交流；教育交流. Trade between China and Britain, cultural exchange (Chinese New Year in London, the British Museum, "
     "Confucius Institutes) and educational exchange (Chinese students in the UK, Mandarin in British schools).",
     [(r"英国|伦敦|中英|贸易|进出口|交流|留学|留学生|孔子学院|外国|海外|国际|一带一路|曼彻斯特", 7)]),
    ("T.1", "trans-en", "Translation into English", 5,
     "Paper 1 Section C: translating a Chinese passage of about 100 characters' worth of sentences into English (20 marks, one per section).",
     [(r"translate", 8)]),
    ("T.2", "trans-cn", "Translation into Chinese", 5,
     "Paper 2 Section A: translating an English passage into Chinese (20 marks, one per section) - characters, measure words and word order "
     "must be correct.",
     [(r"翻译成中文|翻譯成中文", 8)]),
    ("T.3", "grammar", "Grammar and characters", 5,
     "The grammar Pearson lists for A level Chinese: measure words, 了/过/着, complements (result, direction, degree, potential), 把 and 被, "
     "comparison, topic-comment, conjunction pairs (虽然…但是, 不但…而且, 即使…也), 的/得/地, and recognising traditional and simplified characters.",
     [(r"\bgrammar\b", 1)]),
]
for i, (slug, title, author) in enumerate(LIT, 1):
    _T.append((f"L.{i}", slug, title, 6, f"{title} by {author} - plot, characters, themes, context and the writer's techniques.",
               [(WORK_KW[slug], 20)]))
for i, (slug, title, author) in enumerate(FILMS, 1):
    _T.append((f"F.{i}", slug, title, 7, f"{title}, directed by {author} - plot, characters, themes, context and cinematography.",
               [(WORK_KW[slug], 20)]))
_T += [
    ("S.1", "speaking-task1", "Task 1: discussion on a theme", 8,
     "A stimulus card with a short statement on one of the eight sub-themes; 5 minutes' preparation; 6–7 minutes' discussion: the printed "
     "questions, then the wider theme.",
     [(r"stimulus", 5)]),
    ("S.2", "irp", "Task 2: independent research project", 8,
     "Your own research on the society or culture of the Chinese-speaking world: a 2-minute presentation drawing on at least two written sources, then "
     "follow-up questions and a wider discussion (about 10–11 minutes).",
     [(r"research|研究", 5)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": kw, "papers": s["papers"],
                   "order": i, "option": None, "group": s["group"], "rps": []})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
