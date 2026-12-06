"""مولّد تلقائياً — مكتبة flox لـ APL.

مكتبة flox — مكتبة flox للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flox، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLOX_FUNCS = {
    "فلوكس_اجريجات_سبارس_متوسط": "flox.aggregate_sparse.mean",
    "فلوكس_اجريجات_سبارس_ناناد": "flox.aggregate_sparse.nanadd",
    "فلوكس_اجريجات_سبارس_نانلين": "flox.aggregate_sparse.nanlen",
    "فلوكس_اجريجات_سبارس_نانمين": "flox.aggregate_sparse.nanmean",
    "فلوكس_اجريجات_فلوكس_فيل": "flox.aggregate_flox.ffill",
    "فلوكس_اجريجات_فلوكس_كوانتيل": "flox.aggregate_flox.quantile_",
    "فلوكس_اجريجات_فلوكس_متوسط": "flox.aggregate_flox.mean",
    "فلوكس_اجريجات_فلوكس_مجموع_من_سكواريس": "flox.aggregate_flox.sum_of_squares",
    "فلوكس_اجريجات_فلوكس_نانسوم_من_سكواريس": "flox.aggregate_flox.nansum_of_squares",
    "فلوكس_اجريجات_فلوكس_نانلين": "flox.aggregate_flox.nanlen",
    "فلوكس_اجريجات_فلوكس_نانمين": "flox.aggregate_flox.nanmean",
    "فلوكس_اجريجات_نبج_كوانتيل": "flox.aggregate_npg.quantile",
    "فلوكس_اجريجات_نبج_مجموع_من_سكواريس": "flox.aggregate_npg.sum_of_squares",
    "فلوكس_اجريجات_نبج_نانبرود": "flox.aggregate_npg.nanprod",
    "فلوكس_اجريجات_نبج_نانسوم": "flox.aggregate_npg.nansum",
    "فلوكس_اجريجات_نبج_نانسوم_من_سكواريس": "flox.aggregate_npg.nansum_of_squares",
    "فلوكس_اجريجات_نبج_نانكوانتيل": "flox.aggregate_npg.nanquantile",
    "فلوكس_اجريجات_نبج_نانمود": "flox.aggregate_npg.nanmode",
    "فلوكس_اجريجات_نبج_نانميديان": "flox.aggregate_npg.nanmedian",
    "فلوكس_اجريجات_نبج_نمط": "flox.aggregate_npg.mode",
    "فلوكس_اجريجات_نبج_نمط_2": "flox.aggregate_npg.mode_",
    "فلوكس_اجريجات_نبج_وسيط": "flox.aggregate_npg.median",
    "فلوكس_اجريجات_نومباج_نانستد": "flox.aggregate_numbagg.nanstd",
    "فلوكس_اجريجات_نومباج_نانفار": "flox.aggregate_numbagg.nanvar",
    "فلوكس_اجريجات_نومباج_نانلين": "flox.aggregate_numbagg.nanlen",
    "فلوكس_اجريجاتيونس_اج_دتيب": "flox.aggregations.AggDtype",
    "فلوكس_اجريجاتيونس_اج_دتيب_ينيت": "flox.aggregations.AggDtypeInit",
    "فلوكس_اجريجاتيونس_اجريجاتيون": "flox.aggregations.Aggregation",
    "فلوكس_اجريجاتيونس_اجريجاتيون_جديد_ديمس": "flox.aggregations.Aggregation.new_dims",
    "فلوكس_اجريجاتيونس_اجريجاتيون_نوم_جديد_فيكتور_ديمس": "flox.aggregations.Aggregation.num_new_vector_dims",
    "فلوكس_اجريجاتيونس_ارجريدوك_بريبروسيس": "flox.aggregations.argreduce_preprocess",
    "فلوكس_اجريجاتيونس_اعكس": "flox.aggregations.reverse",
    "فلوكس_اجريجاتيونس_اليجنيد_اريس": "flox.aggregations.AlignedArrays",
    "فلوكس_اجريجاتيونس_اليجنيد_اريس_آخر": "flox.aggregations.AlignedArrays.last",
    "فلوكس_اجريجاتيونس_جلب_نبج_اجريجاتيون": "flox.aggregations.get_npg_aggregation",
    "فلوكس_اجريجاتيونس_جينيريك_اجريجات": "flox.aggregations.generic_aggregate",
    "فلوكس_اجريجاتيونس_ديم": "flox.aggregations.Dim",
    "فلوكس_اجريجاتيونس_ديم_حجم": "flox.aggregations.Dim.size",
    "فلوكس_اجريجاتيونس_ديم_هل_سكالار": "flox.aggregations.Dim.is_scalar",
    "فلوكس_اجريجاتيونس_ريتورنس_يمبتي_صف": "flox.aggregations.returns_empty_tuple",
    "فلوكس_اجريجاتيونس_سكان": "flox.aggregations.Scan",
    "فلوكس_اجريجاتيونس_سكان_بيناري_وب": "flox.aggregations.scan_binary_op",
    "فلوكس_اجريجاتيونس_سكان_حالة": "flox.aggregations.ScanState",
    "فلوكس_اجريجاتيونس_كوانتيل_جديد_ديمس_فونك": "flox.aggregations.quantile_new_dims_func",
    "فلوكس_اجريجاتيونس_كونكاتينات": "flox.aggregations.concatenate",
    "فلوكس_داسك_اري_وبس_بارتيال_ريدوك": "flox.dask_array_ops.partial_reduce",
    "فلوكس_فيسواليز_جلب_كولورماب": "flox.visualize.get_colormap",
    "فلوكس_فيسواليز_دراو_ميش": "flox.visualize.draw_mesh",
    "فلوكس_فيسواليز_فاكتوريز_كوهورتس": "flox.visualize.factorize_cohorts",
    "فلوكس_فيسواليز_فيسواليز_جراوبس_1_د": "flox.visualize.visualize_groups_1d",
    "فلوكس_فيسواليز_فيسواليز_جراوبس_2_د": "flox.visualize.visualize_groups_2d",
    "فلوكس_فيسواليز_فيسواليز_كوهورتس_2_د": "flox.visualize.visualize_cohorts_2d",
    "فلوكس_كساري_ريتشونك_فور_بلوكويس": "flox.xarray.rechunk_for_blockwise",
    "فلوكس_كساري_ريتشونك_فور_كوهورتس": "flox.xarray.rechunk_for_cohorts",
    "فلوكس_كساري_كساري_ريدوك": "flox.xarray.xarray_reduce",
    "فلوكس_كسردتيبيس_جلب_بوس_ينفينيتي": "flox.xrdtypes.get_pos_infinity",
    "فلوكس_كسردتيبيس_جلب_فيل_قيمة": "flox.xrdtypes.get_fill_value",
    "فلوكس_كسردتيبيس_جلب_نيج_ينفينيتي": "flox.xrdtypes.get_neg_infinity",
    "فلوكس_كسردتيبيس_دائماً_جريتير_ثان": "flox.xrdtypes.AlwaysGreaterThan",
    "فلوكس_كسردتيبيس_دائماً_ليس_ثان": "flox.xrdtypes.AlwaysLessThan",
    "فلوكس_كسردتيبيس_ميب_بروموت": "flox.xrdtypes.maybe_promote",
    "فلوكس_كسردتيبيس_هل_تاريخ_ووقت_ليك": "flox.xrdtypes.is_datetime_like",
    "فلوكس_كسروتيلس_اساري": "flox.xrutils.asarray",
    "فلوكس_كسروتيلس_بد_فرق_زمني_إلى_عشري": "flox.xrutils.pd_timedelta_to_float",
    "فلوكس_كسروتيلس_بي_فرق_زمني_إلى_عشري": "flox.xrutils.py_timedelta_to_float",
    "فلوكس_كسروتيلس_تاريخ_ووقت_إلى_نوميريك": "flox.xrutils.datetime_to_numeric",
    "فلوكس_كسروتيلس_ريبر_وبجيكت": "flox.xrutils.ReprObject",
    "فلوكس_كسروتيلس_فرق_زمني_إلى_نوميريك": "flox.xrutils.timedelta_to_numeric",
    "فلوكس_كسروتيلس_مودول_افيلابل": "flox.xrutils.module_available",
    "فلوكس_كسروتيلس_نانفيرست": "flox.xrutils.nanfirst",
    "فلوكس_كسروتيلس_نانلاست": "flox.xrutils.nanlast",
    "فلوكس_كسروتيلس_نب_فرق_زمني_64_إلى_عشري": "flox.xrutils.np_timedelta64_to_float",
    "فلوكس_كسروتيلس_نوتنول": "flox.xrutils.notnull",
    "فلوكس_كسروتيلس_هل_داسك_كوليكتيون": "flox.xrutils.is_dask_collection",
    "فلوكس_كسروتيلس_هل_دوك_اري": "flox.xrutils.is_duck_array",
    "فلوكس_كسروتيلس_هل_دوك_داسك_اري": "flox.xrutils.is_duck_dask_array",
    "فلوكس_كسروتيلس_هل_دوك_كوبيد_اري": "flox.xrutils.is_duck_cubed_array",
    "فلوكس_كسروتيلس_هل_سكالار": "flox.xrutils.is_scalar",
    "فلوكس_كسروتيلس_هل_مقطّع_اري": "flox.xrutils.is_chunked_array",
    "فلوكس_كسروتيلس_يسنول": "flox.xrutils.isnull",
    "فلوكس_كور_جد_جمّع_كوهورتس": "flox.core.find_group_cohorts",
    "فلوكس_كور_جراوبي_ريدوك": "flox.core.groupby_reduce",
    "فلوكس_كور_جراوبي_سكان": "flox.core.groupby_scan",
    "فلوكس_كور_داسك_جراوبي_اج": "flox.core.dask_groupby_agg",
    "فلوكس_كور_داسك_جراوبي_سكان": "flox.core.dask_groupby_scan",
    "فلوكس_كور_ريتشونك_فور_بلوكويس": "flox.core.rechunk_for_blockwise",
    "فلوكس_كور_ريتشونك_فور_كوهورتس": "flox.core.rechunk_for_cohorts",
    "فلوكس_كور_رينديكس": "flox.core.reindex_",
    "فلوكس_كور_رينديكس_اري_نوع": "flox.core.ReindexArrayType",
    "فلوكس_كور_رينديكس_اري_نوع_هل_سام_نوع": "flox.core.ReindexArrayType.is_same_type",
    "فلوكس_كور_رينديكس_بيداتا_سبارس_كو": "flox.core.reindex_pydata_sparse_coo",
    "فلوكس_كور_رينديكس_ستراتيجي": "flox.core.ReindexStrategy",
    "فلوكس_كور_رينديكس_ستراتيجي_جلب_داسك_ميتا": "flox.core.ReindexStrategy.get_dask_meta",
    "فلوكس_كور_رينديكس_ستراتيجي_ضبط_بلوكويس_فور_نومبي": "flox.core.ReindexStrategy.set_blockwise_for_numpy",
    "فلوكس_كور_رينديكس_نومبي": "flox.core.reindex_numpy",
    "فلوكس_كور_رينديكس_ينتيرميدياتيس": "flox.core.reindex_intermediates",
    "فلوكس_كور_سليسيس_فروم_تشونكس": "flox.core.slices_from_chunks",
    "فلوكس_كور_سوبسيت_إلى_بلوكس": "flox.core.subset_to_blocks",
    "فلوكس_كور_عامل_بروبس": "flox.core.FactorProps",
    "فلوكس_كور_فاكتوريز": "flox.core.factorize_",
    "فلوكس_كور_فاكتوريز_كوارجس": "flox.core.FactorizeKwargs",
    "فلوكس_كور_كوبيد_جراوبي_اج": "flox.core.cubed_groupby_agg",
    "فلوكس_كور_ليستيفي_جراوبس": "flox.core.listify_groups",
    "فلوكس_كور_مجمّع_ريدوك": "flox.core.grouped_reduce",
    "فلوكس_كور_مقطع_ارجريدوك": "flox.core.chunk_argreduce",
    "فلوكس_كور_مقطع_ريدوك": "flox.core.chunk_reduce",
    "فلوكس_كور_مقطع_سكان": "flox.core.chunk_scan",
    "فلوكس_كور_هل_نانلين": "flox.core.is_nanlen",
    "فلوكس_كور_وفسيت_لابيلس": "flox.core.offset_labels",
    "فلوكس_كور_يدينتيتي": "flox.core.identity",
    "فلوكس_ليب_اري_لير": "flox.lib.ArrayLayer",
    "فلوكس_ليب_اري_لير_إلى_اري": "flox.lib.ArrayLayer.to_array",
}

FLOX_CONSTS = {
    "فلوكس_اجريجات_نومباج_نومباج_سوبورتس_DDOF": "flox.aggregate_numbagg.NUMBAGG_SUPPORTS_DDOF",
    "فلوكس_اجريجاتيونس_TYPE_تشيكينج": "flox.aggregations.TYPE_CHECKING",
    "فلوكس_كساري_TYPE_تشيكينج": "flox.xarray.TYPE_CHECKING",
    "فلوكس_كور_DUMMY_AXIS": "flox.core.DUMMY_AXIS",
    "فلوكس_كور_HAS_سبارس": "flox.core.HAS_SPARSE",
    "فلوكس_كور_HAS_نومباج": "flox.core.HAS_NUMBAGG",
    "فلوكس_كور_TYPE_تشيكينج": "flox.core.TYPE_CHECKING",
}

IMPORT_MODULES = ['flox', 'flox.aggregate_flox', 'flox.aggregate_npg', 'flox.aggregate_numbagg', 'flox.aggregate_sparse', 'flox.aggregations', 'flox.core', 'flox.dask_array_ops', 'flox.lib', 'flox.visualize', 'flox.xarray', 'flox.xrdtypes', 'flox.xrutils']
IMPORT_CHECK = r"(?<![\w.])(?:flox)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLOX_HELP = [
    "# flox - مكتبة flox — مكتبة flox للغة APL للغة APL",
]

_FLOX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flox_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLOX_CONSTS:
        return FLOX_CONSTS[word]
    if word in FLOX_FUNCS:
        return FLOX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLOX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLOX_TOKEN.sub(_flox_replace, text)
