Last updated: 2026-12-05

# مكتبة robotframework_databaselibrary للغة APL

مكتبة DatabaseLibrary للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `DatabaseLibrary`.

## التثبيت

```
عمار مكتبة تحميل robotframework_databaselibrary
```

أو من داخل مشروعك:

```apl
استورد DatabaseLibrary
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `DatabaseLibrary`، فلازم تكون متسطبة:

```
pip install robotframework-databaselibrary
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 42، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داتاباس_ليبراري_اسيرتيون_اسيرتيون` | `DatabaseLibrary.assertion.Assertion` | دالة |
| `داتاباس_ليبراري_اسيرتيون_اسيرتيون_تابل_موست_يكسيست` | `DatabaseLibrary.assertion.Assertion.table_must_exist` | دالة |
| `داتاباس_ليبراري_اسيرتيون_اسيرتيون_تشيك_رو_عدد` | `DatabaseLibrary.assertion.Assertion.check_row_count` | دالة |
| `داتاباس_ليبراري_اسيرتيون_اسيرتيون_تشيك_كويري_نتيجة` | `DatabaseLibrary.assertion.Assertion.check_query_result` | دالة |
| `داتاباس_ليبراري_اسيرتيون_اسيرتيون_تشيك_يف_نوت_يكسيستس_ين_داتاباس` | `DatabaseLibrary.assertion.Assertion.check_if_not_exists_in_database` | دالة |
| `داتاباس_ليبراري_اسيرتيون_اسيرتيون_تشيك_يف_يكسيستس_ين_داتاباس` | `DatabaseLibrary.assertion.Assertion.check_if_exists_in_database` | دالة |
| `داتاباس_ليبراري_اسيرتيون_اسيرتيون_رو_عدد_هل_0` | `DatabaseLibrary.assertion.Assertion.row_count_is_0` | دالة |
| `داتاباس_ليبراري_اسيرتيون_اسيرتيون_رو_عدد_هل_جريتير_ثان_كس` | `DatabaseLibrary.assertion.Assertion.row_count_is_greater_than_x` | دالة |
| `داتاباس_ليبراري_اسيرتيون_اسيرتيون_رو_عدد_هل_ليس_ثان_كس` | `DatabaseLibrary.assertion.Assertion.row_count_is_less_than_x` | دالة |
| `داتاباس_ليبراري_اسيرتيون_اسيرتيون_رو_عدد_هل_يكوال_إلى_كس` | `DatabaseLibrary.assertion.Assertion.row_count_is_equal_to_x` | دالة |
| `داتاباس_ليبراري_بارامس_مزخرف_ريناميد_ارجس` | `DatabaseLibrary.params_decorator.renamed_args` | دالة |
| `داتاباس_ليبراري_داتاباس_ليبراري` | `DatabaseLibrary.DatabaseLibrary` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_إعداد_ريدير` | `DatabaseLibrary.connection_manager.ConfigReader` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_إعداد_ريدير_اسحب` | `DatabaseLibrary.connection_manager.ConfigReader.pop` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_إعداد_ريدير_جلب_كل_افيلابل_بارامس` | `DatabaseLibrary.connection_manager.ConfigReader.get_all_available_params` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون` | `DatabaseLibrary.connection_manager.Connection` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ستور` | `DatabaseLibrary.connection_manager.ConnectionStore` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ستور_اسحب_كونيكتيون` | `DatabaseLibrary.connection_manager.ConnectionStore.pop_connection` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ستور_امسح` | `DatabaseLibrary.connection_manager.ConnectionStore.clear` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ستور_جلب_كونيكتيون` | `DatabaseLibrary.connection_manager.ConnectionStore.get_connection` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ستور_ريجيستير_كونيكتيون` | `DatabaseLibrary.connection_manager.ConnectionStore.register_connection` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ستور_سويتش` | `DatabaseLibrary.connection_manager.ConnectionStore.switch` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير` | `DatabaseLibrary.connection_manager.ConnectionManager` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_ديسكونيكت_فروم_داتاباس` | `DatabaseLibrary.connection_manager.ConnectionManager.disconnect_from_database` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_ديسكونيكت_فروم_كل_داتاباسيس` | `DatabaseLibrary.connection_manager.ConnectionManager.disconnect_from_all_databases` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_سويتش_داتاباس` | `DatabaseLibrary.connection_manager.ConnectionManager.switch_database` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_ضبط_اوتو_كوميت` | `DatabaseLibrary.connection_manager.ConnectionManager.set_auto_commit` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_ضبط_وميت_تريلينج_سيميكولون` | `DatabaseLibrary.connection_manager.ConnectionManager.set_omit_trailing_semicolon` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_كونيكت_إلى_داتاباس` | `DatabaseLibrary.connection_manager.ConnectionManager.connect_to_database` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_كونيكت_إلى_داتاباس_وسينج_كوستوم_بارامس` | `DatabaseLibrary.connection_manager.ConnectionManager.connect_to_database_using_custom_params` | دالة |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_كونيكتيون_ماناجير_كونيكت_إلى_داتاباس_وسينج_كوستوم_كونيكتيون_نص` | `DatabaseLibrary.connection_manager.ConnectionManager.connect_to_database_using_custom_connection_string` | دالة |
| `داتاباس_ليبراري_كويري_كويري` | `DatabaseLibrary.query.Query` | دالة |
| `داتاباس_ليبراري_كويري_كويري_احذف_كل_روس_فروم_تابل` | `DatabaseLibrary.query.Query.delete_all_rows_from_table` | دالة |
| `داتاباس_ليبراري_كويري_كويري_استدعاء_ستوريد_بروسيدور` | `DatabaseLibrary.query.Query.call_stored_procedure` | دالة |
| `داتاباس_ليبراري_كويري_كويري_ديسكريبتيون` | `DatabaseLibrary.query.Query.description` | دالة |
| `داتاباس_ليبراري_كويري_كويري_رو_عدد` | `DatabaseLibrary.query.Query.row_count` | دالة |
| `داتاباس_ليبراري_كويري_كويري_ضبط_تسجيل_كويري_ريسولتس` | `DatabaseLibrary.query.Query.set_logging_query_results` | دالة |
| `داتاباس_ليبراري_كويري_كويري_قسّم_سقل_سكريبت` | `DatabaseLibrary.query.Query.split_sql_script` | دالة |
| `داتاباس_ليبراري_كويري_كويري_قسّم_سقل_نص` | `DatabaseLibrary.query.Query.split_sql_string` | دالة |
| `داتاباس_ليبراري_كويري_كويري_كويري` | `DatabaseLibrary.query.Query.query` | دالة |
| `داتاباس_ليبراري_كويري_كويري_يكسيكوت_سقل_سكريبت` | `DatabaseLibrary.query.Query.execute_sql_script` | دالة |
| `داتاباس_ليبراري_كويري_كويري_يكسيكوت_سقل_نص` | `DatabaseLibrary.query.Query.execute_sql_string` | دالة |
| `داتاباس_ليبراري_داتاباس_ليبراري_ROBOT_ليبراري_SCOPE` | `DatabaseLibrary.DatabaseLibrary.ROBOT_LIBRARY_SCOPE` | ثابت |
| `داتاباس_ليبراري_داتاباس_ليبراري_ROBOT_ليبراري_فيرسيون` | `DatabaseLibrary.DatabaseLibrary.ROBOT_LIBRARY_VERSION` | ثابت |
| `داتاباس_ليبراري_فيرسيون` | `DatabaseLibrary.VERSION` | ثابت |
| `داتاباس_ليبراري_فيرسيون_فيرسيون` | `DatabaseLibrary.version.VERSION` | ثابت |
| `داتاباس_ليبراري_كونيكتيون_ماناجير_TYPE_تشيكينج` | `DatabaseLibrary.connection_manager.TYPE_CHECKING` | ثابت |
