"""مولّد تلقائياً — مكتبة spendline لـ APL.

مكتبة spendline للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spendline، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPENDLINE_FUNCS = {
    "سبيندلين_اوتوباتش_باتش": "spendline.autopatch.patch",
    "سبيندلين_باتش_باتش_بوفير": "spendline.batch.BatchBuffer",
    "سبيندلين_باتش_باتش_بوفير_أضف": "spendline.batch.BatchBuffer.add",
    "سبيندلين_كلينت_جلب_كلينت": "spendline.client.get_client",
    "سبيندلين_كلينت_سبيندلين": "spendline.client.Spendline",
    "سبيندلين_كلينت_سبيندلين_تراك": "spendline.client.Spendline.track",
    "سبيندلين_كوستس_جلب_كوست_طبّق": "spendline.costs.getCostMap",
    "سبيندلين_كوستس_كالكولات_كوست": "spendline.costs.calculate_cost",
    "سبيندلين_كوستس_يكستراكت_وساج": "spendline.costs.extract_usage",
    "سبيندلين_لانجتشين_سبيندلين_رد_نداء_هاندلير": "spendline.langchain.SpendlineCallbackHandler",
    "سبيندلين_لانجتشين_سبيندلين_رد_نداء_هاندلير_عند_لم_بدء": "spendline.langchain.SpendlineCallbackHandler.on_llm_start",
    "سبيندلين_لانجتشين_سبيندلين_رد_نداء_هاندلير_عند_لم_خطأ": "spendline.langchain.SpendlineCallbackHandler.on_llm_error",
    "سبيندلين_لانجتشين_سبيندلين_رد_نداء_هاندلير_عند_لم_نهاية": "spendline.langchain.SpendlineCallbackHandler.on_llm_end",
}

SPENDLINE_CONSTS = {
    "سبيندلين_كلينت_افتراضي_API_URL": "spendline.client.DEFAULT_API_URL",
    "سبيندلين_كوستس_API_URL": "spendline.costs.API_URL",
    "سبيندلين_كوستس_CACHE_TTL": "spendline.costs.CACHE_TTL",
}

IMPORT_MODULES = ['spendline', 'spendline.autopatch', 'spendline.batch', 'spendline.client', 'spendline.costs', 'spendline.langchain', 'spendline.track']
IMPORT_CHECK = r"(?<![\w.])(?:spendline)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPENDLINE_HELP = [
    "# spendline - مكتبة spendline للغة APL",
]

_SPENDLINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spendline_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPENDLINE_CONSTS:
        return SPENDLINE_CONSTS[word]
    if word in SPENDLINE_FUNCS:
        return SPENDLINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPENDLINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPENDLINE_TOKEN.sub(_spendline_replace, text)
