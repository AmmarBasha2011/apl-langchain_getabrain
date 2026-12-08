"""مولّد تلقائياً — مكتبة langchain_getabrain لـ APL.

مكتبة langchain_getabrain للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_getabrain، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_GETABRAIN_FUNCS = {
    "لانجتشين_جيتابرين_تولس_بويلد_كونتينت_بيانات": "langchain_getabrain.tools.build_content_data",
    "لانجتشين_جيتابرين_تولس_جلب_A_برين_اسك_تول": "langchain_getabrain.tools.GetABrainAskTool",
    "لانجتشين_جيتابرين_تولس_جلب_A_برين_اسك_تول_موديل_بوست_ينيت": "langchain_getabrain.tools.GetABrainAskTool.model_post_init",
    "لانجتشين_جيتابرين_تولس_جلب_A_برين_اسك_ينبوت": "langchain_getabrain.tools.GetABrainAskInput",
    "لانجتشين_جيتابرين_تولس_جلب_A_برين_جلب_انسويرس_تول": "langchain_getabrain.tools.GetABrainGetAnswersTool",
    "لانجتشين_جيتابرين_تولس_جلب_A_برين_جلب_انسويرس_تول_موديل_بوست_ينيت": "langchain_getabrain.tools.GetABrainGetAnswersTool.model_post_init",
    "لانجتشين_جيتابرين_تولس_جلب_A_برين_جلب_انسويرس_ينبوت": "langchain_getabrain.tools.GetABrainGetAnswersInput",
    "لانجتشين_جيتابرين_تولس_سوماريز_كويري": "langchain_getabrain.tools.summarize_query",
}

LANGCHAIN_GETABRAIN_CONSTS = {
}

IMPORT_MODULES = ['langchain_getabrain', 'langchain_getabrain.tools']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_getabrain)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_GETABRAIN_HELP = [
    "# langchain_getabrain - مكتبة langchain_getabrain للغة APL",
]

_LANGCHAIN_GETABRAIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_getabrain_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_GETABRAIN_CONSTS:
        return LANGCHAIN_GETABRAIN_CONSTS[word]
    if word in LANGCHAIN_GETABRAIN_FUNCS:
        return LANGCHAIN_GETABRAIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_GETABRAIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_GETABRAIN_TOKEN.sub(_langchain_getabrain_replace, text)
