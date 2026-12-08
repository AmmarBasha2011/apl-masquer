"""مولّد تلقائياً — مكتبة masquer لـ APL.

مكتبة masquer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية masquer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MASQUER_FUNCS = {
    "ماسكوير_اب_سيتوب_تسجيل_يف_بريسينت": "masquer.app.setup_logging_if_present",
    "ماسكوير_اب_ماسق": "masquer.app.masq",
    "ماسكوير_وتيلس_ريسبونس_جلب_ريسبونس": "masquer.utils.response.get_response",
    "ماسكوير_وتيلس_سيليكت_سيليكت_بيانات": "masquer.utils.select.select_data",
    "ماسكوير_وتيلس_فاليدات_فاليدات_ارجس": "masquer.utils.validate.validate_args",
}

MASQUER_CONSTS = {
}

IMPORT_MODULES = ['masquer', 'masquer.app', 'masquer.utils.response', 'masquer.utils.select', 'masquer.utils.validate']
IMPORT_CHECK = r"(?<![\w.])(?:masquer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MASQUER_HELP = [
    "# masquer - مكتبة masquer للغة APL",
]

_MASQUER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _masquer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MASQUER_CONSTS:
        return MASQUER_CONSTS[word]
    if word in MASQUER_FUNCS:
        return MASQUER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MASQUER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MASQUER_TOKEN.sub(_masquer_replace, text)
