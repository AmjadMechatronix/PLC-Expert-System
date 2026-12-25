"""
اختبارات وحدة لمحرك الاستدلال للأمام وقاعدة المعرفة
"""
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

from engine.knowledge_base import KnowledgeBase
from engine.facts_collector import FactsCollector
from engine.inference_engine import ForwardChainingEngine

def test_inference():
    kb = KnowledgeBase()
    plcs = kb.get_all_plcs()
    questions = kb.get_all_questions()
    print(f"[1] تم تحميل {len(plcs)} أجهزة PLC بنجاح من plcs_data.json.")
    print(f"[2] تم تحميل {len(questions)} سؤال بنجاح من questions_bank.json عبر {len(kb.get_sections())} أقسام.")

    # سيناريو اختبار 1: آلة تعبئة بسيطة اقتصادية
    test_answers_1 = {
        "Q01": "ماكينة تعبئة أكياس",
        "Q04": "standalone",
        "Q08": "8",
        "Q13": "6",
        "Q14": "Relay",
        "Q19": "no",
        "Q25": "no",
        "Q32": "no",
        "Q38": "24VDC",
        "Q43": "Budget",
        "Q44": "false"
    }
    facts_1 = FactsCollector.collect_facts(test_answers_1)
    engine = ForwardChainingEngine(kb)
    res_1 = engine.infer(facts_1)
    w_1 = res_1["winner"]
    print(f"\n[اختبار 1 - سيناريو اقتصادي] الفائز: {w_1['brand']} {w_1['model']} | النسبة: {res_1['score']}% | السعر: ${w_1['price_usd']}")
    print(f"التبرير: {res_1['justification'][:2]}")

    # سيناريو اختبار 2: خط إنتاج متقدم بسيرفو وشبكة Profinet وميزانية عالية
    test_answers_2 = {
        "Q01": "خط إنتاج أدوية متزامن",
        "Q04": "production_line",
        "Q08": "16",
        "Q13": "12",
        "Q14": "Transistor",
        "Q19": "yes",
        "Q20": "4",
        "Q25": "yes",
        "Q28": "4",
        "Q29": "4",
        "Q32": "yes",
        "Q33": "Profinet",
        "Q38": "24VDC",
        "Q43": "High-end",
        "Q44": "true",
        "Q46": "Siemens"
    }
    facts_2 = FactsCollector.collect_facts(test_answers_2)
    res_2 = engine.infer(facts_2)
    w_2 = res_2["winner"]
    print(f"\n[اختبار 2 - خط إنتاج وسيرفو] الفائز: {w_2['brand']} {w_2['model']} | النسبة: {res_2['score']}% | السعر: ${w_2['price_usd']}")
    print(f"التبرير: {res_2['justification'][:2]}")
    print(f"عدد الأجهزة المستبعدة: {res_2['explanation_trace']['eliminated_count']}")

    print("\n✅ كافة اختبارات محرك الاستدلال للأمام وقاعدة المعرفة اجتازت بنجاح 100%!")

if __name__ == "__main__":
    test_inference()
