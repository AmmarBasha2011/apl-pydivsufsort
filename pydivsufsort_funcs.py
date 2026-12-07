"""مولّد تلقائياً — مكتبة pydivsufsort لـ APL.

مكتبة pydivsufsort للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydivsufsort، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDIVSUFSORT_FUNCS = {
    "بيديفسوفسورت_ونديرسترينج_MFS_نتيجة": "pydivsufsort.wonderstring.MFSResult",
    "بيديفسوفسورت_ونديرسترينج_سيرتش_نتيجة": "pydivsufsort.wonderstring.SearchResult",
    "بيديفسوفسورت_ونديرسترينج_كاست_إلى_نومبي": "pydivsufsort.wonderstring.cast_to_numpy",
    "بيديفسوفسورت_ونديرسترينج_كومون_سوبسترينجس": "pydivsufsort.wonderstring.common_substrings",
    "بيديفسوفسورت_ونديرسترينج_وندير_نص": "pydivsufsort.wonderstring.WonderString",
    "بيديفسوفسورت_ونديرسترينج_وندير_نص_سيرتش": "pydivsufsort.wonderstring.WonderString.search",
    "بيديفسوفسورت_ونديرسترينج_وندير_نص_لكب": "pydivsufsort.wonderstring.WonderString.lcp",
    "بيديفسوفسورت_ونديرسترينج_وندير_نص_موست_فريكوينت_سوبسترينجس": "pydivsufsort.wonderstring.WonderString.most_frequent_substrings",
}

PYDIVSUFSORT_CONSTS = {
}

IMPORT_MODULES = ['pydivsufsort', 'pydivsufsort.divsufsort', 'pydivsufsort.wonderstring']
IMPORT_CHECK = r"(?<![\w.])(?:pydivsufsort)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDIVSUFSORT_HELP = [
    "# pydivsufsort - مكتبة pydivsufsort للغة APL",
]

_PYDIVSUFSORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydivsufsort_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDIVSUFSORT_CONSTS:
        return PYDIVSUFSORT_CONSTS[word]
    if word in PYDIVSUFSORT_FUNCS:
        return PYDIVSUFSORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDIVSUFSORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDIVSUFSORT_TOKEN.sub(_pydivsufsort_replace, text)
