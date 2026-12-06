"""مولّد تلقائياً — مكتبة casparser لـ APL.

مكتبة casparser — مكتبة casparser للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية casparser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CASPARSER_FUNCS = {
    "كاسبارسير_أنواع_CAS_بيانات": "casparser.types.CASData",
    "كاسبارسير_أنواع_بارتيال_CAS_بيانات": "casparser.types.PartialCASData",
    "كاسبارسير_أنواع_بروسيسيد_CAS_بيانات": "casparser.types.ProcessedCASData",
    "كاسبارسير_أنواع_ترانساكتيون_بيانات": "casparser.types.TransactionData",
    "كاسبارسير_أنواع_ديمات_اكاونت": "casparser.types.DematAccount",
    "كاسبارسير_أنواع_ديمات_اكاونت_فيكس_عشري": "casparser.types.DematAccount.fix_float",
    "كاسبارسير_أنواع_ديمات_ونير": "casparser.types.DematOwner",
    "كاسبارسير_أنواع_ستاتيمينت_بيريود": "casparser.types.StatementPeriod",
    "كاسبارسير_أنواع_ستشيم": "casparser.types.Scheme",
    "كاسبارسير_أنواع_ستشيم_فالواتيون": "casparser.types.SchemeValuation",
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
    "كاسبارسير_اناليسيس_جينس_جين_ينتري": "casparser.analysis.gains.GainEntry",
    "كاسبارسير_اناليسيس_جينس_جين_ينتري_112_A": "casparser.analysis.gains.GainEntry112A",
    "كاسبارسير_اناليسيس_جينس_فوند": "casparser.analysis.gains.Fund",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت": "casparser.analysis.gains.CapitalGainsReport",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_بروسيس_بيانات": "casparser.analysis.gains.CapitalGainsReport.process_data",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جلب_جينس_كسف_بيانات": "casparser.analysis.gains.CapitalGainsReport.get_gains_csv_data",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جلب_سوماري": "casparser.analysis.gains.CapitalGainsReport.get_summary",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جلب_سوماري_كسف_بيانات": "casparser.analysis.gains.CapitalGainsReport.get_summary_csv_data",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جلب_في_قائمة": "casparser.analysis.gains.CapitalGainsReport.get_fy_list",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جينيرات_112_ا": "casparser.analysis.gains.CapitalGainsReport.generate_112a",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جينيرات_112_ا_كسف_بيانات": "casparser.analysis.gains.CapitalGainsReport.generate_112a_csv_data",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_يملك_جينس": "casparser.analysis.gains.CapitalGainsReport.has_gains",
    "كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_يملك_خطأ": "casparser.analysis.gains.CapitalGainsReport.has_error",
    "كاسبارسير_اناليسيس_جينس_ميرجيد_ترانساكتيون": "casparser.analysis.gains.MergedTransaction",
    "كاسبارسير_اناليسيس_جينس_ميرجيد_ترانساكتيون_أضف": "casparser.analysis.gains.MergedTransaction.add",
    "كاسبارسير_اناليسيس_وتيلس_جلب_فين_سنة": "casparser.analysis.utils.get_fin_year",
    "كاسبارسير_اناليسيس_وتيلس_ناف_سيرتش": "casparser.analysis.utils.nav_search",
    "كاسبارسير_بارسيرس_اقرأ_كاس_بدف": "casparser.parsers.read_cas_pdf",
    "كاسبارسير_بارسيرس_بدفمينير_بارس_ينفيستور_معلومات_مف": "casparser.parsers.pdfminer.parse_investor_info_mf",
    "كاسبارسير_بارسيرس_بدفمينير_جمّع_سيميلار_روس": "casparser.parsers.pdfminer.group_similar_rows",
    "كاسبارسير_بارسيرس_بدفمينير_ديتيكت_بدف_ساورك": "casparser.parsers.pdfminer.detect_pdf_source",
    "كاسبارسير_بارسيرس_بدفمينير_كاس_بدف_إلى_نص": "casparser.parsers.pdfminer.cas_pdf_to_text",
    "كاسبارسير_بارسيرس_وتيلس_كاس_2_جسون": "casparser.parsers.utils.cas2json",
    "كاسبارسير_بارسيرس_وتيلس_كاس_2_كسف": "casparser.parsers.utils.cas2csv",
    "كاسبارسير_بارسيرس_وتيلس_كاس_2_كسف_سوماري": "casparser.parsers.utils.cas2csv_summary",
    "كاسبارسير_بارسيرس_وتيلس_هل_أغلق": "casparser.parsers.utils.is_close",
    "كاسبارسير_بروسيس_بروسيس_كاس_نص": "casparser.process.process_cas_text",
    "كاسبارسير_بروسيس_ديتيكت_كاس_نوع": "casparser.process.detect_cas_type",
    "كاسبارسير_بروسيس_كاس_ديتيليد_بارس_ترانساكتيون": "casparser.process.cas_detailed.parse_transaction",
    "كاسبارسير_بروسيس_كاس_ديتيليد_بارس_هيدير": "casparser.process.cas_detailed.parse_header",
    "كاسبارسير_بروسيس_كاس_ديتيليد_بارسيد_ترانساكتيون": "casparser.process.cas_detailed.ParsedTransaction",
    "كاسبارسير_بروسيس_كاس_ديتيليد_بروسيس_ديتيليد_نص": "casparser.process.cas_detailed.process_detailed_text",
    "كاسبارسير_بروسيس_كاس_ديتيليد_جلب_بارسيد_ستشيم_اسم": "casparser.process.cas_detailed.get_parsed_scheme_name",
    "كاسبارسير_بروسيس_كاس_ديتيليد_جلب_ترانساكتيون_نوع": "casparser.process.cas_detailed.get_transaction_type",
    "كاسبارسير_بروسيس_كاس_ديتيليد_نص_إلى_ديسيمال": "casparser.process.cas_detailed.str_to_decimal",
    "كاسبارسير_بروسيس_كاس_سوماري_بارس_هيدير": "casparser.process.cas_summary.parse_header",
    "كاسبارسير_بروسيس_كاس_سوماري_بروسيس_سوماري_نص": "casparser.process.cas_summary.process_summary_text",
    "كاسبارسير_بروسيس_نسدل_ستاتيمينت_بارس_هيدير": "casparser.process.nsdl_statement.parse_header",
    "كاسبارسير_بروسيس_نسدل_ستاتيمينت_بروسيس_نسدل_نص": "casparser.process.nsdl_statement.process_nsdl_text",
    "كاسبارسير_بروسيس_وتيلس_يسين_سيرتش": "casparser.process.utils.isin_search",
    "كاسبارسير_كلي_برينت_جينس": "casparser.cli.print_gains",
    "كاسبارسير_كلي_برينت_سوماري": "casparser.cli.print_summary",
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
    "كاسبارسير_بروسيس_CAS_TYPE_RE": "casparser.process.CAS_TYPE_RE",
    "كاسبارسير_بروسيس_ريجيكس_AMC_RE": "casparser.process.regex.AMC_RE",
    "كاسبارسير_بروسيس_ريجيكس_CAS_TYPE_RE": "casparser.process.regex.CAS_TYPE_RE",
    "كاسبارسير_بروسيس_ريجيكس_CLOSE_UNITS_RE": "casparser.process.regex.CLOSE_UNITS_RE",
    "كاسبارسير_بروسيس_ريجيكس_COST_RE": "casparser.process.regex.COST_RE",
    "كاسبارسير_بروسيس_ريجيكس_DEMAT_AC_TYPE_RE": "casparser.process.regex.DEMAT_AC_TYPE_RE",
    "كاسبارسير_بروسيس_ريجيكس_DEMAT_AC_هولدير_RE": "casparser.process.regex.DEMAT_AC_HOLDER_RE",
    "كاسبارسير_بروسيس_ريجيكس_DEMAT_DP_ID_RE": "casparser.process.regex.DEMAT_DP_ID_RE",
    "كاسبارسير_بروسيس_ريجيكس_DEMAT_MF_TYPE_RE": "casparser.process.regex.DEMAT_MF_TYPE_RE",
    "كاسبارسير_بروسيس_ريجيكس_DEMAT_MF_هيدير_RE": "casparser.process.regex.DEMAT_MF_HEADER_RE",
    "كاسبارسير_بروسيس_ريجيكس_DEMAT_ستاتيمينت_بيريود_RE": "casparser.process.regex.DEMAT_STATEMENT_PERIOD_RE",
    "كاسبارسير_بروسيس_ريجيكس_DEMAT_هيدير_RE": "casparser.process.regex.DEMAT_HEADER_RE",
    "كاسبارسير_بروسيس_ريجيكس_FOLIO_KV_RE": "casparser.process.regex.FOLIO_KV_RE",
    "كاسبارسير_بروسيس_ريجيكس_FOLIO_RE": "casparser.process.regex.FOLIO_RE",
    "كاسبارسير_بروسيس_ريجيكس_NAV_RE": "casparser.process.regex.NAV_RE",
    "كاسبارسير_بروسيس_ريجيكس_NSDL_CDSL_هولدينجس_RE": "casparser.process.regex.NSDL_CDSL_HOLDINGS_RE",
    "كاسبارسير_بروسيس_ريجيكس_NSDL_EQ_RE": "casparser.process.regex.NSDL_EQ_RE",
    "كاسبارسير_بروسيس_ريجيكس_NSDL_MF_RE": "casparser.process.regex.NSDL_MF_RE",
    "كاسبارسير_بروسيس_ريجيكس_NSDL_MF_هولدينجس_RE": "casparser.process.regex.NSDL_MF_HOLDINGS_RE",
    "كاسبارسير_بروسيس_ريجيكس_OPEN_UNITS_RE": "casparser.process.regex.OPEN_UNITS_RE",
    "كاسبارسير_بروسيس_ريجيكس_ترانساكتيون_RE1": "casparser.process.regex.TRANSACTION_RE1",
    "كاسبارسير_بروسيس_ريجيكس_ترانساكتيون_RE2": "casparser.process.regex.TRANSACTION_RE2",
    "كاسبارسير_بروسيس_ريجيكس_ترانساكتيون_RE3": "casparser.process.regex.TRANSACTION_RE3",
    "كاسبارسير_بروسيس_ريجيكس_ترانساكتيون_RE4": "casparser.process.regex.TRANSACTION_RE4",
    "كاسبارسير_بروسيس_ريجيكس_ديتيليد_DATE_RE": "casparser.process.regex.DETAILED_DATE_RE",
    "كاسبارسير_بروسيس_ريجيكس_ديسكريبتيون_TAIL_RE": "casparser.process.regex.DESCRIPTION_TAIL_RE",
    "كاسبارسير_بروسيس_ريجيكس_ديفيديند_RE": "casparser.process.regex.DIVIDEND_RE",
    "كاسبارسير_بروسيس_ريجيكس_ريجيسترار_RE": "casparser.process.regex.REGISTRAR_RE",
    "كاسبارسير_بروسيس_ريجيكس_ستشيم_KV_RE": "casparser.process.regex.SCHEME_KV_RE",
    "كاسبارسير_بروسيس_ريجيكس_ستشيم_RE": "casparser.process.regex.SCHEME_RE",
    "كاسبارسير_بروسيس_ريجيكس_ستشيم_TAIL_RE": "casparser.process.regex.SCHEME_TAIL_RE",
    "كاسبارسير_بروسيس_ريجيكس_سوماري_DATE_RE": "casparser.process.regex.SUMMARY_DATE_RE",
    "كاسبارسير_بروسيس_ريجيكس_سوماري_ROW_RE": "casparser.process.regex.SUMMARY_ROW_RE",
    "كاسبارسير_بروسيس_ريجيكس_فالواتيون_RE": "casparser.process.regex.VALUATION_RE",
    "كاسبارسير_بروسيس_ريجيكس_نوميني_RE": "casparser.process.regex.NOMINEE_RE",
    "كاسبارسير_بروسيس_كاس_ديتيليد_AMC_RE": "casparser.process.cas_detailed.AMC_RE",
    "كاسبارسير_بروسيس_كاس_ديتيليد_CLOSE_UNITS_RE": "casparser.process.cas_detailed.CLOSE_UNITS_RE",
    "كاسبارسير_بروسيس_كاس_ديتيليد_COST_RE": "casparser.process.cas_detailed.COST_RE",
    "كاسبارسير_بروسيس_كاس_ديتيليد_FOLIO_KV_RE": "casparser.process.cas_detailed.FOLIO_KV_RE",
    "كاسبارسير_بروسيس_كاس_ديتيليد_FOLIO_RE": "casparser.process.cas_detailed.FOLIO_RE",
    "كاسبارسير_بروسيس_كاس_ديتيليد_NAV_RE": "casparser.process.cas_detailed.NAV_RE",
    "كاسبارسير_بروسيس_كاس_ديتيليد_OPEN_UNITS_RE": "casparser.process.cas_detailed.OPEN_UNITS_RE",
    "كاسبارسير_بروسيس_كاس_ديتيليد_ترانساكتيون_RE1": "casparser.process.cas_detailed.TRANSACTION_RE1",
    "كاسبارسير_بروسيس_كاس_ديتيليد_ترانساكتيون_RE2": "casparser.process.cas_detailed.TRANSACTION_RE2",
    "كاسبارسير_بروسيس_كاس_ديتيليد_ترانساكتيون_RE3": "casparser.process.cas_detailed.TRANSACTION_RE3",
    "كاسبارسير_بروسيس_كاس_ديتيليد_ترانساكتيون_RE4": "casparser.process.cas_detailed.TRANSACTION_RE4",
    "كاسبارسير_بروسيس_كاس_ديتيليد_ديتيليد_DATE_RE": "casparser.process.cas_detailed.DETAILED_DATE_RE",
    "كاسبارسير_بروسيس_كاس_ديتيليد_ديسكريبتيون_TAIL_RE": "casparser.process.cas_detailed.DESCRIPTION_TAIL_RE",
    "كاسبارسير_بروسيس_كاس_ديتيليد_ديفيديند_RE": "casparser.process.cas_detailed.DIVIDEND_RE",
    "كاسبارسير_بروسيس_كاس_ديتيليد_ريجيسترار_RE": "casparser.process.cas_detailed.REGISTRAR_RE",
    "كاسبارسير_بروسيس_كاس_ديتيليد_ستشيم_KV_RE": "casparser.process.cas_detailed.SCHEME_KV_RE",
    "كاسبارسير_بروسيس_كاس_ديتيليد_ستشيم_RE": "casparser.process.cas_detailed.SCHEME_RE",
    "كاسبارسير_بروسيس_كاس_ديتيليد_فالواتيون_RE": "casparser.process.cas_detailed.VALUATION_RE",
    "كاسبارسير_بروسيس_كاس_ديتيليد_نوميني_RE": "casparser.process.cas_detailed.NOMINEE_RE",
    "كاسبارسير_بروسيس_كاس_سوماري_ستشيم_TAIL_RE": "casparser.process.cas_summary.SCHEME_TAIL_RE",
    "كاسبارسير_بروسيس_كاس_سوماري_سوماري_DATE_RE": "casparser.process.cas_summary.SUMMARY_DATE_RE",
    "كاسبارسير_بروسيس_كاس_سوماري_سوماري_ROW_RE": "casparser.process.cas_summary.SUMMARY_ROW_RE",
    "كاسبارسير_بروسيس_نسدل_ستاتيمينت_DEMAT_AC_TYPE_RE": "casparser.process.nsdl_statement.DEMAT_AC_TYPE_RE",
    "كاسبارسير_بروسيس_نسدل_ستاتيمينت_DEMAT_AC_هولدير_RE": "casparser.process.nsdl_statement.DEMAT_AC_HOLDER_RE",
    "كاسبارسير_بروسيس_نسدل_ستاتيمينت_DEMAT_DP_ID_RE": "casparser.process.nsdl_statement.DEMAT_DP_ID_RE",
    "كاسبارسير_بروسيس_نسدل_ستاتيمينت_DEMAT_MF_TYPE_RE": "casparser.process.nsdl_statement.DEMAT_MF_TYPE_RE",
    "كاسبارسير_بروسيس_نسدل_ستاتيمينت_DEMAT_MF_هيدير_RE": "casparser.process.nsdl_statement.DEMAT_MF_HEADER_RE",
    "كاسبارسير_بروسيس_نسدل_ستاتيمينت_DEMAT_ستاتيمينت_بيريود_RE": "casparser.process.nsdl_statement.DEMAT_STATEMENT_PERIOD_RE",
    "كاسبارسير_بروسيس_نسدل_ستاتيمينت_DEMAT_هيدير_RE": "casparser.process.nsdl_statement.DEMAT_HEADER_RE",
    "كاسبارسير_بروسيس_نسدل_ستاتيمينت_NSDL_CDSL_هولدينجس_RE": "casparser.process.nsdl_statement.NSDL_CDSL_HOLDINGS_RE",
    "كاسبارسير_بروسيس_نسدل_ستاتيمينت_NSDL_EQ_RE": "casparser.process.nsdl_statement.NSDL_EQ_RE",
    "كاسبارسير_بروسيس_نسدل_ستاتيمينت_NSDL_MF_RE": "casparser.process.nsdl_statement.NSDL_MF_RE",
    "كاسبارسير_بروسيس_نسدل_ستاتيمينت_NSDL_MF_هولدينجس_RE": "casparser.process.nsdl_statement.NSDL_MF_HOLDINGS_RE",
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

IMPORT_MODULES = ['casparser', 'casparser.analysis.gains', 'casparser.analysis.utils', 'casparser.cli', 'casparser.enums', 'casparser.exceptions', 'casparser.parsers', 'casparser.parsers.pdfminer', 'casparser.parsers.utils', 'casparser.process', 'casparser.process.cas_detailed', 'casparser.process.cas_summary', 'casparser.process.nsdl_statement', 'casparser.process.regex', 'casparser.process.utils', 'casparser.types']
IMPORT_CHECK = r"(?<![\w.])(?:casparser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CASPARSER_HELP = [
    "# casparser - مكتبة casparser — مكتبة casparser للغة APL للغة APL",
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
