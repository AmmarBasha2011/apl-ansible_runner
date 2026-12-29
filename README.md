Last updated: 2026-12-07

# مكتبة ansible_runner للغة APL

مكتبة ansible_runner للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ansible_runner`.

## التثبيت

```
عمار مكتبة تحميل ansible_runner
```

أو من داخل مشروعك:

```apl
استورد ansible_runner
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ansible_runner`، فلازم تكون متسطبة:

```
pip install ansible-runner
```

## الكلمات اللي بتضيفها

**201 عنصراً عربياً** (الدوال: 184، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `انسيبل_رونير_إعداد_انسيبل_كفج_انسيبل_كفج_إعداد` | `ansible_runner.config.ansible_cfg.AnsibleCfgConfig` | دالة |
| `انسيبل_رونير_إعداد_انسيبل_كفج_انسيبل_كفج_إعداد_بريبار_انسيبل_إعداد_كوماند` | `ansible_runner.config.ansible_cfg.AnsibleCfgConfig.prepare_ansible_config_command` | دالة |
| `انسيبل_رونير_إعداد_دوك_دوك_إعداد` | `ansible_runner.config.doc.DocConfig` | دالة |
| `انسيبل_رونير_إعداد_دوك_دوك_إعداد_بريبار_بلوجين_دوكس_كوماند` | `ansible_runner.config.doc.DocConfig.prepare_plugin_docs_command` | دالة |
| `انسيبل_رونير_إعداد_دوك_دوك_إعداد_بريبار_بلوجين_قائمة_كوماند` | `ansible_runner.config.doc.DocConfig.prepare_plugin_list_command` | دالة |
| `انسيبل_رونير_إعداد_دوك_دوك_إعداد_بريبار_رول_ارجسبيك_كوماند` | `ansible_runner.config.doc.DocConfig.prepare_role_argspec_command` | دالة |
| `انسيبل_رونير_إعداد_دوك_دوك_إعداد_بريبار_رول_قائمة_كوماند` | `ansible_runner.config.doc.DocConfig.prepare_role_list_command` | دالة |
| `انسيبل_رونير_إعداد_رونير_رونير_إعداد` | `ansible_runner.config.runner.RunnerConfig` | دالة |
| `انسيبل_رونير_إعداد_رونير_رونير_إعداد_بريبار` | `ansible_runner.config.runner.RunnerConfig.prepare` | دالة |
| `انسيبل_رونير_إعداد_رونير_رونير_إعداد_بريبار_كوماند` | `ansible_runner.config.runner.RunnerConfig.prepare_command` | دالة |
| `انسيبل_رونير_إعداد_رونير_رونير_إعداد_بريبار_ينف` | `ansible_runner.config.runner.RunnerConfig.prepare_env` | دالة |
| `انسيبل_رونير_إعداد_رونير_رونير_إعداد_بريبار_ينفينتوري` | `ansible_runner.config.runner.RunnerConfig.prepare_inventory` | دالة |
| `انسيبل_رونير_إعداد_رونير_رونير_إعداد_بويلد_بروسيس_يسولاتيون_تيمب_دير` | `ansible_runner.config.runner.RunnerConfig.build_process_isolation_temp_dir` | دالة |
| `انسيبل_رونير_إعداد_رونير_رونير_إعداد_جينيرات_انسيبل_كوماند` | `ansible_runner.config.runner.RunnerConfig.generate_ansible_command` | دالة |
| `انسيبل_رونير_إعداد_رونير_رونير_إعداد_هاندل_كوماند_وراب` | `ansible_runner.config.runner.RunnerConfig.handle_command_wrap` | دالة |
| `انسيبل_رونير_إعداد_رونير_رونير_إعداد_وراب_ارجس_فور_ساندبوكس` | `ansible_runner.config.runner.RunnerConfig.wrap_args_for_sandbox` | دالة |
| `انسيبل_رونير_إعداد_رونير_يكسيكوتيون_نمط` | `ansible_runner.config.runner.ExecutionMode` | دالة |
| `انسيبل_رونير_إعداد_كوماند_كوماند_إعداد` | `ansible_runner.config.command.CommandConfig` | دالة |
| `انسيبل_رونير_إعداد_كوماند_كوماند_إعداد_بريبار_شغّل_كوماند` | `ansible_runner.config.command.CommandConfig.prepare_run_command` | دالة |
| `انسيبل_رونير_إعداد_كوماند_كوماند_إعداد_شاولد_الوكات_تي` | `ansible_runner.config.command.CommandConfig.should_allocate_tty` | دالة |
| `انسيبل_رونير_إعداد_ينفينتوري_ينفينتوري_إعداد` | `ansible_runner.config.inventory.InventoryConfig` | دالة |
| `انسيبل_رونير_إعداد_ينفينتوري_ينفينتوري_إعداد_بريبار_ينفينتوري_كوماند` | `ansible_runner.config.inventory.InventoryConfig.prepare_inventory_command` | دالة |
| `انسيبل_رونير_اوتبوت_ديبوج` | `ansible_runner.output.debug` | دالة |
| `انسيبل_رونير_اوتبوت_ديسبلي` | `ansible_runner.output.display` | دالة |
| `انسيبل_رونير_اوتبوت_ضبط_تراسيباك` | `ansible_runner.output.set_traceback` | دالة |
| `انسيبل_رونير_اوتبوت_ضبط_ديبوج` | `ansible_runner.output.set_debug` | دالة |
| `انسيبل_رونير_اوتبوت_ضبط_لوجفيل` | `ansible_runner.output.set_logfile` | دالة |
| `انسيبل_رونير_اوتبوت_كونفيجور` | `ansible_runner.output.configure` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_انسيبل_JSON_ينكودير_لوكال` | `ansible_runner.display_callback.callback.awx_display.AnsibleJSONEncoderLocal` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_انسيبل_JSON_ينكودير_لوكال_افتراضي` | `ansible_runner.display_callback.callback.awx_display.AnsibleJSONEncoderLocal.default` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_ديسبلي_ويث_كونتيكست` | `ansible_runner.display_callback.callback.awx_display.display_with_context` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول` | `ansible_runner.display_callback.callback.awx_display.CallbackModule` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_امسح_بلي` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.clear_play` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_امسح_تاسك` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.clear_task` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ضبط_بلي` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.set_play` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ضبط_بليبوك` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.set_playbook` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ضبط_تاسك` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.set_task` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ضبط_خيارات` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.set_options` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_إحصاءات` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_stats` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_بدء` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_start` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_بلي_بدء` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_play_start` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_تاسك_بدء` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_task_start` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_تضمين` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_include` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_سيتوب` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_setup` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_فارس_برومبت` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_vars_prompt` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_كلينوب_تاسك_بدء` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_cleanup_task_start` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_نو_هوستس_ريمينينج` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_no_hosts_remaining` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_نو_هوستس_ماتشيد` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_no_hosts_matched` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_نوت_يمبورت_فور_هوست` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_not_import_for_host` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_نوتيفي` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_notify` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_هاندلير_تاسك_بدء` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_handler_task_start` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_بليبوك_عند_يمبورت_فور_هوست` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_playbook_on_import_for_host` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_إعادة_محاولة` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_retry` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_اسينك_بول` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_async_poll` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_اسينك_فيليد` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_async_failed` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_اسينك_وك` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_async_ok` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_بدء` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_start` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_سكيبيد` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_skipped` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_فيليد` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_failed` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_ملف_ديف` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_file_diff` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_نو_هوستس` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_no_hosts` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_وك` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_ok` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عند_ونريتشابل` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_on_unreachable` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عنصر_عند_سكيبيد` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_item_on_skipped` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عنصر_عند_فيليد` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_item_on_failed` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_رونير_عنصر_عند_وك` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_runner_item_on_ok` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_ف_2_عند_ملف_ديف` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.v2_on_file_diff` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_كابتور_يفينت_بيانات` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.capture_event_data` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_كورينت_وقت` | `ansible_runner.display_callback.callback.awx_display.current_time` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_ويث_فيربوسيتي` | `ansible_runner.display_callback.callback.awx_display.with_verbosity` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_ويث_كونتيكست` | `ansible_runner.display_callback.callback.awx_display.with_context` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يسولاتيد_ملف_اكتب` | `ansible_runner.display_callback.callback.awx_display.IsolatedFileWrite` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يسولاتيد_ملف_اكتب_ضبط` | `ansible_runner.display_callback.callback.awx_display.IsolatedFileWrite.set` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست` | `ansible_runner.display_callback.callback.awx_display.EventContext` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_أضف_جلوبال` | `ansible_runner.display_callback.callback.awx_display.EventContext.add_global` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_أضف_لوكال` | `ansible_runner.display_callback.callback.awx_display.EventContext.add_local` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_احذف_جلوبال` | `ansible_runner.display_callback.callback.awx_display.EventContext.remove_global` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_احذف_لوكال` | `ansible_runner.display_callback.callback.awx_display.EventContext.remove_local` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_جلب` | `ansible_runner.display_callback.callback.awx_display.EventContext.get` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_جلب_بداية_قاموس` | `ansible_runner.display_callback.callback.awx_display.EventContext.get_begin_dict` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_جلب_جلوبال` | `ansible_runner.display_callback.callback.awx_display.EventContext.get_global` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_جلب_لوكال` | `ansible_runner.display_callback.callback.awx_display.EventContext.get_local` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_جلب_نهاية_قاموس` | `ansible_runner.display_callback.callback.awx_display.EventContext.get_end_dict` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_ضبط_جلوبال` | `ansible_runner.display_callback.callback.awx_display.EventContext.set_global` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_ضبط_لوكال` | `ansible_runner.display_callback.callback.awx_display.EventContext.set_local` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_فرّغ` | `ansible_runner.display_callback.callback.awx_display.EventContext.dump` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_فرّغ_بداية` | `ansible_runner.display_callback.callback.awx_display.EventContext.dump_begin` | دالة |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_يفينت_كونتيكست_فرّغ_نهاية` | `ansible_runner.display_callback.callback.awx_display.EventContext.dump_end` | دالة |
| `انسيبل_رونير_رونير_رونير` | `ansible_runner.runner.Runner` | دالة |
| `انسيبل_رونير_رونير_رونير_جلب_فاكت_ذاكرة_مؤقتة` | `ansible_runner.runner.Runner.get_fact_cache` | دالة |
| `انسيبل_رونير_رونير_رونير_ستاتوس_رد_نداء` | `ansible_runner.runner.Runner.status_callback` | دالة |
| `انسيبل_رونير_رونير_رونير_شغّل` | `ansible_runner.runner.Runner.run` | دالة |
| `انسيبل_رونير_رونير_رونير_ضبط_فاكت_ذاكرة_مؤقتة` | `ansible_runner.runner.Runner.set_fact_cache` | دالة |
| `انسيبل_رونير_رونير_رونير_كيل_كونتينير` | `ansible_runner.runner.Runner.kill_container` | دالة |
| `انسيبل_رونير_رونير_رونير_هاندل_تيرميناتيون` | `ansible_runner.runner.Runner.handle_termination` | دالة |
| `انسيبل_رونير_رونير_رونير_هوست_يفينتس` | `ansible_runner.runner.Runner.host_events` | دالة |
| `انسيبل_رونير_رونير_رونير_يفينت_رد_نداء` | `ansible_runner.runner.Runner.event_callback` | دالة |
| `انسيبل_رونير_ستريمينج_UUID_ينكودير` | `ansible_runner.streaming.UUIDEncoder` | دالة |
| `انسيبل_رونير_ستريمينج_UUID_ينكودير_افتراضي` | `ansible_runner.streaming.UUIDEncoder.default` | دالة |
| `انسيبل_رونير_ستريمينج_بروسيسور` | `ansible_runner.streaming.Processor` | دالة |
| `انسيبل_رونير_ستريمينج_بروسيسور_ارتيفاكتس_رد_نداء` | `ansible_runner.streaming.Processor.artifacts_callback` | دالة |
| `انسيبل_رونير_ستريمينج_بروسيسور_ستاتوس_رد_نداء` | `ansible_runner.streaming.Processor.status_callback` | دالة |
| `انسيبل_رونير_ستريمينج_بروسيسور_شغّل` | `ansible_runner.streaming.Processor.run` | دالة |
| `انسيبل_رونير_ستريمينج_بروسيسور_يفينت_رد_نداء` | `ansible_runner.streaming.Processor.event_callback` | دالة |
| `انسيبل_رونير_ستريمينج_ترانسميتير` | `ansible_runner.streaming.Transmitter` | دالة |
| `انسيبل_رونير_ستريمينج_ترانسميتير_شغّل` | `ansible_runner.streaming.Transmitter.run` | دالة |
| `انسيبل_رونير_ستريمينج_موك_إعداد` | `ansible_runner.streaming.MockConfig` | دالة |
| `انسيبل_رونير_ستريمينج_وركير` | `ansible_runner.streaming.Worker` | دالة |
| `انسيبل_رونير_ستريمينج_وركير_ارتيفاكتس_هاندلير` | `ansible_runner.streaming.Worker.artifacts_handler` | دالة |
| `انسيبل_رونير_ستريمينج_وركير_حدّث_باثس` | `ansible_runner.streaming.Worker.update_paths` | دالة |
| `انسيبل_رونير_ستريمينج_وركير_ستاتوس_هاندلير` | `ansible_runner.streaming.Worker.status_handler` | دالة |
| `انسيبل_رونير_ستريمينج_وركير_شغّل` | `ansible_runner.streaming.Worker.run` | دالة |
| `انسيبل_رونير_ستريمينج_وركير_فينيشيد_رد_نداء` | `ansible_runner.streaming.Worker.finished_callback` | دالة |
| `انسيبل_رونير_ستريمينج_وركير_يفينت_هاندلير` | `ansible_runner.streaming.Worker.event_handler` | دالة |
| `انسيبل_رونير_كلينوب_أضف_كلينوب_ارجس` | `ansible_runner.cleanup.add_cleanup_args` | دالة |
| `انسيبل_رونير_كلينوب_احذف_اسوسياتيد_فولديرس` | `ansible_runner.cleanup.delete_associated_folders` | دالة |
| `انسيبل_رونير_كلينوب_بروجيكت_يدينتس` | `ansible_runner.cleanup.project_idents` | دالة |
| `انسيبل_رونير_كلينوب_برون_يماجيس` | `ansible_runner.cleanup.prune_images` | دالة |
| `انسيبل_رونير_كلينوب_شغّل_كلينوب` | `ansible_runner.cleanup.run_cleanup` | دالة |
| `انسيبل_رونير_كلينوب_شغّل_كوماند` | `ansible_runner.cleanup.run_command` | دالة |
| `انسيبل_رونير_كلينوب_فاليدات_باتيرن` | `ansible_runner.cleanup.validate_pattern` | دالة |
| `انسيبل_رونير_كلينوب_كلينوب_ديرس` | `ansible_runner.cleanup.cleanup_dirs` | دالة |
| `انسيبل_رونير_كلينوب_كلينوب_يماجيس` | `ansible_runner.cleanup.cleanup_images` | دالة |
| `انسيبل_رونير_كلينوب_هل_اليف` | `ansible_runner.cleanup.is_alive` | دالة |
| `انسيبل_رونير_لودير_ارتيفاكت_لودير` | `ansible_runner.loader.ArtifactLoader` | دالة |
| `انسيبل_رونير_لودير_ارتيفاكت_لودير_ابسباث` | `ansible_runner.loader.ArtifactLoader.abspath` | دالة |
| `انسيبل_رونير_لودير_ارتيفاكت_لودير_حمّل_ملف` | `ansible_runner.loader.ArtifactLoader.load_file` | دالة |
| `انسيبل_رونير_لودير_ارتيفاكت_لودير_يسفيل` | `ansible_runner.loader.ArtifactLoader.isfile` | دالة |
| `انسيبل_رونير_وتيلس_أساس_64_يو_أساس_64_IO` | `ansible_runner.utils.base64io.Base64IO` | دالة |
| `انسيبل_رونير_وتيلس_أساس_64_يو_أساس_64_IO_أغلق` | `ansible_runner.utils.base64io.Base64IO.close` | دالة |
| `انسيبل_رونير_وتيلس_أساس_64_يو_أساس_64_IO_اقرأ` | `ansible_runner.utils.base64io.Base64IO.read` | دالة |
| `انسيبل_رونير_وتيلس_أساس_64_يو_أساس_64_IO_اكتب` | `ansible_runner.utils.base64io.Base64IO.write` | دالة |
| `انسيبل_رونير_وتيلس_أساس_64_يو_أساس_64_IO_ريدابل` | `ansible_runner.utils.base64io.Base64IO.readable` | دالة |
| `انسيبل_رونير_وتيلس_أساس_64_يو_أساس_64_IO_فلوش` | `ansible_runner.utils.base64io.Base64IO.flush` | دالة |
| `انسيبل_رونير_وتيلس_أساس_64_يو_أساس_64_IO_وريتابل` | `ansible_runner.utils.base64io.Base64IO.writable` | دالة |
| `انسيبل_رونير_وتيلس_ارجس_2_كمدلين` | `ansible_runner.utils.args2cmdline` | دالة |
| `انسيبل_رونير_وتيلس_افتح_الأول_دخولاً_اكتب` | `ansible_runner.utils.open_fifo_write` | دالة |
| `انسيبل_رونير_وتيلس_اوتبوت_يفينت_صفّي` | `ansible_runner.utils.OutputEventFilter` | دالة |
| `انسيبل_رونير_وتيلس_اوتبوت_يفينت_صفّي_أغلق` | `ansible_runner.utils.OutputEventFilter.close` | دالة |
| `انسيبل_رونير_وتيلس_اوتبوت_يفينت_صفّي_اكتب` | `ansible_runner.utils.OutputEventFilter.write` | دالة |
| `انسيبل_رونير_وتيلس_اوتبوت_يفينت_صفّي_فلوش` | `ansible_runner.utils.OutputEventFilter.flush` | دالة |
| `انسيبل_رونير_وتيلس_بونتش` | `ansible_runner.utils.Bunch` | دالة |
| `انسيبل_رونير_وتيلس_بونتش_جلب` | `ansible_runner.utils.Bunch.get` | دالة |
| `انسيبل_رونير_وتيلس_بونتش_حدّث` | `ansible_runner.utils.Bunch.update` | دالة |
| `انسيبل_رونير_وتيلس_تشيك_يسولاتيون_يكسيكوتابل_ينستاليد` | `ansible_runner.utils.check_isolation_executable_installed` | دالة |
| `انسيبل_رونير_وتيلس_جلب_بلوجين_دير` | `ansible_runner.utils.get_plugin_dir` | دالة |
| `انسيبل_رونير_وتيلس_جلب_رد_نداء_دير` | `ansible_runner.utils.get_callback_dir` | دالة |
| `انسيبل_رونير_وتيلس_جلب_يكسيكوتابل_مسار` | `ansible_runner.utils.get_executable_path` | دالة |
| `انسيبل_رونير_وتيلس_ريجيستير_فور_كلينوب` | `ansible_runner.utils.register_for_cleanup` | دالة |
| `انسيبل_رونير_وتيلس_سانيتيز_جسون_ريسبونس` | `ansible_runner.utils.sanitize_json_response` | دالة |
| `انسيبل_رونير_وتيلس_سانيتيز_كونتينير_اسم` | `ansible_runner.utils.sanitize_container_name` | دالة |
| `انسيبل_رونير_وتيلس_ستريمينج_تدفق_دير` | `ansible_runner.utils.streaming.stream_dir` | دالة |
| `انسيبل_رونير_وتيلس_ستريمينج_ونستريم_دير` | `ansible_runner.utils.streaming.unstream_dir` | دالة |
| `انسيبل_رونير_وتيلس_سيجنال_هاندلير` | `ansible_runner.utils.signal_handler` | دالة |
| `انسيبل_رونير_وتيلس_فرّغ_ارتيفاكت` | `ansible_runner.utils.dump_artifact` | دالة |
| `انسيبل_رونير_وتيلس_فرّغ_ارتيفاكتس` | `ansible_runner.utils.dump_artifacts` | دالة |
| `انسيبل_رونير_وتيلس_كاباسيتي_جلب_كبو_عدد` | `ansible_runner.utils.capacity.get_cpu_count` | دالة |
| `انسيبل_رونير_وتيلس_كاباسيتي_جلب_ميم_ين_بايتات` | `ansible_runner.utils.capacity.get_mem_in_bytes` | دالة |
| `انسيبل_رونير_وتيلس_كاباسيتي_ينسور_ويد` | `ansible_runner.utils.capacity.ensure_uuid` | دالة |
| `انسيبل_رونير_وتيلس_كلي_ماونتس` | `ansible_runner.utils.cli_mounts` | دالة |
| `انسيبل_رونير_وتيلس_كلينوب_ارتيفاكت_دير` | `ansible_runner.utils.cleanup_artifact_dir` | دالة |
| `انسيبل_رونير_وتيلس_كلينوب_فولدير` | `ansible_runner.utils.cleanup_folder` | دالة |
| `انسيبل_رونير_وتيلس_كوليكت_جديد_يفينتس` | `ansible_runner.utils.collect_new_events` | دالة |
| `انسيبل_رونير_وتيلس_هل_دير_ونير` | `ansible_runner.utils.is_dir_owner` | دالة |
| `انسيبل_رونير_وتيلس_يسبليبوك` | `ansible_runner.utils.isplaybook` | دالة |
| `انسيبل_رونير_وتيلس_يسينفينتوري` | `ansible_runner.utils.isinventory` | دالة |
| `انسيبل_رونير_وتيلس_ينسور_نص` | `ansible_runner.utils.ensure_str` | دالة |
| `انسيبل_رونير_يكسيبتيونس_انسيبل_رونير_استثناء` | `ansible_runner.exceptions.AnsibleRunnerException` | دالة |
| `انسيبل_رونير_يكسيبتيونس_رد_نداء_خطأ` | `ansible_runner.exceptions.CallbackError` | دالة |
| `انسيبل_رونير_يكسيبتيونس_كونفيجوراتيون_خطأ` | `ansible_runner.exceptions.ConfigurationError` | دالة |
| `انسيبل_رونير_ينتيرفاك_جلب_انسيبل_إعداد` | `ansible_runner.interface.get_ansible_config` | دالة |
| `انسيبل_رونير_ينتيرفاك_جلب_بلوجين_دوكس` | `ansible_runner.interface.get_plugin_docs` | دالة |
| `انسيبل_رونير_ينتيرفاك_جلب_بلوجين_دوكس_اسينك` | `ansible_runner.interface.get_plugin_docs_async` | دالة |
| `انسيبل_رونير_ينتيرفاك_جلب_بلوجين_قائمة` | `ansible_runner.interface.get_plugin_list` | دالة |
| `انسيبل_رونير_ينتيرفاك_جلب_رول_ارجسبيك` | `ansible_runner.interface.get_role_argspec` | دالة |
| `انسيبل_رونير_ينتيرفاك_جلب_رول_قائمة` | `ansible_runner.interface.get_role_list` | دالة |
| `انسيبل_رونير_ينتيرفاك_جلب_ينفينتوري` | `ansible_runner.interface.get_inventory` | دالة |
| `انسيبل_رونير_ينتيرفاك_شغّل` | `ansible_runner.interface.run` | دالة |
| `انسيبل_رونير_ينتيرفاك_شغّل_اسينك` | `ansible_runner.interface.run_async` | دالة |
| `انسيبل_رونير_ينتيرفاك_شغّل_كوماند` | `ansible_runner.interface.run_command` | دالة |
| `انسيبل_رونير_ينتيرفاك_شغّل_كوماند_اسينك` | `ansible_runner.interface.run_command_async` | دالة |
| `انسيبل_رونير_ينتيرفاك_ينيت_بلوجين_دوكس_إعداد` | `ansible_runner.interface.init_plugin_docs_config` | دالة |
| `انسيبل_رونير_ينتيرفاك_ينيت_رونير` | `ansible_runner.interface.init_runner` | دالة |
| `انسيبل_رونير_ينتيرفاك_ينيت_كوماند_إعداد` | `ansible_runner.interface.init_command_config` | دالة |
| `انسيبل_رونير_إعداد_رونير_يكسيكوتيون_نمط_NONE` | `ansible_runner.config.runner.ExecutionMode.NONE` | ثابت |
| `انسيبل_رونير_إعداد_رونير_يكسيكوتيون_نمط_RAW` | `ansible_runner.config.runner.ExecutionMode.RAW` | ثابت |
| `انسيبل_رونير_إعداد_رونير_يكسيكوتيون_نمط_انسيبل` | `ansible_runner.config.runner.ExecutionMode.ANSIBLE` | ثابت |
| `انسيبل_رونير_إعداد_رونير_يكسيكوتيون_نمط_انسيبل_بليبوك` | `ansible_runner.config.runner.ExecutionMode.ANSIBLE_PLAYBOOK` | ثابت |
| `انسيبل_رونير_اوتبوت_DEBUG_ينابليد` | `ansible_runner.output.DEBUG_ENABLED` | ثابت |
| `انسيبل_رونير_اوتبوت_تراسيباك_ينابليد` | `ansible_runner.output.TRACEBACK_ENABLED` | ثابت |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_IS_ADHOC` | `ansible_runner.display_callback.callback.awx_display.IS_ADHOC` | ثابت |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_دوكومينتاتيون` | `ansible_runner.display_callback.callback.awx_display.DOCUMENTATION` | ثابت |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_رد_نداء_NAME` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.CALLBACK_NAME` | ثابت |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_رد_نداء_TYPE` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.CALLBACK_TYPE` | ثابت |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_رد_نداء_مودول_رد_نداء_فيرسيون` | `ansible_runner.display_callback.callback.awx_display.CallbackModule.CALLBACK_VERSION` | ثابت |
| `انسيبل_رونير_ديسبلي_رد_نداء_رد_نداء_اوكس_ديسبلي_سينسوريد` | `ansible_runner.display_callback.callback.awx_display.CENSORED` | ثابت |
| `انسيبل_رونير_ديفاولتس_AUTO_إنشاء_نامينج` | `ansible_runner.defaults.AUTO_CREATE_NAMING` | ثابت |
| `انسيبل_رونير_ديفاولتس_GRACE_بيريود_افتراضي` | `ansible_runner.defaults.GRACE_PERIOD_DEFAULT` | ثابت |
| `انسيبل_رونير_رونير_PIPE` | `ansible_runner.runner.PIPE` | ثابت |
| `انسيبل_رونير_كلينوب_GRACE_بيريود_افتراضي` | `ansible_runner.cleanup.GRACE_PERIOD_DEFAULT` | ثابت |
| `انسيبل_رونير_وتيلس_أساس_64_يو_لوجير_NAME` | `ansible_runner.utils.base64io.LOGGER_NAME` | ثابت |
