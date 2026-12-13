"""A* deep dives for Edexcel A-level Chinese (9CN0): urbanisation data, word-order translation walkthrough,
把 sentences and an annotated literary essay paragraph."""
from _svg import *
from _langkit import translation

# ---------- Urbanisation (National Bureau of Statistics, urban share of population) ----------
_URB = [(1978, 17.9), (1990, 26.4), (2000, 36.2), (2010, 49.9), (2020, 63.9), (2023, 66.2)]


def _ux(y):
    return 90 + (y - 1975) / (2025 - 1975) * 680


def _uy(p):
    return 320 - p / 80 * 260


URBAN = svg(840, 380,
    axes(90, 320, 770, 60, "年份", "城镇人口比例 (%)", [(_ux(y), str(y)) for y in (1980, 1990, 2000, 2010, 2020)],
         [(_uy(p), str(p)) for p in (0, 20, 40, 60, 80)]),
    line(90, _uy(50), 770, _uy(50), "grey", 1, dash="4 4", arrow=False), text(765, _uy(50) - 10, "50%", 11, "end", cls="mu"),
    *[g(path("M" + " L".join(f"{_ux(y):.0f},{_uy(p):.0f}" for y, p in _URB[i:i + 2]), "red", 3),
        circle(_ux(_URB[i + 1][0]), _uy(_URB[i + 1][1]), 5, "red", fo=1),
        text(_ux(_URB[i + 1][0]) - 8, _uy(_URB[i + 1][1]) - 14, f"{_URB[i + 1][1]}%", 12, "end", weight="700", fill=C["red"]),
        s=min(i + 1, 4)) for i in range(len(_URB) - 1)],
    g(circle(_ux(1978), _uy(17.9), 6, "red", fo=1), text(_ux(1978) + 10, _uy(17.9) + 16, "1978 改革开放：17.9%", 12, "start", weight="700", fill=C["red"]), s=1),
    g(text(_ux(1980), 80, "1980 经济特区（深圳等）", 12, "start", weight="700", fill=C["blue"]), line(_ux(1980), 90, _ux(1980), 310, "blue", 1, dash="3 4", arrow=False), s=1),
    g(text(_ux(2001) - 4, 105, "2001 加入世贸组织", 12, "end", weight="700", fill=C["purple"]), line(_ux(2001), 115, _ux(2001), 310, "purple", 1, dash="3 4", arrow=False), s=2),
    g(text(_ux(2011) + 4, 92, "2011 城镇人口超过一半", 12, "start", weight="700", fill=C["green"]), line(_ux(2011), 102, _ux(2011), 310, "green", 1, dash="3 4", arrow=False), s=3),
)
URBAN_CAPS = [
    "<b>1978</b>：改革开放开始时，只有大约18%的人住在城市。1980年设立深圳等经济特区，吸引外资和农民工。",
    "<b>1990–2000</b>：沿海城市快速发展；2001年中国加入世贸组织，成为“世界工厂”。",
    "<b>2010–2011</b>：城镇人口第一次超过一半。数以亿计的农民工进城打工，但户口制度让他们难以享受城市的教育和医疗。",
    "<b>2020年代</b>：城镇化率超过三分之二。可以讨论的问题：城乡差距、留守儿童、户口改革、“共同富裕”。Use one precise figure per paragraph in the essay.",
]

# ---------- Translation: Chinese word order ----------
TR = translation(
    [("Many young people", "blue"), ("moved to big cities", "red"), ("last year", "green"), ("in order to find work.", "purple")],
    [("去年", "green"), ("很多年轻人", "blue"), ("为了找工作", "purple"), ("搬到了大城市。", "red")],
    [(2, 0, 1), (0, 1, 2), (3, 2, 3), (1, 3, 4)], "English → Chinese: time and purpose move before the verb")
TR_CAPS = [
    "<b>Time first</b>: ‘last year’ moves to the front (or straight after the subject): <b>去年</b>.",
    "The subject: <b>很多年轻人</b> (no measure word needed after 很多).",
    "Purpose goes <b>before</b> the verb with 为了: <b>为了找工作</b>. English puts it at the end; Chinese does not.",
    "Verb + result/direction complement + 了: <b>搬到了大城市</b>. Order to remember: Time + Subject + (Purpose / Place / Manner) + Verb + Object.",
]

# ---------- 把 sentence ----------
BA = svg(840, 260,
    text(420, 26, "From SVO to a 把 sentence", 14, weight="700"),
    g(box(250, 80, 90, 44, "我", "blue", 18), box(370, 80, 130, 44, "做完了", "red", 18), box(500, 80, 110, 44, "作业", "green", 18),
      text(580, 80, "SVO order", 12, "start", cls="mu"), s=1),
    g(box(210, 190, 90, 44, "我", "blue", 18), box(315, 190, 90, 44, "把", "purple", 18), box(430, 190, 110, 44, "作业", "green", 18),
      box(570, 190, 130, 44, "做完了", "red", 18), path("M500,104 C500,150 440,150 432,166", "green", 2, arrow=True, dash="5 4"),
      text(420, 245, "Subject + 把 + Object + Verb + complement (the verb cannot stand alone)", 12, weight="700", fill=C["purple"]), s=2),
)
BA_CAPS = [
    "A normal SVO sentence: 我做完了作业。",
    "With <b>把</b>, the object moves before the verb, stressing what was <b>done to</b> it. The verb must be followed by something (了, a complement, a place): 我把作业做完了。 Contrast the passive with 被: 作业被我做完了。",
]

DEEP = [
    dict(topic="reform", title="城镇化：数据一目了然",
         intro="Precise statistics make a Theme 4 speaking answer convincing (the themes are tested in Paper 1 and speaking; the Paper 2 essays are on your works). Step through China's urbanisation since 1978.",
         blocks=[
             ("anim", "中国城镇人口比例 1978–2023", URBAN, URBAN_CAPS),
             ("table", ["高级表达", "例句"], [
                 ["不但……而且……", "改革开放不但提高了生活水平，而且扩大了城乡差距。"],
                 ["虽然……但是……", "虽然很多人摆脱了贫困，但是农民工仍然面临很多困难。"],
                 ["随着……", "随着城镇化的发展，留守儿童的问题越来越严重。"],
                 ["与其说……不如说……", "与其说这是经济问题，不如说是社会公平问题。"],
             ]),
         ]),
    dict(topic="trans-cn", title="Translation into Chinese: fixing the word order",
         intro="Most marks are lost on <b>word order</b>. Watch an English sentence rebuilt in Chinese order.",
         blocks=[
             ("anim", "Rebuilding the sentence", TR, TR_CAPS),
             ("table", ["English", "Chinese pattern", "Example"], [
                 ["more and more", "越来越 + adj.", "城市越来越拥挤。"],
                 ["not as … as", "A 没有 B 那么 + adj.", "农村没有城市那么发达。"],
                 ["It was in 2008 that…", "是……的 (past details)", "他是2008年来北京的。"],
                 ["can't afford", "potential complement", "年轻人买不起房子。"],
             ]),
         ]),
    dict(topic="grammar", title="把 sentences, step by step",
         intro="把 and 被 sentences are high-value structures for AO3 range. See how the word order changes.",
         blocks=[
             ("anim", "Building a 把 sentence", BA, BA_CAPS),
             ("pitfalls", ["把 + verb with nothing after it (✗ 我把作业做).", "Using 把 with verbs that do not act on an object (e.g. 喜欢, 是, 有).", "Putting the negative after 把 (✓ 我没把作业做完)."]),
         ]),
    dict(topic="guxiang", title="高分段落示范（附注释）",
         intro="The essay is marked for critical response (AO4) and language (AO3). Here is a top-band paragraph with notes in English.",
         blocks=[
             ("essay", "分析鲁迅在《故乡》中如何表现人与人之间的隔阂。（一个段落）", [
                 ("鲁迅通过“我”与闰土的重逢，深刻地表现了阶级造成的隔阂。少年闰土是一个勇敢、活泼的“小英雄”，而二十年后，他却恭敬地叫“我”一声“老爷！”。", "AO4: a clear argument with a precise quotation; contrast of past and present Runtu."),
                 ("这一声称呼让“我”感到“我们之间已经隔了一层可悲的厚障壁了”。“厚障壁”这个比喻不但写出了两人之间的距离，而且暗示这种距离是社会制度造成的，并不是个人的过错。", "Analysis of the metaphor; 不但……而且 and 并不是 show AO3 range."),
                 ("虽然小说的气氛十分悲凉，但是结尾“其实地上本没有路，走的人多了，也便成了路”给读者留下了希望：鲁迅相信，只要下一代共同努力，就能打破这种隔阂。这反映了五四时期知识分子改造社会的理想。", "Evaluation of the ending with context (May Fourth era, 1921); 虽然……但是 and 只要……就 add complexity."),
             ], "Top band: an argument that answers the question, quotations analysed for effect, context linked to meaning, and a wide range of accurate structures."),
         ]),
]
