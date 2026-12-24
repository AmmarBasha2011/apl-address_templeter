"""مولّد تلقائياً — مكتبة address_templeter لـ APL.

مكتبة address_templeter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية address_templeter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADDRESS_TEMPLETER_FUNCS = {
    "ادريس_تيمبلتر_ادجيكتيف": "address_templeter.adjective",
    "ادريس_تيمبلتر_بارس": "address_templeter.parse",
    "ادريس_تيمبلتر_تاج": "address_templeter.tag",
    "ادريس_تيمبلتر_توكين_فيتوريس": "address_templeter.tokenFeatures",
    "ادريس_تيمبلتر_توكينس_2_فيتوريس": "address_templeter.tokens2features",
    "ادريس_تيمبلتر_توكينيز": "address_templeter.tokenize",
    "ادريس_تيمبلتر_داش_يد": "address_templeter.dash_id",
    "ادريس_تيمبلتر_ديجيتس": "address_templeter.digits",
    "ادريس_تيمبلتر_كاسينج": "address_templeter.casing",
    "ادريس_تيمبلتر_كلين": "address_templeter.clean",
    "ادريس_تيمبلتر_ين_بر": "address_templeter.in_pre",
}

ADDRESS_TEMPLETER_CONSTS = {
    "ادريس_تيمبلتر_MODEL_FILE": "address_templeter.MODEL_FILE",
}

IMPORT_MODULES = ['address_templeter']
IMPORT_CHECK = r"(?<![\w.])(?:address_templeter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADDRESS_TEMPLETER_HELP = [
    "# address_templeter - مكتبة address_templeter للغة APL",
]

_ADDRESS_TEMPLETER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _address_templeter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADDRESS_TEMPLETER_CONSTS:
        return ADDRESS_TEMPLETER_CONSTS[word]
    if word in ADDRESS_TEMPLETER_FUNCS:
        return ADDRESS_TEMPLETER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADDRESS_TEMPLETER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADDRESS_TEMPLETER_TOKEN.sub(_address_templeter_replace, text)
