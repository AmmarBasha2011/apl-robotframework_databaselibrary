"""مولّد تلقائياً — مكتبة robotframework_databaselibrary لـ APL.

مكتبة DatabaseLibrary للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية DatabaseLibrary، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROBOTFRAMEWORK_DATABASELIBRARY_FUNCS = {
    "داتاباس_ليبراري_اسيرتيون_اسيرتيون": "DatabaseLibrary.assertion.Assertion",
    "داتاباس_ليبراري_اسيرتيون_اسيرتيون_تابل_موست_يكسيست": "DatabaseLibrary.assertion.Assertion.table_must_exist",
    "داتاباس_ليبراري_اسيرتيون_اسيرتيون_تشيك_رو_عدد": "DatabaseLibrary.assertion.Assertion.check_row_count",
    "داتاباس_ليبراري_اسيرتيون_اسيرتيون_تشيك_كويري_نتيجة": "DatabaseLibrary.assertion.Assertion.check_query_result",
    "داتاباس_ليبراري_اسيرتيون_اسيرتيون_تشيك_يف_نوت_يكسيستس_ين_داتاباس": "DatabaseLibrary.assertion.Assertion.check_if_not_exists_in_database",
    "داتاباس_ليبراري_اسيرتيون_اسيرتيون_تشيك_يف_يكسيستس_ين_داتاباس": "DatabaseLibrary.assertion.Assertion.check_if_exists_in_database",
    "داتاباس_ليبراري_اسيرتيون_اسيرتيون_رو_عدد_هل_0": "DatabaseLibrary.assertion.Assertion.row_count_is_0",
    "داتاباس_ليبراري_اسيرتيون_اسيرتيون_رو_عدد_هل_جريتير_ثان_كس": "DatabaseLibrary.assertion.Assertion.row_count_is_greater_than_x",
    "داتاباس_ليبراري_اسيرتيون_اسيرتيون_رو_عدد_هل_ليس_ثان_كس": "DatabaseLibrary.assertion.Assertion.row_count_is_less_than_x",
    "داتاباس_ليبراري_اسيرتيون_اسيرتيون_رو_عدد_هل_يكوال_إلى_كس": "DatabaseLibrary.assertion.Assertion.row_count_is_equal_to_x",
    "داتاباس_ليبراري_بارامس_مزخرف_ريناميد_ارجس": "DatabaseLibrary.params_decorator.renamed_args",
    "داتاباس_ليبراري_داتاباس_ليبراري": "DatabaseLibrary.DatabaseLibrary",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_إعداد_ريدير": "DatabaseLibrary.connection_manager.ConfigReader",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_إعداد_ريدير_اسحب": "DatabaseLibrary.connection_manager.ConfigReader.pop",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_إعداد_ريدير_جلب_كل_افيلابل_بارامس": "DatabaseLibrary.connection_manager.ConfigReader.get_all_available_params",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون": "DatabaseLibrary.connection_manager.Connection",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ستور": "DatabaseLibrary.connection_manager.ConnectionStore",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ستور_اسحب_كونيكتيون": "DatabaseLibrary.connection_manager.ConnectionStore.pop_connection",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ستور_امسح": "DatabaseLibrary.connection_manager.ConnectionStore.clear",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ستور_جلب_كونيكتيون": "DatabaseLibrary.connection_manager.ConnectionStore.get_connection",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ستور_ريجيستير_كونيكتيون": "DatabaseLibrary.connection_manager.ConnectionStore.register_connection",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ستور_سويتش": "DatabaseLibrary.connection_manager.ConnectionStore.switch",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير": "DatabaseLibrary.connection_manager.ConnectionManager",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_ديسكونيكت_فروم_داتاباس": "DatabaseLibrary.connection_manager.ConnectionManager.disconnect_from_database",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_ديسكونيكت_فروم_كل_داتاباسيس": "DatabaseLibrary.connection_manager.ConnectionManager.disconnect_from_all_databases",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_سويتش_داتاباس": "DatabaseLibrary.connection_manager.ConnectionManager.switch_database",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_ضبط_اوتو_كوميت": "DatabaseLibrary.connection_manager.ConnectionManager.set_auto_commit",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_ضبط_وميت_تريلينج_سيميكولون": "DatabaseLibrary.connection_manager.ConnectionManager.set_omit_trailing_semicolon",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_كونيكت_إلى_داتاباس": "DatabaseLibrary.connection_manager.ConnectionManager.connect_to_database",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_كونيكت_إلى_داتاباس_وسينج_كوستوم_بارامس": "DatabaseLibrary.connection_manager.ConnectionManager.connect_to_database_using_custom_params",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_كونيكت_إلى_داتاباس_وسينج_كوستوم_كونيكتيون_نص": "DatabaseLibrary.connection_manager.ConnectionManager.connect_to_database_using_custom_connection_string",
    "داتاباس_ليبراري_كويري_كويري": "DatabaseLibrary.query.Query",
    "داتاباس_ليبراري_كويري_كويري_احذف_كل_روس_فروم_تابل": "DatabaseLibrary.query.Query.delete_all_rows_from_table",
    "داتاباس_ليبراري_كويري_كويري_استدعاء_ستوريد_بروسيدور": "DatabaseLibrary.query.Query.call_stored_procedure",
    "داتاباس_ليبراري_كويري_كويري_ديسكريبتيون": "DatabaseLibrary.query.Query.description",
    "داتاباس_ليبراري_كويري_كويري_رو_عدد": "DatabaseLibrary.query.Query.row_count",
    "داتاباس_ليبراري_كويري_كويري_ضبط_تسجيل_كويري_ريسولتس": "DatabaseLibrary.query.Query.set_logging_query_results",
    "داتاباس_ليبراري_كويري_كويري_قسّم_سقل_سكريبت": "DatabaseLibrary.query.Query.split_sql_script",
    "داتاباس_ليبراري_كويري_كويري_قسّم_سقل_نص": "DatabaseLibrary.query.Query.split_sql_string",
    "داتاباس_ليبراري_كويري_كويري_كويري": "DatabaseLibrary.query.Query.query",
    "داتاباس_ليبراري_كويري_كويري_يكسيكوت_سقل_سكريبت": "DatabaseLibrary.query.Query.execute_sql_script",
    "داتاباس_ليبراري_كويري_كويري_يكسيكوت_سقل_نص": "DatabaseLibrary.query.Query.execute_sql_string",
}

ROBOTFRAMEWORK_DATABASELIBRARY_CONSTS = {
    "داتاباس_ليبراري_داتاباس_ليبراري_ROBOT_ليبراري_SCOPE": "DatabaseLibrary.DatabaseLibrary.ROBOT_LIBRARY_SCOPE",
    "داتاباس_ليبراري_داتاباس_ليبراري_ROBOT_ليبراري_فيرسيون": "DatabaseLibrary.DatabaseLibrary.ROBOT_LIBRARY_VERSION",
    "داتاباس_ليبراري_فيرسيون": "DatabaseLibrary.VERSION",
    "داتاباس_ليبراري_فيرسيون_فيرسيون": "DatabaseLibrary.version.VERSION",
    "داتاباس_ليبراري_كونيكتيون_ماناجير_TYPE_تشيكينج": "DatabaseLibrary.connection_manager.TYPE_CHECKING",
}

IMPORT_MODULES = ['DatabaseLibrary', 'DatabaseLibrary.assertion', 'DatabaseLibrary.connection_manager', 'DatabaseLibrary.params_decorator', 'DatabaseLibrary.query', 'DatabaseLibrary.version']
IMPORT_CHECK = r"(?<![\w.])(?:DatabaseLibrary)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROBOTFRAMEWORK_DATABASELIBRARY_HELP = [
    "# robotframework_databaselibrary - مكتبة DatabaseLibrary للغة APL",
]

_ROBOTFRAMEWORK_DATABASELIBRARY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _robotframework_databaselibrary_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROBOTFRAMEWORK_DATABASELIBRARY_CONSTS:
        return ROBOTFRAMEWORK_DATABASELIBRARY_CONSTS[word]
    if word in ROBOTFRAMEWORK_DATABASELIBRARY_FUNCS:
        return ROBOTFRAMEWORK_DATABASELIBRARY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROBOTFRAMEWORK_DATABASELIBRARY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROBOTFRAMEWORK_DATABASELIBRARY_TOKEN.sub(_robotframework_databaselibrary_replace, text)
