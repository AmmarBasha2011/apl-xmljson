"""مولّد تلقائياً — مكتبة xmljson لـ APL.

مكتبة xmljson للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xmljson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XMLJSON_FUNCS = {
    "كسملجسون_G_بيانات": "xmljson.GData",
    "كسملجسون_XML_بيانات": "xmljson.XMLData",
    "كسملجسون_XML_بيانات_بيانات": "xmljson.XMLData.data",
    "كسملجسون_XML_بيانات_يتري": "xmljson.XMLData.etree",
    "كسملجسون_ابديرا": "xmljson.Abdera",
    "كسملجسون_ابديرا_بيانات": "xmljson.Abdera.data",
    "كسملجسون_بادجير_فيش": "xmljson.BadgerFish",
    "كسملجسون_باركير": "xmljson.Parker",
    "كسملجسون_باركير_بيانات": "xmljson.Parker.data",
    "كسملجسون_كوبرا": "xmljson.Cobra",
    "كسملجسون_كوبرا_بيانات": "xmljson.Cobra.data",
    "كسملجسون_كوبرا_يتري": "xmljson.Cobra.etree",
    "كسملجسون_ياهو": "xmljson.Yahoo",
}

XMLJSON_CONSTS = {
}

IMPORT_MODULES = ['xmljson']
IMPORT_CHECK = r"(?<![\w.])(?:xmljson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XMLJSON_HELP = [
    "# xmljson - مكتبة xmljson للغة APL",
]

_XMLJSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xmljson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XMLJSON_CONSTS:
        return XMLJSON_CONSTS[word]
    if word in XMLJSON_FUNCS:
        return XMLJSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XMLJSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XMLJSON_TOKEN.sub(_xmljson_replace, text)
