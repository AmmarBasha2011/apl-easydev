"""مولّد تلقائياً — مكتبة easydev لـ APL.

مكتبة easydev للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية easydev، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EASYDEV_FUNCS = {
    "يسيديف_إعداد_تولس_ديناميك_إعداد_بارسير": "easydev.config_tools.DynamicConfigParser",
    "يسيديف_إعداد_تولس_ديناميك_إعداد_بارسير_أضف_خيار": "easydev.config_tools.DynamicConfigParser.add_option",
    "يسيديف_إعداد_تولس_ديناميك_إعداد_بارسير_اقرأ": "easydev.config_tools.DynamicConfigParser.read",
    "يسيديف_إعداد_تولس_ديناميك_إعداد_بارسير_جلب_خيارات": "easydev.config_tools.DynamicConfigParser.get_options",
    "يسيديف_إعداد_تولس_ديناميك_إعداد_بارسير_ساف": "easydev.config_tools.DynamicConfigParser.save",
    "يسيديف_إعداد_تولس_ديناميك_إعداد_بارسير_سيكتيون_2_قاموس": "easydev.config_tools.DynamicConfigParser.section2dict",
    "يسيديف_إعداد_تولس_كوستوم_إعداد": "easydev.config_tools.CustomConfig",
    "يسيديف_إعداد_تولس_كوستوم_إعداد_احذف": "easydev.config_tools.CustomConfig.remove",
    "يسيديف_إعداد_تولس_كوستوم_إعداد_ينيت": "easydev.config_tools.CustomConfig.init",
    "يسيديف_ابديرس_اب_ديرس": "easydev.appdirs.AppDirs",
    "يسيديف_باثس_جسف": "easydev.paths.gsf",
    "يسيديف_باثس_جلب_باكاج_لوكاتيون": "easydev.paths.get_package_location",
    "يسيديف_باثس_جلب_شار_ملف": "easydev.paths.get_share_file",
    "يسيديف_باثس_جلب_شاريد_ديريكتوري_مسار": "easydev.paths.get_shared_directory_path",
    "يسيديف_باثس_جلب_شاريد_ديريكتوريس": "easydev.paths.get_shared_directories",
    "يسيديف_بروجريسبار_I_بيثون_نوتيبوك_PB": "easydev.progressbar.IPythonNotebookPB",
    "يسيديف_بروجريسبار_I_بيثون_نوتيبوك_PB_انيمات": "easydev.progressbar.IPythonNotebookPB.animate",
    "يسيديف_بروجريسبار_بروجريس": "easydev.progressbar.Progress",
    "يسيديف_بروجريسبار_بروجريس_انيمات": "easydev.progressbar.Progress.animate",
    "يسيديف_بروجريسبار_بروجريس_بار": "easydev.progressbar.ProgressBar",
    "يسيديف_بروجريسبار_بروجريس_بار_2": "easydev.progressbar.progress_bar",
    "يسيديف_بروجريسبار_ريبلاك_عند": "easydev.progressbar.replace_at",
    "يسيديف_بروجريسبار_كونسوليبرينت": "easydev.progressbar.consoleprint",
    "يسيديف_بروجريسبار_نص_بروجريس_بار": "easydev.progressbar.TextProgressBar",
    "يسيديف_بروجريسبار_نص_بروجريس_بار_انيمات": "easydev.progressbar.TextProgressBar.animate",
    "يسيديف_بروجريسبار_نص_بروجريس_بار_بار": "easydev.progressbar.TextProgressBar.bar",
    "يسيديف_بروجريسبار_نص_بروجريس_بار_بروجبار": "easydev.progressbar.TextProgressBar.progbar",
    "يسيديف_بروجريسبار_يبيثونبرينت": "easydev.progressbar.ipythonprint",
    "يسيديف_بروسير_بروس": "easydev.browser.browse",
    "يسيديف_بروسير_مين": "easydev.browser.main",
    "يسيديف_بروفيلير_دو_بروفيل": "easydev.profiler.do_profile",
    "يسيديف_بلاتفورم_جلب_بلاتفورم": "easydev.platform.get_platform",
    "يسيديف_بلاتفورم_هل_لينوكس": "easydev.platform.is_linux",
    "يسيديف_بلاتفورم_هل_ماك": "easydev.platform.is_mac",
    "يسيديف_بلاتفورم_هل_نوافذ": "easydev.platform.is_windows",
    "يسيديف_تسجيل_تولس_تسجيل": "easydev.logging_tools.Logging",
    "يسيديف_تسجيل_تولس_تسجيل_خطأ": "easydev.logging_tools.Logging.error",
    "يسيديف_تسجيل_تولس_تسجيل_ديبوج": "easydev.logging_tools.Logging.debug",
    "يسيديف_تسجيل_تولس_تسجيل_كريتيكال": "easydev.logging_tools.Logging.critical",
    "يسيديف_تسجيل_تولس_تسجيل_معلومات": "easydev.logging_tools.Logging.info",
    "يسيديف_تسجيل_تولس_تسجيل_وارنينج": "easydev.logging_tools.Logging.warning",
    "يسيديف_تشونكس_قسّم_ينتو_تشونكس": "easydev.chunks.split_into_chunks",
    "يسيديف_تولس_اتر_قاموس": "easydev.tools.AttrDict",
    "يسيديف_تولس_اتر_قاموس_إلى_جسون": "easydev.tools.AttrDict.to_json",
    "يسيديف_تولس_اتر_قاموس_حدّث": "easydev.tools.AttrDict.update",
    "يسيديف_تولس_اتر_قاموس_فروم_جسون": "easydev.tools.AttrDict.from_json",
    "يسيديف_تولس_بريسيسيون": "easydev.tools.precision",
    "يسيديف_تولس_تاوتش": "easydev.tools.touch",
    "يسيديف_تولس_تشيك_بارام": "easydev.tools.checkParam",
    "يسيديف_تولس_تشيك_بارام_ين_قائمة": "easydev.tools.check_param_in_list",
    "يسيديف_تولس_تشيك_مدى": "easydev.tools.check_range",
    "يسيديف_تولس_ديف_تولس": "easydev.tools.DevTools",
    "يسيديف_تولس_ديف_تولس_إلى_جسون": "easydev.tools.DevTools.to_json",
    "يسيديف_تولس_ديف_تولس_إلى_قائمة": "easydev.tools.DevTools.to_list",
    "يسيديف_تولس_ديف_تولس_تشيك_بارام_ين_قائمة": "easydev.tools.DevTools.check_param_in_list",
    "يسيديف_تولس_ديف_تولس_تشيك_مدى": "easydev.tools.DevTools.check_range",
    "يسيديف_تولس_ديف_تولس_تشيك_يكسيستس": "easydev.tools.DevTools.check_exists",
    "يسيديف_تولس_ديف_تولس_سوابديكت": "easydev.tools.DevTools.swapdict",
    "يسيديف_تولس_ديف_تولس_شيلكمد": "easydev.tools.DevTools.shellcmd",
    "يسيديف_تولس_ديف_تولس_قائمة_2_نص": "easydev.tools.DevTools.list2string",
    "يسيديف_تولس_ديف_تولس_مكدير": "easydev.tools.DevTools.mkdir",
    "يسيديف_تولس_ديف_تولس_مكديرس": "easydev.tools.DevTools.mkdirs",
    "يسيديف_تولس_سوابديكت": "easydev.tools.swapdict",
    "يسيديف_تولس_شيلكمد": "easydev.tools.shellcmd",
    "يسيديف_تولس_مكديرس": "easydev.tools.mkdirs",
    "يسيديف_تولس_يكسيكوت": "easydev.tools.execute",
    "يسيديف_تيمير_تيمير": "easydev.timer.Timer",
    "يسيديف_جلب_باكاج_فيرسيون": "easydev.get_package_version",
    "يسيديف_خيارات_سمارت_فورماتير": "easydev.options.SmartFormatter",
    "يسيديف_دوك_ونديرلين": "easydev.doc.underline",
    "يسيديف_ديبيندينسيس_جلب_ديبيندينسيس": "easydev.dependencies.get_dependencies",
    "يسيديف_ديكوراتورس_ريكويريس": "easydev.decorators.requires",
    "يسيديف_ديكوراتورس_يفبانداس": "easydev.decorators.ifpandas",
    "يسيديف_ديكوراتورس_يفبيلاب": "easydev.decorators.ifpylab",
    "يسيديف_سفينكس_ثيميس_جلب_سفينكس_ثيميس": "easydev.sphinx_themes.get_sphinx_themes",
    "يسيديف_سفينكس_ثيميس_جلب_مسار_سفينكس_ثيميس": "easydev.sphinx_themes.get_path_sphinx_themes",
    "يسيديف_كوبيبوتون_انسخ_جافاسكريبت_ينتو_ستاتيك_مسار": "easydev.copybutton.copy_javascript_into_static_path",
    "يسيديف_كوبيبوتون_جلب_كوبيبوتون_مسار": "easydev.copybutton.get_copybutton_path",
    "يسيديف_كوبيبوتون_سيتوب": "easydev.copybutton.setup",
    "يسيديف_كوديكس_إلى_قائمة": "easydev.codecs.to_list",
    "يسيديف_كوديكس_توليست": "easydev.codecs.tolist",
    "يسيديف_كوديكس_قائمة_2_نص": "easydev.codecs.list2string",
    "يسيديف_كونسول_تيرم_ويدث_سطر": "easydev.console.term_width_line",
    "يسيديف_كونسول_جلب_تيرمينال_ويدث": "easydev.console.get_terminal_width",
    "يسيديف_كونسول_كولور_تيرمينال": "easydev.console.color_terminal",
    "يسيديف_مد_5_تولس_مد_5": "easydev.md5tools.md5",
    "يسيديف_مولتيكور_مولتي_بروسيسينج": "easydev.multicore.MultiProcessing",
    "يسيديف_مولتيكور_مولتي_بروسيسينج_أضف_جوب": "easydev.multicore.MultiProcessing.add_job",
    "يسيديف_مولتيكور_مولتي_بروسيسينج_ريسيت": "easydev.multicore.MultiProcessing.reset",
    "يسيديف_مولتيكور_مولتي_بروسيسينج_شغّل": "easydev.multicore.MultiProcessing.run",
    "يسيديف_ميسك_جلب_هوم": "easydev.misc.get_home",
    "يسيديف_ميسك_كمد_يكسيستس": "easydev.misc.cmd_exists",
    "يسيديف_ميسك_ين_يبينب": "easydev.misc.in_ipynb",
    "يسيديف_ورل_يسورل_ريتشابل": "easydev.url.isurl_reachable",
    "يسيديف_يسيتيست_اسيرت_قائمة_الموست_يكوال": "easydev.easytest.assert_list_almost_equal",
    "يسيديف_يسيتيست_تريسيتاتر": "easydev.easytest.trysetattr",
    "يسيديف_يسيتيست_تيمب_ملف": "easydev.easytest.TempFile",
    "يسيديف_يسيتيست_تيمب_ملف_احذف": "easydev.easytest.TempFile.delete",
    "يسيديف_يسيتيست_قائمة_ميسماتش_خطأ": "easydev.easytest.ListMismatchError",
}

EASYDEV_CONSTS = {
}

IMPORT_MODULES = ['easydev', 'easydev.appdirs', 'easydev.browser', 'easydev.chunks', 'easydev.codecs', 'easydev.config_tools', 'easydev.console', 'easydev.copybutton', 'easydev.decorators', 'easydev.dependencies', 'easydev.doc', 'easydev.easytest', 'easydev.logging_tools', 'easydev.md5tools', 'easydev.misc', 'easydev.multicore', 'easydev.options', 'easydev.paths', 'easydev.platform', 'easydev.profiler', 'easydev.progressbar', 'easydev.sphinx_themes', 'easydev.timer', 'easydev.tools', 'easydev.url']
IMPORT_CHECK = r"(?<![\w.])(?:easydev)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EASYDEV_HELP = [
    "# easydev - مكتبة easydev للغة APL",
]

_EASYDEV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _easydev_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EASYDEV_CONSTS:
        return EASYDEV_CONSTS[word]
    if word in EASYDEV_FUNCS:
        return EASYDEV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EASYDEV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EASYDEV_TOKEN.sub(_easydev_replace, text)
