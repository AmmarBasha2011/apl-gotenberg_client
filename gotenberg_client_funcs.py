"""مولّد تلقائياً — مكتبة gotenberg_client لـ APL.

مكتبة gotenberg_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gotenberg_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GOTENBERG_CLIENT_FUNCS = {
    "جوتينبيرج_كلينت_خيارات_باج_حجم": "gotenberg_client.options.PageSize",
    "جوتينبيرج_كلينت_خيارات_باج_حجم_إلى_فورم": "gotenberg_client.options.PageSize.to_form",
    "جوتينبيرج_كلينت_خيارات_باج_لياوت": "gotenberg_client.options.PageLayout",
    "جوتينبيرج_كلينت_خيارات_باج_مارجينس_نوع": "gotenberg_client.options.PageMarginsType",
    "جوتينبيرج_كلينت_خيارات_باج_مارجينس_نوع_إلى_فورم": "gotenberg_client.options.PageMarginsType.to_form",
    "جوتينبيرج_كلينت_خيارات_باج_ورينتاتيون": "gotenberg_client.options.PageOrientation",
    "جوتينبيرج_كلينت_خيارات_باج_ورينتاتيون_إلى_فورم": "gotenberg_client.options.PageOrientation.to_form",
    "جوتينبيرج_كلينت_خيارات_بدف_A_فورمات": "gotenberg_client.options.PdfAFormat",
    "جوتينبيرج_كلينت_خيارات_بدف_A_فورمات_إلى_فورم": "gotenberg_client.options.PdfAFormat.to_form",
    "جوتينبيرج_كلينت_خيارات_ترابيد_ستاتوس": "gotenberg_client.options.TrappedStatus",
    "جوتينبيرج_كلينت_خيارات_دونلود_فروم_ورل": "gotenberg_client.options.DownloadFromUrl",
    "جوتينبيرج_كلينت_خيارات_دونلود_فروم_ورل_اسديكت": "gotenberg_client.options.DownloadFromUrl.asdict",
    "جوتينبيرج_كلينت_خيارات_دونلود_فروم_ورل_قاموس": "gotenberg_client.options.DownloadFromUrlDict",
    "جوتينبيرج_كلينت_خيارات_دوّر_انجل": "gotenberg_client.options.RotateAngle",
    "جوتينبيرج_كلينت_خيارات_كوكي_جار": "gotenberg_client.options.CookieJar",
    "جوتينبيرج_كلينت_خيارات_كوكي_جار_اسديكت": "gotenberg_client.options.CookieJar.asdict",
    "جوتينبيرج_كلينت_خيارات_كوكي_جار_قاموس": "gotenberg_client.options.CookieJarDict",
    "جوتينبيرج_كلينت_خيارات_ماجنيفيكاتيون_خيار": "gotenberg_client.options.MagnificationOption",
    "جوتينبيرج_كلينت_خيارات_ميسوريمينت": "gotenberg_client.options.Measurement",
    "جوتينبيرج_كلينت_خيارات_ميسوريمينت_إلى_فورم": "gotenberg_client.options.Measurement.to_form",
    "جوتينبيرج_كلينت_خيارات_ميسوريمينت_ونيت_نوع": "gotenberg_client.options.MeasurementUnitType",
    "جوتينبيرج_كلينت_خيارات_واتيرمارك_ستامب_خيارات": "gotenberg_client.options.WatermarkStampOptions",
    "جوتينبيرج_كلينت_خيارات_واتيرمارك_ستامب_خيارات_إلى_جسون": "gotenberg_client.options.WatermarkStampOptions.to_json",
    "جوتينبيرج_كلينت_خيارات_واتيرمارك_ستامب_ساورك": "gotenberg_client.options.WatermarkStampSource",
    "جوتينبيرج_كلينت_خيارات_ينيتيال_عرض": "gotenberg_client.options.InitialView",
    "جوتينبيرج_كلينت_ريسبونسيس_اضمم_ملف_ريسبونس": "gotenberg_client.responses.ZipFileResponse",
    "جوتينبيرج_كلينت_ريسبونسيس_اضمم_ملف_ريسبونس_يكستراكت_إلى": "gotenberg_client.responses.ZipFileResponse.extract_to",
    "جوتينبيرج_كلينت_ريسبونسيس_بدف_ميتاداتا": "gotenberg_client.responses.PdfMetadata",
    "جوتينبيرج_كلينت_ريسبونسيس_سينجل_ملف_ريسبونس": "gotenberg_client.responses.SingleFileResponse",
    "جوتينبيرج_كلينت_كلينت_أساس_أساس_جوتينبيرج_كلينت": "gotenberg_client.client.base.BaseGotenbergClient",
    "جوتينبيرج_كلينت_كلينت_أساس_أساس_جوتينبيرج_كلينت_أضف_خطأ_ويبهوك_ورل": "gotenberg_client.client.base.BaseGotenbergClient.add_error_webhook_url",
    "جوتينبيرج_كلينت_كلينت_أساس_أساس_جوتينبيرج_كلينت_أضف_هيديرس": "gotenberg_client.client.base.BaseGotenbergClient.add_headers",
    "جوتينبيرج_كلينت_كلينت_أساس_أساس_جوتينبيرج_كلينت_أضف_ويبهوك_ورل": "gotenberg_client.client.base.BaseGotenbergClient.add_webhook_url",
    "جوتينبيرج_كلينت_كلينت_أساس_أساس_جوتينبيرج_كلينت_أغلق": "gotenberg_client.client.base.BaseGotenbergClient.close",
    "جوتينبيرج_كلينت_كلينت_أساس_أساس_جوتينبيرج_كلينت_ضبط_خطأ_ويبهوك_هتب_ميثود": "gotenberg_client.client.base.BaseGotenbergClient.set_error_webhook_http_method",
    "جوتينبيرج_كلينت_كلينت_أساس_أساس_جوتينبيرج_كلينت_ضبط_ويبهوك_هتب_ميثود": "gotenberg_client.client.base.BaseGotenbergClient.set_webhook_http_method",
    "جوتينبيرج_كلينت_كلينت_أساس_أساس_جوتينبيرج_كلينت_ضبط_ويبهوك_يكسترا_هيديرس": "gotenberg_client.client.base.BaseGotenbergClient.set_webhook_extra_headers",
    "جوتينبيرج_كلينت_كلينت_أساس_اسينك_جوتينبيرج_كلينت": "gotenberg_client.client.base.AsyncGotenbergClient",
    "جوتينبيرج_كلينت_كلينت_أساس_اسينك_جوتينبيرج_كلينت_أغلق": "gotenberg_client.client.base.AsyncGotenbergClient.close",
    "جوتينبيرج_كلينت_كلينت_أساس_تزامن_جوتينبيرج_كلينت": "gotenberg_client.client.base.SyncGotenbergClient",
    "جوتينبيرج_كلينت_كلينت_أساس_تزامن_جوتينبيرج_كلينت_أغلق": "gotenberg_client.client.base.SyncGotenbergClient.close",
}

GOTENBERG_CLIENT_CONSTS = {
    "جوتينبيرج_كلينت_خيارات_باج_لياوت_TWO_كولومنس": "gotenberg_client.options.PageLayout.TWO_COLUMNS",
    "جوتينبيرج_كلينت_خيارات_باج_لياوت_افتراضي": "gotenberg_client.options.PageLayout.DEFAULT",
    "جوتينبيرج_كلينت_خيارات_باج_لياوت_سينجل_PAGE": "gotenberg_client.options.PageLayout.SINGLE_PAGE",
    "جوتينبيرج_كلينت_خيارات_باج_لياوت_كونتينواوس": "gotenberg_client.options.PageLayout.CONTINUOUS",
    "جوتينبيرج_كلينت_خيارات_ترابيد_ستاتوس_FALSE": "gotenberg_client.options.TrappedStatus.FALSE",
    "جوتينبيرج_كلينت_خيارات_ترابيد_ستاتوس_TRUE": "gotenberg_client.options.TrappedStatus.TRUE",
    "جوتينبيرج_كلينت_خيارات_ترابيد_ستاتوس_ونكنون": "gotenberg_client.options.TrappedStatus.UNKNOWN",
    "جوتينبيرج_كلينت_خيارات_ماجنيفيكاتيون_خيار_FIT_BOX": "gotenberg_client.options.MagnificationOption.FIT_BOX",
    "جوتينبيرج_كلينت_خيارات_ماجنيفيكاتيون_خيار_FIT_PAGE": "gotenberg_client.options.MagnificationOption.FIT_PAGE",
    "جوتينبيرج_كلينت_خيارات_ماجنيفيكاتيون_خيار_FIT_WIDTH": "gotenberg_client.options.MagnificationOption.FIT_WIDTH",
    "جوتينبيرج_كلينت_خيارات_ماجنيفيكاتيون_خيار_FIT_هيغت": "gotenberg_client.options.MagnificationOption.FIT_HEIGHT",
    "جوتينبيرج_كلينت_خيارات_ماجنيفيكاتيون_خيار_افتراضي": "gotenberg_client.options.MagnificationOption.DEFAULT",
    "جوتينبيرج_كلينت_خيارات_ينيتيال_عرض_NONE": "gotenberg_client.options.InitialView.NONE",
    "جوتينبيرج_كلينت_خيارات_ينيتيال_عرض_اوتلين": "gotenberg_client.options.InitialView.OUTLINE",
    "جوتينبيرج_كلينت_خيارات_ينيتيال_عرض_ثومبنيلس": "gotenberg_client.options.InitialView.THUMBNAILS",
}

IMPORT_MODULES = ['gotenberg_client', 'gotenberg_client.client.base', 'gotenberg_client.options', 'gotenberg_client.responses']
IMPORT_CHECK = r"(?<![\w.])(?:gotenberg_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GOTENBERG_CLIENT_HELP = [
    "# gotenberg_client - مكتبة gotenberg_client للغة APL",
]

_GOTENBERG_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gotenberg_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GOTENBERG_CLIENT_CONSTS:
        return GOTENBERG_CLIENT_CONSTS[word]
    if word in GOTENBERG_CLIENT_FUNCS:
        return GOTENBERG_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GOTENBERG_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GOTENBERG_CLIENT_TOKEN.sub(_gotenberg_client_replace, text)
