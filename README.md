# مكتبة csv23 للغة APL

مكتبة csv23 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `csv23`.

## التثبيت

```
عمار مكتبة تحميل csv23
```

أو من داخل مشروعك:

```apl
استورد csv23
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `csv23`، فلازم تكون متسطبة:

```
pip install csv23
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 28، الثوابت: 24).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كسف_23_افتح_كسف` | `csv23.open_csv` | دالة |
| `كسف_23_دياليكتس_اسي_ديليميتيد` | `csv23.dialects.AsciiDelimited` | دالة |
| `كسف_23_دياليكتس_ريجيستير` | `csv23.dialects.register` | دالة |
| `كسف_23_ريديرس_ريدير` | `csv23.readers.Reader` | دالة |
| `كسف_23_ريديرس_ريدير_2` | `csv23.readers.reader` | دالة |
| `كسف_23_ريديرس_قاموس_ريدير` | `csv23.readers.DictReader` | دالة |
| `كسف_23_ريديرس_ونيكود_بايتات_ريدير` | `csv23.readers.UnicodeBytesReader` | دالة |
| `كسف_23_ريديرس_ونيكود_ريدير` | `csv23.readers.UnicodeReader` | دالة |
| `كسف_23_شورتكوتس_اقرأ_كسف` | `csv23.shortcuts.read_csv` | دالة |
| `كسف_23_شورتكوتس_اكتب_كسف` | `csv23.shortcuts.write_csv` | دالة |
| `كسف_23_شورتكوتس_يتيرسليسيس` | `csv23.shortcuts.iterslices` | دالة |
| `كسف_23_شورتكوتس_يتيروس` | `csv23.shortcuts.iterrows` | دالة |
| `كسف_23_وبينيرس_افتح_ريدير` | `csv23.openers.open_reader` | دالة |
| `كسف_23_وبينيرس_افتح_وريتير` | `csv23.openers.open_writer` | دالة |
| `كسف_23_وريتيرس_قاموس_وريتير` | `csv23.writers.DictWriter` | دالة |
| `كسف_23_وريتيرس_ورابيد_وريتيرو` | `csv23.writers.wrapped_writerow` | دالة |
| `كسف_23_وريتيرس_وريتير` | `csv23.writers.Writer` | دالة |
| `كسف_23_وريتيرس_وريتير_2` | `csv23.writers.writer` | دالة |
| `كسف_23_وريتيرس_ونيكود_بايتات_وريتير` | `csv23.writers.UnicodeBytesWriter` | دالة |
| `كسف_23_وريتيرس_ونيكود_بايتات_وريتير_وريتيرو` | `csv23.writers.UnicodeBytesWriter.writerow` | دالة |
| `كسف_23_وريتيرس_ونيكود_نص_وريتير` | `csv23.writers.UnicodeTextWriter` | دالة |
| `كسف_23_وريتيرس_ونيكود_وريتير` | `csv23.writers.UnicodeWriter` | دالة |
| `كسف_23_وريتيرس_ونيكود_وريتير_وريتيروس` | `csv23.writers.UnicodeWriter.writerows` | دالة |
| `كسف_23_يتيروس` | `csv23.iterrows` | دالة |
| `كسف_23_يكستراس_ناميد_صف_ريدير` | `csv23.extras.NamedTupleReader` | دالة |
| `كسف_23_يكستراس_ناميد_صف_وريتير` | `csv23.extras.NamedTupleWriter` | دالة |
| `كسف_23_يكستراس_ناميد_صف_وريتير_وريتيرو` | `csv23.extras.NamedTupleWriter.writerow` | دالة |
| `كسف_23_يكستراس_ناميد_صف_وريتير_وريتيروس` | `csv23.extras.NamedTupleWriter.writerows` | دالة |
| `كسف_23_QUOTE_ALL` | `csv23.QUOTE_ALL` | ثابت |
| `كسف_23_QUOTE_NONE` | `csv23.QUOTE_NONE` | ثابت |
| `كسف_23_QUOTE_مينيمال` | `csv23.QUOTE_MINIMAL` | ثابت |
| `كسف_23_QUOTE_نونوميريك` | `csv23.QUOTE_NONNUMERIC` | ثابت |
| `كسف_23_دياليكت` | `csv23.DIALECT` | ثابت |
| `كسف_23_دياليكتس_PY2` | `csv23.dialects.PY2` | ثابت |
| `كسف_23_روتيب` | `csv23.ROWTYPE` | ثابت |
| `كسف_23_ريديرس_PY2` | `csv23.readers.PY2` | ثابت |
| `كسف_23_ريديرس_دياليكت` | `csv23.readers.DIALECT` | ثابت |
| `كسف_23_ريديرس_ينكودينج` | `csv23.readers.ENCODING` | ثابت |
| `كسف_23_شورتكوتس_PY2` | `csv23.shortcuts.PY2` | ثابت |
| `كسف_23_شورتكوتس_دياليكت` | `csv23.shortcuts.DIALECT` | ثابت |
| `كسف_23_شورتكوتس_ينكودينج` | `csv23.shortcuts.ENCODING` | ثابت |
| `كسف_23_وبينيرس_PY2` | `csv23.openers.PY2` | ثابت |
| `كسف_23_وبينيرس_دياليكت` | `csv23.openers.DIALECT` | ثابت |
| `كسف_23_وبينيرس_روتيب` | `csv23.openers.ROWTYPE` | ثابت |
| `كسف_23_وبينيرس_ينكودينج` | `csv23.openers.ENCODING` | ثابت |
| `كسف_23_وريتيرس_PY2` | `csv23.writers.PY2` | ثابت |
| `كسف_23_وريتيرس_دياليكت` | `csv23.writers.DIALECT` | ثابت |
| `كسف_23_وريتيرس_ينكودينج` | `csv23.writers.ENCODING` | ثابت |
| `كسف_23_يكستراس_PY2` | `csv23.extras.PY2` | ثابت |
| `كسف_23_يكستراس_ROW_NAME` | `csv23.extras.ROW_NAME` | ثابت |
| `كسف_23_يكستراس_دياليكت` | `csv23.extras.DIALECT` | ثابت |
| `كسف_23_ينكودينج` | `csv23.ENCODING` | ثابت |
