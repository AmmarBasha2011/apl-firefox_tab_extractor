"""مولّد تلقائياً — مكتبة firefox_tab_extractor لـ APL.

مكتبة firefox_tab_extractor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية firefox_tab_extractor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FIREFOX_TAB_EXTRACTOR_FUNCS = {
    "فيريفوكس_تاب_يكستراكتور_كلي_مين": "firefox_tab_extractor.cli.main",
    "فيريفوكس_تاب_يكستراكتور_موديلس_تاب": "firefox_tab_extractor.models.Tab",
    "فيريفوكس_تاب_يكستراكتور_موديلس_تاب_إلى_قاموس": "firefox_tab_extractor.models.Tab.to_dict",
    "فيريفوكس_تاب_يكستراكتور_موديلس_نافذة": "firefox_tab_extractor.models.Window",
    "فيريفوكس_تاب_يكستراكتور_موديلس_نافذة_إلى_قاموس": "firefox_tab_extractor.models.Window.to_dict",
    "فيريفوكس_تاب_يكستراكتور_يكستراكتور_فيريفوكس_تاب_يكستراكتور": "firefox_tab_extractor.extractor.FirefoxTabExtractor",
    "فيريفوكس_تاب_يكستراكتور_يكستراكتور_فيريفوكس_تاب_يكستراكتور_جلب_إحصاءات": "firefox_tab_extractor.extractor.FirefoxTabExtractor.get_statistics",
    "فيريفوكس_تاب_يكستراكتور_يكستراكتور_فيريفوكس_تاب_يكستراكتور_جلب_نوافذ": "firefox_tab_extractor.extractor.FirefoxTabExtractor.get_windows",
    "فيريفوكس_تاب_يكستراكتور_يكستراكتور_فيريفوكس_تاب_يكستراكتور_ساف_إلى_جسون": "firefox_tab_extractor.extractor.FirefoxTabExtractor.save_to_json",
    "فيريفوكس_تاب_يكستراكتور_يكستراكتور_فيريفوكس_تاب_يكستراكتور_ساف_إلى_كسف": "firefox_tab_extractor.extractor.FirefoxTabExtractor.save_to_csv",
    "فيريفوكس_تاب_يكستراكتور_يكستراكتور_فيريفوكس_تاب_يكستراكتور_يكستراكت_تابس": "firefox_tab_extractor.extractor.FirefoxTabExtractor.extract_tabs",
    "فيريفوكس_تاب_يكستراكتور_يكسيبتيونس_LZ_4_ديكومبريسيون_خطأ": "firefox_tab_extractor.exceptions.LZ4DecompressionError",
    "فيريفوكس_تاب_يكستراكتور_يكسيبتيونس_سيسيون_بيانات_خطأ": "firefox_tab_extractor.exceptions.SessionDataError",
    "فيريفوكس_تاب_يكستراكتور_يكسيبتيونس_فيريفوكس_بروفيل_نوت_فاوند_خطأ": "firefox_tab_extractor.exceptions.FirefoxProfileNotFoundError",
    "فيريفوكس_تاب_يكستراكتور_يكسيبتيونس_فيريفوكس_تاب_يكستراكتور_خطأ": "firefox_tab_extractor.exceptions.FirefoxTabExtractorError",
    "فيريفوكس_تاب_يكستراكتور_يكسيبتيونس_نو_تابس_فاوند_خطأ": "firefox_tab_extractor.exceptions.NoTabsFoundError",
}

FIREFOX_TAB_EXTRACTOR_CONSTS = {
}

IMPORT_MODULES = ['firefox_tab_extractor', 'firefox_tab_extractor.cli', 'firefox_tab_extractor.exceptions', 'firefox_tab_extractor.extractor', 'firefox_tab_extractor.models']
IMPORT_CHECK = r"(?<![\w.])(?:firefox_tab_extractor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FIREFOX_TAB_EXTRACTOR_HELP = [
    "# firefox_tab_extractor - مكتبة firefox_tab_extractor للغة APL",
]

_FIREFOX_TAB_EXTRACTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _firefox_tab_extractor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FIREFOX_TAB_EXTRACTOR_CONSTS:
        return FIREFOX_TAB_EXTRACTOR_CONSTS[word]
    if word in FIREFOX_TAB_EXTRACTOR_FUNCS:
        return FIREFOX_TAB_EXTRACTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FIREFOX_TAB_EXTRACTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FIREFOX_TAB_EXTRACTOR_TOKEN.sub(_firefox_tab_extractor_replace, text)
