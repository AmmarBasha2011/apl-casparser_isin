# مكتبة casparser_isin للغة APL

مكتبة casparser_isin للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `casparser_isin`.

## التثبيت

```
عمار مكتبة تحميل casparser_isin
```

أو من داخل مشروعك:

```apl
استورد casparser_isin
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `casparser_isin`، فلازم تكون متسطبة:

```
pip install casparser_isin
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 23، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاسبارسير_يسين_كلي_برينت_فيرسيون` | `casparser_isin.cli.print_version` | دالة |
| `كاسبارسير_يسين_كلي_بويلد_ريكويست` | `casparser_isin.cli.build_request` | دالة |
| `كاسبارسير_يسين_كلي_تشيك_يسين_دب` | `casparser_isin.cli.check_isin_db` | دالة |
| `كاسبارسير_يسين_كلي_جلب_ميتاداتا` | `casparser_isin.cli.get_metadata` | دالة |
| `كاسبارسير_يسين_كلي_جلب_يسين_دب_ديتيلس` | `casparser_isin.cli.get_isin_db_details` | دالة |
| `كاسبارسير_يسين_كلي_حدّث_يسين_دب` | `casparser_isin.cli.update_isin_db` | دالة |
| `كاسبارسير_يسين_كلي_مين` | `casparser_isin.cli.main` | دالة |
| `كاسبارسير_يسين_مف_يسين_ستشيم_بيانات` | `casparser_isin.mf_isin.SchemeData` | دالة |
| `كاسبارسير_يسين_مف_يسين_مفيسين_دب` | `casparser_isin.mf_isin.MFISINDb` | دالة |
| `كاسبارسير_يسين_مف_يسين_مفيسين_دب_ديريكت_يسين_لوكوب` | `casparser_isin.mf_isin.MFISINDb.direct_isin_lookup` | دالة |
| `كاسبارسير_يسين_مف_يسين_مفيسين_دب_ستشيم_لوكوب` | `casparser_isin.mf_isin.MFISINDb.scheme_lookup` | دالة |
| `كاسبارسير_يسين_مف_يسين_مفيسين_دب_ناف_لوكوب` | `casparser_isin.mf_isin.MFISINDb.nav_lookup` | دالة |
| `كاسبارسير_يسين_مف_يسين_مفيسين_دب_يسين_لوكوب` | `casparser_isin.mf_isin.MFISINDb.isin_lookup` | دالة |
| `كاسبارسير_يسين_وتيلس_DB` | `casparser_isin.utils.DB` | دالة |
| `كاسبارسير_يسين_وتيلس_DB_أغلق` | `casparser_isin.utils.DB.close` | دالة |
| `كاسبارسير_يسين_وتيلس_DB_شغّل_كويري` | `casparser_isin.utils.DB.run_query` | دالة |
| `كاسبارسير_يسين_وتيلس_DB_ينيتياليز` | `casparser_isin.utils.DB.initialize` | دالة |
| `كاسبارسير_يسين_وتيلس_جلب_يسين_دب_مسار` | `casparser_isin.utils.get_isin_db_path` | دالة |
| `كاسبارسير_يسين_وتيلس_قاموس_فاكتوري` | `casparser_isin.utils.dict_factory` | دالة |
| `كاسبارسير_يسين_يسين_ISIN_بيانات` | `casparser_isin.isin.ISINData` | دالة |
| `كاسبارسير_يسين_يسين_ISIN_دب` | `casparser_isin.isin.ISINDb` | دالة |
| `كاسبارسير_يسين_يسين_ISIN_دب_باتش_يسين_لوكوب` | `casparser_isin.isin.ISINDb.batch_isin_lookup` | دالة |
| `كاسبارسير_يسين_يسين_ISIN_دب_يسين_لوكوب` | `casparser_isin.isin.ISINDb.isin_lookup` | دالة |
| `كاسبارسير_يسين_كلي_DB_GZ_URL` | `casparser_isin.cli.DB_GZ_URL` | ثابت |
| `كاسبارسير_يسين_كلي_DB_URL` | `casparser_isin.cli.DB_URL` | ثابت |
| `كاسبارسير_يسين_كلي_META_URL` | `casparser_isin.cli.META_URL` | ثابت |
