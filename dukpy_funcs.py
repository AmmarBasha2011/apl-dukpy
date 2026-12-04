"""مولّد تلقائياً — مكتبة dukpy لـ APL.

مكتبة dukpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dukpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DUKPY_FUNCS = {
    "دوكبي_بابيل_جسكس_كومبيل": "dukpy.babel.jsx_compile",
    "دوكبي_تسك_تيبيسكريبت_كومبيل": "dukpy.tsc.typescript_compile",
    "دوكبي_كلي_مين": "dukpy.cli.main",
    "دوكبي_ليسك_ليس_كومبيل": "dukpy.lessc.less_compile",
    "دوكبي_ليسك_ليس_كومبيلير_خطأ": "dukpy.lessc.LessCompilerError",
    "دوكبي_مودول_لودير_JS_مودول_لودير": "dukpy.module_loader.JSModuleLoader",
    "دوكبي_مودول_لودير_JS_مودول_لودير_حمّل": "dukpy.module_loader.JSModuleLoader.load",
    "دوكبي_مودول_لودير_JS_مودول_لودير_ريجيستير_مسار": "dukpy.module_loader.JSModuleLoader.register_path",
    "دوكبي_مودول_لودير_JS_مودول_لودير_ريسولف_ينتري_مسار": "dukpy.module_loader.JSModuleLoader.resolve_entry_path",
    "دوكبي_مودول_لودير_JS_مودول_لودير_فورمات_فور_مسار": "dukpy.module_loader.JSModuleLoader.format_for_path",
    "دوكبي_مودول_لودير_JS_مودول_لودير_لوكوب": "dukpy.module_loader.JSModuleLoader.lookup",
    "دوكبي_نوديليك_FS": "dukpy.nodelike.FS",
    "دوكبي_نوديليك_FS_اقرأ": "dukpy.nodelike.FS.read",
    "دوكبي_نوديليك_FS_يكسيستس": "dukpy.nodelike.FS.exists",
    "دوكبي_نوديليك_نود_ليك_ينتيربريتير": "dukpy.nodelike.NodeLikeInterpreter",
    "دوكبي_ينستال_JS_باكاج_ينستال_خطأ": "dukpy.install.JSPackageInstallError",
    "دوكبي_ينستال_مين": "dukpy.install.main",
    "دوكبي_ينستال_ينستال_جسباكاج": "dukpy.install.install_jspackage",
}

DUKPY_CONSTS = {
    "دوكبي_تسك_TSC_خيارات": "dukpy.tsc.TSC_OPTIONS",
    "دوكبي_تسك_TS_كومبيلير": "dukpy.tsc.TS_COMPILER",
}

IMPORT_MODULES = ['dukpy', 'dukpy.babel', 'dukpy.cli', 'dukpy.evaljs', 'dukpy.install', 'dukpy.lessc', 'dukpy.module_loader', 'dukpy.nodelike', 'dukpy.tsc']
IMPORT_CHECK = r"(?<![\w.])(?:dukpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DUKPY_HELP = [
    "# dukpy - مكتبة dukpy للغة APL",
]

_DUKPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dukpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DUKPY_CONSTS:
        return DUKPY_CONSTS[word]
    if word in DUKPY_FUNCS:
        return DUKPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DUKPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DUKPY_TOKEN.sub(_dukpy_replace, text)
