"""
نظام خبير لاختيار أجهزة PLC الصناعية (Smart PLC Expert Advisor)
================================================================
المكون الأول: قاعدة المعرفة (Knowledge Base)
إشراف الدكتور: أحمد العرشي
================================================================
يقوم هذا الملف بتحميل وإدارة:
1. كتالوج الأجهزة الحقيقية (plcs_data.json) - 27 جهاز من 8 ماركات عالمية.
2. بنك الأسئلة التكيفي (questions_bank.json) - 50 سؤال عبر 9 أقسام.
"""

import os
import sys
import json

def get_base_dir():
    """تحديد المجلد الأساسي لتوافق التشغيل المباشر أو داخل حزمة PyInstaller (.exe)"""
    if getattr(sys, 'frozen', False):
        return sys._MEIPASS
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

class KnowledgeBase:
    def __init__(self):
        self.base_dir = get_base_dir()
        self.data_dir = os.path.join(self.base_dir, "data")
        self.plcs_file = os.path.join(self.data_dir, "plcs_data.json")
        self.questions_file = os.path.join(self.data_dir, "questions_bank.json")
        


        self.plcs = self._load_json(self.plcs_file, default=[])
        self.questions_data = self._load_json(self.questions_file, default={"sections": [], "questions": []})
        self.sections = self.questions_data.get("sections", [])
        self.questions = self.questions_data.get("questions", [])
        
        # فهرسة سريعة
        self.plcs_map = {p["id"]: p for p in self.plcs}
        self.questions_map = {q["id"]: q for q in self.questions}
#دالة آمنة لتحميل الـ JSON:

# تتأكد هل الملف موجود أصلاً os.path.exists
# تحاول تفتحه بترميز utf-8 عشان العربي ما يتكسر
# إذا فشل بسبب خطأ في الـ JSON تطبع رسالة الخطأ [KnowledgeBase Error] وترجع القيمة الافتراضية default بدل ما ينهار البرنامج كله.


    def _load_json(self, file_path, default=None):
        if os.path.exists(file_path):
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception as e:
                print(f"[KnowledgeBase Error] تعذر قراءة {file_path}: {e}")
        return default if default is not None else {}





    def get_all_plcs(self):
        """إرجاع قائمة كافة أجهزة PLC"""
        return self.plcs




    def get_plc(self, plc_id):
        """إرجاع جهاز معين بمعرفه"""
        return self.plcs_map.get(plc_id)





    def get_sections(self):
        """إرجاع أقسام الاستبيان الـ 9"""
        return sorted(self.sections, key=lambda s: s.get("order", 0))






    def get_all_questions(self):
        """إرجاع بنك الأسئلة الـ 50"""
        return self.questions



    def get_question(self, question_id):
        """إرجاع سؤال معين بمعرفه"""
        return self.questions_map.get(question_id)



    def get_questions_by_section(self, section_id):
        """إرجاع أسئلة قسم معين"""
        return [q for q in self.questions if q.get("section") == section_id]
