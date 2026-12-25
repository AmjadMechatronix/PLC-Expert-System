"""
فحص واختبار مسارات وواجهات تطبيق Flask كاملاً عبر test_client
"""
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

from app import app

def test_all_routes():
    client = app.test_client()

    # 1. اختبار الواجهة 1 (الدخول)
    res_entry = client.get("/")
    assert res_entry.status_code == 200, f"Entry screen failed: {res_entry.status_code}"
    assert "مستشار" in res_entry.data.decode("utf-8"), "Missing title in entry screen"
    print("[✓] الواجهة 1 (شاشة الدخول): تعمل بنجاح (HTTP 200)")

    # 2. اختبار الواجهة 2 (الأسئلة التكيفية)
    res_q = client.get("/questions")
    assert res_q.status_code == 200, f"Questions screen failed: {res_q.status_code}"
    assert "الاستبيان التكيّفي" in res_q.data.decode("utf-8"), "Missing questionnaire title"
    print("[✓] الواجهة 2 (شاشة الأسئلة التكيفية): تعمل بنجاح (HTTP 200)")

    # 3. اختبار API محرك الاستدلال للأمام
    sample_answers = {
        "Q01": "آلة تعبئة أدوية",
        "Q04": "production_line",
        "Q08": "14",
        "Q13": "10",
        "Q14": "Transistor",
        "Q19": "yes",
        "Q20": "2",
        "Q25": "yes",
        "Q28": "2",
        "Q32": "yes",
        "Q33": "Ethernet",
        "Q38": "24VDC",
        "Q43": "Medium"
    }
    res_api = client.post("/api/recommend", json=sample_answers)
    assert res_api.status_code == 200, f"API recommend failed: {res_api.status_code}"
    data = res_api.get_json()
    assert "winner" in data, "No winner in API response"
    winner = data["winner"]
    print(f"[✓] واجهة الاستدلال /api/recommend: تعمل بنجاح | الفائز: {winner.get('brand')} {winner.get('model')} (نسبة: {data.get('score')}%)")

    # 4. اختبار الواجهة 3 (شاشة النتائج والتوصية)
    res_res = client.get("/result")
    assert res_res.status_code == 200, f"Result screen failed: {res_res.status_code}"
    assert "لوحة التوصية الهندسية" in res_res.data.decode("utf-8"), "Missing result title"
    print("[✓] الواجهة 3 (شاشة النتائج وتصميم OUTPLC): تعمل بنجاح (HTTP 200)")

    # 5. اختبار تصدير Excel
    res_excel = client.get("/api/export/excel")
    assert res_excel.status_code == 200, f"Excel export failed: {res_excel.status_code}"
    print("[✓] تصدير تقرير Excel: يعمل بنجاح (HTTP 200)")

    # 6. اختبار تصدير PDF
    res_pdf = client.get("/api/export/pdf")
    assert res_pdf.status_code == 200, f"PDF export failed: {res_pdf.status_code}"
    print("[✓] تصدير تقرير الطباعة PDF: يعمل بنجاح (HTTP 200)")

    print("\n🎉 كافة مسارات وواجهات التطبيق ومحرك الاستدلال تعمل بنسبة 100%!")

if __name__ == "__main__":
    test_all_routes()
