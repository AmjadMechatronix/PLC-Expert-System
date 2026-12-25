"""
نظام خبير لاختيار أجهزة PLC الصناعية (Smart PLC Expert Advisor)
================================================================
المكون الثاني - أ: مجمع الحقائق (Facts Collector & Normalizer)
إشراف الدكتور: أحمد العرشي
================================================================
يقوم هذا الكلاس بتحويل وتطبيع إجابات جلسة الاستبيان التفاعلي
إلى حقائق برمجية مهيكلة داخل الذاكرة العاملة (Working Memory)
لمحرك الاستدلال للأمام (Forward Chaining Engine).
"""

class FactsCollector:
    @staticmethod
    def collect_facts(user_answers: dict) -> dict:
        """
        تحويل مدخلات المستخدم الخام إلى حقائق موحدة ومنمطة
        """
        facts = {}
        
        # 1. بيانات المشروع الوصفية (Metadata)
        facts["project_name"] = user_answers.get("Q01", "مشروع أتمتة خط إنتاج صناعي")
        facts["plant_engineer"] = user_answers.get("Q02", "مصنع الأتمتة المتقدمة")
        facts["environment_notes"] = user_answers.get("Q03", "standard_factory")

        # 2. نوع وتصنيف النظام المعماري (System Architecture)
        facts["system_type"] = user_answers.get("Q04", "standalone")
        facts["logic_complexity"] = user_answers.get("Q05", "simple_logic")
        facts["scan_time_req"] = user_answers.get("Q07", "standard")

        # 3. المداخل الرقمية (Digital Inputs)
        di_raw = user_answers.get("Q08", "8")
        try:
            facts["required_di_min"] = int(di_raw)
        except (ValueError, TypeError):
            facts["required_di_min"] = 8
            
        facts["di_voltage"] = user_answers.get("Q09", "24VDC")
        facts["di_polarity"] = user_answers.get("Q10", "pnp")
        facts["needs_interrupts"] = user_answers.get("Q11") == "yes"
        facts["di_spare_margin"] = int(user_answers.get("Q12", "0") if str(user_answers.get("Q12", "0")).isdigit() else 0)

        # 4. المخارج الرقمية (Digital Outputs)
        do_raw = user_answers.get("Q13", "6")
        try:
            facts["required_do_min"] = int(do_raw)
        except (ValueError, TypeError):
            facts["required_do_min"] = 6

        facts["output_type"] = user_answers.get("Q14", "Any")
        facts["do_current_rating"] = user_answers.get("Q15", "low")
        facts["switching_rate"] = user_answers.get("Q16", "slow")
        facts["short_circuit_prot"] = user_answers.get("Q17") == "yes"

        # 5. الإشارات التماثلية (Analog I/O)
        has_analog = user_answers.get("Q19", "no") == "yes"
        facts["has_analog"] = has_analog
        
        if has_analog:
            ai_raw = user_answers.get("Q20", "2")
            ao_raw = user_answers.get("Q22", "0")
            try:
                facts["required_ai_min"] = int(ai_raw)
            except (ValueError, TypeError):
                facts["required_ai_min"] = 2
            try:
                facts["required_ao_min"] = int(ao_raw)
            except (ValueError, TypeError):
                facts["required_ao_min"] = 0
            facts["analog_signal_type"] = user_answers.get("Q21", "voltage_0_10v")
            facts["adc_resolution"] = user_answers.get("Q23", "standard_10bit")
            facts["needs_pid"] = user_answers.get("Q24") == "yes"
        else:
            facts["required_ai_min"] = 0
            facts["required_ao_min"] = 0
            facts["analog_signal_type"] = "none"
            facts["needs_pid"] = False

        # 6. التحكم بالحركة السريعة (Motion Control)
        has_motion = user_answers.get("Q25", "no") == "yes"
        facts["has_motion"] = has_motion
        
        if has_motion:
            facts["motion_axes"] = user_answers.get("Q26", "1")
            facts["motion_control_method"] = user_answers.get("Q27", "pto_pulse")
            pulse_raw = user_answers.get("Q28", "2")
            hsc_raw = user_answers.get("Q29", "2")
            try:
                facts["required_pulse_outputs_min"] = int(pulse_raw)
            except (ValueError, TypeError):
                facts["required_pulse_outputs_min"] = 2
            try:
                facts["required_hsc_min"] = int(hsc_raw)
            except (ValueError, TypeError):
                facts["required_hsc_min"] = 2
            facts["hsc_frequency"] = user_answers.get("Q30", "standard_10k")
            facts["interpolation_req"] = user_answers.get("Q31") == "yes"
        else:
            facts["required_pulse_outputs_min"] = 0
            facts["required_hsc_min"] = 0
            facts["motion_control_method"] = "none"
            facts["interpolation_req"] = False

        # 7. الاتصال والشبكات الصناعية (Communication)
        facts["ethernet_mandatory"] = user_answers.get("Q32") == "yes"
        facts["preferred_protocol"] = user_answers.get("Q33", "Ethernet")
        facts["hmi_type"] = user_answers.get("Q34", "ethernet_hmi")
        facts["opc_ua_req"] = user_answers.get("Q35") == "yes"
        facts["cloud_iot_req"] = user_answers.get("Q36") == "yes"
        facts["serial_needed"] = user_answers.get("Q37") == "yes"

        # 8. التغذية الكهربائية والبيئة (Power & Environment)
        facts["power_supply_pref"] = user_answers.get("Q38", "Any")
        facts["ambient_temp"] = user_answers.get("Q39", "normal_temp")
        facts["ip_rating"] = user_answers.get("Q40", "IP20")
        facts["emc_noise"] = user_answers.get("Q42") == "yes"

        # 9. الميزانية والتوسع والعلامة التجارية (Budget, Expansion & Brand)
        facts["budget_tier"] = user_answers.get("Q43", "Medium")
        facts["expansion_mandatory"] = user_answers.get("Q44") == "true"
        facts["preferred_brand"] = user_answers.get("Q46", "Any")
        facts["preferred_country"] = user_answers.get("Q47", "Any")
        facts["local_spare_importance"] = user_answers.get("Q48", "critical_local")
        facts["preferred_ide"] = user_answers.get("Q49", "any_ide")
        facts["programming_language"] = user_answers.get("Q50", "ladder")

        # الاحتفاظ بكافة الإجابات الخام
        facts["raw_answers"] = user_answers

        return facts
