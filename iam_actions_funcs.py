"""مولّد تلقائياً — مكتبة iam_actions لـ APL.

مكتبة iam_actions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iam_actions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IAM_ACTIONS_FUNCS = {
    "يام_اكتيونس_بيانات_بيانات": "iam_actions.data.data",
    "يام_اكتيونس_جينيرات_اكتيون_طبّق_اكتيون_طبّق": "iam_actions.generate.action_map.ActionMap",
    "يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل": "iam_actions.generate.action_map.AccessLevel",
    "يام_اكتيونس_جينيرات_اكتيون_طبّق_بروسيس_اكتيونس_تابل": "iam_actions.generate.action_map.process_actions_table",
    "يام_اكتيونس_جينيرات_اكتيون_طبّق_جينيرات_اكتيون_طبّق": "iam_actions.generate.action_map.generate_action_map",
    "يام_اكتيونس_جينيرات_اوس_دوكس_اوس_دوكومينتاتيون_باج": "iam_actions.generate.aws_docs.AwsDocumentationPage",
    "يام_اكتيونس_جينيرات_اوس_دوكس_اوس_دوكومينتاتيون_باج_اكتيون_طبّق_تابل": "iam_actions.generate.aws_docs.AwsDocumentationPage.action_map_table",
    "يام_اكتيونس_جينيرات_اوس_دوكس_اوس_دوكومينتاتيون_باج_جد_تابل_فور_هيديرس": "iam_actions.generate.aws_docs.AwsDocumentationPage.find_table_for_headers",
    "يام_اكتيونس_جينيرات_اوس_دوكس_اوس_دوكومينتاتيون_باج_ريدابل_ورل": "iam_actions.generate.aws_docs.AwsDocumentationPage.readable_url",
    "يام_اكتيونس_جينيرات_اوس_دوكس_اوس_دوكومينتاتيون_باج_ريساورك_نوع_تابل": "iam_actions.generate.aws_docs.AwsDocumentationPage.resource_type_table",
    "يام_اكتيونس_جينيرات_اوس_دوكس_اوس_دوكومينتاتيون_باج_فلات_اكتيون_طبّق_تابل": "iam_actions.generate.aws_docs.AwsDocumentationPage.flat_action_map_table",
    "يام_اكتيونس_جينيرات_اوس_دوكس_اوس_دوكومينتاتيون_باج_فيتش": "iam_actions.generate.aws_docs.AwsDocumentationPage.fetch",
    "يام_اكتيونس_جينيرات_اوس_دوكس_فيتش_دوكس_فور_سيرفيسيس": "iam_actions.generate.aws_docs.fetch_docs_for_services",
    "يام_اكتيونس_جينيرات_اوس_دوكس_فيتش_دوكس_فور_سيرفيك": "iam_actions.generate.aws_docs.fetch_docs_for_service",
    "يام_اكتيونس_جينيرات_اوس_دوكس_ميسينج_سيرفيسيس": "iam_actions.generate.aws_docs.missing_services",
    "يام_اكتيونس_جينيرات_جينيرات_JSON_ينكودير_داتاكلاس": "iam_actions.generate.generate.JSONEncoderDataclass",
    "يام_اكتيونس_جينيرات_جينيرات_JSON_ينكودير_داتاكلاس_افتراضي": "iam_actions.generate.generate.JSONEncoderDataclass.default",
    "يام_اكتيونس_جينيرات_جينيرات_إنشاء_ارجومينت_بارسير": "iam_actions.generate.generate.create_argument_parser",
    "يام_اكتيونس_جينيرات_جينيرات_افتراضي_ديريكتوري": "iam_actions.generate.generate.default_directory",
    "يام_اكتيونس_جينيرات_جينيرات_شغّل": "iam_actions.generate.generate.run",
    "يام_اكتيونس_جينيرات_ريساورك_نوع_بروسيس_ريساورك_نوع_تابل": "iam_actions.generate.resource_type.process_resource_type_table",
    "يام_اكتيونس_جينيرات_ريساورك_نوع_جينيرات_ريساورك_نوع": "iam_actions.generate.resource_type.generate_resource_type",
    "يام_اكتيونس_جينيرات_ريساورك_نوع_ريساورك_نوع_ارن_إلى_جلوبس": "iam_actions.generate.resource_type.resource_type_arn_to_globs",
    "يام_اكتيونس_جينيرات_ريساورك_نوع_ريساوك_نوع_ديتيل": "iam_actions.generate.resource_type.ResouceTypeDetail",
    "يام_اكتيونس_جينيرات_سيرفيسيس_إنشاء_سيرفيسيس": "iam_actions.generate.services.create_services",
    "يام_اكتيونس_جينيرات_سيرفيسيس_دونلود_بوليسي_ديفينيتيونس": "iam_actions.generate.services.download_policy_definitions",
    "يام_اكتيونس_جينيرات_سيرفيسيس_سيرفيك": "iam_actions.generate.services.Service",
    "يام_اكتيونس_جينيرات_سيرفيسيس_سيرفيك_ميرج_قائمة": "iam_actions.generate.services.Service.merge_list",
}

IAM_ACTIONS_CONSTS = {
    "يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_GET": "iam_actions.generate.action_map.AccessLevel.GET",
    "يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_LIST": "iam_actions.generate.action_map.AccessLevel.LIST",
    "يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_NONE": "iam_actions.generate.action_map.AccessLevel.NONE",
    "يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_PUT": "iam_actions.generate.action_map.AccessLevel.PUT",
    "يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_READ": "iam_actions.generate.action_map.AccessLevel.READ",
    "يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_WRITE": "iam_actions.generate.action_map.AccessLevel.WRITE",
    "يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_احذف": "iam_actions.generate.action_map.AccessLevel.DELETE",
    "يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_بيرميسيونس_ماناج": "iam_actions.generate.action_map.AccessLevel.PERMISSIONS_MANAGE",
    "يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_تاجينج": "iam_actions.generate.action_map.AccessLevel.TAGGING",
    "يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_ريبليكات": "iam_actions.generate.action_map.AccessLevel.REPLICATE",
    "يام_اكتيونس_جينيرات_اكتيون_طبّق_اكسيس_ليفيل_وندوكومينتيد": "iam_actions.generate.action_map.AccessLevel.UNDOCUMENTED",
    "يام_اكتيونس_جينيرات_اوس_دوكس_BASE_URL": "iam_actions.generate.aws_docs.BASE_URL",
    "يام_اكتيونس_جينيرات_اوس_دوكس_TABLE_URL_تيمبلات": "iam_actions.generate.aws_docs.TABLE_URL_TEMPLATE",
    "يام_اكتيونس_جينيرات_اوس_دوكس_TOC_URL": "iam_actions.generate.aws_docs.TOC_URL",
    "يام_اكتيونس_جينيرات_سيرفيسيس_بوليسيس_URL": "iam_actions.generate.services.POLICIES_URL",
}

IMPORT_MODULES = ['iam_actions', 'iam_actions.data', 'iam_actions.generate.action_map', 'iam_actions.generate.aws_docs', 'iam_actions.generate.generate', 'iam_actions.generate.resource_type', 'iam_actions.generate.services']
IMPORT_CHECK = r"(?<![\w.])(?:iam_actions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IAM_ACTIONS_HELP = [
    "# iam_actions - مكتبة iam_actions للغة APL",
]

_IAM_ACTIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iam_actions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IAM_ACTIONS_CONSTS:
        return IAM_ACTIONS_CONSTS[word]
    if word in IAM_ACTIONS_FUNCS:
        return IAM_ACTIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IAM_ACTIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IAM_ACTIONS_TOKEN.sub(_iam_actions_replace, text)
