"""مولّد تلقائياً — مكتبة casparser_isin لـ APL.

مكتبة casparser_isin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية casparser_isin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CASPARSER_ISIN_FUNCS = {
    "كاسبارسير_يسين_كلي_برينت_فيرسيون": "casparser_isin.cli.print_version",
    "كاسبارسير_يسين_كلي_بويلد_ريكويست": "casparser_isin.cli.build_request",
    "كاسبارسير_يسين_كلي_تشيك_يسين_دب": "casparser_isin.cli.check_isin_db",
    "كاسبارسير_يسين_كلي_جلب_ميتاداتا": "casparser_isin.cli.get_metadata",
    "كاسبارسير_يسين_كلي_جلب_يسين_دب_ديتيلس": "casparser_isin.cli.get_isin_db_details",
    "كاسبارسير_يسين_كلي_حدّث_يسين_دب": "casparser_isin.cli.update_isin_db",
    "كاسبارسير_يسين_كلي_مين": "casparser_isin.cli.main",
    "كاسبارسير_يسين_مف_يسين_ستشيم_بيانات": "casparser_isin.mf_isin.SchemeData",
    "كاسبارسير_يسين_مف_يسين_مفيسين_دب": "casparser_isin.mf_isin.MFISINDb",
    "كاسبارسير_يسين_مف_يسين_مفيسين_دب_ديريكت_يسين_لوكوب": "casparser_isin.mf_isin.MFISINDb.direct_isin_lookup",
    "كاسبارسير_يسين_مف_يسين_مفيسين_دب_ستشيم_لوكوب": "casparser_isin.mf_isin.MFISINDb.scheme_lookup",
    "كاسبارسير_يسين_مف_يسين_مفيسين_دب_ناف_لوكوب": "casparser_isin.mf_isin.MFISINDb.nav_lookup",
    "كاسبارسير_يسين_مف_يسين_مفيسين_دب_يسين_لوكوب": "casparser_isin.mf_isin.MFISINDb.isin_lookup",
    "كاسبارسير_يسين_وتيلس_DB": "casparser_isin.utils.DB",
    "كاسبارسير_يسين_وتيلس_DB_أغلق": "casparser_isin.utils.DB.close",
    "كاسبارسير_يسين_وتيلس_DB_شغّل_كويري": "casparser_isin.utils.DB.run_query",
    "كاسبارسير_يسين_وتيلس_DB_ينيتياليز": "casparser_isin.utils.DB.initialize",
    "كاسبارسير_يسين_وتيلس_جلب_يسين_دب_مسار": "casparser_isin.utils.get_isin_db_path",
    "كاسبارسير_يسين_وتيلس_قاموس_فاكتوري": "casparser_isin.utils.dict_factory",
    "كاسبارسير_يسين_يسين_ISIN_بيانات": "casparser_isin.isin.ISINData",
    "كاسبارسير_يسين_يسين_ISIN_دب": "casparser_isin.isin.ISINDb",
    "كاسبارسير_يسين_يسين_ISIN_دب_باتش_يسين_لوكوب": "casparser_isin.isin.ISINDb.batch_isin_lookup",
    "كاسبارسير_يسين_يسين_ISIN_دب_يسين_لوكوب": "casparser_isin.isin.ISINDb.isin_lookup",
}

CASPARSER_ISIN_CONSTS = {
    "كاسبارسير_يسين_كلي_DB_GZ_URL": "casparser_isin.cli.DB_GZ_URL",
    "كاسبارسير_يسين_كلي_DB_URL": "casparser_isin.cli.DB_URL",
    "كاسبارسير_يسين_كلي_META_URL": "casparser_isin.cli.META_URL",
}

IMPORT_MODULES = ['casparser_isin', 'casparser_isin.cli', 'casparser_isin.isin', 'casparser_isin.mf_isin', 'casparser_isin.utils']
IMPORT_CHECK = r"(?<![\w.])(?:casparser_isin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CASPARSER_ISIN_HELP = [
    "# casparser_isin - مكتبة casparser_isin للغة APL",
]

_CASPARSER_ISIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _casparser_isin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CASPARSER_ISIN_CONSTS:
        return CASPARSER_ISIN_CONSTS[word]
    if word in CASPARSER_ISIN_FUNCS:
        return CASPARSER_ISIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CASPARSER_ISIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CASPARSER_ISIN_TOKEN.sub(_casparser_isin_replace, text)
