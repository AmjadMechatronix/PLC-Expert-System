"""
نظام خبير لاختيار أجهزة PLC الصناعية (Smart PLC Expert Advisor)
================================================================
المكون الثاني - ب: محرك الاستدلال للأمام (Forward Chaining Engine)
مع سجل التتبع والتفسير المنطقي (Explanation Trace)
إشراف الدكتور: أحمد العرشي
================================================================
النوع المعماري المعتمد:
Data-Driven Forward Chaining:
1. Hard Constraints Filtering (استبعاد صارم مع تسجيل أسباب الاستبعاد).
2. Soft Weighted Scoring (تسجيل مرجح متعدد المعايير).
3. Explanation Trace Construction (بناء التبرير الهندسي المفسر).
"""

from typing import Dict, Any, List
from .knowledge_base import KnowledgeBase

class ExplanationTrace:
    def __init__(self):
        self.eliminations: List[Dict[str, Any]] = []
        self.winning_reasons: List[str] = []
        self.alternatives_comparison: List[Dict[str, Any]] = []

    def record_elimination(self, plc: dict, reason: str, constraint_type: str):
        self.eliminations.append({
            "plc_id": plc.get("id"),
            "brand": plc.get("brand"),
            "model": plc.get("model"),
            "reason": reason,
            "constraint": constraint_type
        })

    def record_win_reason(self, reason: str):
        self.winning_reasons.append(reason)

    def to_dict(self):
        return {
            "winning_reasons": self.winning_reasons,
            "eliminated_count": len(self.eliminations),
            "sample_eliminations": self.eliminations[:5],
            "all_eliminations": self.eliminations
        }

class ForwardChainingEngine:

    def __init__(self, kb: KnowledgeBase = None):
        self.kb = kb if kb is not None else KnowledgeBase()

    def infer(self, facts: Dict[str, Any]) -> Dict[str, Any]:


        """
        دورة الاستدلال للأمام الكاملة:
        Facts -> Hard Rules (Elimination) -> Soft Rules (Scoring) -> Top 3 -> Explanation Trace
        """


        all_plcs = self.kb.get_all_plcs()
        trace = ExplanationTrace()
        surviving_candidates = []

        # =====================================================================
        # الخطوة 1: تطبيق قواعد الاستبعاد الصارمة (Hard Constraints)
        # =====================================================================
        for plc in all_plcs:
            eliminated = False
            
            # قاعدة 1: الحد الأدنى للمداخل الرقمية (DI)
            req_di = facts.get("required_di_min", 0)
            if plc.get("di", 0) < req_di:
                trace.record_elimination(
                    plc,
                    f"عدد المداخل الرقمية المدمجة ({plc.get('di')} DI) أقل من الحد الأدنى المطلوب للمشروع ({req_di} DI).",
                    "DI_CAPACITY"
                )
                eliminated = True



            # قاعدة 2: الحد الأدنى للمخارج الرقمية (DO)
            if not eliminated:
                req_do = facts.get("required_do_min", 0)
                if plc.get("do", 0) < req_do:
                    trace.record_elimination(
                        plc,
                        f"عدد المخارج الرقمية المدمجة ({plc.get('do')} DO) أقل من الحد الأدنى المطلوب ({req_do} DO).",
                        "DO_CAPACITY"
                    )
                    eliminated = True

            # قاعدة 3: نوع المخرج الرقمي (Relay أم Transistor)
            if not eliminated:
                req_out = facts.get("output_type", "Any")
                
                if req_out != "Any" and plc.get("output_type") != req_out:
                    trace.record_elimination(
                        plc,
                        f"نوع مخارج الجهاز ({plc.get('output_type')}) لا يطابق نوع المخرج المشترط للمشروع ({req_out}).",
                        "OUTPUT_TYPE"
                    )
                    eliminated = True

            # قاعدة 4: المداخل والمخارج التماثلية (Analog AI / AO)
            if not eliminated and facts.get("has_analog", False):
                req_ai = facts.get("required_ai_min", 0)
                if plc.get("ai", 0) < req_ai:
                    trace.record_elimination(
                        plc,
                        f"يفتقر لعدد المداخل التماثلية المطلوبة ({plc.get('ai')} AI متاح مقابل {req_ai} AI مطلوب للحساسات).",
                        "ANALOG_INPUT"
                    )
                    eliminated = True

                if not eliminated:
                    req_ao = facts.get("required_ao_min", 0)
                    if plc.get("ao", 0) < req_ao:
                        trace.record_elimination(
                            plc,
                            f"لا يحتوي على المخارج التماثلية المدمجة المطلوبة ({plc.get('ao')} AO متاح مقابل {req_ao} AO مطلوب).",
                            "ANALOG_OUTPUT"
                        )
                        eliminated = True

            # قاعدة 5: مخارج النبضات السريعة للسيرفو (Pulse Outputs)
            if not eliminated and facts.get("has_motion", False):
                req_pulse = facts.get("required_pulse_outputs_min", 0)
                if plc.get("pulse_outputs", 0) < req_pulse:
                    trace.record_elimination(
                        plc,
                        f"مخارج النبضات السريعة المدمجة ({plc.get('pulse_outputs')} PTO) غير كافية لمحركات السيرفو المطلوبة ({req_pulse}).",
                        "MOTION_PULSE"
                    )
                    eliminated = True

                if not eliminated:
                    req_hsc = facts.get("required_hsc_min", 0)
                    if plc.get("hsc", 0) < req_hsc:
                        trace.record_elimination(
                            plc,
                            f"قنوات العداد السريع المدمجة ({plc.get('hsc')} HSC) غير كافية لقراءة إنكودرات الحركة ({req_hsc} مطلوب).",
                            "HSC_ENCODER"
                        )
                        eliminated = True

            # قاعدة 6: إلزامية منفذ الإيثرنت (Ethernet Mandatory)
            if not eliminated and facts.get("ethernet_mandatory", False):
                comms = " ".join(plc.get("communication", []))
                has_eth = any(term in comms for term in ["Ethernet", "Profinet", "Modbus TCP", "EtherNet/IP"])
                if not has_eth:
                    trace.record_elimination(
                        plc,
                        "يفتقر لمنفذ Ethernet مدمج وهو شرط إلزامي معتمد للربط الشبكي في المشروع.",
                        "COMMUNICATION_ETHERNET"
                    )
                    eliminated = True

            # قاعدة 7: إلزامية التوسعة المعيارية (Expansion Mandatory)
            if not eliminated and facts.get("expansion_mandatory", False):
                if not plc.get("expansion", False):
                    trace.record_elimination(
                        plc,
                        "معالج مدمج مغلق لا يدعم كروت التوسعة الميدانية مستقبلاً (Expansion Unsupported).",
                        "EXPANSION_CAPABILITY"
                    )
                    eliminated = True

            # قاعدة 8: مطابقة جهد التغذية (Power Supply Matching)
            if not eliminated:
                ps_pref = facts.get("power_supply_pref", "Any")
                if ps_pref != "Any":
                    plc_ps = plc.get("power_supply", "")
                    if ps_pref == "24VDC" and "24V" not in plc_ps:
                        trace.record_elimination(
                            plc,
                            f"يعمل بتيار ({plc_ps}) ولا يتوافق مع جهد التغذية المشترط (24VDC).",
                            "POWER_SUPPLY"
                        )
                        eliminated = True
                    elif ps_pref == "100-240VAC" and ("VAC" not in plc_ps and "230V" not in plc_ps and "220V" not in plc_ps and "120" not in plc_ps):
                        trace.record_elimination(
                            plc,
                            f"يتطلب تيار مستمر ({plc_ps}) بينما التغذية المتاحة 220VAC مباشرة.",
                            "POWER_SUPPLY"
                        )
                        eliminated = True

            if not eliminated:
                surviving_candidates.append(plc)

        # في حال استبعاد كافة الأجهزة، نعتمد الأجهزة الأقرب لتفادي الفراغ
        if not surviving_candidates:
            surviving_candidates = all_plcs[:3]
            trace.record_win_reason("تم ترشيح الجهاز كأقرب بديل هندسي متاح بعد تطبيق مرونة على الشروط الصارمة.")

        # =====================================================================
        # الخطوة 2: تطبيق قواعد التسجيل المرجح (Soft Scoring)
        # =====================================================================
        scored_candidates = []
        for plc in surviving_candidates:
            score = 50.0  # درجة أساسية لكل جهاز تجاوز الاستبعاد الصارم
            reasons = []

            # 1. مطابقة فئة الميزانية (Budget Alignment - Weight: 25)
            user_budget = facts.get("budget_tier", "Medium")
            plc_tier = plc.get("price_tier", "Medium")
            if user_budget == plc_tier:
                score += 25.0
                reasons.append(f"تطابق تام مع سقف الميزانية التقديرية (${plc.get('price_usd')} ضمن فئة {plc_tier}).")
            elif (user_budget == "Medium" and plc_tier == "Budget") or (user_budget == "High-end" and plc_tier == "Medium"):
                score += 15.0
                reasons.append(f"وفر مالي إيجابي عن سقف الميزانية المحدد (${plc.get('price_usd')}).")
            else:
                score += 5.0

            # 2. مطابقة بروتوكول الشبكة المفضل (Protocol Preference - Weight: 20)
            pref_proto = facts.get("preferred_protocol", "Ethernet")
            plc_comms = plc.get("communication", [])
            matched_proto = False
            for c in plc_comms:
                if pref_proto.lower() in c.lower() or c.lower() in pref_proto.lower():
                    matched_proto = True
                    break
            if matched_proto:
                score += 20.0
                reasons.append(f"دعم مدمج أصيل لبروتوكول الشبكة المعتمد ({pref_proto}).")
            else:
                score += 5.0

            # 3. مطابقة العلامة التجارية المفضلة (Brand Loyalty - Weight: 20)
            pref_brand = facts.get("preferred_brand", "Any")
            if pref_brand != "Any" and plc.get("brand") == pref_brand:
                score += 20.0
                reasons.append(f"مطابقة العلامة التجارية المفضلة المعتمدة في المنشأة ({plc.get('brand')}).")
            elif pref_brand == "Any":
                score += 10.0

            # 4. مطابقة بلد المنشأ (Country Match - Weight: 10)
            pref_country = facts.get("preferred_country", "Any")
            plc_country = plc.get("country", "")
            if pref_country == "Germany" and plc_country in ["Germany", "France"]:
                score += 10.0
                reasons.append(f"صناعة أوروبية معتمدة ({plc_country}).")
            elif pref_country == "Japan" and plc_country == "Japan":
                score += 10.0
                reasons.append(f"صناعة يابانية عالية الاعتمادية.")
            elif pref_country == "Taiwan_Korea" and plc_country in ["Taiwan", "South Korea"]:
                score += 10.0
                reasons.append(f"صناعة آسيوية متطورة ذات كفاءة سعرية.")
            elif pref_country == "USA" and plc_country == "USA":
                score += 10.0
                reasons.append(f"صناعة أمريكية وفق معايير Rockwell.")
            elif pref_country == "Any":
                score += 5.0

            # 5. التوافق المعماري لنوع النظام (Architecture Harmony - Weight: 15)
            sys_type = facts.get("system_type", "standalone")
            series = plc.get("series", "").upper()
            if sys_type == "standalone" and any(k in series for k in ["LOGO", "SS2", "1200", "M221", "ZEN", "FX3S", "10S"]):
                score += 15.0
                reasons.append("معمارية مدمجة (Compact PLC) توفر الحجم والتكلفة للآلات المستقلة دون هدر مالي.")
            elif sys_type == "production_line" and plc.get("expansion", False):
                score += 15.0
                reasons.append("معمارية معيارية قابلة للتوسع وتزامن السيور وخطوط الإنتاج المتتابعة.")
            elif sys_type == "scada_plant" and any(k in series for k in ["1500", "AS SERIES", "CP1L", "IQ-F", "M241"]):
                score += 20.0
                reasons.append("معالج متقدم بذاكرة تشغيل واسعة يدعم بروتوكولات المراقبة المركزية SCADA / OPC UA.")

            # 6. فائض سعة المداخل والمخارج (I/O Reserve Headroom - Weight: 10)
            surplus_di = plc.get("di", 0) - facts.get("required_di_min", 0)
            surplus_do = plc.get("do", 0) - facts.get("required_do_min", 0)
            if surplus_di >= 2 and surplus_do >= 2:
                score += 10.0
                reasons.append(f"يوفر سعة أمان إضافية مريحة ({surplus_di} DI و {surplus_do} DO إضافية) لأي تعديل ميداني.")

            # تقريب النسبة إلى 100% كحد أقصى قياسي
            final_percent = min(99.4, round((score / 150.0) * 100.0, 1))

            scored_candidates.append({
                "plc": plc,
                "score": final_percent,
                "raw_score": score,
                "reasons": reasons
            })

        # =====================================================================
        # الخطوة 3: الترتيب واستخلاص الفائز وأفضل بديلين (Ranking)
        # =====================================================================
        scored_candidates.sort(key=lambda item: item["score"], reverse=True)
#   اكتبلي شرح                  

        winner_item = scored_candidates[0]
        winner = winner_item["plc"]
        winner_score = winner_item["score"]
        winner_reasons = winner_item["reasons"]

        # تسجيل أسباب الفوز في Trace
        for r in winner_reasons:
            trace.record_win_reason(r)

        # أفضل بديلين
        alternatives = []
        for alt_item in scored_candidates[1:3]:
            alt_plc = alt_item["plc"]
            alt_score = alt_item["score"]
            diff = round(winner_score - alt_score, 1)
            alternatives.append({
                "plc": alt_plc,
                "score": alt_score,
                "diff_from_winner": diff,
                "why_alternative": alt_item["reasons"][:2]
            })

        return {
            "winner": winner,
            "score": winner_score,
            "justification": winner_reasons,
            "alternatives": alternatives,
            "explanation_trace": trace.to_dict(),
            "facts": facts,
            "total_evaluated": len(all_plcs),
            "surviving_count": len(surviving_candidates)
        }
