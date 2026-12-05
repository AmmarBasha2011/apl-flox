# مكتبة flox للغة APL

مكتبة flox للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flox`.

## التثبيت

```
عمار مكتبة تحميل flox
```

أو من داخل مشروعك:

```apl
استورد flox
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flox`، فلازم تكون متسطبة:

```
pip install flox
```

## الكلمات اللي بتضيفها

**135 عنصراً عربياً** (الدوال: 118، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فلوكس_أنواع_عامل_بروبس` | `flox.types.FactorProps` | دالة |
| `فلوكس_أنواع_فاكتوريز_كوارجس` | `flox.types.FactorizeKwargs` | دالة |
| `فلوكس_اجريجات_فلوكس_فيل` | `flox.aggregate_flox.ffill` | دالة |
| `فلوكس_اجريجات_فلوكس_كوانتيل` | `flox.aggregate_flox.quantile_` | دالة |
| `فلوكس_اجريجات_فلوكس_متوسط` | `flox.aggregate_flox.mean` | دالة |
| `فلوكس_اجريجات_فلوكس_مجموع_من_سكواريس` | `flox.aggregate_flox.sum_of_squares` | دالة |
| `فلوكس_اجريجات_فلوكس_نانسوم_من_سكواريس` | `flox.aggregate_flox.nansum_of_squares` | دالة |
| `فلوكس_اجريجات_فلوكس_نانلين` | `flox.aggregate_flox.nanlen` | دالة |
| `فلوكس_اجريجات_فلوكس_نانمين` | `flox.aggregate_flox.nanmean` | دالة |
| `فلوكس_اجريجات_نبج_كوانتيل` | `flox.aggregate_npg.quantile` | دالة |
| `فلوكس_اجريجات_نبج_مجموع_من_سكواريس` | `flox.aggregate_npg.sum_of_squares` | دالة |
| `فلوكس_اجريجات_نبج_نانبرود` | `flox.aggregate_npg.nanprod` | دالة |
| `فلوكس_اجريجات_نبج_نانسوم` | `flox.aggregate_npg.nansum` | دالة |
| `فلوكس_اجريجات_نبج_نانسوم_من_سكواريس` | `flox.aggregate_npg.nansum_of_squares` | دالة |
| `فلوكس_اجريجات_نبج_نانكوانتيل` | `flox.aggregate_npg.nanquantile` | دالة |
| `فلوكس_اجريجات_نبج_نانمود` | `flox.aggregate_npg.nanmode` | دالة |
| `فلوكس_اجريجات_نبج_نانميديان` | `flox.aggregate_npg.nanmedian` | دالة |
| `فلوكس_اجريجات_نبج_نمط` | `flox.aggregate_npg.mode` | دالة |
| `فلوكس_اجريجات_نبج_نمط_2` | `flox.aggregate_npg.mode_` | دالة |
| `فلوكس_اجريجات_نبج_وسيط` | `flox.aggregate_npg.median` | دالة |
| `فلوكس_اجريجاتيونس_اج_دتيب` | `flox.aggregations.AggDtype` | دالة |
| `فلوكس_اجريجاتيونس_اج_دتيب_ينيت` | `flox.aggregations.AggDtypeInit` | دالة |
| `فلوكس_اجريجاتيونس_اجريجاتيون` | `flox.aggregations.Aggregation` | دالة |
| `فلوكس_اجريجاتيونس_اجريجاتيون_جديد_ديمس` | `flox.aggregations.Aggregation.new_dims` | دالة |
| `فلوكس_اجريجاتيونس_اجريجاتيون_نوم_جديد_فيكتور_ديمس` | `flox.aggregations.Aggregation.num_new_vector_dims` | دالة |
| `فلوكس_اجريجاتيونس_ارجريدوك_بريبروسيس` | `flox.aggregations.argreduce_preprocess` | دالة |
| `فلوكس_اجريجاتيونس_اعكس` | `flox.aggregations.reverse` | دالة |
| `فلوكس_اجريجاتيونس_اليجنيد_اريس` | `flox.aggregations.AlignedArrays` | دالة |
| `فلوكس_اجريجاتيونس_اليجنيد_اريس_آخر` | `flox.aggregations.AlignedArrays.last` | دالة |
| `فلوكس_اجريجاتيونس_بلوكويس_ور_نومبي_فار` | `flox.aggregations.blockwise_or_numpy_var` | دالة |
| `فلوكس_اجريجاتيونس_جلب_نبج_اجريجاتيون` | `flox.aggregations.get_npg_aggregation` | دالة |
| `فلوكس_اجريجاتيونس_جينيريك_اجريجات` | `flox.aggregations.generic_aggregate` | دالة |
| `فلوكس_اجريجاتيونس_ديم` | `flox.aggregations.Dim` | دالة |
| `فلوكس_اجريجاتيونس_ديم_حجم` | `flox.aggregations.Dim.size` | دالة |
| `فلوكس_اجريجاتيونس_ديم_هل_سكالار` | `flox.aggregations.Dim.is_scalar` | دالة |
| `فلوكس_اجريجاتيونس_ريتورنس_يمبتي_صف` | `flox.aggregations.returns_empty_tuple` | دالة |
| `فلوكس_اجريجاتيونس_سكان` | `flox.aggregations.Scan` | دالة |
| `فلوكس_اجريجاتيونس_سكان_بيناري_وب` | `flox.aggregations.scan_binary_op` | دالة |
| `فلوكس_اجريجاتيونس_سكان_حالة` | `flox.aggregations.ScanState` | دالة |
| `فلوكس_اجريجاتيونس_فار_مقطع` | `flox.aggregations.var_chunk` | دالة |
| `فلوكس_اجريجاتيونس_كوانتيل_جديد_ديمس_فونك` | `flox.aggregations.quantile_new_dims_func` | دالة |
| `فلوكس_اجريجاتيونس_كونكاتينات` | `flox.aggregations.concatenate` | دالة |
| `فلوكس_اجريجاتيونس_هل_سوبورتيد_اجريجاتيون` | `flox.aggregations.is_supported_aggregation` | دالة |
| `فلوكس_اجريجاتيونس_هل_فار_مقطع_ريدوكتيون` | `flox.aggregations.is_var_chunk_reduction` | دالة |
| `فلوكس_خيارات_ضبط_خيارات` | `flox.options.set_options` | دالة |
| `فلوكس_داسك_داسك_جراوبي_اج` | `flox.dask.dask_groupby_agg` | دالة |
| `فلوكس_داسك_داسك_جراوبي_سكان` | `flox.dask.dask_groupby_scan` | دالة |
| `فلوكس_داسك_رينديكس_ينتيرميدياتيس` | `flox.dask.reindex_intermediates` | دالة |
| `فلوكس_داسك_سوبسيت_إلى_بلوكس` | `flox.dask.subset_to_blocks` | دالة |
| `فلوكس_داسك_ليستيفي_جراوبس` | `flox.dask.listify_groups` | دالة |
| `فلوكس_ريتشونك_ريتشونك_فور_بلوكويس` | `flox.rechunk.rechunk_for_blockwise` | دالة |
| `فلوكس_ريتشونك_ريتشونك_فور_كوهورتس` | `flox.rechunk.rechunk_for_cohorts` | دالة |
| `فلوكس_رينديكس_رينديكس` | `flox.reindex.reindex_` | دالة |
| `فلوكس_رينديكس_رينديكس_اري_نوع` | `flox.reindex.ReindexArrayType` | دالة |
| `فلوكس_رينديكس_رينديكس_اري_نوع_هل_سام_نوع` | `flox.reindex.ReindexArrayType.is_same_type` | دالة |
| `فلوكس_رينديكس_رينديكس_بيداتا_سبارس_كو` | `flox.reindex.reindex_pydata_sparse_coo` | دالة |
| `فلوكس_رينديكس_رينديكس_ستراتيجي` | `flox.reindex.ReindexStrategy` | دالة |
| `فلوكس_رينديكس_رينديكس_ستراتيجي_جلب_داسك_ميتا` | `flox.reindex.ReindexStrategy.get_dask_meta` | دالة |
| `فلوكس_رينديكس_رينديكس_ستراتيجي_ضبط_بلوكويس_فور_نومبي` | `flox.reindex.ReindexStrategy.set_blockwise_for_numpy` | دالة |
| `فلوكس_رينديكس_رينديكس_نومبي` | `flox.reindex.reindex_numpy` | دالة |
| `فلوكس_سكان_جراوبي_سكان` | `flox.scan.groupby_scan` | دالة |
| `فلوكس_سكان_مجمّع_ريدوك` | `flox.scan.grouped_reduce` | دالة |
| `فلوكس_سكان_مقطع_سكان` | `flox.scan.chunk_scan` | دالة |
| `فلوكس_فاكتوريز_فاكتوريز` | `flox.factorize.factorize_` | دالة |
| `فلوكس_فاكتوريز_وفسيت_لابيلس` | `flox.factorize.offset_labels` | دالة |
| `فلوكس_فيسواليز_جلب_كولورماب` | `flox.visualize.get_colormap` | دالة |
| `فلوكس_فيسواليز_دراو_ميش` | `flox.visualize.draw_mesh` | دالة |
| `فلوكس_فيسواليز_فاكتوريز_كوهورتس` | `flox.visualize.factorize_cohorts` | دالة |
| `فلوكس_فيسواليز_فيسواليز_جراوبس_1_د` | `flox.visualize.visualize_groups_1d` | دالة |
| `فلوكس_فيسواليز_فيسواليز_جراوبس_2_د` | `flox.visualize.visualize_groups_2d` | دالة |
| `فلوكس_فيسواليز_فيسواليز_كوهورتس_2_د` | `flox.visualize.visualize_cohorts_2d` | دالة |
| `فلوكس_كساري_ريتشونك_فور_بلوكويس` | `flox.xarray.rechunk_for_blockwise` | دالة |
| `فلوكس_كساري_ريتشونك_فور_كوهورتس` | `flox.xarray.rechunk_for_cohorts` | دالة |
| `فلوكس_كساري_كساري_ريدوك` | `flox.xarray.xarray_reduce` | دالة |
| `فلوكس_كسردتيبيس_جلب_بوس_ينفينيتي` | `flox.xrdtypes.get_pos_infinity` | دالة |
| `فلوكس_كسردتيبيس_جلب_فيل_قيمة` | `flox.xrdtypes.get_fill_value` | دالة |
| `فلوكس_كسردتيبيس_جلب_نيج_ينفينيتي` | `flox.xrdtypes.get_neg_infinity` | دالة |
| `فلوكس_كسردتيبيس_دائماً_جريتير_ثان` | `flox.xrdtypes.AlwaysGreaterThan` | دالة |
| `فلوكس_كسردتيبيس_دائماً_ليس_ثان` | `flox.xrdtypes.AlwaysLessThan` | دالة |
| `فلوكس_كسردتيبيس_ميب_بروموت` | `flox.xrdtypes.maybe_promote` | دالة |
| `فلوكس_كسردتيبيس_هل_تاريخ_ووقت_ليك` | `flox.xrdtypes.is_datetime_like` | دالة |
| `فلوكس_كسروتيلس_اساري` | `flox.xrutils.asarray` | دالة |
| `فلوكس_كسروتيلس_بد_فرق_زمني_إلى_عشري` | `flox.xrutils.pd_timedelta_to_float` | دالة |
| `فلوكس_كسروتيلس_بي_فرق_زمني_إلى_عشري` | `flox.xrutils.py_timedelta_to_float` | دالة |
| `فلوكس_كسروتيلس_تاريخ_ووقت_إلى_نوميريك` | `flox.xrutils.datetime_to_numeric` | دالة |
| `فلوكس_كسروتيلس_ريبر_وبجيكت` | `flox.xrutils.ReprObject` | دالة |
| `فلوكس_كسروتيلس_فرق_زمني_إلى_نوميريك` | `flox.xrutils.timedelta_to_numeric` | دالة |
| `فلوكس_كسروتيلس_مودول_افيلابل` | `flox.xrutils.module_available` | دالة |
| `فلوكس_كسروتيلس_نانفيرست` | `flox.xrutils.nanfirst` | دالة |
| `فلوكس_كسروتيلس_نانلاست` | `flox.xrutils.nanlast` | دالة |
| `فلوكس_كسروتيلس_نب_فرق_زمني_64_إلى_عشري` | `flox.xrutils.np_timedelta64_to_float` | دالة |
| `فلوكس_كسروتيلس_نوتنول` | `flox.xrutils.notnull` | دالة |
| `فلوكس_كسروتيلس_هل_داسك_كوليكتيون` | `flox.xrutils.is_dask_collection` | دالة |
| `فلوكس_كسروتيلس_هل_دوك_اري` | `flox.xrutils.is_duck_array` | دالة |
| `فلوكس_كسروتيلس_هل_دوك_داسك_اري` | `flox.xrutils.is_duck_dask_array` | دالة |
| `فلوكس_كسروتيلس_هل_دوك_كوبيد_اري` | `flox.xrutils.is_duck_cubed_array` | دالة |
| `فلوكس_كسروتيلس_هل_سكالار` | `flox.xrutils.is_scalar` | دالة |
| `فلوكس_كسروتيلس_هل_مقطّع_اري` | `flox.xrutils.is_chunked_array` | دالة |
| `فلوكس_كسروتيلس_يسنول` | `flox.xrutils.isnull` | دالة |
| `فلوكس_كوبيد_كوبيد_جراوبي_اج` | `flox.cubed.cubed_groupby_agg` | دالة |
| `فلوكس_كور_جراوبي_ريدوك` | `flox.core.groupby_reduce` | دالة |
| `فلوكس_كور_مقطع_ارجريدوك` | `flox.core.chunk_argreduce` | دالة |
| `فلوكس_كور_مقطع_ريدوك` | `flox.core.chunk_reduce` | دالة |
| `فلوكس_كوهورتس_جد_جمّع_كوهورتس` | `flox.cohorts.find_group_cohorts` | دالة |
| `فلوكس_كوهورتس_سليسيس_فروم_تشونكس` | `flox.cohorts.slices_from_chunks` | دالة |
| `فلوكس_ليب_اري_لير` | `flox.lib.ArrayLayer` | دالة |
| `فلوكس_ليب_اري_لير_إلى_اري` | `flox.lib.ArrayLayer.to_array` | دالة |
| `فلوكس_ليب_يدينتيتي` | `flox.lib.identity` | دالة |
| `فلوكس_مولتياري_بدّل` | `flox.multiarray.transpose` | دالة |
| `فلوكس_مولتياري_سكويز` | `flox.multiarray.squeeze` | دالة |
| `فلوكس_مولتياري_فول` | `flox.multiarray.full` | دالة |
| `فلوكس_مولتياري_كونكاتينات` | `flox.multiarray.concatenate` | دالة |
| `فلوكس_مولتياري_مولتي_اري` | `flox.multiarray.MultiArray` | دالة |
| `فلوكس_مولتياري_مولتي_اري_استيب` | `flox.multiarray.MultiArray.astype` | دالة |
| `فلوكس_مولتياري_مولتي_اري_ريشاب` | `flox.multiarray.MultiArray.reshape` | دالة |
| `فلوكس_مولتياري_مولتي_اري_سكويز` | `flox.multiarray.MultiArray.squeeze` | دالة |
| `فلوكس_مولتياري_يكسباند_ديمس` | `flox.multiarray.expand_dims` | دالة |
| `فلوكس_مولتياري_يمبليمينتس` | `flox.multiarray.implements` | دالة |
| `فلوكس_أنواع_TYPE_تشيكينج` | `flox.types.TYPE_CHECKING` | ثابت |
| `فلوكس_اجريجاتيونس_TYPE_تشيكينج` | `flox.aggregations.TYPE_CHECKING` | ثابت |
| `فلوكس_داسك_DUMMY_AXIS` | `flox.dask.DUMMY_AXIS` | ثابت |
| `فلوكس_داسك_TYPE_تشيكينج` | `flox.dask.TYPE_CHECKING` | ثابت |
| `فلوكس_ريتشونك_TYPE_تشيكينج` | `flox.rechunk.TYPE_CHECKING` | ثابت |
| `فلوكس_رينديكس_TYPE_تشيكينج` | `flox.reindex.TYPE_CHECKING` | ثابت |
| `فلوكس_سكان_TYPE_تشيكينج` | `flox.scan.TYPE_CHECKING` | ثابت |
| `فلوكس_فاكتوريز_TYPE_تشيكينج` | `flox.factorize.TYPE_CHECKING` | ثابت |
| `فلوكس_كساري_TYPE_تشيكينج` | `flox.xarray.TYPE_CHECKING` | ثابت |
| `فلوكس_كوبيد_TYPE_تشيكينج` | `flox.cubed.TYPE_CHECKING` | ثابت |
| `فلوكس_كور_DUMMY_AXIS` | `flox.core.DUMMY_AXIS` | ثابت |
| `فلوكس_كور_HAS_سبارس` | `flox.core.HAS_SPARSE` | ثابت |
| `فلوكس_كور_HAS_نومباج` | `flox.core.HAS_NUMBAGG` | ثابت |
| `فلوكس_كور_TYPE_تشيكينج` | `flox.core.TYPE_CHECKING` | ثابت |
| `فلوكس_كوهورتس_TYPE_تشيكينج` | `flox.cohorts.TYPE_CHECKING` | ثابت |
| `فلوكس_ليب_HAS_سبارس` | `flox.lib.HAS_SPARSE` | ثابت |
| `فلوكس_ليب_TYPE_تشيكينج` | `flox.lib.TYPE_CHECKING` | ثابت |
