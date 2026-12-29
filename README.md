Last updated: 2026-12-04

# مكتبة python_fsutil للغة APL

مكتبة fsutil للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fsutil`.

## التثبيت

```
عمار مكتبة تحميل python_fsutil
```

أو من داخل مشروعك:

```apl
استورد fsutil
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fsutil`، فلازم تكون متسطبة:

```
pip install python-fsutil
```

## الكلمات اللي بتضيفها

**89 عنصراً عربياً** (الدوال: 89، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فسوتيل_ارتشيفيس_إنشاء_اضمم_ملف` | `fsutil.archives.create_zip_file` | دالة |
| `فسوتيل_ارتشيفيس_إنشاء_تار_ملف` | `fsutil.archives.create_tar_file` | دالة |
| `فسوتيل_ارتشيفيس_يكستراكت_اضمم_ملف` | `fsutil.archives.extract_zip_file` | دالة |
| `فسوتيل_ارتشيفيس_يكستراكت_تار_ملف` | `fsutil.archives.extract_tar_file` | دالة |
| `فسوتيل_ارجس_جلب_مسار` | `fsutil.args.get_path` | دالة |
| `فسوتيل_باثس_اربط_فيليباث` | `fsutil.paths.join_filepath` | دالة |
| `فسوتيل_باثس_اربط_فيلينام` | `fsutil.paths.join_filename` | دالة |
| `فسوتيل_باثس_اربط_مسار` | `fsutil.paths.join_path` | دالة |
| `فسوتيل_باثس_ترانسفورم_فيليباث` | `fsutil.paths.transform_filepath` | دالة |
| `فسوتيل_باثس_جلب_بارينت_دير` | `fsutil.paths.get_parent_dir` | دالة |
| `فسوتيل_باثس_جلب_فريد_اسم` | `fsutil.paths.get_unique_name` | دالة |
| `فسوتيل_باثس_جلب_فيلينام` | `fsutil.paths.get_filename` | دالة |
| `فسوتيل_باثس_جلب_ملف_باسينام` | `fsutil.paths.get_file_basename` | دالة |
| `فسوتيل_باثس_جلب_ملف_يكستينسيون` | `fsutil.paths.get_file_extension` | دالة |
| `فسوتيل_باثس_قسّم_فيليباث` | `fsutil.paths.split_filepath` | دالة |
| `فسوتيل_باثس_قسّم_فيلينام` | `fsutil.paths.split_filename` | دالة |
| `فسوتيل_باثس_قسّم_مسار` | `fsutil.paths.split_path` | دالة |
| `فسوتيل_بيرمس_جلب_بيرميسيونس` | `fsutil.perms.get_permissions` | دالة |
| `فسوتيل_بيرمس_ضبط_بيرميسيونس` | `fsutil.perms.set_permissions` | دالة |
| `فسوتيل_تشيكس_اسيرت_دير` | `fsutil.checks.assert_dir` | دالة |
| `فسوتيل_تشيكس_اسيرت_ملف` | `fsutil.checks.assert_file` | دالة |
| `فسوتيل_تشيكس_اسيرت_نوت_دير` | `fsutil.checks.assert_not_dir` | دالة |
| `فسوتيل_تشيكس_اسيرت_نوت_ملف` | `fsutil.checks.assert_not_file` | دالة |
| `فسوتيل_تشيكس_اسيرت_نوت_يكسيستس` | `fsutil.checks.assert_not_exists` | دالة |
| `فسوتيل_تشيكس_اسيرت_يكسيستس` | `fsutil.checks.assert_exists` | دالة |
| `فسوتيل_تشيكس_هل_دير` | `fsutil.checks.is_dir` | دالة |
| `فسوتيل_تشيكس_هل_ملف` | `fsutil.checks.is_file` | دالة |
| `فسوتيل_تشيكس_هل_يمبتي` | `fsutil.checks.is_empty` | دالة |
| `فسوتيل_تشيكس_هل_يمبتي_دير` | `fsutil.checks.is_empty_dir` | دالة |
| `فسوتيل_تشيكس_هل_يمبتي_ملف` | `fsutil.checks.is_empty_file` | دالة |
| `فسوتيل_تشيكس_يكسيستس` | `fsutil.checks.exists` | دالة |
| `فسوتيل_ديبس_ريكوير_ريكويستس` | `fsutil.deps.require_requests` | دالة |
| `فسوتيل_ديبس_ريكوير_يامل` | `fsutil.deps.require_yaml` | دالة |
| `فسوتيل_كونفيرتيرس_كونفيرت_حجم_بايتات_إلى_نص` | `fsutil.converters.convert_size_bytes_to_string` | دالة |
| `فسوتيل_كونفيرتيرس_كونفيرت_حجم_نص_إلى_بايتات` | `fsutil.converters.convert_size_string_to_bytes` | دالة |
| `فسوتيل_معلومات_جلب_دير_آخر_موديفيد_تاريخ` | `fsutil.info.get_dir_last_modified_date` | دالة |
| `فسوتيل_معلومات_جلب_دير_آخر_موديفيد_تاريخ_فورماتيد` | `fsutil.info.get_dir_last_modified_date_formatted` | دالة |
| `فسوتيل_معلومات_جلب_دير_حجم` | `fsutil.info.get_dir_size` | دالة |
| `فسوتيل_معلومات_جلب_دير_حجم_فورماتيد` | `fsutil.info.get_dir_size_formatted` | دالة |
| `فسوتيل_معلومات_جلب_دير_كريتيون_تاريخ` | `fsutil.info.get_dir_creation_date` | دالة |
| `فسوتيل_معلومات_جلب_دير_كريتيون_تاريخ_فورماتيد` | `fsutil.info.get_dir_creation_date_formatted` | دالة |
| `فسوتيل_معلومات_جلب_دير_هاش` | `fsutil.info.get_dir_hash` | دالة |
| `فسوتيل_معلومات_جلب_ملف_آخر_موديفيد_تاريخ` | `fsutil.info.get_file_last_modified_date` | دالة |
| `فسوتيل_معلومات_جلب_ملف_آخر_موديفيد_تاريخ_فورماتيد` | `fsutil.info.get_file_last_modified_date_formatted` | دالة |
| `فسوتيل_معلومات_جلب_ملف_حجم` | `fsutil.info.get_file_size` | دالة |
| `فسوتيل_معلومات_جلب_ملف_حجم_فورماتيد` | `fsutil.info.get_file_size_formatted` | دالة |
| `فسوتيل_معلومات_جلب_ملف_كريتيون_تاريخ` | `fsutil.info.get_file_creation_date` | دالة |
| `فسوتيل_معلومات_جلب_ملف_كريتيون_تاريخ_فورماتيد` | `fsutil.info.get_file_creation_date_formatted` | دالة |
| `فسوتيل_معلومات_جلب_ملف_هاش` | `fsutil.info.get_file_hash` | دالة |
| `فسوتيل_وبيراتيونس_إنشاء_دير` | `fsutil.operations.create_dir` | دالة |
| `فسوتيل_وبيراتيونس_إنشاء_ملف` | `fsutil.operations.create_file` | دالة |
| `فسوتيل_وبيراتيونس_احذف_دير` | `fsutil.operations.delete_dir` | دالة |
| `فسوتيل_وبيراتيونس_احذف_دير_2` | `fsutil.operations.remove_dir` | دالة |
| `فسوتيل_وبيراتيونس_احذف_دير_كونتينت` | `fsutil.operations.delete_dir_content` | دالة |
| `فسوتيل_وبيراتيونس_احذف_دير_كونتينت_2` | `fsutil.operations.remove_dir_content` | دالة |
| `فسوتيل_وبيراتيونس_احذف_ديرس` | `fsutil.operations.delete_dirs` | دالة |
| `فسوتيل_وبيراتيونس_احذف_ديرس_2` | `fsutil.operations.remove_dirs` | دالة |
| `فسوتيل_وبيراتيونس_احذف_فيليس` | `fsutil.operations.delete_files` | دالة |
| `فسوتيل_وبيراتيونس_احذف_فيليس_2` | `fsutil.operations.remove_files` | دالة |
| `فسوتيل_وبيراتيونس_احذف_ملف` | `fsutil.operations.delete_file` | دالة |
| `فسوتيل_وبيراتيونس_احذف_ملف_2` | `fsutil.operations.remove_file` | دالة |
| `فسوتيل_وبيراتيونس_انسخ_دير` | `fsutil.operations.copy_dir` | دالة |
| `فسوتيل_وبيراتيونس_انسخ_دير_كونتينت` | `fsutil.operations.copy_dir_content` | دالة |
| `فسوتيل_وبيراتيونس_انسخ_ملف` | `fsutil.operations.copy_file` | دالة |
| `فسوتيل_وبيراتيونس_دونلود_ملف` | `fsutil.operations.download_file` | دالة |
| `فسوتيل_وبيراتيونس_ريبلاك_دير` | `fsutil.operations.replace_dir` | دالة |
| `فسوتيل_وبيراتيونس_ريبلاك_ملف` | `fsutil.operations.replace_file` | دالة |
| `فسوتيل_وبيراتيونس_رينام_دير` | `fsutil.operations.rename_dir` | دالة |
| `فسوتيل_وبيراتيونس_رينام_ملف` | `fsutil.operations.rename_file` | دالة |
| `فسوتيل_وبيراتيونس_رينام_ملف_باسينام` | `fsutil.operations.rename_file_basename` | دالة |
| `فسوتيل_وبيراتيونس_رينام_ملف_يكستينسيون` | `fsutil.operations.rename_file_extension` | دالة |
| `فسوتيل_وبيراتيونس_سيرتش_ديرس` | `fsutil.operations.search_dirs` | دالة |
| `فسوتيل_وبيراتيونس_سيرتش_فيليس` | `fsutil.operations.search_files` | دالة |
| `فسوتيل_وبيراتيونس_قائمة_ديرس` | `fsutil.operations.list_dirs` | دالة |
| `فسوتيل_وبيراتيونس_قائمة_فيليس` | `fsutil.operations.list_files` | دالة |
| `فسوتيل_وبيراتيونس_كلين_دير` | `fsutil.operations.clean_dir` | دالة |
| `فسوتيل_وبيراتيونس_ماك_ديرس` | `fsutil.operations.make_dirs` | دالة |
| `فسوتيل_وبيراتيونس_ماك_ديرس_فور_ملف` | `fsutil.operations.make_dirs_for_file` | دالة |
| `فسوتيل_وبيراتيونس_موف_دير` | `fsutil.operations.move_dir` | دالة |
| `فسوتيل_وبيراتيونس_موف_ملف` | `fsutil.operations.move_file` | دالة |
| `فسوتيل_يو_اقرأ_ملف` | `fsutil.io.read_file` | دالة |
| `فسوتيل_يو_اقرأ_ملف_أسطر` | `fsutil.io.read_file_lines` | دالة |
| `فسوتيل_يو_اقرأ_ملف_أسطر_عدد` | `fsutil.io.read_file_lines_count` | دالة |
| `فسوتيل_يو_اقرأ_ملف_جسون` | `fsutil.io.read_file_json` | دالة |
| `فسوتيل_يو_اقرأ_ملف_فروم_ورل` | `fsutil.io.read_file_from_url` | دالة |
| `فسوتيل_يو_اقرأ_ملف_يامل` | `fsutil.io.read_file_yaml` | دالة |
| `فسوتيل_يو_اكتب_ملف` | `fsutil.io.write_file` | دالة |
| `فسوتيل_يو_اكتب_ملف_جسون` | `fsutil.io.write_file_json` | دالة |
| `فسوتيل_يو_اكتب_ملف_يامل` | `fsutil.io.write_file_yaml` | دالة |
