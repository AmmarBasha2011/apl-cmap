"""مولّد تلقائياً — مكتبة cmap لـ APL.

مكتبة cmap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cmap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CMAP_FUNCS = {
    "كماب_بيانات_فيسبي_فير": "cmap.data.vispy.fire",
    "كماب_بيانات_كوبيهيليكس_كوبيهيليكس": "cmap.data.cubehelix.cubehelix",
    "كماب_بيانات_ماتلاب_بريسم": "cmap.data.matlab.prism",
    "كماب_بيانات_ماتلاب_علم": "cmap.data.matlab.flag",
    "كماب_بيانات_يوريك_هيت": "cmap.data.yorick.heat",
}

CMAP_CONSTS = {
    "كماب_TYPE_تشيكينج": "cmap.TYPE_CHECKING",
    "كماب_بيانات_جنوبلوت_TYPE_تشيكينج": "cmap.data.gnuplot.TYPE_CHECKING",
    "كماب_بيانات_فيسبي_TYPE_تشيكينج": "cmap.data.vispy.TYPE_CHECKING",
}

IMPORT_MODULES = ['cmap', 'cmap.data.cubehelix', 'cmap.data.gnuplot', 'cmap.data.matlab', 'cmap.data.vispy', 'cmap.data.yorick']
IMPORT_CHECK = r"(?<![\w.])(?:cmap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CMAP_HELP = [
    "# cmap - مكتبة cmap للغة APL",
]

_CMAP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cmap_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CMAP_CONSTS:
        return CMAP_CONSTS[word]
    if word in CMAP_FUNCS:
        return CMAP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CMAP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CMAP_TOKEN.sub(_cmap_replace, text)
