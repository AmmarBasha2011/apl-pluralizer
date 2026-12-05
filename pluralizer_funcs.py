"""مولّد تلقائياً — مكتبة pluralizer لـ APL.

مكتبة pluralizer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pluralizer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLURALIZER_FUNCS = {
    "بلوراليزير_بلوراليزير_بلوراليزير": "pluralizer.pluralizer.Pluralizer",
    "بلوراليزير_بلوراليزير_بلوراليزير_أضف_بلورال_رول": "pluralizer.pluralizer.Pluralizer.add_plural_rule",
    "بلوراليزير_بلوراليزير_بلوراليزير_أضف_سينجولار_رول": "pluralizer.pluralizer.Pluralizer.add_singular_rule",
    "بلوراليزير_بلوراليزير_بلوراليزير_أضف_ونكاونتابل_رول": "pluralizer.pluralizer.Pluralizer.add_uncountable_rule",
    "بلوراليزير_بلوراليزير_بلوراليزير_أضف_يريجولار_رول": "pluralizer.pluralizer.Pluralizer.add_irregular_rule",
    "بلوراليزير_بلوراليزير_بلوراليزير_بلورال": "pluralizer.pluralizer.Pluralizer.plural",
    "بلوراليزير_بلوراليزير_بلوراليزير_بلوراليز": "pluralizer.pluralizer.Pluralizer.pluralize",
    "بلوراليزير_بلوراليزير_بلوراليزير_سينجولار": "pluralizer.pluralizer.Pluralizer.singular",
    "بلوراليزير_بلوراليزير_بلوراليزير_هل_بلورال": "pluralizer.pluralizer.Pluralizer.is_plural",
    "بلوراليزير_بلوراليزير_بلوراليزير_هل_سينجولار": "pluralizer.pluralizer.Pluralizer.is_singular",
}

PLURALIZER_CONSTS = {
}

IMPORT_MODULES = ['pluralizer', 'pluralizer.pluralizer']
IMPORT_CHECK = r"(?<![\w.])(?:pluralizer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLURALIZER_HELP = [
    "# pluralizer - مكتبة pluralizer للغة APL",
]

_PLURALIZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pluralizer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLURALIZER_CONSTS:
        return PLURALIZER_CONSTS[word]
    if word in PLURALIZER_FUNCS:
        return PLURALIZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLURALIZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLURALIZER_TOKEN.sub(_pluralizer_replace, text)
