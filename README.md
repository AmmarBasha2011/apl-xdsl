Last updated: 2026-12-06

# مكتبة xdsl للغة APL

مكتبة benchmarks للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `benchmarks`.

## التثبيت

```
عمار مكتبة تحميل xdsl
```

أو من داخل مشروعك:

```apl
استورد benchmarks
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `benchmarks`، فلازم تكون متسطبة:

```
pip install xdsl
```

## الكلمات اللي بتضيفها

**148 عنصراً عربياً** (الدوال: 133، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بينتشماركس_بارسير_بارسير` | `benchmarks.parser.Parser` | دالة |
| `بينتشماركس_بارسير_بارسير_وقت_كونستانت_100` | `benchmarks.parser.Parser.time_constant_100` | دالة |
| `بينتشماركس_بارسير_بارسير_وقت_كونستانت_1000` | `benchmarks.parser.Parser.time_constant_1000` | دالة |
| `بينتشماركس_بارسير_بارسير_وقت_لارج_كونستانت_تينسور` | `benchmarks.parser.Parser.time_large_constant_tensor` | دالة |
| `بينتشماركس_بارسير_بارسير_يجنور_وقت_دينس_اتر` | `benchmarks.parser.Parser.ignore_time_dense_attr` | دالة |
| `بينتشماركس_بارسير_بارسير_يجنور_وقت_دينس_اتر_هيكس` | `benchmarks.parser.Parser.ignore_time_dense_attr_hex` | دالة |
| `بينتشماركس_برينتير_برينتير` | `benchmarks.printer.Printer` | دالة |
| `بينتشماركس_برينتير_برينتير_وقت_دينس_اتر` | `benchmarks.printer.Printer.time_dense_attr` | دالة |
| `بينتشماركس_برينتير_برينتير_وقت_كونستانت_0` | `benchmarks.printer.Printer.time_constant_0` | دالة |
| `بينتشماركس_برينتير_برينتير_وقت_كونستانت_100` | `benchmarks.printer.Printer.time_constant_100` | دالة |
| `بينتشماركس_برينتير_برينتير_وقت_كونستانت_1000` | `benchmarks.printer.Printer.time_constant_1000` | دالة |
| `بينتشماركس_بينتش_وتيلس_بارس_ارجومينتس` | `benchmarks.bench_utils.parse_arguments` | دالة |
| `بينتشماركس_بينتش_وتيلس_بروفيل` | `benchmarks.bench_utils.profile` | دالة |
| `بينتشماركس_بينتش_وتيلس_بينتشمارك_روت_ديريكتوري` | `benchmarks.bench_utils.benchmark_root_directory` | دالة |
| `بينتشماركس_بينتش_وتيلس_بينتشمارك_فونكتيون` | `benchmarks.bench_utils.BenchmarkFunction` | دالة |
| `بينتشماركس_بينتش_وتيلس_بينتشمارك_كلاس` | `benchmarks.bench_utils.BenchmarkClass` | دالة |
| `بينتشماركس_بينتش_وتيلس_بينسترومينت_بينتشمارك` | `benchmarks.bench_utils.pyinstrument_benchmark` | دالة |
| `بينتشماركس_بينتش_وتيلس_تيميت_بينتشمارك` | `benchmarks.bench_utils.timeit_benchmark` | دالة |
| `بينتشماركس_بينتش_وتيلس_جلب_بينتشمارك_رونس` | `benchmarks.bench_utils.get_benchmark_runs` | دالة |
| `بينتشماركس_بينتش_وتيلس_ديس_بينتشمارك` | `benchmarks.bench_utils.dis_benchmark` | دالة |
| `بينتشماركس_بينتش_وتيلس_ساف_إلى_كرر` | `benchmarks.bench_utils.safe_to_repeat` | دالة |
| `بينتشماركس_بينتش_وتيلس_شغّل_بينتشمارك` | `benchmarks.bench_utils.run_benchmark` | دالة |
| `بينتشماركس_بينتش_وتيلس_شو` | `benchmarks.bench_utils.show` | دالة |
| `بينتشماركس_بينتش_وتيلس_فيزتراسير_بينتشمارك` | `benchmarks.bench_utils.viztracer_benchmark` | دالة |
| `بينتشماركس_بينتش_وتيلس_كبروفيل_بينتشمارك` | `benchmarks.bench_utils.cprofile_benchmark` | دالة |
| `بينتشماركس_ريوريتينج_احذف_ونوسيد` | `benchmarks.rewriting.RemoveUnused` | دالة |
| `بينتشماركس_ريوريتينج_احذف_ونوسيد_وقت_نتيجة_فقط_يفيكتس` | `benchmarks.rewriting.RemoveUnused.time_result_only_effects` | دالة |
| `بينتشماركس_ريوريتينج_احذف_ونوسيد_وقت_هل_تريفيالي_ديد` | `benchmarks.rewriting.RemoveUnused.time_is_trivially_dead` | دالة |
| `بينتشماركس_ريوريتينج_احذف_ونوسيد_وقت_واولد_بي_تريفيالي_ديد` | `benchmarks.rewriting.RemoveUnused.time_would_be_trivially_dead` | دالة |
| `بينتشماركس_ريوريتينج_احذف_ونوسيد_وقت_وبيراتيون_جلب_تريتس_من_نوع` | `benchmarks.rewriting.RemoveUnused.time_operation_get_traits_of_type` | دالة |
| `بينتشماركس_ريوريتينج_باتيرن_ريوريتينج` | `benchmarks.rewriting.PatternRewriting` | دالة |
| `بينتشماركس_ريوريتينج_باتيرن_ريوريتينج_وقت_أدرج_بوينت_قبل` | `benchmarks.rewriting.PatternRewriting.time_insert_point_before` | دالة |
| `بينتشماركس_ريوريتينج_باتيرن_ريوريتينج_وقت_جلب_تريت` | `benchmarks.rewriting.PatternRewriting.time_get_trait` | دالة |
| `بينتشماركس_ريوريتينج_باتيرن_ريوريتينج_وقت_ريجيون_والك` | `benchmarks.rewriting.PatternRewriting.time_region_walk` | دالة |
| `بينتشماركس_ريوريتينج_باتيرن_ريوريتينج_وقت_فيريفي_فارياديك_حجم` | `benchmarks.rewriting.PatternRewriting.time_verify_variadic_size` | دالة |
| `بينتشماركس_ريوريتينج_باتيرن_ريوريتينج_وقت_وركليست_اسحب` | `benchmarks.rewriting.PatternRewriting.time_worklist_pop` | دالة |
| `بينتشماركس_ريوريتينج_باتيرن_ريوريتينج_وقت_وركليست_بوش` | `benchmarks.rewriting.PatternRewriting.time_worklist_push` | دالة |
| `بينتشماركس_ريوريتينج_باتيرن_ريوريتينج_يجنور_وقت_باتيرن_ريوريتير_أدرج_وب` | `benchmarks.rewriting.PatternRewriting.ignore_time_pattern_rewriter_insert_op` | دالة |
| `بينتشماركس_ريوريتينج_بارس_مودول` | `benchmarks.rewriting.parse_module` | دالة |
| `بينتشماركس_ريوريتينج_ريجيون_DCE` | `benchmarks.rewriting.RegionDCE` | دالة |
| `بينتشماركس_ريوريتينج_ريجيون_DCE_وقت_بوست_وردير_مكرر` | `benchmarks.rewriting.RegionDCE.time_post_order_iterator` | دالة |
| `بينتشماركس_ريوريتينج_ريجيون_DCE_وقت_ليفيسيت_احذف_ديد` | `benchmarks.rewriting.RegionDCE.time_liveset_delete_dead` | دالة |
| `بينتشماركس_ريوريتينج_ريجيون_DCE_وقت_ليفيسيت_ضبط_ليف` | `benchmarks.rewriting.RegionDCE.time_liveset_set_live` | دالة |
| `بينتشماركس_ريوريتينج_ريوريتينج_ميكروبينتشماركس` | `benchmarks.rewriting.RewritingMicrobenchmarks` | دالة |
| `بينتشماركس_ريوريتينج_ريوريتينج_ميكروبينتشماركس_سيتوب` | `benchmarks.rewriting.RewritingMicrobenchmarks.setup` | دالة |
| `بينتشماركس_ريوريتينج_كانونيكاليزاتيون` | `benchmarks.rewriting.Canonicalization` | دالة |
| `بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_سافالوي_اسم_هينت` | `benchmarks.rewriting.Canonicalization.time_ssavalue_name_hint` | دالة |
| `بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_سافالوي_ريبلاك_حسب` | `benchmarks.rewriting.Canonicalization.time_ssavalue_replace_by` | دالة |
| `بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_سافالوي_يراس` | `benchmarks.rewriting.Canonicalization.time_ssavalue_erase` | دالة |
| `بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_كونست_يفالوات_وبيراند` | `benchmarks.rewriting.Canonicalization.time_const_evaluate_operand` | دالة |
| `بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_هاندل_وبيراتيون_ريموفال` | `benchmarks.rewriting.Canonicalization.time_handle_operation_removal` | دالة |
| `بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_وبيراتيون_إنشاء` | `benchmarks.rewriting.Canonicalization.time_operation_create` | دالة |
| `بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_يرويثوسيس_أضف_وس` | `benchmarks.rewriting.Canonicalization.time_irwithuses_add_use` | دالة |
| `بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_ينتيجير_اتر_فيريفي` | `benchmarks.rewriting.Canonicalization.time_integer_attr_verify` | دالة |
| `بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_ينتيجير_اتر_كريتيون` | `benchmarks.rewriting.Canonicalization.time_integer_attr_creation` | دالة |
| `بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_ينتيجير_نوع_نورماليزيد_قيمة` | `benchmarks.rewriting.Canonicalization.time_integer_type_normalized_value` | دالة |
| `بينتشماركس_ريوريتينج_كانونيكاليزاتيون_يجنور_وقت_بلوك_ديتاتش_وب` | `benchmarks.rewriting.Canonicalization.ignore_time_block_detach_op` | دالة |
| `بينتشماركس_ريوريتينج_كانونيكاليزاتيون_يجنور_وقت_وبيراتيون_أسقط_كل_ريفيرينسيس` | `benchmarks.rewriting.Canonicalization.ignore_time_operation_drop_all_references` | دالة |
| `بينتشماركس_ريوريتينج_كانونيكاليزاتيون_يجنور_وقت_يرويثوسيس_احذف_وس` | `benchmarks.rewriting.Canonicalization.ignore_time_irwithuses_remove_use` | دالة |
| `بينتشماركس_ريوريتينج_كونستانت_فولدينج` | `benchmarks.rewriting.ConstantFolding` | دالة |
| `بينتشماركس_ريوريتينج_كونستانت_فولدينج_سيتوب` | `benchmarks.rewriting.ConstantFolding.setup` | دالة |
| `بينتشماركس_ريوريتينج_كونستانت_فولدينج_سيتوب_كونستانت_فولدينج_100` | `benchmarks.rewriting.ConstantFolding.setup_constant_folding_100` | دالة |
| `بينتشماركس_ريوريتينج_كونستانت_فولدينج_سيتوب_كونستانت_فولدينج_1000` | `benchmarks.rewriting.ConstantFolding.setup_constant_folding_1000` | دالة |
| `بينتشماركس_ريوريتينج_كونستانت_فولدينج_سيتوب_كونستانت_فولدينج_20` | `benchmarks.rewriting.ConstantFolding.setup_constant_folding_20` | دالة |
| `بينتشماركس_ريوريتينج_كونستانت_فولدينج_وقت_كونستانت_فولدينج_100` | `benchmarks.rewriting.ConstantFolding.time_constant_folding_100` | دالة |
| `بينتشماركس_ريوريتينج_كونستانت_فولدينج_وقت_كونستانت_فولدينج_1000` | `benchmarks.rewriting.ConstantFolding.time_constant_folding_1000` | دالة |
| `بينتشماركس_ريوريتينج_كونستانت_فولدينج_وقت_كونستانت_فولدينج_20` | `benchmarks.rewriting.ConstantFolding.time_constant_folding_20` | دالة |
| `بينتشماركس_ريوريتينج_كونستانت_فولدينج_وقت_كونستانت_فولدينج_سبيسياليسيد_20` | `benchmarks.rewriting.ConstantFolding.time_constant_folding_specialised_20` | دالة |
| `بينتشماركس_ريوريتينج_كونستانت_فولدينج_وقت_كونستانت_فولدينج_سيمبل_20` | `benchmarks.rewriting.ConstantFolding.time_constant_folding_simple_20` | دالة |
| `بينتشماركس_فيريفير_فيريفير` | `benchmarks.verifier.Verifier` | دالة |
| `بينتشماركس_فيريفير_فيريفير_وقت_دينس_اتر_هيكس` | `benchmarks.verifier.Verifier.time_dense_attr_hex` | دالة |
| `بينتشماركس_فيريفير_فيريفير_وقت_كونستانت_100` | `benchmarks.verifier.Verifier.time_constant_100` | دالة |
| `بينتشماركس_فيريفير_فيريفير_وقت_كونستانت_1000` | `benchmarks.verifier.Verifier.time_constant_1000` | دالة |
| `بينتشماركس_لفم_باكيند_LLVM_باكيند` | `benchmarks.llvm_backend.LLVMBackend` | دالة |
| `بينتشماركس_لفم_باكيند_LLVM_باكيند_وقت_كونفيرت_مودول` | `benchmarks.llvm_backend.LLVMBackend.time_convert_module` | دالة |
| `بينتشماركس_ليكسير_ليكسير` | `benchmarks.lexer.Lexer` | دالة |
| `بينتشماركس_ليكسير_ليكسير_وقت_كونستانت_100` | `benchmarks.lexer.Lexer.time_constant_100` | دالة |
| `بينتشماركس_ليكسير_ليكسير_وقت_كونستانت_1000` | `benchmarks.lexer.Lexer.time_constant_1000` | دالة |
| `بينتشماركس_ليكسير_ليكسير_وقت_يمبتي_بروجرام` | `benchmarks.lexer.Lexer.time_empty_program` | دالة |
| `بينتشماركس_ليكسير_ليكسير_يجنور_وقت_دينس_اتر` | `benchmarks.lexer.Lexer.ignore_time_dense_attr` | دالة |
| `بينتشماركس_ليكسير_ليكسير_يجنور_وقت_دينس_اتر_هيكس` | `benchmarks.lexer.Lexer.ignore_time_dense_attr_hex` | دالة |
| `بينتشماركس_ميكروبينتشماركس_IR_ترافيرسال` | `benchmarks.microbenchmarks.IRTraversal` | دالة |
| `بينتشماركس_ميكروبينتشماركس_IR_ترافيرسال_وقت_كرر_بلوك_وبس` | `benchmarks.microbenchmarks.IRTraversal.time_iterate_block_ops` | دالة |
| `بينتشماركس_ميكروبينتشماركس_IR_ترافيرسال_وقت_كرر_وبس` | `benchmarks.microbenchmarks.IRTraversal.time_iterate_ops` | دالة |
| `بينتشماركس_ميكروبينتشماركس_IR_ترافيرسال_وقت_والك_بلوك_وبس` | `benchmarks.microbenchmarks.IRTraversal.time_walk_block_ops` | دالة |
| `بينتشماركس_ميكروبينتشماركس_تريت_A` | `benchmarks.microbenchmarks.TraitA` | دالة |
| `بينتشماركس_ميكروبينتشماركس_تريت_B` | `benchmarks.microbenchmarks.TraitB` | دالة |
| `بينتشماركس_ميكروبينتشماركس_جلب_كلون_وب` | `benchmarks.microbenchmarks.get_clone_op` | دالة |
| `بينتشماركس_ميكروبينتشماركس_جلب_وبتريت_سوبكلاس` | `benchmarks.microbenchmarks.get_optrait_subclass` | دالة |
| `بينتشماركس_ميكروبينتشماركس_وب_كريتيون` | `benchmarks.microbenchmarks.OpCreation` | دالة |
| `بينتشماركس_ميكروبينتشماركس_وب_كريتيون_وقت_وبيراتيون_إنشاء` | `benchmarks.microbenchmarks.OpCreation.time_operation_create` | دالة |
| `بينتشماركس_ميكروبينتشماركس_وب_كريتيون_وقت_وبيراتيون_إنشاء_وبتيميسيد` | `benchmarks.microbenchmarks.OpCreation.time_operation_create_optimised` | دالة |
| `بينتشماركس_ميكروبينتشماركس_وب_كريتيون_وقت_وبيراتيون_بويلد` | `benchmarks.microbenchmarks.OpCreation.time_operation_build` | دالة |
| `بينتشماركس_ميكروبينتشماركس_وب_كريتيون_وقت_وبيراتيون_كلون` | `benchmarks.microbenchmarks.OpCreation.time_operation_clone` | دالة |
| `بينتشماركس_ميكروبينتشماركس_وب_كريتيون_وقت_وبيراتيون_كلون_سينجل` | `benchmarks.microbenchmarks.OpCreation.time_operation_clone_single` | دالة |
| `بينتشماركس_ميكروبينتشماركس_وب_كريتيون_وقت_وبيراتيون_كونستانت_إنشاء` | `benchmarks.microbenchmarks.OpCreation.time_operation_constant_create` | دالة |
| `بينتشماركس_ميكروبينتشماركس_وب_كريتيون_وقت_وبيراتيون_كونستانت_ينيت` | `benchmarks.microbenchmarks.OpCreation.time_operation_constant_init` | دالة |
| `بينتشماركس_ميكروبينتشماركس_يكستينسيبيليتي` | `benchmarks.microbenchmarks.Extensibility` | دالة |
| `بينتشماركس_ميكروبينتشماركس_يكستينسيبيليتي_وقت_تريت_تشيك` | `benchmarks.microbenchmarks.Extensibility.time_trait_check` | دالة |
| `بينتشماركس_ميكروبينتشماركس_يكستينسيبيليتي_وقت_تريت_تشيك_سينجل` | `benchmarks.microbenchmarks.Extensibility.time_trait_check_single` | دالة |
| `بينتشماركس_ميكروبينتشماركس_يكستينسيبيليتي_وقت_تريت_تشيك_نيج` | `benchmarks.microbenchmarks.Extensibility.time_trait_check_neg` | دالة |
| `بينتشماركس_ميكروبينتشماركس_يكستينسيبيليتي_وقت_ينتيرفاك_تشيك` | `benchmarks.microbenchmarks.Extensibility.time_interface_check` | دالة |
| `بينتشماركس_ميكروبينتشماركس_يكستينسيبيليتي_وقت_ينتيرفاك_تشيك_تريت` | `benchmarks.microbenchmarks.Extensibility.time_interface_check_trait` | دالة |
| `بينتشماركس_ميكروبينتشماركس_يمبتي_وب` | `benchmarks.microbenchmarks.EmptyOp` | دالة |
| `بينتشماركس_ميكروبينتشماركس_يمبتي_وب_جلب_يردل_ديفينيتيون` | `benchmarks.microbenchmarks.EmptyOp.get_irdl_definition` | دالة |
| `بينتشماركس_ميكروبينتشماركس_يمبتي_وب_فيريفي` | `benchmarks.microbenchmarks.EmptyOp.verify_` | دالة |
| `بينتشماركس_ميكروبينتشماركس_يملك_تريت_A_وب` | `benchmarks.microbenchmarks.HasTraitAOp` | دالة |
| `بينتشماركس_ميكروبينتشماركس_يملك_تريت_A_وب_جلب_يردل_ديفينيتيون` | `benchmarks.microbenchmarks.HasTraitAOp.get_irdl_definition` | دالة |
| `بينتشماركس_ميكروبينتشماركس_يملك_تريت_A_وب_فيريفي` | `benchmarks.microbenchmarks.HasTraitAOp.verify_` | دالة |
| `بينتشماركس_ميكروبينتشماركس_يملك_كثير_تريت_وب` | `benchmarks.microbenchmarks.HasManyTraitOp` | دالة |
| `بينتشماركس_ميكروبينتشماركس_يملك_كثير_تريت_وب_جلب_يردل_ديفينيتيون` | `benchmarks.microbenchmarks.HasManyTraitOp.get_irdl_definition` | دالة |
| `بينتشماركس_ميكروبينتشماركس_يملك_كثير_تريت_وب_فيريفي` | `benchmarks.microbenchmarks.HasManyTraitOp.verify_` | دالة |
| `بينتشماركس_وارميد_تيميت_وارميد_تيميت` | `benchmarks.warmed_timeit.warmed_timeit` | دالة |
| `بينتشماركس_وركلودس_وركلود_بويلدير` | `benchmarks.workloads.WorkloadBuilder` | دالة |
| `بينتشماركس_وركلودس_وركلود_بويلدير_كونستانت_فولدينج` | `benchmarks.workloads.WorkloadBuilder.constant_folding` | دالة |
| `بينتشماركس_وركلودس_وركلود_بويلدير_كونستانت_فولدينج_مودول` | `benchmarks.workloads.WorkloadBuilder.constant_folding_module` | دالة |
| `بينتشماركس_وركلودس_وركلود_بويلدير_لارج_دينس_اتر` | `benchmarks.workloads.WorkloadBuilder.large_dense_attr` | دالة |
| `بينتشماركس_وركلودس_وركلود_بويلدير_لارج_دينس_اتر_مودول` | `benchmarks.workloads.WorkloadBuilder.large_dense_attr_module` | دالة |
| `بينتشماركس_وركلودس_وركلود_بويلدير_لارج_دينس_اتر_هيكس` | `benchmarks.workloads.WorkloadBuilder.large_dense_attr_hex` | دالة |
| `بينتشماركس_وركلودس_وركلود_بويلدير_لارج_كونستانت_تينسور` | `benchmarks.workloads.WorkloadBuilder.large_constant_tensor` | دالة |
| `بينتشماركس_وركلودس_وركلود_بويلدير_وراب_مودول` | `benchmarks.workloads.WorkloadBuilder.wrap_module` | دالة |
| `بينتشماركس_وركلودس_وركلود_بويلدير_يمبتي` | `benchmarks.workloads.WorkloadBuilder.empty` | دالة |
| `بينتشماركس_يمبورتس_يمبورت_XDSL` | `benchmarks.imports.ImportXDSL` | دالة |
| `بينتشماركس_يمبورتس_يمبورت_XDSL_وقت_يمبورت_كسدسل` | `benchmarks.imports.ImportXDSL.time_import_xdsl` | دالة |
| `بينتشماركس_يمبورتس_يمبورت_دياليكتس` | `benchmarks.imports.ImportDialects` | دالة |
| `بينتشماركس_يمبورتس_يمبورت_دياليكتس_وقت_كل_كونستانت_حمّل` | `benchmarks.imports.ImportDialects.time_all_constant_load` | دالة |
| `بينتشماركس_يمبورتس_يمبورت_دياليكتس_يجنور_وقت_اريث_حمّل` | `benchmarks.imports.ImportDialects.ignore_time_arith_load` | دالة |
| `بينتشماركس_يمبورتس_يمبورت_دياليكتس_يجنور_وقت_افين_حمّل` | `benchmarks.imports.ImportDialects.ignore_time_affine_load` | دالة |
| `بينتشماركس_يمبورتس_يمبورت_دياليكتس_يجنور_وقت_بويلتين_حمّل` | `benchmarks.imports.ImportDialects.ignore_time_builtin_load` | دالة |
| `بينتشماركس_يمبورتس_يمبورت_دياليكتس_يجنور_وقت_تيست_حمّل` | `benchmarks.imports.ImportDialects.ignore_time_test_load` | دالة |
| `بينتشماركس_يمبورتس_يمبورت_دياليكتس_يجنور_وقت_كف_حمّل` | `benchmarks.imports.ImportDialects.ignore_time_cf_load` | دالة |
| `بينتشماركس_يمبورتس_يمبورت_ينتيربريتيرس` | `benchmarks.imports.ImportInterpreters` | دالة |
| `بينتشماركس_يمبورتس_يمبورت_ينتيربريتيرس_وقت_كل_كونستانت_حمّل` | `benchmarks.imports.ImportInterpreters.time_all_constant_load` | دالة |
| `بينتشماركس_بارسير_بارسير_وركلود_LARGE_DENSE_ATTR` | `benchmarks.parser.Parser.WORKLOAD_LARGE_DENSE_ATTR` | ثابت |
| `بينتشماركس_بارسير_بارسير_وركلود_LARGE_DENSE_ATTR_HEX` | `benchmarks.parser.Parser.WORKLOAD_LARGE_DENSE_ATTR_HEX` | ثابت |
| `بينتشماركس_بارسير_بارسير_وركلود_LARGE_كونستانت_تينسور` | `benchmarks.parser.Parser.WORKLOAD_LARGE_CONSTANT_TENSOR` | ثابت |
| `بينتشماركس_بارسير_بارسير_وركلود_كونستانت_100` | `benchmarks.parser.Parser.WORKLOAD_CONSTANT_100` | ثابت |
| `بينتشماركس_بارسير_بارسير_وركلود_كونستانت_1000` | `benchmarks.parser.Parser.WORKLOAD_CONSTANT_1000` | ثابت |
| `بينتشماركس_ليكسير_ليكسير_وركلود_EMPTY` | `benchmarks.lexer.Lexer.WORKLOAD_EMPTY` | ثابت |
| `بينتشماركس_ليكسير_ليكسير_وركلود_LARGE_DENSE_ATTR` | `benchmarks.lexer.Lexer.WORKLOAD_LARGE_DENSE_ATTR` | ثابت |
| `بينتشماركس_ليكسير_ليكسير_وركلود_LARGE_DENSE_ATTR_HEX` | `benchmarks.lexer.Lexer.WORKLOAD_LARGE_DENSE_ATTR_HEX` | ثابت |
| `بينتشماركس_ليكسير_ليكسير_وركلود_كونستانت_100` | `benchmarks.lexer.Lexer.WORKLOAD_CONSTANT_100` | ثابت |
| `بينتشماركس_ليكسير_ليكسير_وركلود_كونستانت_1000` | `benchmarks.lexer.Lexer.WORKLOAD_CONSTANT_1000` | ثابت |
| `بينتشماركس_ميكروبينتشماركس_IR_ترافيرسال_يكسامبل_BLOCK_NUM_OPS` | `benchmarks.microbenchmarks.IRTraversal.EXAMPLE_BLOCK_NUM_OPS` | ثابت |
| `بينتشماركس_ميكروبينتشماركس_NUM_كونستروكتيد_تريتس` | `benchmarks.microbenchmarks.NUM_CONSTRUCTED_TRAITS` | ثابت |
| `بينتشماركس_وارميد_تيميت_PERF_كاونتير_ريسولوتيون` | `benchmarks.warmed_timeit.PERF_COUNTER_RESOLUTION` | ثابت |
| `بينتشماركس_وركلودس_HEX_CHARS` | `benchmarks.workloads.HEX_CHARS` | ثابت |
| `بينتشماركس_وركلودس_عشوائي_SEED` | `benchmarks.workloads.RANDOM_SEED` | ثابت |
