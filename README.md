Last updated: 2026-12-07

# مكتبة iam_actions للغة APL

مكتبة iam_actions للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `iam_actions`.

## التثبيت

```
عمار مكتبة تحميل iam_actions
```

أو من داخل مشروعك:

```apl
استورد iam_actions
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `iam_actions`، فلازم تكون متسطبة:

```
pip install iam-actions
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 28، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يام_اكتيونس_بيانات_بيانات` | `iam_actions.data.data` | دالة |
| `يام_اكتيونس_جينيرات_اكتيون_طبّق_اكتيون_طبّق` | `iam_actions.generate.action_map.ActionMap` | دالة |
| `يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل` | `iam_actions.generate.action_map.AccessLevel` | دالة |
| `يام_اكتيونس_جينيرات_اكتيون_طبّق_بروسيس_اكتيونس_تابل` | `iam_actions.generate.action_map.process_actions_table` | دالة |
| `يام_اكتيونس_جينيرات_اكتيون_طبّق_جينيرات_اكتيون_طبّق` | `iam_actions.generate.action_map.generate_action_map` | دالة |
| `يام_اكتيونس_جينيرات_اوس_دوكس_اوس_دوكومينتاتيون_باج` | `iam_actions.generate.aws_docs.AwsDocumentationPage` | دالة |
| `يام_اكتيونس_جينيرات_اوس_دوكس_اوس_دوكومينتاتيون_باج_اكتيون_طبّق_تابل` | `iam_actions.generate.aws_docs.AwsDocumentationPage.action_map_table` | دالة |
| `يام_اكتيونس_جينيرات_اوس_دوكس_اوس_دوكومينتاتيون_باج_جد_تابل_فور_هيديرس` | `iam_actions.generate.aws_docs.AwsDocumentationPage.find_table_for_headers` | دالة |
| `يام_اكتيونس_جينيرات_اوس_دوكس_اوس_دوكومينتاتيون_باج_ريدابل_ورل` | `iam_actions.generate.aws_docs.AwsDocumentationPage.readable_url` | دالة |
| `يام_اكتيونس_جينيرات_اوس_دوكس_اوس_دوكومينتاتيون_باج_ريساورك_نوع_تابل` | `iam_actions.generate.aws_docs.AwsDocumentationPage.resource_type_table` | دالة |
| `يام_اكتيونس_جينيرات_اوس_دوكس_اوس_دوكومينتاتيون_باج_فلات_اكتيون_طبّق_تابل` | `iam_actions.generate.aws_docs.AwsDocumentationPage.flat_action_map_table` | دالة |
| `يام_اكتيونس_جينيرات_اوس_دوكس_اوس_دوكومينتاتيون_باج_فيتش` | `iam_actions.generate.aws_docs.AwsDocumentationPage.fetch` | دالة |
| `يام_اكتيونس_جينيرات_اوس_دوكس_فيتش_دوكس_فور_سيرفيسيس` | `iam_actions.generate.aws_docs.fetch_docs_for_services` | دالة |
| `يام_اكتيونس_جينيرات_اوس_دوكس_فيتش_دوكس_فور_سيرفيك` | `iam_actions.generate.aws_docs.fetch_docs_for_service` | دالة |
| `يام_اكتيونس_جينيرات_اوس_دوكس_ميسينج_سيرفيسيس` | `iam_actions.generate.aws_docs.missing_services` | دالة |
| `يام_اكتيونس_جينيرات_جينيرات_JSON_ينكودير_داتاكلاس` | `iam_actions.generate.generate.JSONEncoderDataclass` | دالة |
| `يام_اكتيونس_جينيرات_جينيرات_JSON_ينكودير_داتاكلاس_افتراضي` | `iam_actions.generate.generate.JSONEncoderDataclass.default` | دالة |
| `يام_اكتيونس_جينيرات_جينيرات_إنشاء_ارجومينت_بارسير` | `iam_actions.generate.generate.create_argument_parser` | دالة |
| `يام_اكتيونس_جينيرات_جينيرات_افتراضي_ديريكتوري` | `iam_actions.generate.generate.default_directory` | دالة |
| `يام_اكتيونس_جينيرات_جينيرات_شغّل` | `iam_actions.generate.generate.run` | دالة |
| `يام_اكتيونس_جينيرات_ريساورك_نوع_بروسيس_ريساورك_نوع_تابل` | `iam_actions.generate.resource_type.process_resource_type_table` | دالة |
| `يام_اكتيونس_جينيرات_ريساورك_نوع_جينيرات_ريساورك_نوع` | `iam_actions.generate.resource_type.generate_resource_type` | دالة |
| `يام_اكتيونس_جينيرات_ريساورك_نوع_ريساورك_نوع_ارن_إلى_جلوبس` | `iam_actions.generate.resource_type.resource_type_arn_to_globs` | دالة |
| `يام_اكتيونس_جينيرات_ريساورك_نوع_ريساوك_نوع_ديتيل` | `iam_actions.generate.resource_type.ResouceTypeDetail` | دالة |
| `يام_اكتيونس_جينيرات_سيرفيسيس_إنشاء_سيرفيسيس` | `iam_actions.generate.services.create_services` | دالة |
| `يام_اكتيونس_جينيرات_سيرفيسيس_دونلود_بوليسي_ديفينيتيونس` | `iam_actions.generate.services.download_policy_definitions` | دالة |
| `يام_اكتيونس_جينيرات_سيرفيسيس_سيرفيك` | `iam_actions.generate.services.Service` | دالة |
| `يام_اكتيونس_جينيرات_سيرفيسيس_سيرفيك_ميرج_قائمة` | `iam_actions.generate.services.Service.merge_list` | دالة |
| `يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_GET` | `iam_actions.generate.action_map.AccessLevel.GET` | ثابت |
| `يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_LIST` | `iam_actions.generate.action_map.AccessLevel.LIST` | ثابت |
| `يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_NONE` | `iam_actions.generate.action_map.AccessLevel.NONE` | ثابت |
| `يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_PUT` | `iam_actions.generate.action_map.AccessLevel.PUT` | ثابت |
| `يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_READ` | `iam_actions.generate.action_map.AccessLevel.READ` | ثابت |
| `يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_WRITE` | `iam_actions.generate.action_map.AccessLevel.WRITE` | ثابت |
| `يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_احذف` | `iam_actions.generate.action_map.AccessLevel.DELETE` | ثابت |
| `يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_بيرميسيونس_ماناج` | `iam_actions.generate.action_map.AccessLevel.PERMISSIONS_MANAGE` | ثابت |
| `يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_تاجينج` | `iam_actions.generate.action_map.AccessLevel.TAGGING` | ثابت |
| `يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_ريبليكات` | `iam_actions.generate.action_map.AccessLevel.REPLICATE` | ثابت |
| `يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_وندوكومينتيد` | `iam_actions.generate.action_map.AccessLevel.UNDOCUMENTED` | ثابت |
| `يام_اكتيونس_جينيرات_اوس_دوكس_BASE_URL` | `iam_actions.generate.aws_docs.BASE_URL` | ثابت |
| `يام_اكتيونس_جينيرات_اوس_دوكس_TABLE_URL_تيمبلات` | `iam_actions.generate.aws_docs.TABLE_URL_TEMPLATE` | ثابت |
| `يام_اكتيونس_جينيرات_اوس_دوكس_TOC_URL` | `iam_actions.generate.aws_docs.TOC_URL` | ثابت |
| `يام_اكتيونس_جينيرات_سيرفيسيس_بوليسيس_URL` | `iam_actions.generate.services.POLICIES_URL` | ثابت |
