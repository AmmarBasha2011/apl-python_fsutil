"""مولّد تلقائياً — مكتبة python_fsutil لـ APL.

مكتبة fsutil للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fsutil، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_FSUTIL_FUNCS = {
    "فسوتيل_ارتشيفيس_إنشاء_اضمم_ملف": "fsutil.archives.create_zip_file",
    "فسوتيل_ارتشيفيس_إنشاء_تار_ملف": "fsutil.archives.create_tar_file",
    "فسوتيل_ارتشيفيس_يكستراكت_اضمم_ملف": "fsutil.archives.extract_zip_file",
    "فسوتيل_ارتشيفيس_يكستراكت_تار_ملف": "fsutil.archives.extract_tar_file",
    "فسوتيل_ارجس_جلب_مسار": "fsutil.args.get_path",
    "فسوتيل_باثس_اربط_فيليباث": "fsutil.paths.join_filepath",
    "فسوتيل_باثس_اربط_فيلينام": "fsutil.paths.join_filename",
    "فسوتيل_باثس_اربط_مسار": "fsutil.paths.join_path",
    "فسوتيل_باثس_ترانسفورم_فيليباث": "fsutil.paths.transform_filepath",
    "فسوتيل_باثس_جلب_بارينت_دير": "fsutil.paths.get_parent_dir",
    "فسوتيل_باثس_جلب_فريد_اسم": "fsutil.paths.get_unique_name",
    "فسوتيل_باثس_جلب_فيلينام": "fsutil.paths.get_filename",
    "فسوتيل_باثس_جلب_ملف_باسينام": "fsutil.paths.get_file_basename",
    "فسوتيل_باثس_جلب_ملف_يكستينسيون": "fsutil.paths.get_file_extension",
    "فسوتيل_باثس_قسّم_فيليباث": "fsutil.paths.split_filepath",
    "فسوتيل_باثس_قسّم_فيلينام": "fsutil.paths.split_filename",
    "فسوتيل_باثس_قسّم_مسار": "fsutil.paths.split_path",
    "فسوتيل_بيرمس_جلب_بيرميسيونس": "fsutil.perms.get_permissions",
    "فسوتيل_بيرمس_ضبط_بيرميسيونس": "fsutil.perms.set_permissions",
    "فسوتيل_تشيكس_اسيرت_دير": "fsutil.checks.assert_dir",
    "فسوتيل_تشيكس_اسيرت_ملف": "fsutil.checks.assert_file",
    "فسوتيل_تشيكس_اسيرت_نوت_دير": "fsutil.checks.assert_not_dir",
    "فسوتيل_تشيكس_اسيرت_نوت_ملف": "fsutil.checks.assert_not_file",
    "فسوتيل_تشيكس_اسيرت_نوت_يكسيستس": "fsutil.checks.assert_not_exists",
    "فسوتيل_تشيكس_اسيرت_يكسيستس": "fsutil.checks.assert_exists",
    "فسوتيل_تشيكس_هل_دير": "fsutil.checks.is_dir",
    "فسوتيل_تشيكس_هل_ملف": "fsutil.checks.is_file",
    "فسوتيل_تشيكس_هل_يمبتي": "fsutil.checks.is_empty",
    "فسوتيل_تشيكس_هل_يمبتي_دير": "fsutil.checks.is_empty_dir",
    "فسوتيل_تشيكس_هل_يمبتي_ملف": "fsutil.checks.is_empty_file",
    "فسوتيل_تشيكس_يكسيستس": "fsutil.checks.exists",
    "فسوتيل_ديبس_ريكوير_ريكويستس": "fsutil.deps.require_requests",
    "فسوتيل_ديبس_ريكوير_يامل": "fsutil.deps.require_yaml",
    "فسوتيل_كونفيرتيرس_كونفيرت_حجم_بايتات_إلى_نص": "fsutil.converters.convert_size_bytes_to_string",
    "فسوتيل_كونفيرتيرس_كونفيرت_حجم_نص_إلى_بايتات": "fsutil.converters.convert_size_string_to_bytes",
    "فسوتيل_معلومات_جلب_دير_آخر_موديفيد_تاريخ": "fsutil.info.get_dir_last_modified_date",
    "فسوتيل_معلومات_جلب_دير_آخر_موديفيد_تاريخ_فورماتيد": "fsutil.info.get_dir_last_modified_date_formatted",
    "فسوتيل_معلومات_جلب_دير_حجم": "fsutil.info.get_dir_size",
    "فسوتيل_معلومات_جلب_دير_حجم_فورماتيد": "fsutil.info.get_dir_size_formatted",
    "فسوتيل_معلومات_جلب_دير_كريتيون_تاريخ": "fsutil.info.get_dir_creation_date",
    "فسوتيل_معلومات_جلب_دير_كريتيون_تاريخ_فورماتيد": "fsutil.info.get_dir_creation_date_formatted",
    "فسوتيل_معلومات_جلب_دير_هاش": "fsutil.info.get_dir_hash",
    "فسوتيل_معلومات_جلب_ملف_آخر_موديفيد_تاريخ": "fsutil.info.get_file_last_modified_date",
    "فسوتيل_معلومات_جلب_ملف_آخر_موديفيد_تاريخ_فورماتيد": "fsutil.info.get_file_last_modified_date_formatted",
    "فسوتيل_معلومات_جلب_ملف_حجم": "fsutil.info.get_file_size",
    "فسوتيل_معلومات_جلب_ملف_حجم_فورماتيد": "fsutil.info.get_file_size_formatted",
    "فسوتيل_معلومات_جلب_ملف_كريتيون_تاريخ": "fsutil.info.get_file_creation_date",
    "فسوتيل_معلومات_جلب_ملف_كريتيون_تاريخ_فورماتيد": "fsutil.info.get_file_creation_date_formatted",
    "فسوتيل_معلومات_جلب_ملف_هاش": "fsutil.info.get_file_hash",
    "فسوتيل_وبيراتيونس_إنشاء_دير": "fsutil.operations.create_dir",
    "فسوتيل_وبيراتيونس_إنشاء_ملف": "fsutil.operations.create_file",
    "فسوتيل_وبيراتيونس_احذف_دير": "fsutil.operations.delete_dir",
    "فسوتيل_وبيراتيونس_احذف_دير_2": "fsutil.operations.remove_dir",
    "فسوتيل_وبيراتيونس_احذف_دير_كونتينت": "fsutil.operations.delete_dir_content",
    "فسوتيل_وبيراتيونس_احذف_دير_كونتينت_2": "fsutil.operations.remove_dir_content",
    "فسوتيل_وبيراتيونس_احذف_ديرس": "fsutil.operations.delete_dirs",
    "فسوتيل_وبيراتيونس_احذف_ديرس_2": "fsutil.operations.remove_dirs",
    "فسوتيل_وبيراتيونس_احذف_فيليس": "fsutil.operations.delete_files",
    "فسوتيل_وبيراتيونس_احذف_فيليس_2": "fsutil.operations.remove_files",
    "فسوتيل_وبيراتيونس_احذف_ملف": "fsutil.operations.delete_file",
    "فسوتيل_وبيراتيونس_احذف_ملف_2": "fsutil.operations.remove_file",
    "فسوتيل_وبيراتيونس_انسخ_دير": "fsutil.operations.copy_dir",
    "فسوتيل_وبيراتيونس_انسخ_دير_كونتينت": "fsutil.operations.copy_dir_content",
    "فسوتيل_وبيراتيونس_انسخ_ملف": "fsutil.operations.copy_file",
    "فسوتيل_وبيراتيونس_دونلود_ملف": "fsutil.operations.download_file",
    "فسوتيل_وبيراتيونس_ريبلاك_دير": "fsutil.operations.replace_dir",
    "فسوتيل_وبيراتيونس_ريبلاك_ملف": "fsutil.operations.replace_file",
    "فسوتيل_وبيراتيونس_رينام_دير": "fsutil.operations.rename_dir",
    "فسوتيل_وبيراتيونس_رينام_ملف": "fsutil.operations.rename_file",
    "فسوتيل_وبيراتيونس_رينام_ملف_باسينام": "fsutil.operations.rename_file_basename",
    "فسوتيل_وبيراتيونس_رينام_ملف_يكستينسيون": "fsutil.operations.rename_file_extension",
    "فسوتيل_وبيراتيونس_سيرتش_ديرس": "fsutil.operations.search_dirs",
    "فسوتيل_وبيراتيونس_سيرتش_فيليس": "fsutil.operations.search_files",
    "فسوتيل_وبيراتيونس_قائمة_ديرس": "fsutil.operations.list_dirs",
    "فسوتيل_وبيراتيونس_قائمة_فيليس": "fsutil.operations.list_files",
    "فسوتيل_وبيراتيونس_كلين_دير": "fsutil.operations.clean_dir",
    "فسوتيل_وبيراتيونس_ماك_ديرس": "fsutil.operations.make_dirs",
    "فسوتيل_وبيراتيونس_ماك_ديرس_فور_ملف": "fsutil.operations.make_dirs_for_file",
    "فسوتيل_وبيراتيونس_موف_دير": "fsutil.operations.move_dir",
    "فسوتيل_وبيراتيونس_موف_ملف": "fsutil.operations.move_file",
    "فسوتيل_يو_اقرأ_ملف": "fsutil.io.read_file",
    "فسوتيل_يو_اقرأ_ملف_أسطر": "fsutil.io.read_file_lines",
    "فسوتيل_يو_اقرأ_ملف_أسطر_عدد": "fsutil.io.read_file_lines_count",
    "فسوتيل_يو_اقرأ_ملف_جسون": "fsutil.io.read_file_json",
    "فسوتيل_يو_اقرأ_ملف_فروم_ورل": "fsutil.io.read_file_from_url",
    "فسوتيل_يو_اقرأ_ملف_يامل": "fsutil.io.read_file_yaml",
    "فسوتيل_يو_اكتب_ملف": "fsutil.io.write_file",
    "فسوتيل_يو_اكتب_ملف_جسون": "fsutil.io.write_file_json",
    "فسوتيل_يو_اكتب_ملف_يامل": "fsutil.io.write_file_yaml",
}

PYTHON_FSUTIL_CONSTS = {
}

IMPORT_MODULES = ['fsutil', 'fsutil.archives', 'fsutil.args', 'fsutil.checks', 'fsutil.converters', 'fsutil.deps', 'fsutil.info', 'fsutil.io', 'fsutil.operations', 'fsutil.paths', 'fsutil.perms']
IMPORT_CHECK = r"(?<![\w.])(?:fsutil)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_FSUTIL_HELP = [
    "# python_fsutil - مكتبة fsutil للغة APL",
]

_PYTHON_FSUTIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_fsutil_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_FSUTIL_CONSTS:
        return PYTHON_FSUTIL_CONSTS[word]
    if word in PYTHON_FSUTIL_FUNCS:
        return PYTHON_FSUTIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_FSUTIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_FSUTIL_TOKEN.sub(_python_fsutil_replace, text)
