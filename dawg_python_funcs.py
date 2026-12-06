"""مولّد تلقائياً — مكتبة dawg_python لـ APL.

مكتبة dawg_python للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dawg_python، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DAWG_PYTHON_FUNCS = {
    "داوج_بيثون_داوجس_DAWG": "dawg_python.dawgs.DAWG",
    "داوج_بيثون_داوجس_DAWG_بريفيكسيس": "dawg_python.dawgs.DAWG.prefixes",
    "داوج_بيثون_داوجس_DAWG_حمّل": "dawg_python.dawgs.DAWG.load",
    "داوج_بيثون_داوجس_DAWG_سيميلار_مفاتيح": "dawg_python.dawgs.DAWG.similar_keys",
    "داوج_بيثون_داوجس_DAWG_كومبيل_ريبلاسيس": "dawg_python.dawgs.DAWG.compile_replaces",
    "داوج_بيثون_داوجس_بايتات_DAWG": "dawg_python.dawgs.BytesDAWG",
    "داوج_بيثون_داوجس_بايتات_DAWG_ب_جلب_قيمة": "dawg_python.dawgs.BytesDAWG.b_get_value",
    "داوج_بيثون_داوجس_بايتات_DAWG_جلب": "dawg_python.dawgs.BytesDAWG.get",
    "داوج_بيثون_داوجس_بايتات_DAWG_سيميلار_عناصر": "dawg_python.dawgs.BytesDAWG.similar_items",
    "داوج_بيثون_داوجس_بايتات_DAWG_سيميلار_عنصر_قيم": "dawg_python.dawgs.BytesDAWG.similar_item_values",
    "داوج_بيثون_داوجس_بايتات_DAWG_عناصر": "dawg_python.dawgs.BytesDAWG.items",
    "داوج_بيثون_داوجس_بايتات_DAWG_مفاتيح": "dawg_python.dawgs.BytesDAWG.keys",
    "داوج_بيثون_داوجس_بايتات_DAWG_يتيركيس": "dawg_python.dawgs.BytesDAWG.iterkeys",
    "داوج_بيثون_داوجس_بايتات_DAWG_يتيريتيمس": "dawg_python.dawgs.BytesDAWG.iteritems",
    "داوج_بيثون_داوجس_ريكورد_DAWG": "dawg_python.dawgs.RecordDAWG",
    "داوج_بيثون_داوجس_ريكورد_DAWG_عناصر": "dawg_python.dawgs.RecordDAWG.items",
    "داوج_بيثون_داوجس_ريكورد_DAWG_يتيريتيمس": "dawg_python.dawgs.RecordDAWG.iteritems",
    "داوج_بيثون_داوجس_صحيح_DAWG": "dawg_python.dawgs.IntDAWG",
    "داوج_بيثون_داوجس_صحيح_DAWG_ب_جلب_قيمة": "dawg_python.dawgs.IntDAWG.b_get_value",
    "داوج_بيثون_داوجس_صحيح_DAWG_جلب": "dawg_python.dawgs.IntDAWG.get",
    "داوج_بيثون_داوجس_صحيح_كومبليتيون_DAWG": "dawg_python.dawgs.IntCompletionDAWG",
    "داوج_بيثون_داوجس_صحيح_كومبليتيون_DAWG_عناصر": "dawg_python.dawgs.IntCompletionDAWG.items",
    "داوج_بيثون_داوجس_صحيح_كومبليتيون_DAWG_يتيريتيمس": "dawg_python.dawgs.IntCompletionDAWG.iteritems",
    "داوج_بيثون_داوجس_كومبليتيون_DAWG": "dawg_python.dawgs.CompletionDAWG",
    "داوج_بيثون_داوجس_كومبليتيون_DAWG_حمّل": "dawg_python.dawgs.CompletionDAWG.load",
    "داوج_بيثون_داوجس_كومبليتيون_DAWG_مفاتيح": "dawg_python.dawgs.CompletionDAWG.keys",
    "داوج_بيثون_داوجس_كومبليتيون_DAWG_يتيركيس": "dawg_python.dawgs.CompletionDAWG.iterkeys",
    "داوج_بيثون_غلاف_جويد": "dawg_python.wrapper.Guide",
    "داوج_بيثون_غلاف_جويد_اقرأ": "dawg_python.wrapper.Guide.read",
    "داوج_بيثون_غلاف_جويد_تشيلد": "dawg_python.wrapper.Guide.child",
    "داوج_بيثون_غلاف_جويد_حجم": "dawg_python.wrapper.Guide.size",
    "داوج_بيثون_غلاف_جويد_سيبلينج": "dawg_python.wrapper.Guide.sibling",
    "داوج_بيثون_غلاف_ديكتيوناري": "dawg_python.wrapper.Dictionary",
    "داوج_بيثون_غلاف_ديكتيوناري_اقرأ": "dawg_python.wrapper.Dictionary.read",
    "داوج_بيثون_غلاف_ديكتيوناري_جد": "dawg_python.wrapper.Dictionary.find",
    "داوج_بيثون_غلاف_ديكتيوناري_حمّل": "dawg_python.wrapper.Dictionary.load",
    "داوج_بيثون_غلاف_ديكتيوناري_فولو_بايتات": "dawg_python.wrapper.Dictionary.follow_bytes",
    "داوج_بيثون_غلاف_ديكتيوناري_فولو_حرف": "dawg_python.wrapper.Dictionary.follow_char",
    "داوج_بيثون_غلاف_ديكتيوناري_قيمة": "dawg_python.wrapper.Dictionary.value",
    "داوج_بيثون_غلاف_ديكتيوناري_يحتوي": "dawg_python.wrapper.Dictionary.contains",
    "داوج_بيثون_غلاف_ديكتيوناري_يملك_قيمة": "dawg_python.wrapper.Dictionary.has_value",
    "داوج_بيثون_غلاف_كومبليتير": "dawg_python.wrapper.Completer",
    "داوج_بيثون_غلاف_كومبليتير_التالي": "dawg_python.wrapper.Completer.next",
    "داوج_بيثون_غلاف_كومبليتير_بدء": "dawg_python.wrapper.Completer.start",
    "داوج_بيثون_غلاف_كومبليتير_قيمة": "dawg_python.wrapper.Completer.value",
    "داوج_بيثون_كومبات_صحيح_فروم_بيت": "dawg_python.compat.int_from_byte",
    "داوج_بيثون_ونيتس_قيمة": "dawg_python.units.value",
    "داوج_بيثون_ونيتس_لابيل": "dawg_python.units.label",
    "داوج_بيثون_ونيتس_وفسيت": "dawg_python.units.offset",
    "داوج_بيثون_ونيتس_يملك_ليف": "dawg_python.units.has_leaf",
}

DAWG_PYTHON_CONSTS = {
    "داوج_بيثون_داوجس_MAX_VALUE_SIZE": "dawg_python.dawgs.MAX_VALUE_SIZE",
    "داوج_بيثون_داوجس_بيلود_سيباراتور": "dawg_python.dawgs.PAYLOAD_SEPARATOR",
    "داوج_بيثون_داوجس_لوكوب_ERROR": "dawg_python.dawgs.LOOKUP_ERROR",
    "داوج_بيثون_غلاف_جويد_ROOT": "dawg_python.wrapper.Guide.ROOT",
    "داوج_بيثون_غلاف_ديكتيوناري_ROOT": "dawg_python.wrapper.Dictionary.ROOT",
    "داوج_بيثون_كومبات_PY3": "dawg_python.compat.PY3",
    "داوج_بيثون_ونيتس_HAS_LEAF_BIT": "dawg_python.units.HAS_LEAF_BIT",
    "داوج_بيثون_ونيتس_IS_LEAF_BIT": "dawg_python.units.IS_LEAF_BIT",
    "داوج_بيثون_ونيتس_بريسيسيون_MASK": "dawg_python.units.PRECISION_MASK",
    "داوج_بيثون_ونيتس_وفسيت_MAX": "dawg_python.units.OFFSET_MAX",
    "داوج_بيثون_ونيتس_يكستينسيون_BIT": "dawg_python.units.EXTENSION_BIT",
}

IMPORT_MODULES = ['dawg_python', 'dawg_python.compat', 'dawg_python.dawgs', 'dawg_python.units', 'dawg_python.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:dawg_python)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DAWG_PYTHON_HELP = [
    "# dawg_python - مكتبة dawg_python للغة APL",
]

_DAWG_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dawg_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DAWG_PYTHON_CONSTS:
        return DAWG_PYTHON_CONSTS[word]
    if word in DAWG_PYTHON_FUNCS:
        return DAWG_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DAWG_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DAWG_PYTHON_TOKEN.sub(_dawg_python_replace, text)
