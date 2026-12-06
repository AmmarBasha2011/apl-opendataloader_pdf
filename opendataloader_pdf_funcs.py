"""مولّد تلقائياً — مكتبة opendataloader_pdf لـ APL.

مكتبة opendataloader_pdf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية opendataloader_pdf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENDATALOADER_PDF_FUNCS = {
    "وبينداتالودير_بدف_بايتات_ينبوت_كونفيرت_بايتات": "opendataloader_pdf.bytes_input.convert_bytes",
    "وبينداتالودير_بدف_رونير_شغّل_جار": "opendataloader_pdf.runner.run_jar",
    "وبينداتالودير_بدف_غلاف_شغّل": "opendataloader_pdf.wrapper.run",
    "وبينداتالودير_بدف_غلاف_مين": "opendataloader_pdf.wrapper.main",
    "وبينداتالودير_بدف_كلي_خيارات_جينيراتيد_أضف_خيارات_إلى_بارسير": "opendataloader_pdf.cli_options_generated.add_options_to_parser",
    "وبينداتالودير_بدف_كونفيرت_جينيراتيد_كونفيرت": "opendataloader_pdf.convert_generated.convert",
    "وبينداتالودير_بدف_هيبريد_سيرفير_إنشاء_اب": "opendataloader_pdf.hybrid_server.create_app",
    "وبينداتالودير_بدف_هيبريد_سيرفير_إنشاء_كونفيرتير": "opendataloader_pdf.hybrid_server.create_converter",
    "وبينداتالودير_بدف_هيبريد_سيرفير_بويلد_كونفيرسيون_ريسبونس": "opendataloader_pdf.hybrid_server.build_conversion_response",
    "وبينداتالودير_بدف_هيبريد_سيرفير_سانيتيز_ونيكود": "opendataloader_pdf.hybrid_server.sanitize_unicode",
    "وبينداتالودير_بدف_هيبريد_سيرفير_كونفيجور_تسجيل": "opendataloader_pdf.hybrid_server.configure_logging",
    "وبينداتالودير_بدف_هيبريد_سيرفير_مين": "opendataloader_pdf.hybrid_server.main",
    "وبينداتالودير_بدف_هيبريد_سيرفير_يكستراكت_تيمينجس": "opendataloader_pdf.hybrid_server.extract_timings",
    "وبينداتالودير_بدف_هيبريد_لاونتشير_هيبريد_سيرفير": "opendataloader_pdf.hybrid_launcher.HybridServer",
    "وبينداتالودير_بدف_هيبريد_لاونتشير_هيبريد_سيرفير_إيقاف": "opendataloader_pdf.hybrid_launcher.HybridServer.stop",
    "وبينداتالودير_بدف_هيبريد_لاونتشير_هيبريد_سيرفير_بدء": "opendataloader_pdf.hybrid_launcher.HybridServer.start",
}

OPENDATALOADER_PDF_CONSTS = {
    "وبينداتالودير_بدف_هيبريد_سيرفير_JOB_وبجيكت_LIMIT_KILL_ON_JOB_CLOSE": "opendataloader_pdf.hybrid_server.JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE",
    "وبينداتالودير_بدف_هيبريد_سيرفير_MAX_FILE_SIZE": "opendataloader_pdf.hybrid_server.MAX_FILE_SIZE",
    "وبينداتالودير_بدف_هيبريد_سيرفير_افتراضي_HOST": "opendataloader_pdf.hybrid_server.DEFAULT_HOST",
    "وبينداتالودير_بدف_هيبريد_سيرفير_افتراضي_PORT": "opendataloader_pdf.hybrid_server.DEFAULT_PORT",
    "وبينداتالودير_بدف_هيبريد_سيرفير_وبلود_CHUNK_SIZE": "opendataloader_pdf.hybrid_server.UPLOAD_CHUNK_SIZE",
}

IMPORT_MODULES = ['opendataloader_pdf', 'opendataloader_pdf.bytes_input', 'opendataloader_pdf.cli_options_generated', 'opendataloader_pdf.convert_generated', 'opendataloader_pdf.hybrid_launcher', 'opendataloader_pdf.hybrid_server', 'opendataloader_pdf.runner', 'opendataloader_pdf.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:opendataloader_pdf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENDATALOADER_PDF_HELP = [
    "# opendataloader_pdf - مكتبة opendataloader_pdf للغة APL",
]

_OPENDATALOADER_PDF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opendataloader_pdf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENDATALOADER_PDF_CONSTS:
        return OPENDATALOADER_PDF_CONSTS[word]
    if word in OPENDATALOADER_PDF_FUNCS:
        return OPENDATALOADER_PDF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENDATALOADER_PDF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENDATALOADER_PDF_TOKEN.sub(_opendataloader_pdf_replace, text)
