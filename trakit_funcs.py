"""مولّد تلقائياً — مكتبة trakit لـ APL.

مكتبة trakit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية trakit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRAKIT_FUNCS = {
    "تراكيت_إعداد_إعداد": "trakit.config.Config",
    "تراكيت_ابي_تراك_يت_ابي": "trakit.api.TrakItApi",
    "تراكيت_ابي_تراك_يت_ابي_تراكيت": "trakit.api.TrakItApi.trakit",
    "تراكيت_ابي_تراكيت": "trakit.api.trakit",
    "تراكيت_باتيرنس_احذف_كلمة_نوت_عند_بدء_ور_التالي_إلى_لانجواج": "trakit.patterns.RemoveWordNotAtStartOrNextToLanguage",
    "تراكيت_باتيرنس_احذف_كلمة_نوت_عند_بدء_ور_التالي_إلى_لانجواج_وهين": "trakit.patterns.RemoveWordNotAtStartOrNextToLanguage.when",
    "تراكيت_باتيرنس_احذف_كود_ويثاوت_لانجواج": "trakit.patterns.RemoveCodeWithoutLanguage",
    "تراكيت_باتيرنس_احذف_كود_ويثاوت_لانجواج_وهين": "trakit.patterns.RemoveCodeWithoutLanguage.when",
    "تراكيت_باتيرنس_كونفيجور": "trakit.patterns.configure",
    "تراكيت_كلمات_إلى_توافيق": "trakit.words.to_combinations",
    "تراكيت_كلمات_إلى_سينتينك": "trakit.words.to_sentence",
    "تراكيت_كلمات_إلى_طابق": "trakit.words.to_match",
    "تراكيت_كلمات_إلى_كلمات": "trakit.words.to_words",
    "تراكيت_كلمات_بلانك": "trakit.words.blank",
    "تراكيت_كلمات_بلانك_أساس_اسم_اند_يكستينسيون": "trakit.words.blank_base_name_and_extension",
    "تراكيت_كلمات_بلانك_تيتشنيكال_تيرمس": "trakit.words.blank_technical_terms",
    "تراكيت_كلمات_بلانك_ريليس_ناميس": "trakit.words.blank_release_names",
    "تراكيت_كلمات_بلانك_طابق": "trakit.words.blank_match",
    "تراكيت_كونتيكست_كونتيكست": "trakit.context.Context",
    "تراكيت_كونتيكست_كونتيكست_اكسيبت": "trakit.context.Context.accept",
    "تراكيت_كونفيرتيرس_كاونتري_جويس_كاونتري_كونفيرتير": "trakit.converters.country.GuessCountryConverter",
    "تراكيت_كونفيرتيرس_كاونتري_جويس_كاونتري_كونفيرتير_اعكس": "trakit.converters.country.GuessCountryConverter.reverse",
    "تراكيت_كونفيرتيرس_كاونتري_جويس_كاونتري_كونفيرتير_كونفيرت": "trakit.converters.country.GuessCountryConverter.convert",
    "تراكيت_كونفيرتيرس_لانجواج_جويس_لانجواج_كونفيرتير": "trakit.converters.language.GuessLanguageConverter",
    "تراكيت_كونفيرتيرس_لانجواج_جويس_لانجواج_كونفيرتير_اعكس": "trakit.converters.language.GuessLanguageConverter.reverse",
    "تراكيت_كونفيرتيرس_لانجواج_جويس_لانجواج_كونفيرتير_كونفيرت": "trakit.converters.language.GuessLanguageConverter.convert",
    "تراكيت_لانجواج_لانجواج": "trakit.language.language",
    "تراكيت_لانجواج_لانجواج_فيندير": "trakit.language.LanguageFinder",
    "تراكيت_لانجواج_لانجواج_فيندير_اكسيبت_كلمة": "trakit.language.LanguageFinder.accept_word",
    "تراكيت_لانجواج_لانجواج_فيندير_جد": "trakit.language.LanguageFinder.find",
    "تراكيت_لانجواج_لانجواج_فيندير_جد_لانجواج": "trakit.language.LanguageFinder.find_language",
}

TRAKIT_CONSTS = {
}

IMPORT_MODULES = ['trakit', 'trakit.api', 'trakit.config', 'trakit.context', 'trakit.converters.country', 'trakit.converters.language', 'trakit.language', 'trakit.patterns', 'trakit.words']
IMPORT_CHECK = r"(?<![\w.])(?:trakit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRAKIT_HELP = [
    "# trakit - مكتبة trakit للغة APL",
]

_TRAKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _trakit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRAKIT_CONSTS:
        return TRAKIT_CONSTS[word]
    if word in TRAKIT_FUNCS:
        return TRAKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRAKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRAKIT_TOKEN.sub(_trakit_replace, text)
