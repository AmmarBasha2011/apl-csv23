"""مولّد تلقائياً — مكتبة csv23 لـ APL.

مكتبة csv23 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية csv23، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CSV23_FUNCS = {
    "كسف_23_افتح_كسف": "csv23.open_csv",
    "كسف_23_دياليكتس_اسي_ديليميتيد": "csv23.dialects.AsciiDelimited",
    "كسف_23_دياليكتس_ريجيستير": "csv23.dialects.register",
    "كسف_23_ريديرس_ريدير": "csv23.readers.Reader",
    "كسف_23_ريديرس_ريدير_2": "csv23.readers.reader",
    "كسف_23_ريديرس_قاموس_ريدير": "csv23.readers.DictReader",
    "كسف_23_ريديرس_ونيكود_بايتات_ريدير": "csv23.readers.UnicodeBytesReader",
    "كسف_23_ريديرس_ونيكود_ريدير": "csv23.readers.UnicodeReader",
    "كسف_23_شورتكوتس_اقرأ_كسف": "csv23.shortcuts.read_csv",
    "كسف_23_شورتكوتس_اكتب_كسف": "csv23.shortcuts.write_csv",
    "كسف_23_شورتكوتس_يتيرسليسيس": "csv23.shortcuts.iterslices",
    "كسف_23_شورتكوتس_يتيروس": "csv23.shortcuts.iterrows",
    "كسف_23_وبينيرس_افتح_ريدير": "csv23.openers.open_reader",
    "كسف_23_وبينيرس_افتح_وريتير": "csv23.openers.open_writer",
    "كسف_23_وريتيرس_قاموس_وريتير": "csv23.writers.DictWriter",
    "كسف_23_وريتيرس_ورابيد_وريتيرو": "csv23.writers.wrapped_writerow",
    "كسف_23_وريتيرس_وريتير": "csv23.writers.Writer",
    "كسف_23_وريتيرس_وريتير_2": "csv23.writers.writer",
    "كسف_23_وريتيرس_ونيكود_بايتات_وريتير": "csv23.writers.UnicodeBytesWriter",
    "كسف_23_وريتيرس_ونيكود_بايتات_وريتير_وريتيرو": "csv23.writers.UnicodeBytesWriter.writerow",
    "كسف_23_وريتيرس_ونيكود_نص_وريتير": "csv23.writers.UnicodeTextWriter",
    "كسف_23_وريتيرس_ونيكود_وريتير": "csv23.writers.UnicodeWriter",
    "كسف_23_وريتيرس_ونيكود_وريتير_وريتيروس": "csv23.writers.UnicodeWriter.writerows",
    "كسف_23_يتيروس": "csv23.iterrows",
    "كسف_23_يكستراس_ناميد_صف_ريدير": "csv23.extras.NamedTupleReader",
    "كسف_23_يكستراس_ناميد_صف_وريتير": "csv23.extras.NamedTupleWriter",
    "كسف_23_يكستراس_ناميد_صف_وريتير_وريتيرو": "csv23.extras.NamedTupleWriter.writerow",
    "كسف_23_يكستراس_ناميد_صف_وريتير_وريتيروس": "csv23.extras.NamedTupleWriter.writerows",
}

CSV23_CONSTS = {
    "كسف_23_QUOTE_ALL": "csv23.QUOTE_ALL",
    "كسف_23_QUOTE_NONE": "csv23.QUOTE_NONE",
    "كسف_23_QUOTE_مينيمال": "csv23.QUOTE_MINIMAL",
    "كسف_23_QUOTE_نونوميريك": "csv23.QUOTE_NONNUMERIC",
    "كسف_23_دياليكت": "csv23.DIALECT",
    "كسف_23_دياليكتس_PY2": "csv23.dialects.PY2",
    "كسف_23_روتيب": "csv23.ROWTYPE",
    "كسف_23_ريديرس_PY2": "csv23.readers.PY2",
    "كسف_23_ريديرس_دياليكت": "csv23.readers.DIALECT",
    "كسف_23_ريديرس_ينكودينج": "csv23.readers.ENCODING",
    "كسف_23_شورتكوتس_PY2": "csv23.shortcuts.PY2",
    "كسف_23_شورتكوتس_دياليكت": "csv23.shortcuts.DIALECT",
    "كسف_23_شورتكوتس_ينكودينج": "csv23.shortcuts.ENCODING",
    "كسف_23_وبينيرس_PY2": "csv23.openers.PY2",
    "كسف_23_وبينيرس_دياليكت": "csv23.openers.DIALECT",
    "كسف_23_وبينيرس_روتيب": "csv23.openers.ROWTYPE",
    "كسف_23_وبينيرس_ينكودينج": "csv23.openers.ENCODING",
    "كسف_23_وريتيرس_PY2": "csv23.writers.PY2",
    "كسف_23_وريتيرس_دياليكت": "csv23.writers.DIALECT",
    "كسف_23_وريتيرس_ينكودينج": "csv23.writers.ENCODING",
    "كسف_23_يكستراس_PY2": "csv23.extras.PY2",
    "كسف_23_يكستراس_ROW_NAME": "csv23.extras.ROW_NAME",
    "كسف_23_يكستراس_دياليكت": "csv23.extras.DIALECT",
    "كسف_23_ينكودينج": "csv23.ENCODING",
}

IMPORT_MODULES = ['csv23', 'csv23.dialects', 'csv23.extras', 'csv23.openers', 'csv23.readers', 'csv23.shortcuts', 'csv23.writers']
IMPORT_CHECK = r"(?<![\w.])(?:csv23)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CSV23_HELP = [
    "# csv23 - مكتبة csv23 للغة APL",
]

_CSV23_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _csv23_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CSV23_CONSTS:
        return CSV23_CONSTS[word]
    if word in CSV23_FUNCS:
        return CSV23_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CSV23_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CSV23_TOKEN.sub(_csv23_replace, text)
