"""مولّد تلقائياً — مكتبة casparser لـ APL.

مكتبة casparser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية casparser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CASPARSER_FUNCS = {
    "كاسبارسير_أنواع_CAS_بيانات": "casparser.types.CASData",
    "كاسبارسير_أنواع_NPS_اكاونت": "casparser.types.NPSAccount",
    "كاسبارسير_أنواع_NPS_ستشيم": "casparser.types.NPSScheme",
    "كاسبارسير_أنواع_NPS_ستشيم_فيكس_عشري": "casparser.types.NPSScheme.fix_float",
    "كاسبارسير_أنواع_بوند": "casparser.types.Bond",
    "كاسبارسير_أنواع_بوند_فيكس_عشري": "casparser.types.Bond.fix_float",
    "كاسبارسير_أنواع_ترانساكتيون_بيانات": "casparser.types.TransactionData",
    "كاسبارسير_أنواع_ترانساكتيون_بيانات_فيكس_عشري": "casparser.types.TransactionData.fix_float",
    "كاسبارسير_أنواع_ديمات_اكاونت": "casparser.types.DematAccount",
    "كاسبارسير_أنواع_ديمات_اكاونت_فيكس_عشري": "casparser.types.DematAccount.fix_float",
    "كاسبارسير_أنواع_ديمات_ونير": "casparser.types.DematOwner",
    "كاسبارسير_أنواع_ستاتيمينت_بيريود": "casparser.types.StatementPeriod",
    "كاسبارسير_أنواع_ستشيم": "casparser.types.Scheme",
    "كاسبارسير_أنواع_ستشيم_فالواتيون": "casparser.types.SchemeValuation",
    "كاسبارسير_أنواع_ستشيم_فالواتيون_فيكس_عشري": "casparser.types.SchemeValuation.fix_float",
    "كاسبارسير_أنواع_ستشيم_فيكس_عشري": "casparser.types.Scheme.fix_float",
    "كاسبارسير_أنواع_فوليو": "casparser.types.Folio",
    "كاسبارسير_أنواع_موتوال_فوند": "casparser.types.MutualFund",
    "كاسبارسير_أنواع_موتوال_فوند_فيكس_عشري": "casparser.types.MutualFund.fix_float",
    "كاسبارسير_أنواع_نسدلكاس_بيانات": "casparser.types.NSDLCASData",
    "كاسبارسير_أنواع_يكويتي": "casparser.types.Equity",
    "كاسبارسير_أنواع_يكويتي_فيكس_عشري": "casparser.types.Equity.fix_float",
    "كاسبارسير_أنواع_ينفيستور_معلومات": "casparser.types.InvestorInfo",
    "كاسبارسير_اناليسيس_جينس_FIFO_ونيتس": "casparser.analysis.gains.FIFOUnits",
    "كاسبارسير_اناليسيس_جينس_FIFO_ونيتس_بروسيس": "casparser.analysis.gains.FIFOUnits.process",
    "كاسبارسير_اناليسيس_جينس_FIFO_ونيتس_بوي": "casparser.analysis.gains.FIFOUnits.buy",
    "كاسبارسير_اناليسيس_جينس_FIFO_ونيتس_سيل": "casparser.analysis.gains.FIFOUnits.sell",
    "كاسبارسير_اناليسيس_جينس_FIFO_ونيتس_ميرج_ترانساكتيونس": "casparser.analysis.gains.FIFOUnits.merge_transactions",
    "كاسبارسير_اناليسيس_جينس_جلب_فوند_نوع": "casparser.analysis.gains.get_fund_type",
    "كاسبارسير_اناليسيس_جينس_جيفت_ينتري": "casparser.analysis.gains.GiftEntry",
    "كاسبارسير_اناليسيس_جينس_جيفت_ينتري_فروم_ترانساكتيون": "casparser.analysis.gains.GiftEntry.from_transaction",
    "كاسبارسير_اناليسيس_جينس_جين_ينتري": "casparser.analysis.gains.GainEntry",
    "كاسبارسير_اناليسيس_جينس_جين_ينتري_112_A": "casparser.analysis.gains.GainEntry112A",
    "كاسبارسير_اناليسيس_جينس_فوند": "casparser.analysis.gains.Fund",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت": "casparser.analysis.gains.CapitalGainsReport",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_بروسيس_بيانات": "casparser.analysis.gains.CapitalGainsReport.process_data",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جلب_جيفتس_كسف_بيانات": "casparser.analysis.gains.CapitalGainsReport.get_gifts_csv_data",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جلب_جينس_كسف_بيانات": "casparser.analysis.gains.CapitalGainsReport.get_gains_csv_data",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جلب_سوماري": "casparser.analysis.gains.CapitalGainsReport.get_summary",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جلب_سوماري_كسف_بيانات": "casparser.analysis.gains.CapitalGainsReport.get_summary_csv_data",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جلب_في_قائمة": "casparser.analysis.gains.CapitalGainsReport.get_fy_list",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جينيرات_112_ا": "casparser.analysis.gains.CapitalGainsReport.generate_112a",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جينيرات_112_ا_كسف_بيانات": "casparser.analysis.gains.CapitalGainsReport.generate_112a_csv_data",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_كوارتيرلي_جينس": "casparser.analysis.gains.CapitalGainsReport.quarterly_gains",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_يملك_جيفتس": "casparser.analysis.gains.CapitalGainsReport.has_gifts",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_يملك_جينس": "casparser.analysis.gains.CapitalGainsReport.has_gains",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_يملك_خطأ": "casparser.analysis.gains.CapitalGainsReport.has_error",
    "كاسبارسير_اناليسيس_جينس_ميرجيد_ترانساكتيون": "casparser.analysis.gains.MergedTransaction",
    "كاسبارسير_اناليسيس_جينس_ميرجيد_ترانساكتيون_أضف": "casparser.analysis.gains.MergedTransaction.add",
    "كاسبارسير_اناليسيس_وتيلس_جلب_فين_سنة": "casparser.analysis.utils.get_fin_year",
    "كاسبارسير_اناليسيس_وتيلس_ناف_سيرتش": "casparser.analysis.utils.nav_search",
    "كاسبارسير_بارسيرس_اقرأ_كاس_بدف": "casparser.parsers.read_cas_pdf",
    "كاسبارسير_بارسيرس_باجيوبج_اتوم": "casparser.parsers.pageobj.Atom",
    "كاسبارسير_بارسيرس_باجيوبج_بلوك": "casparser.parsers.pageobj.Block",
    "كاسبارسير_بارسيرس_باجيوبج_بلوك_نص": "casparser.parsers.pageobj.Block.text",
    "كاسبارسير_بارسيرس_باجيوبج_بلوكس_فروم_اتومس": "casparser.parsers.pageobj.blocks_from_atoms",
    "كاسبارسير_بارسيرس_باجيوبج_سيل": "casparser.parsers.pageobj.Cell",
    "كاسبارسير_بارسيرس_باجيوبج_يكستراكت_اتومس": "casparser.parsers.pageobj.extract_atoms",
    "كاسبارسير_بارسيرس_باجيوبج_يكستراكت_بلوكس": "casparser.parsers.pageobj.extract_blocks",
    "كاسبارسير_بارسيرس_ديتيكت_ديتيكت_كاس_نوع": "casparser.parsers.detect.detect_cas_type",
    "كاسبارسير_بارسيرس_ديتيكت_ديتيكت_ملف_نوع": "casparser.parsers.detect.detect_file_type",
    "كاسبارسير_بارسيرس_كامس_ديتيليد_اسيجن_سيلس": "casparser.parsers.cams_detailed.assign_cells",
    "كاسبارسير_بارسيرس_كامس_ديتيليد_بارس": "casparser.parsers.cams_detailed.parse",
    "كاسبارسير_بارسيرس_كامس_ديتيليد_ديتيكت_تكسن_كولومنس": "casparser.parsers.cams_detailed.detect_txn_columns",
    "كاسبارسير_بارسيرس_كامس_ديتيليد_كولومن": "casparser.parsers.cams_detailed.Column",
    "كاسبارسير_بارسيرس_كامس_سوماري_اسيجن_سوماري_سيلس": "casparser.parsers.cams_summary.assign_summary_cells",
    "كاسبارسير_بارسيرس_كامس_سوماري_بارس": "casparser.parsers.cams_summary.parse",
    "كاسبارسير_بارسيرس_كامس_سوماري_ديتيكت_سوماري_كولومنس": "casparser.parsers.cams_summary.detect_summary_columns",
    "كاسبارسير_بارسيرس_كدسل_بارس_كدسل": "casparser.parsers.cdsl.parse_cdsl",
    "كاسبارسير_بارسيرس_نسدل_بارس_نسدل": "casparser.parsers.nsdl.parse_nsdl",
    "كاسبارسير_بارسيرس_وتيلس_كاس_2_جسون": "casparser.parsers.utils.cas2json",
    "كاسبارسير_بارسيرس_وتيلس_كاس_2_كسف": "casparser.parsers.utils.cas2csv",
    "كاسبارسير_بارسيرس_وتيلس_كاس_2_كسف_سوماري": "casparser.parsers.utils.cas2csv_summary",
    "كاسبارسير_بارسيرس_وتيلس_هل_أغلق": "casparser.parsers.utils.is_close",
    "كاسبارسير_بارسيرس_يكستراكت_باج": "casparser.parsers.extract.Page",
    "كاسبارسير_بارسيرس_يكستراكت_حرف": "casparser.parsers.extract.Char",
    "كاسبارسير_بارسيرس_يكستراكت_سطر": "casparser.parsers.extract.Line",
    "كاسبارسير_بارسيرس_يكستراكت_يكستراكت_باجيس": "casparser.parsers.extract.extract_pages",
    "كاسبارسير_كلي_برينت_جيفتس": "casparser.cli.print_gifts",
    "كاسبارسير_كلي_برينت_جينس": "casparser.cli.print_gains",
    "كاسبارسير_كلي_برينت_سوماري": "casparser.cli.print_summary",
    "كاسبارسير_كلي_برينت_كوارتيرلي": "casparser.cli.print_quarterly",
    "كاسبارسير_كلي_برينت_نسدل": "casparser.cli.print_nsdl",
    "كاسبارسير_كلي_جلب_كولور": "casparser.cli.get_color",
    "كاسبارسير_كلي_ساف_جينس_112_ا": "casparser.cli.save_gains_112a",
    "كاسبارسير_كلي_فاليدات_في": "casparser.cli.validate_fy",
    "كاسبارسير_كلي_فورمات_INR": "casparser.cli.formatINR",
    "كاسبارسير_كلي_فورمات_رقم": "casparser.cli.format_number",
    "كاسبارسير_يكسيبتيونس_CAS_بارس_خطأ": "casparser.exceptions.CASParseError",
    "كاسبارسير_يكسيبتيونس_CAS_ينتيجريتي_خطأ": "casparser.exceptions.CASIntegrityError",
    "كاسبارسير_يكسيبتيونس_بارسير_استثناء": "casparser.exceptions.ParserException",
    "كاسبارسير_يكسيبتيونس_جينس_خطأ": "casparser.exceptions.GainsError",
    "كاسبارسير_يكسيبتيونس_هيدير_بارس_خطأ": "casparser.exceptions.HeaderParseError",
    "كاسبارسير_يكسيبتيونس_ينكوريكت_باسورد_خطأ": "casparser.exceptions.IncorrectPasswordError",
    "كاسبارسير_يكسيبتيونس_ينكومبليت_CAS_خطأ": "casparser.exceptions.IncompleteCASError",
    "كاسبارسير_ينومس_CAS_ملف_نوع": "casparser.enums.CASFileType",
    "كاسبارسير_ينومس_اوتو_ينوم": "casparser.enums.AutoEnum",
    "كاسبارسير_ينومس_ترانساكتيون_نوع": "casparser.enums.TransactionType",
    "كاسبارسير_ينومس_جين_نوع": "casparser.enums.GainType",
    "كاسبارسير_ينومس_فوند_نوع": "casparser.enums.FundType",
    "كاسبارسير_ينومس_ملف_نوع": "casparser.enums.FileType",
}

CASPARSER_CONSTS = {
    "كاسبارسير_TYPE_تشيكينج": "casparser.TYPE_CHECKING",
    "كاسبارسير_اناليسيس_جينس_ROUND_HALF_UP": "casparser.analysis.gains.ROUND_HALF_UP",
    "كاسبارسير_اناليسيس_جينس_ترانسفير_COL_FY_START_YEAR": "casparser.analysis.gains.TRANSFER_COL_FY_START_YEAR",
    "كاسبارسير_اناليسيس_جينس_كونسوليداتيد_AE_FROM_FY_START_YEAR": "casparser.analysis.gains.CONSOLIDATED_AE_FROM_FY_START_YEAR",
    "كاسبارسير_اناليسيس_جينس_كونسوليداتيد_AE_ISIN": "casparser.analysis.gains.CONSOLIDATED_AE_ISIN",
    "كاسبارسير_اناليسيس_جينس_كونسوليداتيد_AE_NAME": "casparser.analysis.gains.CONSOLIDATED_AE_NAME",
    "كاسبارسير_بارسيرس_باجيوبج_LEFT_EDGE_X": "casparser.parsers.pageobj.LEFT_EDGE_X",
    "كاسبارسير_بارسيرس_باجيوبج_SOFT_هيفين": "casparser.parsers.pageobj.SOFT_HYPHEN",
    "كاسبارسير_بارسيرس_باجيوبج_STRIP_فيرتيكال_GAP": "casparser.parsers.pageobj.STRIP_VERTICAL_GAP",
    "كاسبارسير_بارسيرس_باجيوبج_X_LEFT_TOL": "casparser.parsers.pageobj.X_LEFT_TOL",
    "كاسبارسير_بارسيرس_باجيوبج_Y_BLOCK_TOL": "casparser.parsers.pageobj.Y_BLOCK_TOL",
    "كاسبارسير_بارسيرس_باجيوبج_Y_LINE_TOL": "casparser.parsers.pageobj.Y_LINE_TOL",
    "كاسبارسير_بارسيرس_باجيوبج_سينتير_LEFT_ALIGN_TOL": "casparser.parsers.pageobj.CENTER_LEFT_ALIGN_TOL",
    "كاسبارسير_بارسيرس_كامس_ديتيليد_TXN_MIN_HITS": "casparser.parsers.cams_detailed.TXN_MIN_HITS",
    "كاسبارسير_بارسيرس_كامس_ديتيليد_كونتينواتيون_MAX_GAP": "casparser.parsers.cams_detailed.CONTINUATION_MAX_GAP",
    "كاسبارسير_بارسيرس_كامس_ديتيليد_نوميريك_ZONE_WIDTH": "casparser.parsers.cams_detailed.NUMERIC_ZONE_WIDTH",
    "كاسبارسير_بارسيرس_كامس_ديتيليد_هيدير_نافذة_Y": "casparser.parsers.cams_detailed.HEADER_WINDOW_Y",
    "كاسبارسير_بارسيرس_كامس_سوماري_سوماري_MIN_HITS": "casparser.parsers.cams_summary.SUMMARY_MIN_HITS",
    "كاسبارسير_بارسيرس_كامس_سوماري_كسكلوستير_GAP": "casparser.parsers.cams_summary.XCLUSTER_GAP",
    "كاسبارسير_بارسيرس_كامس_سوماري_نوميريك_WIDTH": "casparser.parsers.cams_summary.NUMERIC_WIDTH",
    "كاسبارسير_بارسيرس_كامس_سوماري_هيدير_نافذة_Y": "casparser.parsers.cams_summary.HEADER_WINDOW_Y",
    "كاسبارسير_بارسيرس_كدسل_NPS_ستشيم_ماركير": "casparser.parsers.cdsl.NPS_SCHEME_MARKER",
    "كاسبارسير_بارسيرس_نسدل_UNITS_كلوستير_X_EPS": "casparser.parsers.nsdl.UNITS_CLUSTER_X_EPS",
    "كاسبارسير_بارسيرس_نسدل_VALUE_COL_X_EPS": "casparser.parsers.nsdl.VALUE_COL_X_EPS",
    "كاسبارسير_بارسيرس_يكستراكت_X_وفيرلي_MIN_FRAC": "casparser.parsers.extract.X_OVERLAY_MIN_FRAC",
    "كاسبارسير_بارسيرس_يكستراكت_Y_TOL": "casparser.parsers.extract.Y_TOL",
    "كاسبارسير_بارسيرس_يكستراكت_Y_وفيرلي_MIN_وفسيت": "casparser.parsers.extract.Y_OVERLAY_MIN_OFFSET",
    "كاسبارسير_بارسيرس_يكستراكت_Y_وفيرلي_ROW_TOL": "casparser.parsers.extract.Y_OVERLAY_ROW_TOL",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_GIFT_IN": "casparser.enums.TransactionType.GIFT_IN",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_GIFT_OUT": "casparser.enums.TransactionType.GIFT_OUT",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_MISC": "casparser.enums.TransactionType.MISC",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_STAMP_DUTY_TAX": "casparser.enums.TransactionType.STAMP_DUTY_TAX",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_STT_TAX": "casparser.enums.TransactionType.STT_TAX",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_TDS_TAX": "casparser.enums.TransactionType.TDS_TAX",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_بورتشاس": "casparser.enums.TransactionType.PURCHASE",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_بورتشاس_SIP": "casparser.enums.TransactionType.PURCHASE_SIP",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_ديفيديند_بياوت": "casparser.enums.TransactionType.DIVIDEND_PAYOUT",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_ديفيديند_رينفيست": "casparser.enums.TransactionType.DIVIDEND_REINVEST",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_ريديمبتيون": "casparser.enums.TransactionType.REDEMPTION",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_ريفيرسال": "casparser.enums.TransactionType.REVERSAL",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_سويتش_IN": "casparser.enums.TransactionType.SWITCH_IN",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_سويتش_IN_ميرجير": "casparser.enums.TransactionType.SWITCH_IN_MERGER",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_سويتش_OUT": "casparser.enums.TransactionType.SWITCH_OUT",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_سويتش_OUT_ميرجير": "casparser.enums.TransactionType.SWITCH_OUT_MERGER",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_سيجريجاتيون": "casparser.enums.TransactionType.SEGREGATION",
    "كاسبارسير_ينومس_ترانساكتيون_نوع_ونكنون": "casparser.enums.TransactionType.UNKNOWN",
}

IMPORT_MODULES = ['casparser', 'casparser.analysis.gains', 'casparser.analysis.utils', 'casparser.cli', 'casparser.enums', 'casparser.exceptions', 'casparser.parsers', 'casparser.parsers.cams_detailed', 'casparser.parsers.cams_summary', 'casparser.parsers.cdsl', 'casparser.parsers.detect', 'casparser.parsers.extract', 'casparser.parsers.nsdl', 'casparser.parsers.pageobj', 'casparser.parsers.utils', 'casparser.types']
IMPORT_CHECK = r"(?<![\w.])(?:casparser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CASPARSER_HELP = [
    "# casparser - مكتبة casparser للغة APL",
]

_CASPARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _casparser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CASPARSER_CONSTS:
        return CASPARSER_CONSTS[word]
    if word in CASPARSER_FUNCS:
        return CASPARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CASPARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CASPARSER_TOKEN.sub(_casparser_replace, text)
