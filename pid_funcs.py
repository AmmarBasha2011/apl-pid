"""مولّد تلقائياً — مكتبة pid لـ APL.

مكتبة pid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PID_FUNCS = {
    "بيد_أساس_بيد_ملف_أساس": "pid.base.PidFileBase",
    "بيد_أساس_بيد_ملف_أساس_أغلق": "pid.base.PidFileBase.close",
    "بيد_أساس_بيد_ملف_أساس_إنشاء": "pid.base.PidFileBase.create",
    "بيد_أساس_بيد_ملف_أساس_تشيك": "pid.base.PidFileBase.check",
    "بيد_أساس_بيد_ملف_أساس_سيتوب": "pid.base.PidFileBase.setup",
    "بيد_أساس_بيد_ملف_الريدي_رونينج_خطأ": "pid.base.PidFileAlreadyRunningError",
    "بيد_أساس_بيد_ملف_الريدي_لوكيد_خطأ": "pid.base.PidFileAlreadyLockedError",
    "بيد_أساس_بيد_ملف_خطأ": "pid.base.PidFileError",
    "بيد_أساس_بيد_ملف_كونفيجوراتيون_خطأ": "pid.base.PidFileConfigurationError",
    "بيد_أساس_بيد_ملف_ونريدابل_خطأ": "pid.base.PidFileUnreadableError",
    "بيد_بوسيكس_بيد_ملف": "pid.posix.PidFile",
    "بيد_مزخرف_بيدفيل": "pid.decorator.pidfile",
    "بيد_وتيلس_ديتيرمين_بيد_ديريكتوري": "pid.utils.determine_pid_directory",
    "بيد_وتيلس_يفيكتيف_اكسيس": "pid.utils.effective_access",
}

PID_CONSTS = {
    "بيد_PID_CHECK_EMPTY": "pid.PID_CHECK_EMPTY",
    "بيد_PID_CHECK_ساميبيد": "pid.PID_CHECK_SAMEPID",
    "بيد_PID_CHECK_نوترونينج": "pid.PID_CHECK_NOTRUNNING",
    "بيد_PID_CHECK_نوفيل": "pid.PID_CHECK_NOFILE",
    "بيد_أساس_PID_CHECK_EMPTY": "pid.base.PID_CHECK_EMPTY",
    "بيد_أساس_PID_CHECK_ساميبيد": "pid.base.PID_CHECK_SAMEPID",
    "بيد_أساس_PID_CHECK_نوترونينج": "pid.base.PID_CHECK_NOTRUNNING",
    "بيد_أساس_PID_CHECK_نوفيل": "pid.base.PID_CHECK_NOFILE",
    "بيد_أساس_افتراضي_CHMOD": "pid.base.DEFAULT_CHMOD",
    "بيد_أساس_افتراضي_PID_DIR": "pid.base.DEFAULT_PID_DIR",
    "بيد_افتراضي_PID_DIR": "pid.DEFAULT_PID_DIR",
}

IMPORT_MODULES = ['pid', 'pid.base', 'pid.decorator', 'pid.posix', 'pid.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PID_HELP = [
    "# pid - مكتبة pid للغة APL",
]

_PID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PID_CONSTS:
        return PID_CONSTS[word]
    if word in PID_FUNCS:
        return PID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PID_TOKEN.sub(_pid_replace, text)
