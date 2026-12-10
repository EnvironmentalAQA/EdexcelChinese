"""Old-specification papers that still test the current 9CN0 content.

The legacy Edexcel GCE Chinese (2008 specification, examined to 2019) Unit 2, 6CN02 Understanding and Written Response, had listening,
reading and writing sections.  Pearson still hosts the 2017-2019 question papers and mark schemes.  The listening questions cannot be
used (the recordings are not available) and are left out, as are questions on themes 9CN0 does not have.  The 6CN04 papers are not
public.
"""
BOARD = "Edexcel"
SPEC = "9CN0"
OLD_SPEC = "Edexcel GCE Chinese (2008 specification, to 2019)"
LAYOUT = "edexcel"
SOURCES = [
    ("url", "https://qualifications.pearson.com/content/dam/pdf/A-Level/Chinese/2013/Exam-materials/6CN02_01_que_20170522.pdf", "6CN02", "QP", "JUN17"),
    ("url", "https://qualifications.pearson.com/content/dam/pdf/A-Level/Chinese/2013/Exam-materials/6CN02_01_rms_20170816.pdf", "6CN02", "MS", "JUN17"),
    ("url", "https://qualifications.pearson.com/content/dam/pdf/A-Level/Chinese/2013/Exam-materials/6CN02_01_que_20180522.pdf", "6CN02", "QP", "JUN18"),
    ("url", "https://qualifications.pearson.com/content/dam/pdf/A-Level/Chinese/2013/Exam-materials/6CN02_01_rms_20180815.pdf", "6CN02", "MS", "JUN18"),
    ("url", "https://qualifications.pearson.com/content/dam/pdf/A-Level/Chinese/2013/Exam-materials/6CN02_01_que_20190514.pdf", "6CN02", "QP", "JUN19"),
    ("url", "https://qualifications.pearson.com/content/dam/pdf/A-Level/Chinese/2013/Exam-materials/6CN02_01_rms_20190815.pdf", "6CN02", "MS", "JUN19"),
]
UNITS = {"6CN02": "Unit 2 · Understanding and Written Response"}
SIMPLIFIED_ONLY = True
OFFSPEC = [
    r"肥胖|吸烟|减肥|健康饮食|戒烟",              # health and lifestyle: not a 9CN0 theme
]
QWORD = False
HEADINGS = r"^(SECTION [A-C])"
# questions 1-4 are listening (the recordings are not available) and 8 is a 30-mark letter/essay task, which 9CN0 does not set;
# what is left: the reading questions 5-7, on a 9CN0 theme
DROP_Q = {"6CN02": [1, 2, 3, 4, 8]}
_THEMES = ["family", "education-work", "traditions", "culture", "technology", "economy-environment", "reform", "china-uk"]
UNIT_TOPICS = {"6CN02": _THEMES}
KW_ONLY = {"6CN02"}
REPLACE_KW = {}
PART_MIN = 6       # a reading text belongs to a theme only when several of its words point there
