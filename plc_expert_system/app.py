"""
نظام خبير لاختيار أجهزة PLC الصناعية (Smart PLC Expert Advisor)
================================================================
المكون الثالث: التطبيق الرئيسي والخادم المكتبي (Main Desktop App)
مشروع مادة: الأنظمة الخبيرة (Expert Systems)
إشراف الدكتور: أحمد العرشي
================================================================
القرار المعماري للنظام:
- خادم مدمج (Flask Web Server) يربط واجهات المستخدم بمحرك الاستدلال للأمام.
- تشغيل التطبيق في نافذة مكتبية مستقلة عبر مكتبة pywebview (أو المتصفح تلقائياً).
"""

# =====================================================================
# 1. استيراد المكتبات القياسية والتقنية (Standard & External Imports)
# =====================================================================
import os           # للتعامل مع مسارات الملفات والمجلدات في نظام التشغيل
import sys          # للوصول لمتغيرات بيئة بايثون ومسار التجميع للتنفيذي (.exe)
import json         # لتسلسل وتحويل البيانات من وإلى نسق JSON
import threading    # لتشغيل السيرفر في خيط معالجة خلفي بالتوازي مع الواجهة
import socket       # لفحص منافذ الشبكة المحلية والتأكد من توفر منفذ شاغر
import webbrowser   # لفتح المتصفح التلقائي كخطة بديلة في حال غياب pywebview

# استيراد أدوات خادم الويب المصغر Flask
from flask import Flask, render_template, request, jsonify, redirect, url_for, send_file


# =====================================================================
# 2. ضبط المسارات الأساسية وتوافقية الملف التنفيذي (PyInstaller Portability)
# =====================================================================
# عند تجميع الكود كملف تنفيذي (.exe)، يفك النظام الملفات في مجلد مؤقت يُسمى sys._MEIPASS
if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS  # بيئة التشغيل كملف .exe مستقل
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # بيئة التطوير عبر كود Python

# إضافة المجلد الأساسي لقائمة مسارات بايثون ليتمكن من استيراد حزمة engine بسلاسة
sys.path.insert(0, BASE_DIR)

# استيراد الأعمدة الأربعة للنظام الخبير من مجلد engine
from engine.knowledge_base import KnowledgeBase         # إدارة قاعدة المعرفة (الأجهزة والأسئلة)
from engine.facts_collector import FactsCollector       # تطبيع إجابات المستخدم إلى حقائق مهيكلة
from engine.inference_engine import ForwardChainingEngine # محرك الاستدلال للأمام (Hard/Soft)
from engine.report_generator import ReportGenerator     # توليد التقارير الرسمية (PDF / Excel)


# =====================================================================
# 3. تهيئة التطبيق ومحرك الذكاء الاصطناعي (App & Engine Initialization)
# =====================================================================
# إنشاء كائن التطبيق مع ربطه بمجلدي القوالب (HTML) والملفات الثابتة (CSS/JS/Images)
app = Flask(
    __name__, 
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)
app.config["SECRET_KEY"] = "smart-plc-expert-system-2026"

# تهيئة قاعدة المعرفة وتحميل كتالوج الـ 27 جهاز وبنك الـ 50 سؤالاً في الذاكرة
kb = KnowledgeBase()

# تهيئة محرك الاستدلال للأمام وربطه بقاعدة المعرفة
engine = ForwardChainingEngine(kb)

# ذاكرة الجلسة العامة (Global State) لحفظ آخر نتيجة تقييم لعرضها وتصديرها كتقرير
current_session_result = None


# =====================================================================
# 4. دالة البحث التلقائي عن منفذ شبكة شاغر (Dynamic Port Allocator)
# =====================================================================
def find_free_port(start_port=8055):
    """
    البحث التلقائي عن منفذ محلي متاح لتجنب خطأ (Port Already in Use).
    يبدأ الفحص من المنفذ 8055 ويتصاعد حتى يجد منفذاً شاغراً.
    """
    port = start_port
    while port < 65535:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            # إذا فشل الاتصال، فهذا يعني أن المنفذ شاغر ومتاح للاستخدام
            if s.connect_ex(('127.0.0.1', port)) != 0:
                return port
            port += 1
    return 8080  # منفذ احتياطي في حال استنفاد المحاولات


# =====================================================================
# 5. مسارات واجهات المستخدم الثلاث (UI Routing & Presentation Layer)
# =====================================================================

@app.route("/")
def entry_screen():
    """
    الواجهة 1: شاشة الدخول والترحيب وتسجيل المشروع.
    المخرج: عرض صفحة entry.html.
    """
    return render_template("entry.html")


@app.route("/questions")
def questions_screen():
    """
    الواجهة 2: شاشة الاستبيان التكيّفي الذكي.
    المدخلات: تسحب الأسئلة الـ 50 والأقسام الـ 9 من قاعدة المعرفة.
    المخرج: حقن الأسئلة كبيانات JSON داخل صفحة questions.html لإدارتها تفاعلياً عبر JavaScript.
    """
    questions = kb.get_all_questions()
    sections = kb.get_sections()
    return render_template(
        "questions.html", 
        questions_json=json.dumps(questions, ensure_ascii=False),
        sections_json=json.dumps(sections, ensure_ascii=False)
    )


@app.route("/result")
def result_screen():
    """
    الواجهة 3: شاشة التوصية الهندسية المعتمدة والبدائل المقارنة والمخطط الشبكي.
    المخرج: دمج بيانات الجهاز الفائز وسجل التفسير داخل قالب result.html عبر محرك Jinja2.
    """
    global current_session_result
    
    # ميزة أمان (Fallback): في حال فتح الرابط مباشرة دون تعبئة استبيان، نضع سيناريو افتراضي
    if not current_session_result:
        default_facts = FactsCollector.collect_facts({
            "Q04": "production_line",
            "Q08": "14",
            "Q13": "10",
            "Q14": "Transistor",
            "Q19": "yes",
            "Q25": "yes",
            "Q32": "yes",
            "Q33": "Profinet",
            "Q43": "High-end"
        })
        current_session_result = engine.infer(default_facts)
        
    return render_template(
        "result.html", 
        winner=current_session_result["winner"],
        result=current_session_result,
        facts=current_session_result.get("facts", {})
    )


# =====================================================================
# 6. واجهات برمجة التطبيقات والتصدير (REST API & Reporting Endpoints)
# =====================================================================

@app.route("/api/recommend", methods=["POST"])
def api_recommend():
    """
    الواجهة البرمجية المركزية (The Core API Endpoint):
    1. استقبال إجابات المستخدم من المتصفح عبر طلب HTTP POST (JSON).
    2. تطبيع الإجابات وتحويلها إلى حقائق هندسية عبر FactsCollector.
    3. تمرير الحقائق لمحرك الاستدلال للأمام engine.infer(facts).
    4. تخزين النتيجة في ذاكرة الجلسة وإرجاعها للمتصفح كـ JSON.
    """
    global current_session_result
    try:
        user_answers = request.get_json(force=True)
        facts = FactsCollector.collect_facts(user_answers)
        result = engine.infer(facts)
        current_session_result = result
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/export/excel")
def export_excel():
    """
    تصدير التقرير الهندسي المعتمد بصيغة Microsoft Excel (.xlsx):
    يقوم بإنشاء ورقة عمل مفصلة بالمواصفات والبدائل وتحميلها فوراً لجهاز المستخدم.
    """
    global current_session_result
    if not current_session_result:
        return "لا توجد نتيجة حالية للتصدير", 400
    
    out_dir = os.path.join(BASE_DIR, "exports")
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "PLC_Recommendation_Report.xlsx")
    saved_file = ReportGenerator.generate_excel_report(current_session_result, out_file)
    return send_file(saved_file, as_attachment=True)


@app.route("/api/export/pdf")
def export_pdf():
    """
    توليد وتجهيز تقرير الطباعة الرسمي PDF:
    يقوم بتوليد صفحة HTML مجهزة بأنماط الطباعة الهندسية (Print CSS) جاهزة للحفظ كـ PDF.
    """
    global current_session_result
    if not current_session_result:
        return "لا توجد نتيجة حالية", 400
    
    out_dir = os.path.join(BASE_DIR, "exports")
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "PLC_Report_Print.html")
    saved_file = ReportGenerator.generate_html_print_report(current_session_result, out_file)
    return send_file(saved_file)


# =====================================================================
# 7. دوال التشغيل المتوازي ونقطة الدخول (Concurrency & Desktop Launcher)
# =====================================================================

def start_flask(port):
    """دالة مخصصة لتشغيل خادم Flask بصمت وبدون وضع إعادة التحميل (No Reloader)"""
    app.run(host="127.0.0.1", port=port, debug=False, use_reloader=False)


def main():
    """
    نقطة الانطلاق الرئيسية للتطبيق:
    1. تخصيص المنفذ المحلي وتوليد الرابط.
    2. إطلاق خادم Flask في خيط معالجة خلفي مستقل (Background Daemon Thread).
    3. محاولة فتح التطبيق كنافذة مكتبية أصلية عبر pywebview.
    4. كخطة بديلة: فتح المتصفح التلقائي وإبقاء الخادم قيد العمل.
    """
    port = find_free_port()
    url = f"http://127.0.0.1:{port}"

    # تشغيل خادم Flask في خلفية التطبيق لعدم تجميد الواجهة
    t = threading.Thread(target=start_flask, args=(port,), daemon=True)
    t.start()

    print(f"============================================================")
    print(f"  نظام خبير لاختيار PLC الصناعي (Smart PLC Expert Advisor)")
    print(f"  إشراف الدكتور: أحمد العرشي")
    print(f"  SERVER WEB: {url}")
    print(f"============================================================")

    # محاولة تشغيل نافذة سطح مكتب حقيقية عبر pywebview
    try:
        import webview
        print("  [✓] جاري تشغيل نافذة التطبيق المكتبي المستقلة (pywebview)...")
        webview.create_window(
            title="مستشار PLC الذكي v2.4 — د. أحمد العرشي",
            url=url,
            width=1320,
            height=860,
            resizable=True,
            min_size=(1024, 700)
        )
        webview.start()
    except Exception as e:
        # خطة بديلة نظيفة في حال عدم توفر مكتبة pywebview
        print(f"  [i] تشغيل عبر المتصفح القياسي: {e}")
        webbrowser.open_new(url)
        
        # حلقة استمرار عمل الخادم حتى يضغط المستخدم Ctrl+C
        import time
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            sys.exit(0)


# نقطة الدخول عند تشغيل الملف مباشرة عبر بايثون
if __name__ == "__main__":
    main()
