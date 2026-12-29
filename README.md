Last updated: 2026-12-08

# مكتبة pid للغة APL

مكتبة pid للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pid`.

## التثبيت

```
عمار مكتبة تحميل pid
```

أو من داخل مشروعك:

```apl
استورد pid
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pid`، فلازم تكون متسطبة:

```
pip install pid
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 14، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيد_أساس_بيد_ملف_أساس` | `pid.base.PidFileBase` | دالة |
| `بيد_أساس_بيد_ملف_أساس_أغلق` | `pid.base.PidFileBase.close` | دالة |
| `بيد_أساس_بيد_ملف_أساس_إنشاء` | `pid.base.PidFileBase.create` | دالة |
| `بيد_أساس_بيد_ملف_أساس_تشيك` | `pid.base.PidFileBase.check` | دالة |
| `بيد_أساس_بيد_ملف_أساس_سيتوب` | `pid.base.PidFileBase.setup` | دالة |
| `بيد_أساس_بيد_ملف_الريدي_رونينج_خطأ` | `pid.base.PidFileAlreadyRunningError` | دالة |
| `بيد_أساس_بيد_ملف_الريدي_لوكيد_خطأ` | `pid.base.PidFileAlreadyLockedError` | دالة |
| `بيد_أساس_بيد_ملف_خطأ` | `pid.base.PidFileError` | دالة |
| `بيد_أساس_بيد_ملف_كونفيجوراتيون_خطأ` | `pid.base.PidFileConfigurationError` | دالة |
| `بيد_أساس_بيد_ملف_ونريدابل_خطأ` | `pid.base.PidFileUnreadableError` | دالة |
| `بيد_بوسيكس_بيد_ملف` | `pid.posix.PidFile` | دالة |
| `بيد_مزخرف_بيدفيل` | `pid.decorator.pidfile` | دالة |
| `بيد_وتيلس_ديتيرمين_بيد_ديريكتوري` | `pid.utils.determine_pid_directory` | دالة |
| `بيد_وتيلس_يفيكتيف_اكسيس` | `pid.utils.effective_access` | دالة |
| `بيد_PID_CHECK_EMPTY` | `pid.PID_CHECK_EMPTY` | ثابت |
| `بيد_PID_CHECK_ساميبيد` | `pid.PID_CHECK_SAMEPID` | ثابت |
| `بيد_PID_CHECK_نوترونينج` | `pid.PID_CHECK_NOTRUNNING` | ثابت |
| `بيد_PID_CHECK_نوفيل` | `pid.PID_CHECK_NOFILE` | ثابت |
| `بيد_أساس_PID_CHECK_EMPTY` | `pid.base.PID_CHECK_EMPTY` | ثابت |
| `بيد_أساس_PID_CHECK_ساميبيد` | `pid.base.PID_CHECK_SAMEPID` | ثابت |
| `بيد_أساس_PID_CHECK_نوترونينج` | `pid.base.PID_CHECK_NOTRUNNING` | ثابت |
| `بيد_أساس_PID_CHECK_نوفيل` | `pid.base.PID_CHECK_NOFILE` | ثابت |
| `بيد_أساس_افتراضي_CHMOD` | `pid.base.DEFAULT_CHMOD` | ثابت |
| `بيد_أساس_افتراضي_PID_DIR` | `pid.base.DEFAULT_PID_DIR` | ثابت |
| `بيد_افتراضي_PID_DIR` | `pid.DEFAULT_PID_DIR` | ثابت |
