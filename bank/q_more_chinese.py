"""Extra 9CN0 practice: a sixth essay title for every set work, and grammar exercises (the grammar topic had only quick checks)."""
from gen.model import Q
from bank.q_paper2 import E
from bank.q_paper1 import S

_E = [
    ("folding-beijing", "《北京折叠》(作者 郝景芳)<br>探讨小说如何表现时间在不同阶层之间的分配。",
     ["Time is rationed: 24, 16 and 8 hours – the elite literally have more life.", "Third Space sleeps while others live; their time is controlled by the folding.",
      "Lao Dao's mission is a race against the clock – tension created by time limits.", "Time as a metaphor for opportunity and inequality in modern cities."]),
    ("pigeon", "《一只叫凤的鸽子》(作者 曹文轩)<br>分析小说中大自然描写的作用。",
     ["Natural description sets mood and contrasts with the characters' hardship.", "The sky and flight linked to freedom and hope.",
      "Seasonal change marks the passage of time and change in relationships.", "Lyrical style typical of Cao Wenxuan."]),
    ("chengnan", "《城南旧事》(作者 林海音)<br>分析英子这个叙述者的作用。",
     ["Child narrator: innocence exposes adult prejudice (Xiuzhen called mad).", "Retrospective narration adds adult nostalgia and loss.",
      "Yingzi's actions drive the plot in 《惠安馆》 (reuniting mother and daughter).", "Her growing up in 《爸爸的花儿落了》."]),
    ("guxiang", "《故乡》(作者 鲁迅)<br>探讨小说中“希望”这个主题。",
     ["The narrator's disillusion with the present.", "Hope placed in the next generation (Hong'er and Shuisheng).",
      "Runtu's idols compared with the narrator's 'hope' – both may be illusions.", "The road image: hope exists only if people act."]),
    ("not-one-less", "《一个都不能少》(导演 张艺谋)<br>探讨电影中金钱的作用。",
     ["The 50-yuan promise motivates Wei Minzhi at first.", "Counting money for the bus fare – the class maths lesson with bricks.",
      "Poverty forces Zhang Huike into the city.", "Donations after the TV appearance – money from outside solves the problem, raising questions."]),
    ("vote-for-me", "《请投我一票》(导演 陈为军)<br>分析父母在选举中的作用。",
     ["Parents coach speeches and strategies.", "Luo Lei's father provides gifts (monorail trip).",
      "Xiaofei's mother cannot offer the same support.", "The election reflects adult competition and values."]),
    ("beijing-bicycle", "《十七岁的单车》(导演 王小帅)<br>分析电影的结尾。",
     ["Guei carries the broken bike through the city – endurance and loss.", "Jian's violent retaliation with a brick shows youth anger.",
      "No resolution: the city does not change.", "Visual style: long take of Guei among traffic."]),
    ("tin-shui-wai", "《天水围的日与夜》(导演 许鞍华)<br>探讨电影如何表现老年人的生活。",
     ["Grandma Leung's loneliness: eating alone, visiting her late husband's family.", "Gwai-tse's mother in hospital.",
      "Shared meals bring warmth and dignity.", "The Mid-Autumn Festival as a new family reunion."]),
]
QUESTIONS = [E(f"E-X-{slug}", slug, t, pts) for slug, t, pts in _E]

_G = [("用“把”字句改写下面的句子。(a) 我做完了作业。(b) 他打破了窗户。(c) 请你关上门。", 3,
       ["(a) 我把作业做完了。", "(b) 他把窗户打破了。", "(c) 请你把门关上。"]),
      ("用“被”字句改写下面的句子。(a) 小偷偷走了我的钱包。(b) 妈妈吃了蛋糕。(c) 老师批评了他。", 3,
       ["(a) 我的钱包被小偷偷走了。", "(b) 蛋糕被妈妈吃了。", "(c) 他被老师批评了。"]),
      ("填上“的”、“得”或“地”。(a) 她跑___很快。(b) 这是我___书。(c) 他高兴___笑了。(d) 你说___对。", 4,
       ["(a) 得", "(b) 的", "(c) 地", "(d) 得"]),
      ("用“比”改写，表示比较。(a) 北京很大，天津没有那么大。(b) 我十七岁，我哥哥二十岁。(c) 今天很冷，昨天没有今天冷。", 3,
       ["(a) 北京比天津大。", "(b) 我哥哥比我大三岁。", "(c) 今天比昨天冷。"]),
      ("用括号里的关联词把两个句子连成一句。(a) 天气很冷。他没穿外套。(虽然……但是……) (b) 你努力学习。你会考上大学。(只要……就……) "
       "(c) 她会说中文。她会说日语。(不但……而且……)", 3,
       ["(a) 虽然天气很冷，但是他没穿外套。", "(b) 只要你努力学习，就会考上大学。", "(c) 她不但会说中文，而且会说日语。"])]
for i, (t, m, pts) in enumerate(_G, 1):
    QUESTIONS.append(Q(f"GR-X-{i}", "grammar", [S(t, m, pts + ["Note: one mark per correct answer; characters must be correct."], d=3)], kind="grammar"))
