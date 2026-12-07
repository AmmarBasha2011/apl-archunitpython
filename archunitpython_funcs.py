"""مولّد تلقائياً — مكتبة archunitpython لـ APL.

مكتبة archunitpython للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية archunitpython، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARCHUNITPYTHON_FUNCS = {
    "ارتشونيتبيثون_إعداد_لودير_روليس_فروم_إعداد": "archunitpython.config.loader.rules_from_config",
    "ارتشونيتبيثون_إعداد_لودير_كونفيجوريد_رول": "archunitpython.config.loader.ConfiguredRule",
    "ارتشونيتبيثون_إعداد_لودير_كونفيجوريد_رول_تشيك": "archunitpython.config.loader.ConfiguredRule.check",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_باتيرن_اطوِ": "archunitpython.graph.graph_reporter.PatternCollapse",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف": "archunitpython.graph.graph_reporter.project_graph",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير": "archunitpython.graph.graph_reporter.ProjectGraphBuilder",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_إلى_جسون": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.to_json",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_إلى_د_2": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.to_d2",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_إلى_دوت": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.to_dot",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_إلى_كسف": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.to_csv",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_إلى_ميرميد": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.to_mermaid",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_إلى_هتمل": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.to_html",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_اطوِ_إلى_فولدير_ديبث": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.collapse_to_folder_depth",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_اطوِ_حسب_باتيرن": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.collapse_by_pattern",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_تضمين_سيلف_ديبيندينسيس": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.include_self_dependencies",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_تضمين_يكستيرنال_ديبيندينسيس": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.include_external_dependencies",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_تيتليد": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.titled",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_ديبيندينتس_من": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.dependents_of",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_ريتشابل_فروم": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.reachable_from",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_سنابشوت": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.snapshot",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_فوكوس_عند": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.focus_on",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_ويث_تشيك_خيارات": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.with_check_options",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_يكسبورت_اس_جسون": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.export_as_json",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_يكسبورت_اس_د_2": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.export_as_d2",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_يكسبورت_اس_دوت": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.export_as_dot",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_يكسبورت_اس_كسف": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.export_as_csv",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_يكسبورت_اس_ميرميد": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.export_as_mermaid",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_بروجيكت_جراف_بويلدير_يكسبورت_اس_هتمل": "archunitpython.graph.graph_reporter.ProjectGraphBuilder.export_as_html",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورت_سنابشوت": "archunitpython.graph.graph_reporter.GraphReportSnapshot",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورت_سوماري": "archunitpython.graph.graph_reporter.GraphReportSummary",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورت_نود": "archunitpython.graph.graph_reporter.GraphReportNode",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورت_يدج": "archunitpython.graph.graph_reporter.GraphReportEdge",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورتير": "archunitpython.graph.graph_reporter.GraphReporter",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورتير_إلى_جسون": "archunitpython.graph.graph_reporter.GraphReporter.to_json",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورتير_إلى_د_2": "archunitpython.graph.graph_reporter.GraphReporter.to_d2",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورتير_إلى_دوت": "archunitpython.graph.graph_reporter.GraphReporter.to_dot",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورتير_إلى_كسف": "archunitpython.graph.graph_reporter.GraphReporter.to_csv",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورتير_إلى_ميرميد": "archunitpython.graph.graph_reporter.GraphReporter.to_mermaid",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورتير_إلى_هتمل": "archunitpython.graph.graph_reporter.GraphReporter.to_html",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورتير_إنشاء_سنابشوت": "archunitpython.graph.graph_reporter.GraphReporter.create_snapshot",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورتير_يكسبورت_اس_جسون": "archunitpython.graph.graph_reporter.GraphReporter.export_as_json",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورتير_يكسبورت_اس_د_2": "archunitpython.graph.graph_reporter.GraphReporter.export_as_d2",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورتير_يكسبورت_اس_دوت": "archunitpython.graph.graph_reporter.GraphReporter.export_as_dot",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورتير_يكسبورت_اس_كسف": "archunitpython.graph.graph_reporter.GraphReporter.export_as_csv",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورتير_يكسبورت_اس_ميرميد": "archunitpython.graph.graph_reporter.GraphReporter.export_as_mermaid",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_ريبورتير_يكسبورت_اس_هتمل": "archunitpython.graph.graph_reporter.GraphReporter.export_as_html",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_جراف_كويري_خيارات": "archunitpython.graph.graph_reporter.GraphQueryOptions",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_فولدير_ديبث_اطوِ": "archunitpython.graph.graph_reporter.FolderDepthCollapse",
    "ارتشونيتبيثون_سليسيس_اسيرتيون_ادميسيبل_يدجيس_جاثير_بوسيتيف_فيولاتيونس": "archunitpython.slices.assertion.admissible_edges.gather_positive_violations",
    "ارتشونيتبيثون_سليسيس_اسيرتيون_ادميسيبل_يدجيس_جاثير_فيولاتيونس": "archunitpython.slices.assertion.admissible_edges.gather_violations",
    "ارتشونيتبيثون_سليسيس_اسيرتيون_ادميسيبل_يدجيس_فيولاتينج_يدج": "archunitpython.slices.assertion.admissible_edges.ViolatingEdge",
    "ارتشونيتبيثون_سليسيس_اسيرتيون_ادميسيبل_يدجيس_كوهيرينك_خيارات": "archunitpython.slices.assertion.admissible_edges.CoherenceOptions",
    "ارتشونيتبيثون_سليسيس_بروجيكتيون_سليسينج_بروجيكتيونس_شريحة_حسب_باتيرن": "archunitpython.slices.projection.slicing_projections.slice_by_pattern",
    "ارتشونيتبيثون_سليسيس_بروجيكتيون_سليسينج_بروجيكتيونس_شريحة_حسب_ريجيكس": "archunitpython.slices.projection.slicing_projections.slice_by_regex",
    "ارتشونيتبيثون_سليسيس_بروجيكتيون_سليسينج_بروجيكتيونس_شريحة_حسب_ملف_سوفيكس": "archunitpython.slices.projection.slicing_projections.slice_by_file_suffix",
    "ارتشونيتبيثون_سليسيس_بروجيكتيون_سليسينج_بروجيكتيونس_يدينتيتي": "archunitpython.slices.projection.slicing_projections.identity",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_بروجيكت_سليسيس": "archunitpython.slices.fluentapi.slices.project_slices",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_بوسيتيف_شرط_بويلدير": "archunitpython.slices.fluentapi.slices.PositiveConditionBuilder",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_بوسيتيف_شرط_بويلدير_ادهير_إلى_دياجرام": "archunitpython.slices.fluentapi.slices.PositiveConditionBuilder.adhere_to_diagram",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_بوسيتيف_شرط_بويلدير_ادهير_إلى_دياجرام_ين_ملف": "archunitpython.slices.fluentapi.slices.PositiveConditionBuilder.adhere_to_diagram_in_file",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_بوسيتيف_شرط_بويلدير_يجنورينج_ورفان_سليسيس": "archunitpython.slices.fluentapi.slices.PositiveConditionBuilder.ignoring_orphan_slices",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_بوسيتيف_شرط_بويلدير_يجنورينج_يكستيرنال_سليسيس": "archunitpython.slices.fluentapi.slices.PositiveConditionBuilder.ignoring_external_slices",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_بوسيتيف_شريحة_شرط": "archunitpython.slices.fluentapi.slices.PositiveSliceCondition",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_بوسيتيف_شريحة_شرط_تشيك": "archunitpython.slices.fluentapi.slices.PositiveSliceCondition.check",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_شريحة_شرط_بويلدير": "archunitpython.slices.fluentapi.slices.SliceConditionBuilder",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_شريحة_شرط_بويلدير_ديفينيد_حسب": "archunitpython.slices.fluentapi.slices.SliceConditionBuilder.defined_by",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_شريحة_شرط_بويلدير_ديفينيد_حسب_ريجيكس": "archunitpython.slices.fluentapi.slices.SliceConditionBuilder.defined_by_regex",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_شريحة_شرط_بويلدير_شاولد": "archunitpython.slices.fluentapi.slices.SliceConditionBuilder.should",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_شريحة_شرط_بويلدير_شاولد_نوت": "archunitpython.slices.fluentapi.slices.SliceConditionBuilder.should_not",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_نيجاتيف_شرط_بويلدير": "archunitpython.slices.fluentapi.slices.NegativeConditionBuilder",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_نيجاتيف_شرط_بويلدير_يحتوي_ديبيندينسي": "archunitpython.slices.fluentapi.slices.NegativeConditionBuilder.contain_dependency",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_نيجاتيف_شريحة_شرط": "archunitpython.slices.fluentapi.slices.NegativeSliceCondition",
    "ارتشونيتبيثون_سليسيس_فلوينتابي_سليسيس_نيجاتيف_شريحة_شرط_تشيك": "archunitpython.slices.fluentapi.slices.NegativeSliceCondition.check",
    "ارتشونيتبيثون_سليسيس_ومل_جينيرات_روليس_جينيرات_رول": "archunitpython.slices.uml.generate_rules.generate_rule",
    "ارتشونيتبيثون_سليسيس_ومل_جينيرات_روليس_رول": "archunitpython.slices.uml.generate_rules.Rule",
    "ارتشونيتبيثون_كومون_أنواع_باتيرن_ماتشينج_خيارات": "archunitpython.common.types.PatternMatchingOptions",
    "ارتشونيتبيثون_كومون_أنواع_صفّي": "archunitpython.common.types.Filter",
    "ارتشونيتبيثون_كومون_اسيرتيون_فيولاتيون_فيولاتيون": "archunitpython.common.assertion.violation.Violation",
    "ارتشونيتبيثون_كومون_اسيرتيون_فيولاتيون_يمبتي_تيست_فيولاتيون": "archunitpython.common.assertion.violation.EmptyTestViolation",
    "ارتشونيتبيثون_كومون_باتيرن_ماتشينج_مسار_ويثاوت_فيلينام": "archunitpython.common.pattern_matching.path_without_filename",
    "ارتشونيتبيثون_كومون_باتيرن_ماتشينج_مطابقات_أي_باتيرن": "archunitpython.common.pattern_matching.matches_any_pattern",
    "ارتشونيتبيثون_كومون_باتيرن_ماتشينج_مطابقات_باتيرن": "archunitpython.common.pattern_matching.matches_pattern",
    "ارتشونيتبيثون_كومون_باتيرن_ماتشينج_مطابقات_باتيرن_كلاسنام": "archunitpython.common.pattern_matching.matches_pattern_classname",
    "ارتشونيتبيثون_كومون_باتيرن_ماتشينج_مطابقات_كل_باتيرنس": "archunitpython.common.pattern_matching.matches_all_patterns",
    "ارتشونيتبيثون_كومون_باتيرن_ماتشينج_نورماليز_مسار": "archunitpython.common.pattern_matching.normalize_path",
    "ارتشونيتبيثون_كومون_باتيرن_ماتشينج_يكستراكت_فيلينام": "archunitpython.common.pattern_matching.extract_filename",
    "ارتشونيتبيثون_كومون_بروجيكتيون_أنواع_بروجيكتيد_نود": "archunitpython.common.projection.types.ProjectedNode",
    "ارتشونيتبيثون_كومون_بروجيكتيون_أنواع_بروجيكتيد_يدج": "archunitpython.common.projection.types.ProjectedEdge",
    "ارتشونيتبيثون_كومون_بروجيكتيون_أنواع_مابيد_يدج": "archunitpython.common.projection.types.MappedEdge",
    "ارتشونيتبيثون_كومون_بروجيكتيون_بروجيكت_نوديس_بروجيكت_إلى_نوديس": "archunitpython.common.projection.project_nodes.project_to_nodes",
    "ارتشونيتبيثون_كومون_بروجيكتيون_سيكليس_تارجان_سك_تارجان_SCC": "archunitpython.common.projection.cycles.tarjan_scc.TarjanSCC",
    "ارتشونيتبيثون_كومون_بروجيكتيون_سيكليس_تارجان_سك_تارجان_SCC_جد_سترونجلي_كونيكتيد_كومبونينتس": "archunitpython.common.projection.cycles.tarjan_scc.TarjanSCC.find_strongly_connected_components",
    "ارتشونيتبيثون_كومون_بروجيكتيون_سيكليس_جوهنسونس_ابسب_جوهنسونس_APSP": "archunitpython.common.projection.cycles.johnsons_apsp.JohnsonsAPSP",
    "ارتشونيتبيثون_كومون_بروجيكتيون_سيكليس_جوهنسونس_ابسب_جوهنسونس_APSP_جد_سيمبل_سيكليس": "archunitpython.common.projection.cycles.johnsons_apsp.JohnsonsAPSP.find_simple_cycles",
    "ارتشونيتبيثون_كومون_بروجيكتيون_سيكليس_دورة_وتيلس_دورة_وتيلس": "archunitpython.common.projection.cycles.cycle_utils.CycleUtils",
    "ارتشونيتبيثون_كومون_بروجيكتيون_سيكليس_دورة_وتيلس_دورة_وتيلس_ترانسفورم_يدج_بيانات": "archunitpython.common.projection.cycles.cycle_utils.CycleUtils.transform_edge_data",
    "ارتشونيتبيثون_كومون_بروجيكتيون_سيكليس_دورة_وتيلس_دورة_وتيلس_جد_فريد_نوديس": "archunitpython.common.projection.cycles.cycle_utils.CycleUtils.find_unique_nodes",
    "ارتشونيتبيثون_كومون_بروجيكتيون_سيكليس_دورة_وتيلس_دورة_وتيلس_جلب_اوتجوينج_نيغباورس": "archunitpython.common.projection.cycles.cycle_utils.CycleUtils.get_outgoing_neighbours",
    "ارتشونيتبيثون_كومون_بروجيكتيون_سيكليس_سيكليس_كالكولات_سيكليس": "archunitpython.common.projection.cycles.cycles.calculate_cycles",
    "ارتشونيتبيثون_كومون_بروجيكتيون_سيكليس_موديل_رقم_نود": "archunitpython.common.projection.cycles.model.NumberNode",
    "ارتشونيتبيثون_كومون_بروجيكتيون_سيكليس_موديل_رقم_يدج": "archunitpython.common.projection.cycles.model.NumberEdge",
    "ارتشونيتبيثون_كومون_بروجيكتيون_يدج_بروجيكتيونس_بير_يدج": "archunitpython.common.projection.edge_projections.per_edge",
    "ارتشونيتبيثون_كومون_بروجيكتيون_يدج_بروجيكتيونس_بير_يكستيرنال_يدج": "archunitpython.common.projection.edge_projections.per_external_edge",
    "ارتشونيتبيثون_كومون_بروجيكتيون_يدج_بروجيكتيونس_بير_ينتيرنال_يدج": "archunitpython.common.projection.edge_projections.per_internal_edge",
    "ارتشونيتبيثون_كومون_تسجيل_أنواع_تسجيل_خيارات": "archunitpython.common.logging.types.LoggingOptions",
    "ارتشونيتبيثون_كومون_تسجيل_ينسبيكتيون_ديبوج": "archunitpython.common.logging.inspection.debug",
    "ارتشونيتبيثون_كومون_تسجيل_ينسبيكتيون_ديبوج_ينابليد": "archunitpython.common.logging.inspection.debug_enabled",
    "ارتشونيتبيثون_كومون_تسجيل_ينسبيكتيون_ينسبيكتيون_سيسيون": "archunitpython.common.logging.inspection.InspectionSession",
    "ارتشونيتبيثون_كومون_تسجيل_ينسبيكتيون_ينسبيكتيون_سيسيون_أغلق": "archunitpython.common.logging.inspection.InspectionSession.close",
    "ارتشونيتبيثون_كومون_تسجيل_ينسبيكتيون_ينسبيكتيون_سيسيون_يميت": "archunitpython.common.logging.inspection.InspectionSession.emit",
    "ارتشونيتبيثون_كومون_خطأ_يرورس_تيتشنيكال_خطأ": "archunitpython.common.error.errors.TechnicalError",
    "ارتشونيتبيثون_كومون_خطأ_يرورس_وسير_خطأ": "archunitpython.common.error.errors.UserError",
    "ارتشونيتبيثون_كومون_ريجيكس_فاكتوري_ريجيكس_فاكتوري": "archunitpython.common.regex_factory.RegexFactory",
    "ارتشونيتبيثون_كومون_ريجيكس_فاكتوري_ريجيكس_فاكتوري_فولدير_ماتشير": "archunitpython.common.regex_factory.RegexFactory.folder_matcher",
    "ارتشونيتبيثون_كومون_ريجيكس_فاكتوري_ريجيكس_فاكتوري_فيلينام_ماتشير": "archunitpython.common.regex_factory.RegexFactory.filename_matcher",
    "ارتشونيتبيثون_كومون_ريجيكس_فاكتوري_ريجيكس_فاكتوري_كلاسنام_ماتشير": "archunitpython.common.regex_factory.RegexFactory.classname_matcher",
    "ارتشونيتبيثون_كومون_ريجيكس_فاكتوري_ريجيكس_فاكتوري_مسار_ماتشير": "archunitpython.common.regex_factory.RegexFactory.path_matcher",
    "ارتشونيتبيثون_كومون_ريجيكس_فاكتوري_ريجيكس_فاكتوري_يكساكت_ملف_ماتشير": "archunitpython.common.regex_factory.RegexFactory.exact_file_matcher",
    "ارتشونيتبيثون_كومون_فلوينتابي_تشيكابل_تشيك_خيارات": "archunitpython.common.fluentapi.checkable.CheckOptions",
    "ارتشونيتبيثون_كومون_فلوينتابي_تشيكابل_تشيكابل": "archunitpython.common.fluentapi.checkable.Checkable",
    "ارتشونيتبيثون_كومون_فلوينتابي_تشيكابل_تشيكابل_تشيك": "archunitpython.common.fluentapi.checkable.Checkable.check",
    "ارتشونيتبيثون_كومون_فلوينتابي_تشيكابل_رول_راتيونال_ميكسين": "archunitpython.common.fluentapi.checkable.RuleRationaleMixin",
    "ارتشونيتبيثون_كومون_فلوينتابي_تشيكابل_رول_راتيونال_ميكسين_بيكاوس": "archunitpython.common.fluentapi.checkable.RuleRationaleMixin.because",
    "ارتشونيتبيثون_كومون_فلوينتابي_ينسبيكتيون_ينسبيكت_تشيك": "archunitpython.common.fluentapi.inspection.inspect_check",
    "ارتشونيتبيثون_كومون_وتيل_ديكلاراتيون_ديتيكتور_ديكلاراتيون_كاونتس": "archunitpython.common.util.declaration_detector.DeclarationCounts",
    "ارتشونيتبيثون_كومون_وتيل_ديكلاراتيون_ديتيكتور_عدد_ديكلاراتيونس": "archunitpython.common.util.declaration_detector.count_declarations",
    "ارتشونيتبيثون_كومون_وتيل_ديكلاراتيون_ديتيكتور_هل_بروتوكول_كلاس": "archunitpython.common.util.declaration_detector.is_protocol_class",
    "ارتشونيتبيثون_كومون_وتيل_ديكلاراتيون_ديتيكتور_هل_مجرد_كلاس": "archunitpython.common.util.declaration_detector.is_abstract_class",
    "ارتشونيتبيثون_كومون_وتيل_ديكلاراتيون_ديتيكتور_هل_مجرد_ميثود": "archunitpython.common.util.declaration_detector.is_abstract_method",
    "ارتشونيتبيثون_كومون_وتيل_لوجير_تشيك_لوجير": "archunitpython.common.util.logger.CheckLogger",
    "ارتشونيتبيثون_كومون_وتيل_لوجير_تشيك_لوجير_أغلق": "archunitpython.common.util.logger.CheckLogger.close",
    "ارتشونيتبيثون_كومون_وتيل_لوجير_تشيك_لوجير_بدء_تشيك": "archunitpython.common.util.logger.CheckLogger.start_check",
    "ارتشونيتبيثون_كومون_وتيل_لوجير_تشيك_لوجير_خطأ": "archunitpython.common.util.logger.CheckLogger.error",
    "ارتشونيتبيثون_كومون_وتيل_لوجير_تشيك_لوجير_ديبوج": "archunitpython.common.util.logger.CheckLogger.debug",
    "ارتشونيتبيثون_كومون_وتيل_لوجير_تشيك_لوجير_سجل_بروجريس": "archunitpython.common.util.logger.CheckLogger.log_progress",
    "ارتشونيتبيثون_كومون_وتيل_لوجير_تشيك_لوجير_سجل_فيولاتيون": "archunitpython.common.util.logger.CheckLogger.log_violation",
    "ارتشونيتبيثون_كومون_وتيل_لوجير_تشيك_لوجير_معلومات": "archunitpython.common.util.logger.CheckLogger.info",
    "ارتشونيتبيثون_كومون_وتيل_لوجير_تشيك_لوجير_نهاية_تشيك": "archunitpython.common.util.logger.CheckLogger.end_check",
    "ارتشونيتبيثون_كومون_وتيل_لوجير_تشيك_لوجير_وارن": "archunitpython.common.util.logger.CheckLogger.warn",
    "ارتشونيتبيثون_كومون_يكستراكتيون_جراف_يدج": "archunitpython.common.extraction.graph.Edge",
    "ارتشونيتبيثون_كومون_يكستراكتيون_جراف_يمبورت_كيند": "archunitpython.common.extraction.graph.ImportKind",
}

ARCHUNITPYTHON_CONSTS = {
    "ارتشونيتبيثون_جراف_افتراضي_TITLE": "archunitpython.graph.DEFAULT_TITLE",
    "ارتشونيتبيثون_جراف_جراف_ريبورتير_افتراضي_TITLE": "archunitpython.graph.graph_reporter.DEFAULT_TITLE",
}

IMPORT_MODULES = ['archunitpython', 'archunitpython.common.assertion.violation', 'archunitpython.common.error.errors', 'archunitpython.common.extraction.extract_graph', 'archunitpython.common.extraction.graph', 'archunitpython.common.fluentapi.checkable', 'archunitpython.common.fluentapi.inspection', 'archunitpython.common.logging.inspection', 'archunitpython.common.logging.types', 'archunitpython.common.pattern_matching', 'archunitpython.common.projection.cycles.cycle_utils', 'archunitpython.common.projection.cycles.cycles', 'archunitpython.common.projection.cycles.johnsons_apsp', 'archunitpython.common.projection.cycles.model', 'archunitpython.common.projection.cycles.tarjan_scc', 'archunitpython.common.projection.edge_projections', 'archunitpython.common.projection.project_cycles', 'archunitpython.common.projection.project_edges', 'archunitpython.common.projection.project_nodes', 'archunitpython.common.projection.types', 'archunitpython.common.regex_factory', 'archunitpython.common.types', 'archunitpython.common.util.declaration_detector', 'archunitpython.common.util.logger', 'archunitpython.config.loader', 'archunitpython.files.assertion.custom_file_logic', 'archunitpython.files.assertion.cycle_free', 'archunitpython.files.assertion.depend_on_external_modules', 'archunitpython.files.assertion.depend_on_files', 'archunitpython.files.assertion.matching_files', 'archunitpython.files.fluentapi.files', 'archunitpython.graph', 'archunitpython.graph.graph_reporter', 'archunitpython.layers.assertion.layer_dependencies', 'archunitpython.layers.fluentapi.layers', 'archunitpython.metrics.assertion.metric_thresholds', 'archunitpython.metrics.calculation.count', 'archunitpython.metrics.calculation.distance', 'archunitpython.metrics.calculation.lcom', 'archunitpython.metrics.common.types', 'archunitpython.metrics.extraction.extract_class_info', 'archunitpython.metrics.fluentapi.export_utils', 'archunitpython.metrics.fluentapi.metrics', 'archunitpython.slices.assertion.admissible_edges', 'archunitpython.slices.fluentapi.slices', 'archunitpython.slices.projection.slicing_projections', 'archunitpython.slices.uml.export_diagram', 'archunitpython.slices.uml.generate_rules']
IMPORT_CHECK = r"(?<![\w.])(?:archunitpython)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARCHUNITPYTHON_HELP = [
    "# archunitpython - مكتبة archunitpython للغة APL",
]

_ARCHUNITPYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _archunitpython_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARCHUNITPYTHON_CONSTS:
        return ARCHUNITPYTHON_CONSTS[word]
    if word in ARCHUNITPYTHON_FUNCS:
        return ARCHUNITPYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARCHUNITPYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARCHUNITPYTHON_TOKEN.sub(_archunitpython_replace, text)
