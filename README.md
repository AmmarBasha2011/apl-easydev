# مكتبة easydev للغة APL

مكتبة easydev للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `easydev`.

## التثبيت

```
عمار مكتبة تحميل easydev
```

أو من داخل مشروعك:

```apl
استورد easydev
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `easydev`، فلازم تكون متسطبة:

```
pip install easydev
```

## الكلمات اللي بتضيفها

**99 عنصراً عربياً** (الدوال: 99، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يسيديف_إعداد_تولس_ديناميك_إعداد_بارسير` | `easydev.config_tools.DynamicConfigParser` | دالة |
| `يسيديف_إعداد_تولس_ديناميك_إعداد_بارسير_أضف_خيار` | `easydev.config_tools.DynamicConfigParser.add_option` | دالة |
| `يسيديف_إعداد_تولس_ديناميك_إعداد_بارسير_اقرأ` | `easydev.config_tools.DynamicConfigParser.read` | دالة |
| `يسيديف_إعداد_تولس_ديناميك_إعداد_بارسير_جلب_خيارات` | `easydev.config_tools.DynamicConfigParser.get_options` | دالة |
| `يسيديف_إعداد_تولس_ديناميك_إعداد_بارسير_ساف` | `easydev.config_tools.DynamicConfigParser.save` | دالة |
| `يسيديف_إعداد_تولس_ديناميك_إعداد_بارسير_سيكتيون_2_قاموس` | `easydev.config_tools.DynamicConfigParser.section2dict` | دالة |
| `يسيديف_إعداد_تولس_كوستوم_إعداد` | `easydev.config_tools.CustomConfig` | دالة |
| `يسيديف_إعداد_تولس_كوستوم_إعداد_احذف` | `easydev.config_tools.CustomConfig.remove` | دالة |
| `يسيديف_إعداد_تولس_كوستوم_إعداد_ينيت` | `easydev.config_tools.CustomConfig.init` | دالة |
| `يسيديف_ابديرس_اب_ديرس` | `easydev.appdirs.AppDirs` | دالة |
| `يسيديف_باثس_جسف` | `easydev.paths.gsf` | دالة |
| `يسيديف_باثس_جلب_باكاج_لوكاتيون` | `easydev.paths.get_package_location` | دالة |
| `يسيديف_باثس_جلب_شار_ملف` | `easydev.paths.get_share_file` | دالة |
| `يسيديف_باثس_جلب_شاريد_ديريكتوري_مسار` | `easydev.paths.get_shared_directory_path` | دالة |
| `يسيديف_باثس_جلب_شاريد_ديريكتوريس` | `easydev.paths.get_shared_directories` | دالة |
| `يسيديف_بروجريسبار_I_بيثون_نوتيبوك_PB` | `easydev.progressbar.IPythonNotebookPB` | دالة |
| `يسيديف_بروجريسبار_I_بيثون_نوتيبوك_PB_انيمات` | `easydev.progressbar.IPythonNotebookPB.animate` | دالة |
| `يسيديف_بروجريسبار_بروجريس` | `easydev.progressbar.Progress` | دالة |
| `يسيديف_بروجريسبار_بروجريس_انيمات` | `easydev.progressbar.Progress.animate` | دالة |
| `يسيديف_بروجريسبار_بروجريس_بار` | `easydev.progressbar.ProgressBar` | دالة |
| `يسيديف_بروجريسبار_بروجريس_بار_2` | `easydev.progressbar.progress_bar` | دالة |
| `يسيديف_بروجريسبار_ريبلاك_عند` | `easydev.progressbar.replace_at` | دالة |
| `يسيديف_بروجريسبار_كونسوليبرينت` | `easydev.progressbar.consoleprint` | دالة |
| `يسيديف_بروجريسبار_نص_بروجريس_بار` | `easydev.progressbar.TextProgressBar` | دالة |
| `يسيديف_بروجريسبار_نص_بروجريس_بار_انيمات` | `easydev.progressbar.TextProgressBar.animate` | دالة |
| `يسيديف_بروجريسبار_نص_بروجريس_بار_بار` | `easydev.progressbar.TextProgressBar.bar` | دالة |
| `يسيديف_بروجريسبار_نص_بروجريس_بار_بروجبار` | `easydev.progressbar.TextProgressBar.progbar` | دالة |
| `يسيديف_بروجريسبار_يبيثونبرينت` | `easydev.progressbar.ipythonprint` | دالة |
| `يسيديف_بروسير_بروس` | `easydev.browser.browse` | دالة |
| `يسيديف_بروسير_مين` | `easydev.browser.main` | دالة |
| `يسيديف_بروفيلير_دو_بروفيل` | `easydev.profiler.do_profile` | دالة |
| `يسيديف_بلاتفورم_جلب_بلاتفورم` | `easydev.platform.get_platform` | دالة |
| `يسيديف_بلاتفورم_هل_لينوكس` | `easydev.platform.is_linux` | دالة |
| `يسيديف_بلاتفورم_هل_ماك` | `easydev.platform.is_mac` | دالة |
| `يسيديف_بلاتفورم_هل_نوافذ` | `easydev.platform.is_windows` | دالة |
| `يسيديف_تسجيل_تولس_تسجيل` | `easydev.logging_tools.Logging` | دالة |
| `يسيديف_تسجيل_تولس_تسجيل_خطأ` | `easydev.logging_tools.Logging.error` | دالة |
| `يسيديف_تسجيل_تولس_تسجيل_ديبوج` | `easydev.logging_tools.Logging.debug` | دالة |
| `يسيديف_تسجيل_تولس_تسجيل_كريتيكال` | `easydev.logging_tools.Logging.critical` | دالة |
| `يسيديف_تسجيل_تولس_تسجيل_معلومات` | `easydev.logging_tools.Logging.info` | دالة |
| `يسيديف_تسجيل_تولس_تسجيل_وارنينج` | `easydev.logging_tools.Logging.warning` | دالة |
| `يسيديف_تشونكس_قسّم_ينتو_تشونكس` | `easydev.chunks.split_into_chunks` | دالة |
| `يسيديف_تولس_اتر_قاموس` | `easydev.tools.AttrDict` | دالة |
| `يسيديف_تولس_اتر_قاموس_إلى_جسون` | `easydev.tools.AttrDict.to_json` | دالة |
| `يسيديف_تولس_اتر_قاموس_حدّث` | `easydev.tools.AttrDict.update` | دالة |
| `يسيديف_تولس_اتر_قاموس_فروم_جسون` | `easydev.tools.AttrDict.from_json` | دالة |
| `يسيديف_تولس_بريسيسيون` | `easydev.tools.precision` | دالة |
| `يسيديف_تولس_تاوتش` | `easydev.tools.touch` | دالة |
| `يسيديف_تولس_تشيك_بارام` | `easydev.tools.checkParam` | دالة |
| `يسيديف_تولس_تشيك_بارام_ين_قائمة` | `easydev.tools.check_param_in_list` | دالة |
| `يسيديف_تولس_تشيك_مدى` | `easydev.tools.check_range` | دالة |
| `يسيديف_تولس_ديف_تولس` | `easydev.tools.DevTools` | دالة |
| `يسيديف_تولس_ديف_تولس_إلى_جسون` | `easydev.tools.DevTools.to_json` | دالة |
| `يسيديف_تولس_ديف_تولس_إلى_قائمة` | `easydev.tools.DevTools.to_list` | دالة |
| `يسيديف_تولس_ديف_تولس_تشيك_بارام_ين_قائمة` | `easydev.tools.DevTools.check_param_in_list` | دالة |
| `يسيديف_تولس_ديف_تولس_تشيك_مدى` | `easydev.tools.DevTools.check_range` | دالة |
| `يسيديف_تولس_ديف_تولس_تشيك_يكسيستس` | `easydev.tools.DevTools.check_exists` | دالة |
| `يسيديف_تولس_ديف_تولس_سوابديكت` | `easydev.tools.DevTools.swapdict` | دالة |
| `يسيديف_تولس_ديف_تولس_شيلكمد` | `easydev.tools.DevTools.shellcmd` | دالة |
| `يسيديف_تولس_ديف_تولس_قائمة_2_نص` | `easydev.tools.DevTools.list2string` | دالة |
| `يسيديف_تولس_ديف_تولس_مكدير` | `easydev.tools.DevTools.mkdir` | دالة |
| `يسيديف_تولس_ديف_تولس_مكديرس` | `easydev.tools.DevTools.mkdirs` | دالة |
| `يسيديف_تولس_سوابديكت` | `easydev.tools.swapdict` | دالة |
| `يسيديف_تولس_شيلكمد` | `easydev.tools.shellcmd` | دالة |
| `يسيديف_تولس_مكديرس` | `easydev.tools.mkdirs` | دالة |
| `يسيديف_تولس_يكسيكوت` | `easydev.tools.execute` | دالة |
| `يسيديف_تيمير_تيمير` | `easydev.timer.Timer` | دالة |
| `يسيديف_جلب_باكاج_فيرسيون` | `easydev.get_package_version` | دالة |
| `يسيديف_خيارات_سمارت_فورماتير` | `easydev.options.SmartFormatter` | دالة |
| `يسيديف_دوك_ونديرلين` | `easydev.doc.underline` | دالة |
| `يسيديف_ديبيندينسيس_جلب_ديبيندينسيس` | `easydev.dependencies.get_dependencies` | دالة |
| `يسيديف_ديكوراتورس_ريكويريس` | `easydev.decorators.requires` | دالة |
| `يسيديف_ديكوراتورس_يفبانداس` | `easydev.decorators.ifpandas` | دالة |
| `يسيديف_ديكوراتورس_يفبيلاب` | `easydev.decorators.ifpylab` | دالة |
| `يسيديف_سفينكس_ثيميس_جلب_سفينكس_ثيميس` | `easydev.sphinx_themes.get_sphinx_themes` | دالة |
| `يسيديف_سفينكس_ثيميس_جلب_مسار_سفينكس_ثيميس` | `easydev.sphinx_themes.get_path_sphinx_themes` | دالة |
| `يسيديف_كوبيبوتون_انسخ_جافاسكريبت_ينتو_ستاتيك_مسار` | `easydev.copybutton.copy_javascript_into_static_path` | دالة |
| `يسيديف_كوبيبوتون_جلب_كوبيبوتون_مسار` | `easydev.copybutton.get_copybutton_path` | دالة |
| `يسيديف_كوبيبوتون_سيتوب` | `easydev.copybutton.setup` | دالة |
| `يسيديف_كوديكس_إلى_قائمة` | `easydev.codecs.to_list` | دالة |
| `يسيديف_كوديكس_توليست` | `easydev.codecs.tolist` | دالة |
| `يسيديف_كوديكس_قائمة_2_نص` | `easydev.codecs.list2string` | دالة |
| `يسيديف_كونسول_تيرم_ويدث_سطر` | `easydev.console.term_width_line` | دالة |
| `يسيديف_كونسول_جلب_تيرمينال_ويدث` | `easydev.console.get_terminal_width` | دالة |
| `يسيديف_كونسول_كولور_تيرمينال` | `easydev.console.color_terminal` | دالة |
| `يسيديف_مد_5_تولس_مد_5` | `easydev.md5tools.md5` | دالة |
| `يسيديف_مولتيكور_مولتي_بروسيسينج` | `easydev.multicore.MultiProcessing` | دالة |
| `يسيديف_مولتيكور_مولتي_بروسيسينج_أضف_جوب` | `easydev.multicore.MultiProcessing.add_job` | دالة |
| `يسيديف_مولتيكور_مولتي_بروسيسينج_ريسيت` | `easydev.multicore.MultiProcessing.reset` | دالة |
| `يسيديف_مولتيكور_مولتي_بروسيسينج_شغّل` | `easydev.multicore.MultiProcessing.run` | دالة |
| `يسيديف_ميسك_جلب_هوم` | `easydev.misc.get_home` | دالة |
| `يسيديف_ميسك_كمد_يكسيستس` | `easydev.misc.cmd_exists` | دالة |
| `يسيديف_ميسك_ين_يبينب` | `easydev.misc.in_ipynb` | دالة |
| `يسيديف_ورل_يسورل_ريتشابل` | `easydev.url.isurl_reachable` | دالة |
| `يسيديف_يسيتيست_اسيرت_قائمة_الموست_يكوال` | `easydev.easytest.assert_list_almost_equal` | دالة |
| `يسيديف_يسيتيست_تريسيتاتر` | `easydev.easytest.trysetattr` | دالة |
| `يسيديف_يسيتيست_تيمب_ملف` | `easydev.easytest.TempFile` | دالة |
| `يسيديف_يسيتيست_تيمب_ملف_احذف` | `easydev.easytest.TempFile.delete` | دالة |
| `يسيديف_يسيتيست_قائمة_ميسماتش_خطأ` | `easydev.easytest.ListMismatchError` | دالة |
