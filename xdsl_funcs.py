"""مولّد تلقائياً — مكتبة xdsl لـ APL.

مكتبة benchmarks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية benchmarks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XDSL_FUNCS = {
    "بينتشماركس_بارسير_بارسير": "benchmarks.parser.Parser",
    "بينتشماركس_بارسير_بارسير_وقت_كونستانت_100": "benchmarks.parser.Parser.time_constant_100",
    "بينتشماركس_بارسير_بارسير_وقت_كونستانت_1000": "benchmarks.parser.Parser.time_constant_1000",
    "بينتشماركس_بارسير_بارسير_وقت_لارج_كونستانت_تينسور": "benchmarks.parser.Parser.time_large_constant_tensor",
    "بينتشماركس_بارسير_بارسير_يجنور_وقت_دينس_اتر": "benchmarks.parser.Parser.ignore_time_dense_attr",
    "بينتشماركس_بارسير_بارسير_يجنور_وقت_دينس_اتر_هيكس": "benchmarks.parser.Parser.ignore_time_dense_attr_hex",
    "بينتشماركس_برينتير_برينتير": "benchmarks.printer.Printer",
    "بينتشماركس_برينتير_برينتير_وقت_دينس_اتر": "benchmarks.printer.Printer.time_dense_attr",
    "بينتشماركس_برينتير_برينتير_وقت_كونستانت_0": "benchmarks.printer.Printer.time_constant_0",
    "بينتشماركس_برينتير_برينتير_وقت_كونستانت_100": "benchmarks.printer.Printer.time_constant_100",
    "بينتشماركس_برينتير_برينتير_وقت_كونستانت_1000": "benchmarks.printer.Printer.time_constant_1000",
    "بينتشماركس_بينتش_وتيلس_بارس_ارجومينتس": "benchmarks.bench_utils.parse_arguments",
    "بينتشماركس_بينتش_وتيلس_بروفيل": "benchmarks.bench_utils.profile",
    "بينتشماركس_بينتش_وتيلس_بينتشمارك_روت_ديريكتوري": "benchmarks.bench_utils.benchmark_root_directory",
    "بينتشماركس_بينتش_وتيلس_بينتشمارك_فونكتيون": "benchmarks.bench_utils.BenchmarkFunction",
    "بينتشماركس_بينتش_وتيلس_بينتشمارك_كلاس": "benchmarks.bench_utils.BenchmarkClass",
    "بينتشماركس_بينتش_وتيلس_بينسترومينت_بينتشمارك": "benchmarks.bench_utils.pyinstrument_benchmark",
    "بينتشماركس_بينتش_وتيلس_تيميت_بينتشمارك": "benchmarks.bench_utils.timeit_benchmark",
    "بينتشماركس_بينتش_وتيلس_جلب_بينتشمارك_رونس": "benchmarks.bench_utils.get_benchmark_runs",
    "بينتشماركس_بينتش_وتيلس_ديس_بينتشمارك": "benchmarks.bench_utils.dis_benchmark",
    "بينتشماركس_بينتش_وتيلس_ساف_إلى_كرر": "benchmarks.bench_utils.safe_to_repeat",
    "بينتشماركس_بينتش_وتيلس_شغّل_بينتشمارك": "benchmarks.bench_utils.run_benchmark",
    "بينتشماركس_بينتش_وتيلس_شو": "benchmarks.bench_utils.show",
    "بينتشماركس_بينتش_وتيلس_فيزتراسير_بينتشمارك": "benchmarks.bench_utils.viztracer_benchmark",
    "بينتشماركس_بينتش_وتيلس_كبروفيل_بينتشمارك": "benchmarks.bench_utils.cprofile_benchmark",
    "بينتشماركس_ريوريتينج_احذف_ونوسيد": "benchmarks.rewriting.RemoveUnused",
    "بينتشماركس_ريوريتينج_احذف_ونوسيد_وقت_نتيجة_فقط_يفيكتس": "benchmarks.rewriting.RemoveUnused.time_result_only_effects",
    "بينتشماركس_ريوريتينج_احذف_ونوسيد_وقت_هل_تريفيالي_ديد": "benchmarks.rewriting.RemoveUnused.time_is_trivially_dead",
    "بينتشماركس_ريوريتينج_احذف_ونوسيد_وقت_واولد_بي_تريفيالي_ديد": "benchmarks.rewriting.RemoveUnused.time_would_be_trivially_dead",
    "بينتشماركس_ريوريتينج_احذف_ونوسيد_وقت_وبيراتيون_جلب_تريتس_من_نوع": "benchmarks.rewriting.RemoveUnused.time_operation_get_traits_of_type",
    "بينتشماركس_ريوريتينج_باتيرن_ريوريتينج": "benchmarks.rewriting.PatternRewriting",
    "بينتشماركس_ريوريتينج_باتيرن_ريوريتينج_وقت_أدرج_بوينت_قبل": "benchmarks.rewriting.PatternRewriting.time_insert_point_before",
    "بينتشماركس_ريوريتينج_باتيرن_ريوريتينج_وقت_جلب_تريت": "benchmarks.rewriting.PatternRewriting.time_get_trait",
    "بينتشماركس_ريوريتينج_باتيرن_ريوريتينج_وقت_ريجيون_والك": "benchmarks.rewriting.PatternRewriting.time_region_walk",
    "بينتشماركس_ريوريتينج_باتيرن_ريوريتينج_وقت_فيريفي_فارياديك_حجم": "benchmarks.rewriting.PatternRewriting.time_verify_variadic_size",
    "بينتشماركس_ريوريتينج_باتيرن_ريوريتينج_وقت_وركليست_اسحب": "benchmarks.rewriting.PatternRewriting.time_worklist_pop",
    "بينتشماركس_ريوريتينج_باتيرن_ريوريتينج_وقت_وركليست_بوش": "benchmarks.rewriting.PatternRewriting.time_worklist_push",
    "بينتشماركس_ريوريتينج_باتيرن_ريوريتينج_يجنور_وقت_باتيرن_ريوريتير_أدرج_وب": "benchmarks.rewriting.PatternRewriting.ignore_time_pattern_rewriter_insert_op",
    "بينتشماركس_ريوريتينج_بارس_مودول": "benchmarks.rewriting.parse_module",
    "بينتشماركس_ريوريتينج_ريجيون_DCE": "benchmarks.rewriting.RegionDCE",
    "بينتشماركس_ريوريتينج_ريجيون_DCE_وقت_بوست_وردير_مكرر": "benchmarks.rewriting.RegionDCE.time_post_order_iterator",
    "بينتشماركس_ريوريتينج_ريجيون_DCE_وقت_ليفيسيت_احذف_ديد": "benchmarks.rewriting.RegionDCE.time_liveset_delete_dead",
    "بينتشماركس_ريوريتينج_ريجيون_DCE_وقت_ليفيسيت_ضبط_ليف": "benchmarks.rewriting.RegionDCE.time_liveset_set_live",
    "بينتشماركس_ريوريتينج_ريوريتينج_ميكروبينتشماركس": "benchmarks.rewriting.RewritingMicrobenchmarks",
    "بينتشماركس_ريوريتينج_ريوريتينج_ميكروبينتشماركس_سيتوب": "benchmarks.rewriting.RewritingMicrobenchmarks.setup",
    "بينتشماركس_ريوريتينج_كانونيكاليزاتيون": "benchmarks.rewriting.Canonicalization",
    "بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_سافالوي_اسم_هينت": "benchmarks.rewriting.Canonicalization.time_ssavalue_name_hint",
    "بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_سافالوي_ريبلاك_حسب": "benchmarks.rewriting.Canonicalization.time_ssavalue_replace_by",
    "بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_سافالوي_يراس": "benchmarks.rewriting.Canonicalization.time_ssavalue_erase",
    "بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_كونست_يفالوات_وبيراند": "benchmarks.rewriting.Canonicalization.time_const_evaluate_operand",
    "بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_هاندل_وبيراتيون_ريموفال": "benchmarks.rewriting.Canonicalization.time_handle_operation_removal",
    "بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_وبيراتيون_إنشاء": "benchmarks.rewriting.Canonicalization.time_operation_create",
    "بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_يرويثوسيس_أضف_وس": "benchmarks.rewriting.Canonicalization.time_irwithuses_add_use",
    "بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_ينتيجير_اتر_فيريفي": "benchmarks.rewriting.Canonicalization.time_integer_attr_verify",
    "بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_ينتيجير_اتر_كريتيون": "benchmarks.rewriting.Canonicalization.time_integer_attr_creation",
    "بينتشماركس_ريوريتينج_كانونيكاليزاتيون_وقت_ينتيجير_نوع_نورماليزيد_قيمة": "benchmarks.rewriting.Canonicalization.time_integer_type_normalized_value",
    "بينتشماركس_ريوريتينج_كانونيكاليزاتيون_يجنور_وقت_بلوك_ديتاتش_وب": "benchmarks.rewriting.Canonicalization.ignore_time_block_detach_op",
    "بينتشماركس_ريوريتينج_كانونيكاليزاتيون_يجنور_وقت_وبيراتيون_أسقط_كل_ريفيرينسيس": "benchmarks.rewriting.Canonicalization.ignore_time_operation_drop_all_references",
    "بينتشماركس_ريوريتينج_كانونيكاليزاتيون_يجنور_وقت_يرويثوسيس_احذف_وس": "benchmarks.rewriting.Canonicalization.ignore_time_irwithuses_remove_use",
    "بينتشماركس_ريوريتينج_كونستانت_فولدينج": "benchmarks.rewriting.ConstantFolding",
    "بينتشماركس_ريوريتينج_كونستانت_فولدينج_سيتوب": "benchmarks.rewriting.ConstantFolding.setup",
    "بينتشماركس_ريوريتينج_كونستانت_فولدينج_سيتوب_كونستانت_فولدينج_100": "benchmarks.rewriting.ConstantFolding.setup_constant_folding_100",
    "بينتشماركس_ريوريتينج_كونستانت_فولدينج_سيتوب_كونستانت_فولدينج_1000": "benchmarks.rewriting.ConstantFolding.setup_constant_folding_1000",
    "بينتشماركس_ريوريتينج_كونستانت_فولدينج_سيتوب_كونستانت_فولدينج_20": "benchmarks.rewriting.ConstantFolding.setup_constant_folding_20",
    "بينتشماركس_ريوريتينج_كونستانت_فولدينج_وقت_كونستانت_فولدينج_100": "benchmarks.rewriting.ConstantFolding.time_constant_folding_100",
    "بينتشماركس_ريوريتينج_كونستانت_فولدينج_وقت_كونستانت_فولدينج_1000": "benchmarks.rewriting.ConstantFolding.time_constant_folding_1000",
    "بينتشماركس_ريوريتينج_كونستانت_فولدينج_وقت_كونستانت_فولدينج_20": "benchmarks.rewriting.ConstantFolding.time_constant_folding_20",
    "بينتشماركس_ريوريتينج_كونستانت_فولدينج_وقت_كونستانت_فولدينج_سبيسياليسيد_20": "benchmarks.rewriting.ConstantFolding.time_constant_folding_specialised_20",
    "بينتشماركس_ريوريتينج_كونستانت_فولدينج_وقت_كونستانت_فولدينج_سيمبل_20": "benchmarks.rewriting.ConstantFolding.time_constant_folding_simple_20",
    "بينتشماركس_فيريفير_فيريفير": "benchmarks.verifier.Verifier",
    "بينتشماركس_فيريفير_فيريفير_وقت_دينس_اتر_هيكس": "benchmarks.verifier.Verifier.time_dense_attr_hex",
    "بينتشماركس_فيريفير_فيريفير_وقت_كونستانت_100": "benchmarks.verifier.Verifier.time_constant_100",
    "بينتشماركس_فيريفير_فيريفير_وقت_كونستانت_1000": "benchmarks.verifier.Verifier.time_constant_1000",
    "بينتشماركس_لفم_باكيند_LLVM_باكيند": "benchmarks.llvm_backend.LLVMBackend",
    "بينتشماركس_لفم_باكيند_LLVM_باكيند_وقت_كونفيرت_مودول": "benchmarks.llvm_backend.LLVMBackend.time_convert_module",
    "بينتشماركس_ليكسير_ليكسير": "benchmarks.lexer.Lexer",
    "بينتشماركس_ليكسير_ليكسير_وقت_كونستانت_100": "benchmarks.lexer.Lexer.time_constant_100",
    "بينتشماركس_ليكسير_ليكسير_وقت_كونستانت_1000": "benchmarks.lexer.Lexer.time_constant_1000",
    "بينتشماركس_ليكسير_ليكسير_وقت_يمبتي_بروجرام": "benchmarks.lexer.Lexer.time_empty_program",
    "بينتشماركس_ليكسير_ليكسير_يجنور_وقت_دينس_اتر": "benchmarks.lexer.Lexer.ignore_time_dense_attr",
    "بينتشماركس_ليكسير_ليكسير_يجنور_وقت_دينس_اتر_هيكس": "benchmarks.lexer.Lexer.ignore_time_dense_attr_hex",
    "بينتشماركس_ميكروبينتشماركس_IR_ترافيرسال": "benchmarks.microbenchmarks.IRTraversal",
    "بينتشماركس_ميكروبينتشماركس_IR_ترافيرسال_وقت_كرر_بلوك_وبس": "benchmarks.microbenchmarks.IRTraversal.time_iterate_block_ops",
    "بينتشماركس_ميكروبينتشماركس_IR_ترافيرسال_وقت_كرر_وبس": "benchmarks.microbenchmarks.IRTraversal.time_iterate_ops",
    "بينتشماركس_ميكروبينتشماركس_IR_ترافيرسال_وقت_والك_بلوك_وبس": "benchmarks.microbenchmarks.IRTraversal.time_walk_block_ops",
    "بينتشماركس_ميكروبينتشماركس_تريت_A": "benchmarks.microbenchmarks.TraitA",
    "بينتشماركس_ميكروبينتشماركس_تريت_B": "benchmarks.microbenchmarks.TraitB",
    "بينتشماركس_ميكروبينتشماركس_جلب_كلون_وب": "benchmarks.microbenchmarks.get_clone_op",
    "بينتشماركس_ميكروبينتشماركس_جلب_وبتريت_سوبكلاس": "benchmarks.microbenchmarks.get_optrait_subclass",
    "بينتشماركس_ميكروبينتشماركس_وب_كريتيون": "benchmarks.microbenchmarks.OpCreation",
    "بينتشماركس_ميكروبينتشماركس_وب_كريتيون_وقت_وبيراتيون_إنشاء": "benchmarks.microbenchmarks.OpCreation.time_operation_create",
    "بينتشماركس_ميكروبينتشماركس_وب_كريتيون_وقت_وبيراتيون_إنشاء_وبتيميسيد": "benchmarks.microbenchmarks.OpCreation.time_operation_create_optimised",
    "بينتشماركس_ميكروبينتشماركس_وب_كريتيون_وقت_وبيراتيون_بويلد": "benchmarks.microbenchmarks.OpCreation.time_operation_build",
    "بينتشماركس_ميكروبينتشماركس_وب_كريتيون_وقت_وبيراتيون_كلون": "benchmarks.microbenchmarks.OpCreation.time_operation_clone",
    "بينتشماركس_ميكروبينتشماركس_وب_كريتيون_وقت_وبيراتيون_كلون_سينجل": "benchmarks.microbenchmarks.OpCreation.time_operation_clone_single",
    "بينتشماركس_ميكروبينتشماركس_وب_كريتيون_وقت_وبيراتيون_كونستانت_إنشاء": "benchmarks.microbenchmarks.OpCreation.time_operation_constant_create",
    "بينتشماركس_ميكروبينتشماركس_وب_كريتيون_وقت_وبيراتيون_كونستانت_ينيت": "benchmarks.microbenchmarks.OpCreation.time_operation_constant_init",
    "بينتشماركس_ميكروبينتشماركس_يكستينسيبيليتي": "benchmarks.microbenchmarks.Extensibility",
    "بينتشماركس_ميكروبينتشماركس_يكستينسيبيليتي_وقت_تريت_تشيك": "benchmarks.microbenchmarks.Extensibility.time_trait_check",
    "بينتشماركس_ميكروبينتشماركس_يكستينسيبيليتي_وقت_تريت_تشيك_سينجل": "benchmarks.microbenchmarks.Extensibility.time_trait_check_single",
    "بينتشماركس_ميكروبينتشماركس_يكستينسيبيليتي_وقت_تريت_تشيك_نيج": "benchmarks.microbenchmarks.Extensibility.time_trait_check_neg",
    "بينتشماركس_ميكروبينتشماركس_يكستينسيبيليتي_وقت_ينتيرفاك_تشيك": "benchmarks.microbenchmarks.Extensibility.time_interface_check",
    "بينتشماركس_ميكروبينتشماركس_يكستينسيبيليتي_وقت_ينتيرفاك_تشيك_تريت": "benchmarks.microbenchmarks.Extensibility.time_interface_check_trait",
    "بينتشماركس_ميكروبينتشماركس_يمبتي_وب": "benchmarks.microbenchmarks.EmptyOp",
    "بينتشماركس_ميكروبينتشماركس_يمبتي_وب_جلب_يردل_ديفينيتيون": "benchmarks.microbenchmarks.EmptyOp.get_irdl_definition",
    "بينتشماركس_ميكروبينتشماركس_يمبتي_وب_فيريفي": "benchmarks.microbenchmarks.EmptyOp.verify_",
    "بينتشماركس_ميكروبينتشماركس_يملك_تريت_A_وب": "benchmarks.microbenchmarks.HasTraitAOp",
    "بينتشماركس_ميكروبينتشماركس_يملك_تريت_A_وب_جلب_يردل_ديفينيتيون": "benchmarks.microbenchmarks.HasTraitAOp.get_irdl_definition",
    "بينتشماركس_ميكروبينتشماركس_يملك_تريت_A_وب_فيريفي": "benchmarks.microbenchmarks.HasTraitAOp.verify_",
    "بينتشماركس_ميكروبينتشماركس_يملك_كثير_تريت_وب": "benchmarks.microbenchmarks.HasManyTraitOp",
    "بينتشماركس_ميكروبينتشماركس_يملك_كثير_تريت_وب_جلب_يردل_ديفينيتيون": "benchmarks.microbenchmarks.HasManyTraitOp.get_irdl_definition",
    "بينتشماركس_ميكروبينتشماركس_يملك_كثير_تريت_وب_فيريفي": "benchmarks.microbenchmarks.HasManyTraitOp.verify_",
    "بينتشماركس_وارميد_تيميت_وارميد_تيميت": "benchmarks.warmed_timeit.warmed_timeit",
    "بينتشماركس_وركلودس_وركلود_بويلدير": "benchmarks.workloads.WorkloadBuilder",
    "بينتشماركس_وركلودس_وركلود_بويلدير_كونستانت_فولدينج": "benchmarks.workloads.WorkloadBuilder.constant_folding",
    "بينتشماركس_وركلودس_وركلود_بويلدير_كونستانت_فولدينج_مودول": "benchmarks.workloads.WorkloadBuilder.constant_folding_module",
    "بينتشماركس_وركلودس_وركلود_بويلدير_لارج_دينس_اتر": "benchmarks.workloads.WorkloadBuilder.large_dense_attr",
    "بينتشماركس_وركلودس_وركلود_بويلدير_لارج_دينس_اتر_مودول": "benchmarks.workloads.WorkloadBuilder.large_dense_attr_module",
    "بينتشماركس_وركلودس_وركلود_بويلدير_لارج_دينس_اتر_هيكس": "benchmarks.workloads.WorkloadBuilder.large_dense_attr_hex",
    "بينتشماركس_وركلودس_وركلود_بويلدير_لارج_كونستانت_تينسور": "benchmarks.workloads.WorkloadBuilder.large_constant_tensor",
    "بينتشماركس_وركلودس_وركلود_بويلدير_وراب_مودول": "benchmarks.workloads.WorkloadBuilder.wrap_module",
    "بينتشماركس_وركلودس_وركلود_بويلدير_يمبتي": "benchmarks.workloads.WorkloadBuilder.empty",
    "بينتشماركس_يمبورتس_يمبورت_XDSL": "benchmarks.imports.ImportXDSL",
    "بينتشماركس_يمبورتس_يمبورت_XDSL_وقت_يمبورت_كسدسل": "benchmarks.imports.ImportXDSL.time_import_xdsl",
    "بينتشماركس_يمبورتس_يمبورت_دياليكتس": "benchmarks.imports.ImportDialects",
    "بينتشماركس_يمبورتس_يمبورت_دياليكتس_وقت_كل_كونستانت_حمّل": "benchmarks.imports.ImportDialects.time_all_constant_load",
    "بينتشماركس_يمبورتس_يمبورت_دياليكتس_يجنور_وقت_اريث_حمّل": "benchmarks.imports.ImportDialects.ignore_time_arith_load",
    "بينتشماركس_يمبورتس_يمبورت_دياليكتس_يجنور_وقت_افين_حمّل": "benchmarks.imports.ImportDialects.ignore_time_affine_load",
    "بينتشماركس_يمبورتس_يمبورت_دياليكتس_يجنور_وقت_بويلتين_حمّل": "benchmarks.imports.ImportDialects.ignore_time_builtin_load",
    "بينتشماركس_يمبورتس_يمبورت_دياليكتس_يجنور_وقت_تيست_حمّل": "benchmarks.imports.ImportDialects.ignore_time_test_load",
    "بينتشماركس_يمبورتس_يمبورت_دياليكتس_يجنور_وقت_كف_حمّل": "benchmarks.imports.ImportDialects.ignore_time_cf_load",
    "بينتشماركس_يمبورتس_يمبورت_ينتيربريتيرس": "benchmarks.imports.ImportInterpreters",
    "بينتشماركس_يمبورتس_يمبورت_ينتيربريتيرس_وقت_كل_كونستانت_حمّل": "benchmarks.imports.ImportInterpreters.time_all_constant_load",
}

XDSL_CONSTS = {
    "بينتشماركس_بارسير_بارسير_وركلود_LARGE_DENSE_ATTR": "benchmarks.parser.Parser.WORKLOAD_LARGE_DENSE_ATTR",
    "بينتشماركس_بارسير_بارسير_وركلود_LARGE_DENSE_ATTR_HEX": "benchmarks.parser.Parser.WORKLOAD_LARGE_DENSE_ATTR_HEX",
    "بينتشماركس_بارسير_بارسير_وركلود_LARGE_كونستانت_تينسور": "benchmarks.parser.Parser.WORKLOAD_LARGE_CONSTANT_TENSOR",
    "بينتشماركس_بارسير_بارسير_وركلود_كونستانت_100": "benchmarks.parser.Parser.WORKLOAD_CONSTANT_100",
    "بينتشماركس_بارسير_بارسير_وركلود_كونستانت_1000": "benchmarks.parser.Parser.WORKLOAD_CONSTANT_1000",
    "بينتشماركس_ليكسير_ليكسير_وركلود_EMPTY": "benchmarks.lexer.Lexer.WORKLOAD_EMPTY",
    "بينتشماركس_ليكسير_ليكسير_وركلود_LARGE_DENSE_ATTR": "benchmarks.lexer.Lexer.WORKLOAD_LARGE_DENSE_ATTR",
    "بينتشماركس_ليكسير_ليكسير_وركلود_LARGE_DENSE_ATTR_HEX": "benchmarks.lexer.Lexer.WORKLOAD_LARGE_DENSE_ATTR_HEX",
    "بينتشماركس_ليكسير_ليكسير_وركلود_كونستانت_100": "benchmarks.lexer.Lexer.WORKLOAD_CONSTANT_100",
    "بينتشماركس_ليكسير_ليكسير_وركلود_كونستانت_1000": "benchmarks.lexer.Lexer.WORKLOAD_CONSTANT_1000",
    "بينتشماركس_ميكروبينتشماركس_IR_ترافيرسال_يكسامبل_BLOCK_NUM_OPS": "benchmarks.microbenchmarks.IRTraversal.EXAMPLE_BLOCK_NUM_OPS",
    "بينتشماركس_ميكروبينتشماركس_NUM_كونستروكتيد_تريتس": "benchmarks.microbenchmarks.NUM_CONSTRUCTED_TRAITS",
    "بينتشماركس_وارميد_تيميت_PERF_كاونتير_ريسولوتيون": "benchmarks.warmed_timeit.PERF_COUNTER_RESOLUTION",
    "بينتشماركس_وركلودس_HEX_CHARS": "benchmarks.workloads.HEX_CHARS",
    "بينتشماركس_وركلودس_عشوائي_SEED": "benchmarks.workloads.RANDOM_SEED",
}

IMPORT_MODULES = ['benchmarks', 'benchmarks.bench_utils', 'benchmarks.imports', 'benchmarks.lexer', 'benchmarks.llvm_backend', 'benchmarks.microbenchmarks', 'benchmarks.parser', 'benchmarks.printer', 'benchmarks.rewriting', 'benchmarks.verifier', 'benchmarks.warmed_timeit', 'benchmarks.workloads']
IMPORT_CHECK = r"(?<![\w.])(?:benchmarks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XDSL_HELP = [
    "# xdsl - مكتبة benchmarks للغة APL",
]

_XDSL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xdsl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XDSL_CONSTS:
        return XDSL_CONSTS[word]
    if word in XDSL_FUNCS:
        return XDSL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XDSL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XDSL_TOKEN.sub(_xdsl_replace, text)
