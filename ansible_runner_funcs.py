"""مولّد تلقائياً — مكتبة ansible_runner لـ APL.

مكتبة ansible_runner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ansible_runner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANSIBLE_RUNNER_FUNCS = {
    "انسيبل_رونير_إعداد_انسيبل_كفج_انسيبل_كفج_إعداد": "ansible_runner.config.ansible_cfg.AnsibleCfgConfig",
    "انسيبل_رونير_إعداد_انسيبل_كفج_انسيبل_كفج_إعداد_بريبار_انسيبل_إعداد_كوماند": "ansible_runner.config.ansible_cfg.AnsibleCfgConfig.prepare_ansible_config_command",
    "انسيبل_رونير_إعداد_دوك_دوك_إعداد": "ansible_runner.config.doc.DocConfig",
    "انسيبل_رونير_إعداد_دوك_دوك_إعداد_بريبار_بلوجين_دوكس_كوماند": "ansible_runner.config.doc.DocConfig.prepare_plugin_docs_command",
    "انسيبل_رونير_إعداد_دوك_دوك_إعداد_بريبار_بلوجين_قائمة_كوماند": "ansible_runner.config.doc.DocConfig.prepare_plugin_list_command",
    "انسيبل_رونير_إعداد_دوك_دوك_إعداد_بريبار_رول_ارجسبيك_كوماند": "ansible_runner.config.doc.DocConfig.prepare_role_argspec_command",
    "انسيبل_رونير_إعداد_دوك_دوك_إعداد_بريبار_رول_قائمة_كوماند": "ansible_runner.config.doc.DocConfig.prepare_role_list_command",
    "انسيبل_رونير_إعداد_رونير_رونير_إعداد": "ansible_runner.config.runner.RunnerConfig",
    "انسيبل_رونير_إعداد_رونير_رونير_إعداد_بريبار": "ansible_runner.config.runner.RunnerConfig.prepare",
    "انسيبل_رونير_إعداد_رونير_رونير_إعداد_بريبار_كوماند": "ansible_runner.config.runner.RunnerConfig.prepare_command",
    "انسيبل_رونير_إعداد_رونير_رونير_إعداد_بريبار_ينف": "ansible_runner.config.runner.RunnerConfig.prepare_env",
    "انسيبل_رونير_إعداد_رونير_رونير_إعداد_بريبار_ينفينتوري": "ansible_runner.config.runner.RunnerConfig.prepare_inventory",
    "انسيبل_رونير_إعداد_رونير_رونير_إعداد_بويلد_بروسيس_يسولاتيون_تيمب_دير": "ansible_runner.config.runner.RunnerConfig.build_process_isolation_temp_dir",
    "انسيبل_رونير_إعداد_رونير_رونير_إعداد_جينيرات_انسيبل_كوماند": "ansible_runner.config.runner.RunnerConfig.generate_ansible_command",
    "انسيبل_رونير_إعداد_رونير_رونير_إعداد_هاندل_كوماند_وراب": "ansible_runner.config.runner.RunnerConfig.handle_command_wrap",
    "انسيبل_رونير_إعداد_رونير_رونير_إعداد_وراب_ارجس_فور_ساندبوكس": "ansible_runner.config.runner.RunnerConfig.wrap_args_for_sandbox",
    "انسيبل_رونير_إعداد_رونير_يكسيكوتيون_نمط": "ansible_runner.config.runner.ExecutionMode",
    "انسيبل_رونير_إعداد_كوماند_كوماند_إعداد": "ansible_runner.config.command.CommandConfig",
    "انسيبل_رونير_إعداد_كوماند_كوماند_إعداد_بريبار_شغّل_كوماند": "ansible_runner.config.command.CommandConfig.prepare_run_command",
    "انسيبل_رونير_إعداد_كوماند_كوماند_إعداد_شاولد_الوكات_تي": "ansible_runner.config.command.CommandConfig.should_allocate_tty",
    "انسيبل_رونير_إعداد_ينفينتوري_ينفينتوري_إعداد": "ansible_runner.config.inventory.InventoryConfig",
    "انسيبل_رونير_إعداد_ينفينتوري_ينفينتوري_إعداد_بريبار_ينفينتوري_كوماند": "ansible_runner.config.inventory.InventoryConfig.prepare_inventory_command",
    "انسيبل_رونير_اوتبوت_ديبوج": "ansible_runner.output.debug",
    "انسيبل_رونير_اوتبوت_ديسبلي": "ansible_runner.output.display",
    "انسيبل_رونير_اوتبوت_ضبط_تراسيباك": "ansible_runner.output.set_traceback",
    "انسيبل_رونير_اوتبوت_ضبط_ديبوج": "ansible_runner.output.set_debug",
    "انسيبل_رونير_اوتبوت_ضبط_لوجفيل": "ansible_runner.output.set_logfile",
    "انسيبل_رونير_اوتبوت_كونفيجور": "ansible_runner.output.configure",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_انسيبل_JSON_ينكودير_لوكال": "ansible_runner.display_callback.callback.awx_display.AnsibleJSONEncoderLocal",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_انسيبل_JSON_ينكودير_لوكال_افتراضي": "ansible_runner.display_callback.callback.awx_display.AnsibleJSONEncoderLocal.default",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_ديسبلي_ويث_كونتيكست": "ansible_runner.display_callback.callback.awx_display.display_with_context",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول": "ansible_runner.display_callback.callback.awx_display.CallbackModule",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_امسح_بلي": "ansible_runner.display_callback.callback.awx_display.CallbackModule.clear_play",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_امسح_تاسك": "ansible_runner.display_callback.callback.awx_display.CallbackModule.clear_task",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ضبط_بلي": "ansible_runner.display_callback.callback.awx_display.CallbackModule.set_play",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ضبط_بليبوك": "ansible_runner.display_callback.callback.awx_display.CallbackModule.set_playbook",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ضبط_تاسك": "ansible_runner.display_callback.callback.awx_display.CallbackModule.set_task",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ضبط_خيارات": "ansible_runner.display_callback.callback.awx_display.CallbackModule.set_options",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_إحصاءات": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_stats",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_بدء": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_start",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_بلي_بدء": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_play_start",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_تاسك_بدء": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_task_start",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_تضمين": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_include",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_سيتوب": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_setup",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_فارس_برومبت": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_vars_prompt",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_كلينوب_تاسك_بدء": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_cleanup_task_start",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_نو_هوستس_ريمينينج": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_no_hosts_remaining",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_نو_هوستس_ماتشيد": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_no_hosts_matched",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_نوت_يمبورت_فور_هوست": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_not_import_for_host",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_نوتيفي": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_notify",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_هاندلير_تاسك_بدء": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_handler_task_start",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_يمبورت_فور_هوست": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_import_for_host",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_إعادة_محاولة": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_retry",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_اسينك_بول": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_async_poll",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_اسينك_فيليد": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_async_failed",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_اسينك_وك": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_async_ok",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_بدء": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_start",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_سكيبيد": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_skipped",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_فيليد": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_failed",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_ملف_ديف": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_file_diff",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_نو_هوستس": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_no_hosts",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_وك": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_ok",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_ونريتشابل": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_unreachable",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عنصر_عند_سكيبيد": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_item_on_skipped",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عنصر_عند_فيليد": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_item_on_failed",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عنصر_عند_وك": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_item_on_ok",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_عند_ملف_ديف": "ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_on_file_diff",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_كابتور_يفينت_بيانات": "ansible_runner.display_callback.callback.awx_display.CallbackModule.capture_event_data",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_كورينت_وقت": "ansible_runner.display_callback.callback.awx_display.current_time",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_ويث_فيربوسيتي": "ansible_runner.display_callback.callback.awx_display.with_verbosity",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_ويث_كونتيكست": "ansible_runner.display_callback.callback.awx_display.with_context",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يسولاتيد_ملف_اكتب": "ansible_runner.display_callback.callback.awx_display.IsolatedFileWrite",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يسولاتيد_ملف_اكتب_ضبط": "ansible_runner.display_callback.callback.awx_display.IsolatedFileWrite.set",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست": "ansible_runner.display_callback.callback.awx_display.EventContext",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_أضف_جلوبال": "ansible_runner.display_callback.callback.awx_display.EventContext.add_global",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_أضف_لوكال": "ansible_runner.display_callback.callback.awx_display.EventContext.add_local",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_احذف_جلوبال": "ansible_runner.display_callback.callback.awx_display.EventContext.remove_global",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_احذف_لوكال": "ansible_runner.display_callback.callback.awx_display.EventContext.remove_local",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_جلب": "ansible_runner.display_callback.callback.awx_display.EventContext.get",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_جلب_بداية_قاموس": "ansible_runner.display_callback.callback.awx_display.EventContext.get_begin_dict",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_جلب_جلوبال": "ansible_runner.display_callback.callback.awx_display.EventContext.get_global",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_جلب_لوكال": "ansible_runner.display_callback.callback.awx_display.EventContext.get_local",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_جلب_نهاية_قاموس": "ansible_runner.display_callback.callback.awx_display.EventContext.get_end_dict",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_ضبط_جلوبال": "ansible_runner.display_callback.callback.awx_display.EventContext.set_global",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_ضبط_لوكال": "ansible_runner.display_callback.callback.awx_display.EventContext.set_local",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_فرّغ": "ansible_runner.display_callback.callback.awx_display.EventContext.dump",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_فرّغ_بداية": "ansible_runner.display_callback.callback.awx_display.EventContext.dump_begin",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_فرّغ_نهاية": "ansible_runner.display_callback.callback.awx_display.EventContext.dump_end",
    "انسيبل_رونير_رونير_رونير": "ansible_runner.runner.Runner",
    "انسيبل_رونير_رونير_رونير_جلب_فاكت_ذاكرة_مؤقتة": "ansible_runner.runner.Runner.get_fact_cache",
    "انسيبل_رونير_رونير_رونير_ستاتوس_رد_نداء": "ansible_runner.runner.Runner.status_callback",
    "انسيبل_رونير_رونير_رونير_شغّل": "ansible_runner.runner.Runner.run",
    "انسيبل_رونير_رونير_رونير_ضبط_فاكت_ذاكرة_مؤقتة": "ansible_runner.runner.Runner.set_fact_cache",
    "انسيبل_رونير_رونير_رونير_كيل_كونتينير": "ansible_runner.runner.Runner.kill_container",
    "انسيبل_رونير_رونير_رونير_هاندل_تيرميناتيون": "ansible_runner.runner.Runner.handle_termination",
    "انسيبل_رونير_رونير_رونير_هوست_يفينتس": "ansible_runner.runner.Runner.host_events",
    "انسيبل_رونير_رونير_رونير_يفينت_رد_نداء": "ansible_runner.runner.Runner.event_callback",
    "انسيبل_رونير_ستريمينج_UUID_ينكودير": "ansible_runner.streaming.UUIDEncoder",
    "انسيبل_رونير_ستريمينج_UUID_ينكودير_افتراضي": "ansible_runner.streaming.UUIDEncoder.default",
    "انسيبل_رونير_ستريمينج_بروسيسور": "ansible_runner.streaming.Processor",
    "انسيبل_رونير_ستريمينج_بروسيسور_ارتيفاكتس_رد_نداء": "ansible_runner.streaming.Processor.artifacts_callback",
    "انسيبل_رونير_ستريمينج_بروسيسور_ستاتوس_رد_نداء": "ansible_runner.streaming.Processor.status_callback",
    "انسيبل_رونير_ستريمينج_بروسيسور_شغّل": "ansible_runner.streaming.Processor.run",
    "انسيبل_رونير_ستريمينج_بروسيسور_يفينت_رد_نداء": "ansible_runner.streaming.Processor.event_callback",
    "انسيبل_رونير_ستريمينج_ترانسميتير": "ansible_runner.streaming.Transmitter",
    "انسيبل_رونير_ستريمينج_ترانسميتير_شغّل": "ansible_runner.streaming.Transmitter.run",
    "انسيبل_رونير_ستريمينج_موك_إعداد": "ansible_runner.streaming.MockConfig",
    "انسيبل_رونير_ستريمينج_وركير": "ansible_runner.streaming.Worker",
    "انسيبل_رونير_ستريمينج_وركير_ارتيفاكتس_هاندلير": "ansible_runner.streaming.Worker.artifacts_handler",
    "انسيبل_رونير_ستريمينج_وركير_حدّث_باثس": "ansible_runner.streaming.Worker.update_paths",
    "انسيبل_رونير_ستريمينج_وركير_ستاتوس_هاندلير": "ansible_runner.streaming.Worker.status_handler",
    "انسيبل_رونير_ستريمينج_وركير_شغّل": "ansible_runner.streaming.Worker.run",
    "انسيبل_رونير_ستريمينج_وركير_فينيشيد_رد_نداء": "ansible_runner.streaming.Worker.finished_callback",
    "انسيبل_رونير_ستريمينج_وركير_يفينت_هاندلير": "ansible_runner.streaming.Worker.event_handler",
    "انسيبل_رونير_كلينوب_أضف_كلينوب_ارجس": "ansible_runner.cleanup.add_cleanup_args",
    "انسيبل_رونير_كلينوب_احذف_اسوسياتيد_فولديرس": "ansible_runner.cleanup.delete_associated_folders",
    "انسيبل_رونير_كلينوب_بروجيكت_يدينتس": "ansible_runner.cleanup.project_idents",
    "انسيبل_رونير_كلينوب_برون_يماجيس": "ansible_runner.cleanup.prune_images",
    "انسيبل_رونير_كلينوب_شغّل_كلينوب": "ansible_runner.cleanup.run_cleanup",
    "انسيبل_رونير_كلينوب_شغّل_كوماند": "ansible_runner.cleanup.run_command",
    "انسيبل_رونير_كلينوب_فاليدات_باتيرن": "ansible_runner.cleanup.validate_pattern",
    "انسيبل_رونير_كلينوب_كلينوب_ديرس": "ansible_runner.cleanup.cleanup_dirs",
    "انسيبل_رونير_كلينوب_كلينوب_يماجيس": "ansible_runner.cleanup.cleanup_images",
    "انسيبل_رونير_كلينوب_هل_اليف": "ansible_runner.cleanup.is_alive",
    "انسيبل_رونير_لودير_ارتيفاكت_لودير": "ansible_runner.loader.ArtifactLoader",
    "انسيبل_رونير_لودير_ارتيفاكت_لودير_ابسباث": "ansible_runner.loader.ArtifactLoader.abspath",
    "انسيبل_رونير_لودير_ارتيفاكت_لودير_حمّل_ملف": "ansible_runner.loader.ArtifactLoader.load_file",
    "انسيبل_رونير_لودير_ارتيفاكت_لودير_يسفيل": "ansible_runner.loader.ArtifactLoader.isfile",
    "انسيبل_رونير_وتيلس_أساس_64_يو_أساس_64_IO": "ansible_runner.utils.base64io.Base64IO",
    "انسيبل_رونير_وتيلس_أساس_64_يو_أساس_64_IO_أغلق": "ansible_runner.utils.base64io.Base64IO.close",
    "انسيبل_رونير_وتيلس_أساس_64_يو_أساس_64_IO_اقرأ": "ansible_runner.utils.base64io.Base64IO.read",
    "انسيبل_رونير_وتيلس_أساس_64_يو_أساس_64_IO_اكتب": "ansible_runner.utils.base64io.Base64IO.write",
    "انسيبل_رونير_وتيلس_أساس_64_يو_أساس_64_IO_ريدابل": "ansible_runner.utils.base64io.Base64IO.readable",
    "انسيبل_رونير_وتيلس_أساس_64_يو_أساس_64_IO_فلوش": "ansible_runner.utils.base64io.Base64IO.flush",
    "انسيبل_رونير_وتيلس_أساس_64_يو_أساس_64_IO_وريتابل": "ansible_runner.utils.base64io.Base64IO.writable",
    "انسيبل_رونير_وتيلس_ارجس_2_كمدلين": "ansible_runner.utils.args2cmdline",
    "انسيبل_رونير_وتيلس_افتح_الأول_دخولاً_اكتب": "ansible_runner.utils.open_fifo_write",
    "انسيبل_رونير_وتيلس_اوتبوت_يفينت_صفّي": "ansible_runner.utils.OutputEventFilter",
    "انسيبل_رونير_وتيلس_اوتبوت_يفينت_صفّي_أغلق": "ansible_runner.utils.OutputEventFilter.close",
    "انسيبل_رونير_وتيلس_اوتبوت_يفينت_صفّي_اكتب": "ansible_runner.utils.OutputEventFilter.write",
    "انسيبل_رونير_وتيلس_اوتبوت_يفينت_صفّي_فلوش": "ansible_runner.utils.OutputEventFilter.flush",
    "انسيبل_رونير_وتيلس_بونتش": "ansible_runner.utils.Bunch",
    "انسيبل_رونير_وتيلس_بونتش_جلب": "ansible_runner.utils.Bunch.get",
    "انسيبل_رونير_وتيلس_بونتش_حدّث": "ansible_runner.utils.Bunch.update",
    "انسيبل_رونير_وتيلس_تشيك_يسولاتيون_يكسيكوتابل_ينستاليد": "ansible_runner.utils.check_isolation_executable_installed",
    "انسيبل_رونير_وتيلس_جلب_بلوجين_دير": "ansible_runner.utils.get_plugin_dir",
    "انسيبل_رونير_وتيلس_جلب_رد_نداء_دير": "ansible_runner.utils.get_callback_dir",
    "انسيبل_رونير_وتيلس_جلب_يكسيكوتابل_مسار": "ansible_runner.utils.get_executable_path",
    "انسيبل_رونير_وتيلس_ريجيستير_فور_كلينوب": "ansible_runner.utils.register_for_cleanup",
    "انسيبل_رونير_وتيلس_سانيتيز_جسون_ريسبونس": "ansible_runner.utils.sanitize_json_response",
    "انسيبل_رونير_وتيلس_سانيتيز_كونتينير_اسم": "ansible_runner.utils.sanitize_container_name",
    "انسيبل_رونير_وتيلس_ستريمينج_تدفق_دير": "ansible_runner.utils.streaming.stream_dir",
    "انسيبل_رونير_وتيلس_ستريمينج_ونستريم_دير": "ansible_runner.utils.streaming.unstream_dir",
    "انسيبل_رونير_وتيلس_سيجنال_هاندلير": "ansible_runner.utils.signal_handler",
    "انسيبل_رونير_وتيلس_فرّغ_ارتيفاكت": "ansible_runner.utils.dump_artifact",
    "انسيبل_رونير_وتيلس_فرّغ_ارتيفاكتس": "ansible_runner.utils.dump_artifacts",
    "انسيبل_رونير_وتيلس_كاباسيتي_جلب_كبو_عدد": "ansible_runner.utils.capacity.get_cpu_count",
    "انسيبل_رونير_وتيلس_كاباسيتي_جلب_ميم_ين_بايتات": "ansible_runner.utils.capacity.get_mem_in_bytes",
    "انسيبل_رونير_وتيلس_كاباسيتي_ينسور_ويد": "ansible_runner.utils.capacity.ensure_uuid",
    "انسيبل_رونير_وتيلس_كلي_ماونتس": "ansible_runner.utils.cli_mounts",
    "انسيبل_رونير_وتيلس_كلينوب_ارتيفاكت_دير": "ansible_runner.utils.cleanup_artifact_dir",
    "انسيبل_رونير_وتيلس_كلينوب_فولدير": "ansible_runner.utils.cleanup_folder",
    "انسيبل_رونير_وتيلس_كوليكت_جديد_يفينتس": "ansible_runner.utils.collect_new_events",
    "انسيبل_رونير_وتيلس_هل_دير_ونير": "ansible_runner.utils.is_dir_owner",
    "انسيبل_رونير_وتيلس_يسبليبوك": "ansible_runner.utils.isplaybook",
    "انسيبل_رونير_وتيلس_يسينفينتوري": "ansible_runner.utils.isinventory",
    "انسيبل_رونير_وتيلس_ينسور_نص": "ansible_runner.utils.ensure_str",
    "انسيبل_رونير_يكسيبتيونس_انسيبل_رونير_استثناء": "ansible_runner.exceptions.AnsibleRunnerException",
    "انسيبل_رونير_يكسيبتيونس_رد_نداء_خطأ": "ansible_runner.exceptions.CallbackError",
    "انسيبل_رونير_يكسيبتيونس_كونفيجوراتيون_خطأ": "ansible_runner.exceptions.ConfigurationError",
    "انسيبل_رونير_ينتيرفاك_جلب_انسيبل_إعداد": "ansible_runner.interface.get_ansible_config",
    "انسيبل_رونير_ينتيرفاك_جلب_بلوجين_دوكس": "ansible_runner.interface.get_plugin_docs",
    "انسيبل_رونير_ينتيرفاك_جلب_بلوجين_دوكس_اسينك": "ansible_runner.interface.get_plugin_docs_async",
    "انسيبل_رونير_ينتيرفاك_جلب_بلوجين_قائمة": "ansible_runner.interface.get_plugin_list",
    "انسيبل_رونير_ينتيرفاك_جلب_رول_ارجسبيك": "ansible_runner.interface.get_role_argspec",
    "انسيبل_رونير_ينتيرفاك_جلب_رول_قائمة": "ansible_runner.interface.get_role_list",
    "انسيبل_رونير_ينتيرفاك_جلب_ينفينتوري": "ansible_runner.interface.get_inventory",
    "انسيبل_رونير_ينتيرفاك_شغّل": "ansible_runner.interface.run",
    "انسيبل_رونير_ينتيرفاك_شغّل_اسينك": "ansible_runner.interface.run_async",
    "انسيبل_رونير_ينتيرفاك_شغّل_كوماند": "ansible_runner.interface.run_command",
    "انسيبل_رونير_ينتيرفاك_شغّل_كوماند_اسينك": "ansible_runner.interface.run_command_async",
    "انسيبل_رونير_ينتيرفاك_ينيت_بلوجين_دوكس_إعداد": "ansible_runner.interface.init_plugin_docs_config",
    "انسيبل_رونير_ينتيرفاك_ينيت_رونير": "ansible_runner.interface.init_runner",
    "انسيبل_رونير_ينتيرفاك_ينيت_كوماند_إعداد": "ansible_runner.interface.init_command_config",
}

ANSIBLE_RUNNER_CONSTS = {
    "انسيبل_رونير_إعداد_رونير_يكسيكوتيون_نمط_NONE": "ansible_runner.config.runner.ExecutionMode.NONE",
    "انسيبل_رونير_إعداد_رونير_يكسيكوتيون_نمط_RAW": "ansible_runner.config.runner.ExecutionMode.RAW",
    "انسيبل_رونير_إعداد_رونير_يكسيكوتيون_نمط_انسيبل": "ansible_runner.config.runner.ExecutionMode.ANSIBLE",
    "انسيبل_رونير_إعداد_رونير_يكسيكوتيون_نمط_انسيبل_بليبوك": "ansible_runner.config.runner.ExecutionMode.ANSIBLE_PLAYBOOK",
    "انسيبل_رونير_اوتبوت_DEBUG_ينابليد": "ansible_runner.output.DEBUG_ENABLED",
    "انسيبل_رونير_اوتبوت_تراسيباك_ينابليد": "ansible_runner.output.TRACEBACK_ENABLED",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_IS_ADHOC": "ansible_runner.display_callback.callback.awx_display.IS_ADHOC",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_دوكومينتاتيون": "ansible_runner.display_callback.callback.awx_display.DOCUMENTATION",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_رد_نداء_NAME": "ansible_runner.display_callback.callback.awx_display.CallbackModule.CALLBACK_NAME",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_رد_نداء_TYPE": "ansible_runner.display_callback.callback.awx_display.CallbackModule.CALLBACK_TYPE",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_رد_نداء_فيرسيون": "ansible_runner.display_callback.callback.awx_display.CallbackModule.CALLBACK_VERSION",
    "انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_سينسوريد": "ansible_runner.display_callback.callback.awx_display.CENSORED",
    "انسيبل_رونير_ديفاولتس_AUTO_إنشاء_نامينج": "ansible_runner.defaults.AUTO_CREATE_NAMING",
    "انسيبل_رونير_ديفاولتس_GRACE_بيريود_افتراضي": "ansible_runner.defaults.GRACE_PERIOD_DEFAULT",
    "انسيبل_رونير_رونير_PIPE": "ansible_runner.runner.PIPE",
    "انسيبل_رونير_كلينوب_GRACE_بيريود_افتراضي": "ansible_runner.cleanup.GRACE_PERIOD_DEFAULT",
    "انسيبل_رونير_وتيلس_أساس_64_يو_لوجير_NAME": "ansible_runner.utils.base64io.LOGGER_NAME",
}

IMPORT_MODULES = ['ansible_runner', 'ansible_runner.cleanup', 'ansible_runner.config.ansible_cfg', 'ansible_runner.config.command', 'ansible_runner.config.doc', 'ansible_runner.config.inventory', 'ansible_runner.config.runner', 'ansible_runner.defaults', 'ansible_runner.display_callback.callback.awx_display', 'ansible_runner.exceptions', 'ansible_runner.interface', 'ansible_runner.loader', 'ansible_runner.output', 'ansible_runner.runner', 'ansible_runner.streaming', 'ansible_runner.utils', 'ansible_runner.utils.base64io', 'ansible_runner.utils.capacity', 'ansible_runner.utils.streaming']
IMPORT_CHECK = r"(?<![\w.])(?:ansible_runner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANSIBLE_RUNNER_HELP = [
    "# ansible_runner - مكتبة ansible_runner للغة APL",
]

_ANSIBLE_RUNNER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ansible_runner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANSIBLE_RUNNER_CONSTS:
        return ANSIBLE_RUNNER_CONSTS[word]
    if word in ANSIBLE_RUNNER_FUNCS:
        return ANSIBLE_RUNNER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANSIBLE_RUNNER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANSIBLE_RUNNER_TOKEN.sub(_ansible_runner_replace, text)
