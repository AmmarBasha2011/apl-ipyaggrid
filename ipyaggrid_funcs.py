"""مولّد تلقائياً — مكتبة ipyaggrid لـ APL.

مكتبة ipyaggrid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ipyaggrid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPYAGGRID_FUNCS = {
    "يبياجريد_بويلدير_بارامس_بويلدير_بارامس": "ipyaggrid.builder_params.BuilderParams",
    "يبياجريد_بويلدير_بارامس_بويلدير_بارامس_إلى_قاموس": "ipyaggrid.builder_params.BuilderParams.to_dict",
    "يبياجريد_بويلدير_بارامس_بويلدير_بارامس_بريبروسيس_ينبوت": "ipyaggrid.builder_params.BuilderParams.preprocess_input",
    "يبياجريد_بويلدير_بارامس_بويلدير_بارامس_برينت": "ipyaggrid.builder_params.BuilderParams.pprint",
    "يبياجريد_بويلدير_بارامس_بويلدير_بارامس_بويلد": "ipyaggrid.builder_params.BuilderParams.build",
    "يبياجريد_بويلدير_بارامس_بويلدير_بارامس_فاليد": "ipyaggrid.builder_params.BuilderParams.valid",
    "يبياجريد_جريد_جريد": "ipyaggrid.grid.Grid",
    "يبياجريد_جريد_جريد_احذف_سيليكتيد_روس": "ipyaggrid.grid.Grid.delete_selected_rows",
    "يبياجريد_جريد_جريد_جلب_جريد": "ipyaggrid.grid.Grid.get_grid",
    "يبياجريد_جريد_جريد_جلب_سيليكتيد_روس": "ipyaggrid.grid.Grid.get_selected_rows",
    "يبياجريد_جريد_جريد_جلب_سيليكتيد_كولومنس": "ipyaggrid.grid.Grid.get_selected_columns",
    "يبياجريد_جريد_جريد_حدّث_جريد_بيانات": "ipyaggrid.grid.Grid.update_grid_data",
    "يبياجريد_جريد_جريد_حدّث_سيلس": "ipyaggrid.grid.Grid.update_cells",
    "يبياجريد_جريد_جريد_شو_هيلبيرس": "ipyaggrid.grid.Grid.show_helpers",
    "يبياجريد_جريد_جريد_فرّغ": "ipyaggrid.grid.Grid.dump",
    "يبياجريد_جريد_جريد_يكسبورت": "ipyaggrid.grid.Grid.export",
    "يبياجريد_جريد_جريد_يكسبورت_هتمل": "ipyaggrid.grid.Grid.export_html",
    "يبياجريد_ديسبلي_يكسبورت_هتمل_كود": "ipyaggrid.display.export_html_code",
    "يبياجريد_فليكسبوكس_فليكسبوكس_ستاندارد_فليكسبوكس_ستاندارد": "ipyaggrid.flexbox.flexbox_standard.FlexboxStandard",
    "يبياجريد_فليكسبوكس_فليكسبوكس_كس_فليكسبوكس_CSS": "ipyaggrid.flexbox.flexbox_css.FlexboxCSS",
    "يبياجريد_فليكسبوكس_فليكسبوكس_كس_فليكسبوكس_CSS_بويلد_كس": "ipyaggrid.flexbox.flexbox_css.FlexboxCSS.build_css",
    "يبياجريد_فليكسبوكس_فليكسبوكس_كس_فليكسبوكس_CSS_هل_طول_حجم": "ipyaggrid.flexbox.flexbox_css.FlexboxCSS.is_length_size",
    "يبياجريد_فليكسبوكس_فليكسبوكس_كس_فليكسبوكس_CSS_هل_فاليد": "ipyaggrid.flexbox.flexbox_css.FlexboxCSS.is_valid",
    "يبياجريد_فليكسبوكس_فليكسبوكس_كس_فليكسبوكس_CSS_هيلب": "ipyaggrid.flexbox.flexbox_css.FlexboxCSS.help",
    "يبياجريد_كومونيتي_جريد": "ipyaggrid.community.Grid",
    "يبياجريد_وتيل_وتيل": "ipyaggrid.util.Util",
    "يبياجريد_وتيل_وتيل_أضف_فهرس_اس_كول": "ipyaggrid.util.Util.add_index_as_col",
    "يبياجريد_وتيل_وتيل_بريبار_سينجلينديكس_دف": "ipyaggrid.util.Util.prepare_singleindex_df",
    "يبياجريد_وتيل_وتيل_بريبار_مولتينديكس_دف": "ipyaggrid.util.Util.prepare_multiindex_df",
    "يبياجريد_وتيل_وتيل_بويلد_بيانات": "ipyaggrid.util.Util.build_data",
    "يبياجريد_وتيل_وتيل_بويلد_خيارات": "ipyaggrid.util.Util.build_options",
    "يبياجريد_وتيل_وتيل_بويلد_كس_روليس": "ipyaggrid.util.Util.build_css_rules",
    "يبياجريد_وتيل_وتيل_بويلد_كول_ديفس_فور_سي_كولس": "ipyaggrid.util.Util.build_colDefs_for_si_cols",
    "يبياجريد_وتيل_وتيل_بويلد_كول_ديفس_فور_مي_روس": "ipyaggrid.util.Util.build_colDefs_for_mi_rows",
    "يبياجريد_وتيل_وتيل_بويلد_كول_ديفس_فور_مي_كولس": "ipyaggrid.util.Util.build_colDefs_for_mi_cols",
    "يبياجريد_وتيل_وتيل_بيانات_إلى_جسون": "ipyaggrid.util.Util.data_to_json",
    "يبياجريد_وتيل_وتيل_بيانات_فروم_جسون": "ipyaggrid.util.Util.data_from_json",
    "يبياجريد_وتيل_وتيل_جسون_سيريال": "ipyaggrid.util.Util.json_serial",
    "يبياجريد_وتيل_وتيل_جلب_ليسينس": "ipyaggrid.util.Util.get_license",
    "يبياجريد_وتيل_وتيل_حدّث_كولومن_أنواع": "ipyaggrid.util.Util.update_columnTypes",
    "يبياجريد_وتيل_وتيل_حدّث_كولومن_ديفس": "ipyaggrid.util.Util.update_columnDefs",
    "يبياجريد_وتيل_وتيل_حمّل_ملف": "ipyaggrid.util.Util.load_file",
    "يبياجريد_وتيل_وتيل_خيارات_إلى_جسون": "ipyaggrid.util.Util.options_to_json",
    "يبياجريد_وتيل_وتيل_سانيتيز_ستروكت": "ipyaggrid.util.Util.sanitize_struct",
    "يبياجريد_وتيل_وتيل_سانيتيز_نص": "ipyaggrid.util.Util.sanitize_str",
    "يبياجريد_وتيل_وتيل_ستريب_كومينتس": "ipyaggrid.util.Util.strip_comments",
    "يبياجريد_وتيل_وتيل_سطّح_مي_رو_دف": "ipyaggrid.util.Util.flatten_mi_row_df",
    "يبياجريد_وتيل_وتيل_سطّح_مي_كول_دف": "ipyaggrid.util.Util.flatten_mi_col_df",
    "يبياجريد_وتيل_وتيل_سيتوب_مينو": "ipyaggrid.util.Util.setup_menu",
    "يبياجريد_وتيل_وتيل_كوريكت_دف_كول_اسم": "ipyaggrid.util.Util.correct_df_col_name",
    "يبياجريد_وتيل_وتيل_مولتي_خيارات_إلى_جسون": "ipyaggrid.util.Util.multi_options_to_json",
    "يبياجريد_وتيل_وتيل_هل_دف": "ipyaggrid.util.Util.is_df",
    "يبياجريد_وتيل_وتيل_هل_مولتينديكس_دف": "ipyaggrid.util.Util.is_multiindex_df",
    "يبياجريد_وتيل_وتيل_هل_مولتينديكس_رو_دف": "ipyaggrid.util.Util.is_multiindex_row_df",
    "يبياجريد_وتيل_وتيل_هل_مولتينديكس_كول_دف": "ipyaggrid.util.Util.is_multiindex_col_df",
    "يبياجريد_وتيل_وتيل_يمبليسيت_كولومن_ديفس": "ipyaggrid.util.Util.implicit_columnDefs",
    "يبياجريد_وتيل_وتيل_ينكود_ب_64": "ipyaggrid.util.Util.encode_b64",
}

IPYAGGRID_CONSTS = {
}

IMPORT_MODULES = ['ipyaggrid', 'ipyaggrid.builder_params', 'ipyaggrid.community', 'ipyaggrid.display', 'ipyaggrid.flexbox.flexbox_css', 'ipyaggrid.flexbox.flexbox_standard', 'ipyaggrid.grid', 'ipyaggrid.util']
IMPORT_CHECK = r"(?<![\w.])(?:ipyaggrid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPYAGGRID_HELP = [
    "# ipyaggrid - مكتبة ipyaggrid للغة APL",
]

_IPYAGGRID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipyaggrid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPYAGGRID_CONSTS:
        return IPYAGGRID_CONSTS[word]
    if word in IPYAGGRID_FUNCS:
        return IPYAGGRID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPYAGGRID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPYAGGRID_TOKEN.sub(_ipyaggrid_replace, text)
