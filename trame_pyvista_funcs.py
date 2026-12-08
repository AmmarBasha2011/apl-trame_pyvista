"""مولّد تلقائياً — مكتبة trame_pyvista لـ APL.

مكتبة trame للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية trame، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRAME_PYVISTA_FUNCS = {
    "ترام_اب_جوبيتير_كس_فولسكرين": "trame.app.jupyter_css.fullscreen",
    "ترام_اب_ديف_احذف_تشانج_ليستينيرس": "trame.app.dev.remove_change_listeners",
    "ترام_اب_ديف_امسح_تشانج_ليستينيرس": "trame.app.dev.clear_change_listeners",
    "ترام_اب_ديف_ريلود": "trame.app.dev.reload",
    "ترام_اب_ديمو_كون": "trame.app.demo.Cone",
    "ترام_اب_ديمو_كون_ريسيت_ريسولوتيون": "trame.app.demo.Cone.reset_resolution",
    "ترام_اب_ديمو_مين": "trame.app.demo.main",
    "ترام_اب_كور_ابلي_كلينت_نوع": "trame.app.core.apply_client_type",
    "ترام_اب_كور_جلب_سيرفير": "trame.app.core.get_server",
    "ترام_اب_كور_جلب_كلينت": "trame.app.core.get_client",
    "ترام_اب_ملف_وبلود_كلينت_ملف": "trame.app.file_upload.ClientFile",
    "ترام_تولس_إعادة_محاولة_حدّث_إعادة_محاولة_ملف": "trame.tools.retry.update_retry_file",
    "ترام_تولس_إعادة_محاولة_مين": "trame.tools.retry.main",
    "ترام_تولس_اب_إنشاء_اب_ملف": "trame.tools.app.create_app_file",
    "ترام_تولس_اب_مين": "trame.tools.app.main",
    "ترام_تولس_بروفيلير_بروفيلير_اناليزير": "trame.tools.profiler.ProfilerAnalyzer",
    "ترام_تولس_بروفيلير_بروفيلير_اناليزير_أسطر": "trame.tools.profiler.ProfilerAnalyzer.lines",
    "ترام_تولس_بروفيلير_بروفيلير_اناليزير_تيكستس": "trame.tools.profiler.ProfilerAnalyzer.texts",
    "ترام_تولس_بروفيلير_بروفيلير_اناليزير_ريكتس": "trame.tools.profiler.ProfilerAnalyzer.rects",
    "ترام_تولس_بروفيلير_بروفيلير_فيوير": "trame.tools.profiler.ProfilerViewer",
    "ترام_تولس_بروفيلير_بروفيلير_فيوير_حدّث_بروفيليس": "trame.tools.profiler.ProfilerViewer.update_profiles",
    "ترام_تولس_بروفيلير_بروفيلير_فيوير_موف": "trame.tools.profiler.ProfilerViewer.move",
    "ترام_تولس_بروفيلير_تيتل": "trame.tools.profiler.Title",
    "ترام_تولس_بروفيلير_ريكت": "trame.tools.profiler.Rect",
    "ترام_تولس_بروفيلير_ريكورد": "trame.tools.profiler.Record",
    "ترام_تولس_بروفيلير_ريكورد_ابلي_وفسيت": "trame.tools.profiler.Record.apply_offset",
    "ترام_تولس_بروفيلير_ريكورد_يكسبيند_وقت": "trame.tools.profiler.Record.expend_time",
    "ترام_تولس_بروفيلير_سطر": "trame.tools.profiler.Line",
    "ترام_تولس_بروفيلير_مين": "trame.tools.profiler.main",
    "ترام_تولس_بروفيلير_نص": "trame.tools.profiler.Text",
    "ترام_تولس_سيرف_مولتي_كلينت_سيرفير": "trame.tools.serve.MultiClientServer",
    "ترام_تولس_سيرف_مولتي_كلينت_سيرفير_إيقاف": "trame.tools.serve.MultiClientServer.stop",
    "ترام_تولس_سيرف_مولتي_كلينت_سيرفير_شغّل": "trame.tools.serve.MultiClientServer.run",
    "ترام_تولس_سيرف_مين": "trame.tools.serve.main",
    "ترام_تولس_فتك_جلب_رينديرينج_ينفورماتيون": "trame.tools.vtk.get_rendering_information",
    "ترام_تولس_فتك_فتك_رينديرينج_معلومات": "trame.tools.vtk.VtkRenderingInfo",
    "ترام_تولس_فتك_مين": "trame.tools.vtk.main",
    "ترام_تولس_و_ستاتيك_كونتينت_جينيراتور": "trame.tools.www.StaticContentGenerator",
    "ترام_تولس_و_ستاتيك_كونتينت_جينيراتور_أضف_بروتوكول_إلى_كونفيجور": "trame.tools.www.StaticContentGenerator.add_protocol_to_configure",
    "ترام_تولس_و_ستاتيك_كونتينت_جينيراتور_اكتب": "trame.tools.www.StaticContentGenerator.write",
    "ترام_تولس_و_ستاتيك_كونتينت_جينيراتور_ينابل_كل": "trame.tools.www.StaticContentGenerator.enable_all",
    "ترام_تولس_و_ستاتيك_كونتينت_جينيراتور_ينابل_مودول": "trame.tools.www.StaticContentGenerator.enable_module",
    "ترام_تولس_و_ستاتيك_كونتينت_جينيراتور_ينابل_مودوليس": "trame.tools.www.StaticContentGenerator.enable_modules",
    "ترام_تولس_و_مين": "trame.tools.www.main",
    "ترام_تولس_ويدجيتس_جينيراتور_إلى_بي_اتر": "trame.tools.widgets.generator.to_py_attr",
    "ترام_تولس_ويدجيتس_جينيراتور_إلى_بي_هيلب": "trame.tools.widgets.generator.to_py_help",
    "ترام_تولس_ويدجيتس_جينيراتور_إنشاء_أساس_ستروكتور": "trame.tools.widgets.generator.create_base_structure",
    "ترام_تولس_ويدجيتس_جينيراتور_إنشاء_مودول_ينيت": "trame.tools.widgets.generator.create_module_init",
    "ترام_تولس_ويدجيتس_جينيراتور_إنشاء_ويب_كونتينت": "trame.tools.widgets.generator.create_web_content",
    "ترام_تولس_ويدجيتس_جينيراتور_جينيرات_ترام_باكاج": "trame.tools.widgets.generator.generate_trame_package",
    "ترام_تولس_ويدجيتس_جينيراتور_مولتي_سطر_هيلب": "trame.tools.widgets.generator.multi_line_help",
    "ترام_تولس_ويدجيتس_جينيراتور_هاندل_ريلاتيف_مسار": "trame.tools.widgets.generator.handle_relative_path",
    "ترام_تولس_ويدجيتس_جينيراتور_هاندل_ورل": "trame.tools.widgets.generator.handle_url",
    "ترام_تولس_ويدجيتس_جينيراتور_هاندل_ينلين": "trame.tools.widgets.generator.handle_inline",
    "ترام_تولس_ويدجيتس_وتيلس_اتر_إلى_بي": "trame.tools.widgets.utils.attr_to_py",
    "ترام_تولس_ويدجيتس_وتيلس_كاميل_إلى_داش": "trame.tools.widgets.utils.camel_to_dash",
    "ترام_ويدجيتس_بارافيو_ينيتياليز": "trame.widgets.paraview.initialize",
    "ترام_ويدجيتس_داتاكلاس_ينيتياليز": "trame.widgets.dataclass.initialize",
    "ترام_ويدجيتس_ركا_ينيتياليز": "trame.widgets.rca.initialize",
    "ترام_ويدجيتس_ريكت_ينيتياليز": "trame.widgets.react.initialize",
    "ترام_ويدجيتس_فتك_ينيتياليز": "trame.widgets.vtk.initialize",
    "ترام_ويدجيتس_فتكلوكال_ينيتياليز": "trame.widgets.vtklocal.initialize",
    "ترام_ويدجيتس_فويتيفي_2_ينيتياليز": "trame.widgets.vuetify2.initialize",
    "ترام_ويدجيتس_فويتيفي_3_ينيتياليز": "trame.widgets.vuetify3.initialize",
    "ترام_ويدجيتس_فويتيفي_4_ينيتياليز": "trame.widgets.vuetify4.initialize",
    "ترام_ويدجيتس_فويتيفي_ينيتياليز": "trame.widgets.vuetify.initialize",
    "ترام_ويدجيتس_كلينت_ينيتياليز": "trame.widgets.client.initialize",
    "ترام_ويدجيتس_هتمل_ينيتياليز": "trame.widgets.html.initialize",
}

TRAME_PYVISTA_CONSTS = {
    "ترام_اب_كور_افتراضي_NAME": "trame.app.core.DEFAULT_NAME",
    "ترام_تولس_بروفيلير_LABEL_WIDTH": "trame.tools.profiler.LABEL_WIDTH",
    "ترام_تولس_بروفيلير_هيغت": "trame.tools.profiler.HEIGHT",
    "ترام_تولس_ويدجيتس_جينيراتور_PKG_INIT": "trame.tools.widgets.generator.PKG_INIT",
    "ترام_تولس_ويدجيتس_جينيراتور_URL_FILE_COUNT": "trame.tools.widgets.generator.URL_FILE_COUNT",
    "ترام_مودوليس_ركا_BASE_URL": "trame.modules.rca.BASE_URL",
    "ترام_ويدجيتس_بيفيستا_HAS_VTK_94": "trame.widgets.pyvista.HAS_VTK_94",
    "ترام_ويدجيتس_بيفيستا_TYPE_تشيكينج": "trame.widgets.pyvista.TYPE_CHECKING",
}

IMPORT_MODULES = ['trame', 'trame.app.core', 'trame.app.demo', 'trame.app.dev', 'trame.app.file_upload', 'trame.app.jupyter_css', 'trame.modules.rca', 'trame.tools.app', 'trame.tools.profiler', 'trame.tools.retry', 'trame.tools.serve', 'trame.tools.vtk', 'trame.tools.widgets.generator', 'trame.tools.widgets.utils', 'trame.tools.www', 'trame.widgets.client', 'trame.widgets.dataclass', 'trame.widgets.html', 'trame.widgets.paraview', 'trame.widgets.pyvista', 'trame.widgets.rca', 'trame.widgets.react', 'trame.widgets.vtk', 'trame.widgets.vtklocal', 'trame.widgets.vuetify', 'trame.widgets.vuetify2', 'trame.widgets.vuetify3', 'trame.widgets.vuetify4']
IMPORT_CHECK = r"(?<![\w.])(?:trame)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRAME_PYVISTA_HELP = [
    "# trame_pyvista - مكتبة trame للغة APL",
]

_TRAME_PYVISTA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _trame_pyvista_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRAME_PYVISTA_CONSTS:
        return TRAME_PYVISTA_CONSTS[word]
    if word in TRAME_PYVISTA_FUNCS:
        return TRAME_PYVISTA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRAME_PYVISTA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRAME_PYVISTA_TOKEN.sub(_trame_pyvista_replace, text)
