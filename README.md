# مكتبة casparser للغة APL

مكتبة casparser للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `casparser`.

## التثبيت

```
عمار مكتبة تحميل casparser
```

أو من داخل مشروعك:

```apl
استورد casparser
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `casparser`، فلازم تكون متسطبة:

```
pip install casparser
```

## الكلمات اللي بتضيفها

**147 عنصراً عربياً** (الدوال: 101، الثوابت: 46).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاسبارسير_أنواع_CAS_بيانات` | `casparser.types.CASData` | دالة |
| `كاسبارسير_أنواع_NPS_اكاونت` | `casparser.types.NPSAccount` | دالة |
| `كاسبارسير_أنواع_NPS_ستشيم` | `casparser.types.NPSScheme` | دالة |
| `كاسبارسير_أنواع_NPS_ستشيم_فيكس_عشري` | `casparser.types.NPSScheme.fix_float` | دالة |
| `كاسبارسير_أنواع_بوند` | `casparser.types.Bond` | دالة |
| `كاسبارسير_أنواع_بوند_فيكس_عشري` | `casparser.types.Bond.fix_float` | دالة |
| `كاسبارسير_أنواع_ترانساكتيون_بيانات` | `casparser.types.TransactionData` | دالة |
| `كاسبارسير_أنواع_ترانساكتيون_بيانات_فيكس_عشري` | `casparser.types.TransactionData.fix_float` | دالة |
| `كاسبارسير_أنواع_ديمات_اكاونت` | `casparser.types.DematAccount` | دالة |
| `كاسبارسير_أنواع_ديمات_اكاونت_فيكس_عشري` | `casparser.types.DematAccount.fix_float` | دالة |
| `كاسبارسير_أنواع_ديمات_ونير` | `casparser.types.DematOwner` | دالة |
| `كاسبارسير_أنواع_ستاتيمينت_بيريود` | `casparser.types.StatementPeriod` | دالة |
| `كاسبارسير_أنواع_ستشيم` | `casparser.types.Scheme` | دالة |
| `كاسبارسير_أنواع_ستشيم_فالواتيون` | `casparser.types.SchemeValuation` | دالة |
| `كاسبارسير_أنواع_ستشيم_فالواتيون_فيكس_عشري` | `casparser.types.SchemeValuation.fix_float` | دالة |
| `كاسبارسير_أنواع_ستشيم_فيكس_عشري` | `casparser.types.Scheme.fix_float` | دالة |
| `كاسبارسير_أنواع_فوليو` | `casparser.types.Folio` | دالة |
| `كاسبارسير_أنواع_موتوال_فوند` | `casparser.types.MutualFund` | دالة |
| `كاسبارسير_أنواع_موتوال_فوند_فيكس_عشري` | `casparser.types.MutualFund.fix_float` | دالة |
| `كاسبارسير_أنواع_نسدلكاس_بيانات` | `casparser.types.NSDLCASData` | دالة |
| `كاسبارسير_أنواع_يكويتي` | `casparser.types.Equity` | دالة |
| `كاسبارسير_أنواع_يكويتي_فيكس_عشري` | `casparser.types.Equity.fix_float` | دالة |
| `كاسبارسير_أنواع_ينفيستور_معلومات` | `casparser.types.InvestorInfo` | دالة |
| `كاسبارسير_اناليسيس_جينس_FIFO_ونيتس` | `casparser.analysis.gains.FIFOUnits` | دالة |
| `كاسبارسير_اناليسيس_جينس_FIFO_ونيتس_بروسيس` | `casparser.analysis.gains.FIFOUnits.process` | دالة |
| `كاسبارسير_اناليسيس_جينس_FIFO_ونيتس_بوي` | `casparser.analysis.gains.FIFOUnits.buy` | دالة |
| `كاسبارسير_اناليسيس_جينس_FIFO_ونيتس_سيل` | `casparser.analysis.gains.FIFOUnits.sell` | دالة |
| `كاسبارسير_اناليسيس_جينس_FIFO_ونيتس_ميرج_ترانساكتيونس` | `casparser.analysis.gains.FIFOUnits.merge_transactions` | دالة |
| `كاسبارسير_اناليسيس_جينس_جلب_فوند_نوع` | `casparser.analysis.gains.get_fund_type` | دالة |
| `كاسبارسير_اناليسيس_جينس_جيفت_ينتري` | `casparser.analysis.gains.GiftEntry` | دالة |
| `كاسبارسير_اناليسيس_جينس_جيفت_ينتري_فروم_ترانساكتيون` | `casparser.analysis.gains.GiftEntry.from_transaction` | دالة |
| `كاسبارسير_اناليسيس_جينس_جين_ينتري` | `casparser.analysis.gains.GainEntry` | دالة |
| `كاسبارسير_اناليسيس_جينس_جين_ينتري_112_A` | `casparser.analysis.gains.GainEntry112A` | دالة |
| `كاسبارسير_اناليسيس_جينس_فوند` | `casparser.analysis.gains.Fund` | دالة |
| `كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت` | `casparser.analysis.gains.CapitalGainsReport` | دالة |
| `كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_بروسيس_بيانات` | `casparser.analysis.gains.CapitalGainsReport.process_data` | دالة |
| `كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جلب_جيفتس_كسف_بيانات` | `casparser.analysis.gains.CapitalGainsReport.get_gifts_csv_data` | دالة |
| `كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جلب_جينس_كسف_بيانات` | `casparser.analysis.gains.CapitalGainsReport.get_gains_csv_data` | دالة |
| `كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جلب_سوماري` | `casparser.analysis.gains.CapitalGainsReport.get_summary` | دالة |
| `كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جلب_سوماري_كسف_بيانات` | `casparser.analysis.gains.CapitalGainsReport.get_summary_csv_data` | دالة |
| `كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جلب_في_قائمة` | `casparser.analysis.gains.CapitalGainsReport.get_fy_list` | دالة |
| `كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جينيرات_112_ا` | `casparser.analysis.gains.CapitalGainsReport.generate_112a` | دالة |
| `كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_جينيرات_112_ا_كسف_بيانات` | `casparser.analysis.gains.CapitalGainsReport.generate_112a_csv_data` | دالة |
| `كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_كوارتيرلي_جينس` | `casparser.analysis.gains.CapitalGainsReport.quarterly_gains` | دالة |
| `كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_يملك_جيفتس` | `casparser.analysis.gains.CapitalGainsReport.has_gifts` | دالة |
| `كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_يملك_جينس` | `casparser.analysis.gains.CapitalGainsReport.has_gains` | دالة |
| `كاسبارسير_اناليسيس_جينس_كابيتال_جينس_ريبورت_يملك_خطأ` | `casparser.analysis.gains.CapitalGainsReport.has_error` | دالة |
| `كاسبارسير_اناليسيس_جينس_ميرجيد_ترانساكتيون` | `casparser.analysis.gains.MergedTransaction` | دالة |
| `كاسبارسير_اناليسيس_جينس_ميرجيد_ترانساكتيون_أضف` | `casparser.analysis.gains.MergedTransaction.add` | دالة |
| `كاسبارسير_اناليسيس_وتيلس_جلب_فين_سنة` | `casparser.analysis.utils.get_fin_year` | دالة |
| `كاسبارسير_اناليسيس_وتيلس_ناف_سيرتش` | `casparser.analysis.utils.nav_search` | دالة |
| `كاسبارسير_بارسيرس_اقرأ_كاس_بدف` | `casparser.parsers.read_cas_pdf` | دالة |
| `كاسبارسير_بارسيرس_باجيوبج_اتوم` | `casparser.parsers.pageobj.Atom` | دالة |
| `كاسبارسير_بارسيرس_باجيوبج_بلوك` | `casparser.parsers.pageobj.Block` | دالة |
| `كاسبارسير_بارسيرس_باجيوبج_بلوك_نص` | `casparser.parsers.pageobj.Block.text` | دالة |
| `كاسبارسير_بارسيرس_باجيوبج_بلوكس_فروم_اتومس` | `casparser.parsers.pageobj.blocks_from_atoms` | دالة |
| `كاسبارسير_بارسيرس_باجيوبج_سيل` | `casparser.parsers.pageobj.Cell` | دالة |
| `كاسبارسير_بارسيرس_باجيوبج_يكستراكت_اتومس` | `casparser.parsers.pageobj.extract_atoms` | دالة |
| `كاسبارسير_بارسيرس_باجيوبج_يكستراكت_بلوكس` | `casparser.parsers.pageobj.extract_blocks` | دالة |
| `كاسبارسير_بارسيرس_ديتيكت_ديتيكت_كاس_نوع` | `casparser.parsers.detect.detect_cas_type` | دالة |
| `كاسبارسير_بارسيرس_ديتيكت_ديتيكت_ملف_نوع` | `casparser.parsers.detect.detect_file_type` | دالة |
| `كاسبارسير_بارسيرس_كامس_ديتيليد_اسيجن_سيلس` | `casparser.parsers.cams_detailed.assign_cells` | دالة |
| `كاسبارسير_بارسيرس_كامس_ديتيليد_بارس` | `casparser.parsers.cams_detailed.parse` | دالة |
| `كاسبارسير_بارسيرس_كامس_ديتيليد_ديتيكت_تكسن_كولومنس` | `casparser.parsers.cams_detailed.detect_txn_columns` | دالة |
| `كاسبارسير_بارسيرس_كامس_ديتيليد_كولومن` | `casparser.parsers.cams_detailed.Column` | دالة |
| `كاسبارسير_بارسيرس_كامس_سوماري_اسيجن_سوماري_سيلس` | `casparser.parsers.cams_summary.assign_summary_cells` | دالة |
| `كاسبارسير_بارسيرس_كامس_سوماري_بارس` | `casparser.parsers.cams_summary.parse` | دالة |
| `كاسبارسير_بارسيرس_كامس_سوماري_ديتيكت_سوماري_كولومنس` | `casparser.parsers.cams_summary.detect_summary_columns` | دالة |
| `كاسبارسير_بارسيرس_كدسل_بارس_كدسل` | `casparser.parsers.cdsl.parse_cdsl` | دالة |
| `كاسبارسير_بارسيرس_نسدل_بارس_نسدل` | `casparser.parsers.nsdl.parse_nsdl` | دالة |
| `كاسبارسير_بارسيرس_وتيلس_كاس_2_جسون` | `casparser.parsers.utils.cas2json` | دالة |
| `كاسبارسير_بارسيرس_وتيلس_كاس_2_كسف` | `casparser.parsers.utils.cas2csv` | دالة |
| `كاسبارسير_بارسيرس_وتيلس_كاس_2_كسف_سوماري` | `casparser.parsers.utils.cas2csv_summary` | دالة |
| `كاسبارسير_بارسيرس_وتيلس_هل_أغلق` | `casparser.parsers.utils.is_close` | دالة |
| `كاسبارسير_بارسيرس_يكستراكت_باج` | `casparser.parsers.extract.Page` | دالة |
| `كاسبارسير_بارسيرس_يكستراكت_حرف` | `casparser.parsers.extract.Char` | دالة |
| `كاسبارسير_بارسيرس_يكستراكت_سطر` | `casparser.parsers.extract.Line` | دالة |
| `كاسبارسير_بارسيرس_يكستراكت_يكستراكت_باجيس` | `casparser.parsers.extract.extract_pages` | دالة |
| `كاسبارسير_كلي_برينت_جيفتس` | `casparser.cli.print_gifts` | دالة |
| `كاسبارسير_كلي_برينت_جينس` | `casparser.cli.print_gains` | دالة |
| `كاسبارسير_كلي_برينت_سوماري` | `casparser.cli.print_summary` | دالة |
| `كاسبارسير_كلي_برينت_كوارتيرلي` | `casparser.cli.print_quarterly` | دالة |
| `كاسبارسير_كلي_برينت_نسدل` | `casparser.cli.print_nsdl` | دالة |
| `كاسبارسير_كلي_جلب_كولور` | `casparser.cli.get_color` | دالة |
| `كاسبارسير_كلي_ساف_جينس_112_ا` | `casparser.cli.save_gains_112a` | دالة |
| `كاسبارسير_كلي_فاليدات_في` | `casparser.cli.validate_fy` | دالة |
| `كاسبارسير_كلي_فورمات_INR` | `casparser.cli.formatINR` | دالة |
| `كاسبارسير_كلي_فورمات_رقم` | `casparser.cli.format_number` | دالة |
| `كاسبارسير_يكسيبتيونس_CAS_بارس_خطأ` | `casparser.exceptions.CASParseError` | دالة |
| `كاسبارسير_يكسيبتيونس_CAS_ينتيجريتي_خطأ` | `casparser.exceptions.CASIntegrityError` | دالة |
| `كاسبارسير_يكسيبتيونس_بارسير_استثناء` | `casparser.exceptions.ParserException` | دالة |
| `كاسبارسير_يكسيبتيونس_جينس_خطأ` | `casparser.exceptions.GainsError` | دالة |
| `كاسبارسير_يكسيبتيونس_هيدير_بارس_خطأ` | `casparser.exceptions.HeaderParseError` | دالة |
| `كاسبارسير_يكسيبتيونس_ينكوريكت_باسورد_خطأ` | `casparser.exceptions.IncorrectPasswordError` | دالة |
| `كاسبارسير_يكسيبتيونس_ينكومبليت_CAS_خطأ` | `casparser.exceptions.IncompleteCASError` | دالة |
| `كاسبارسير_ينومس_CAS_ملف_نوع` | `casparser.enums.CASFileType` | دالة |
| `كاسبارسير_ينومس_اوتو_ينوم` | `casparser.enums.AutoEnum` | دالة |
| `كاسبارسير_ينومس_ترانساكتيون_نوع` | `casparser.enums.TransactionType` | دالة |
| `كاسبارسير_ينومس_جين_نوع` | `casparser.enums.GainType` | دالة |
| `كاسبارسير_ينومس_فوند_نوع` | `casparser.enums.FundType` | دالة |
| `كاسبارسير_ينومس_ملف_نوع` | `casparser.enums.FileType` | دالة |
| `كاسبارسير_TYPE_تشيكينج` | `casparser.TYPE_CHECKING` | ثابت |
| `كاسبارسير_اناليسيس_جينس_ROUND_HALF_UP` | `casparser.analysis.gains.ROUND_HALF_UP` | ثابت |
| `كاسبارسير_اناليسيس_جينس_ترانسفير_COL_FY_START_YEAR` | `casparser.analysis.gains.TRANSFER_COL_FY_START_YEAR` | ثابت |
| `كاسبارسير_اناليسيس_جينس_كونسوليداتيد_AE_FROM_FY_START_YEAR` | `casparser.analysis.gains.CONSOLIDATED_AE_FROM_FY_START_YEAR` | ثابت |
| `كاسبارسير_اناليسيس_جينس_كونسوليداتيد_AE_ISIN` | `casparser.analysis.gains.CONSOLIDATED_AE_ISIN` | ثابت |
| `كاسبارسير_اناليسيس_جينس_كونسوليداتيد_AE_NAME` | `casparser.analysis.gains.CONSOLIDATED_AE_NAME` | ثابت |
| `كاسبارسير_بارسيرس_باجيوبج_LEFT_EDGE_X` | `casparser.parsers.pageobj.LEFT_EDGE_X` | ثابت |
| `كاسبارسير_بارسيرس_باجيوبج_SOFT_هيفين` | `casparser.parsers.pageobj.SOFT_HYPHEN` | ثابت |
| `كاسبارسير_بارسيرس_باجيوبج_STRIP_فيرتيكال_GAP` | `casparser.parsers.pageobj.STRIP_VERTICAL_GAP` | ثابت |
| `كاسبارسير_بارسيرس_باجيوبج_X_LEFT_TOL` | `casparser.parsers.pageobj.X_LEFT_TOL` | ثابت |
| `كاسبارسير_بارسيرس_باجيوبج_Y_BLOCK_TOL` | `casparser.parsers.pageobj.Y_BLOCK_TOL` | ثابت |
| `كاسبارسير_بارسيرس_باجيوبج_Y_LINE_TOL` | `casparser.parsers.pageobj.Y_LINE_TOL` | ثابت |
| `كاسبارسير_بارسيرس_باجيوبج_سينتير_LEFT_ALIGN_TOL` | `casparser.parsers.pageobj.CENTER_LEFT_ALIGN_TOL` | ثابت |
| `كاسبارسير_بارسيرس_كامس_ديتيليد_TXN_MIN_HITS` | `casparser.parsers.cams_detailed.TXN_MIN_HITS` | ثابت |
| `كاسبارسير_بارسيرس_كامس_ديتيليد_كونتينواتيون_MAX_GAP` | `casparser.parsers.cams_detailed.CONTINUATION_MAX_GAP` | ثابت |
| `كاسبارسير_بارسيرس_كامس_ديتيليد_نوميريك_ZONE_WIDTH` | `casparser.parsers.cams_detailed.NUMERIC_ZONE_WIDTH` | ثابت |
| `كاسبارسير_بارسيرس_كامس_ديتيليد_هيدير_نافذة_Y` | `casparser.parsers.cams_detailed.HEADER_WINDOW_Y` | ثابت |
| `كاسبارسير_بارسيرس_كامس_سوماري_سوماري_MIN_HITS` | `casparser.parsers.cams_summary.SUMMARY_MIN_HITS` | ثابت |
| `كاسبارسير_بارسيرس_كامس_سوماري_كسكلوستير_GAP` | `casparser.parsers.cams_summary.XCLUSTER_GAP` | ثابت |
| `كاسبارسير_بارسيرس_كامس_سوماري_نوميريك_WIDTH` | `casparser.parsers.cams_summary.NUMERIC_WIDTH` | ثابت |
| `كاسبارسير_بارسيرس_كامس_سوماري_هيدير_نافذة_Y` | `casparser.parsers.cams_summary.HEADER_WINDOW_Y` | ثابت |
| `كاسبارسير_بارسيرس_كدسل_NPS_ستشيم_ماركير` | `casparser.parsers.cdsl.NPS_SCHEME_MARKER` | ثابت |
| `كاسبارسير_بارسيرس_نسدل_UNITS_كلوستير_X_EPS` | `casparser.parsers.nsdl.UNITS_CLUSTER_X_EPS` | ثابت |
| `كاسبارسير_بارسيرس_نسدل_VALUE_COL_X_EPS` | `casparser.parsers.nsdl.VALUE_COL_X_EPS` | ثابت |
| `كاسبارسير_بارسيرس_يكستراكت_X_وفيرلي_MIN_FRAC` | `casparser.parsers.extract.X_OVERLAY_MIN_FRAC` | ثابت |
| `كاسبارسير_بارسيرس_يكستراكت_Y_TOL` | `casparser.parsers.extract.Y_TOL` | ثابت |
| `كاسبارسير_بارسيرس_يكستراكت_Y_وفيرلي_MIN_وفسيت` | `casparser.parsers.extract.Y_OVERLAY_MIN_OFFSET` | ثابت |
| `كاسبارسير_بارسيرس_يكستراكت_Y_وفيرلي_ROW_TOL` | `casparser.parsers.extract.Y_OVERLAY_ROW_TOL` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_GIFT_IN` | `casparser.enums.TransactionType.GIFT_IN` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_GIFT_OUT` | `casparser.enums.TransactionType.GIFT_OUT` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_MISC` | `casparser.enums.TransactionType.MISC` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_STAMP_DUTY_TAX` | `casparser.enums.TransactionType.STAMP_DUTY_TAX` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_STT_TAX` | `casparser.enums.TransactionType.STT_TAX` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_TDS_TAX` | `casparser.enums.TransactionType.TDS_TAX` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_بورتشاس` | `casparser.enums.TransactionType.PURCHASE` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_بورتشاس_SIP` | `casparser.enums.TransactionType.PURCHASE_SIP` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_ديفيديند_بياوت` | `casparser.enums.TransactionType.DIVIDEND_PAYOUT` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_ديفيديند_رينفيست` | `casparser.enums.TransactionType.DIVIDEND_REINVEST` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_ريديمبتيون` | `casparser.enums.TransactionType.REDEMPTION` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_ريفيرسال` | `casparser.enums.TransactionType.REVERSAL` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_سويتش_IN` | `casparser.enums.TransactionType.SWITCH_IN` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_سويتش_IN_ميرجير` | `casparser.enums.TransactionType.SWITCH_IN_MERGER` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_سويتش_OUT` | `casparser.enums.TransactionType.SWITCH_OUT` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_سويتش_OUT_ميرجير` | `casparser.enums.TransactionType.SWITCH_OUT_MERGER` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_سيجريجاتيون` | `casparser.enums.TransactionType.SEGREGATION` | ثابت |
| `كاسبارسير_ينومس_ترانساكتيون_نوع_ونكنون` | `casparser.enums.TransactionType.UNKNOWN` | ثابت |
