<div align="center">

# ⚡ مستشار PLC الذكي | Smart PLC Expert Advisor v2.4
### نظام خبير هجين قائم على المعرفة والاستدلال للأمام لاختيار وحدات الـ PLC الصناعية
**مشروع متقدم لمادة الأنظمة الخبيرة (Expert Systems) — إشراف الدكتور القدير: أحمد العرشي**

---

[![Python](https://img.shields.io/badge/Python-3.9%20%7C%203.10%20%7C%203.11%20%7C%203.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20Engine-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![pywebview](https://img.shields.io/badge/Desktop-Native%20GUI-007ACC?style=for-the-badge&logo=windows&logoColor=white)](https://pywebview.flowrl.com/)
[![Tests](https://img.shields.io/badge/Tests-100%25%20Passing-brightgreen?style=for-the-badge&logo=checkmarx&logoColor=white)]()
[![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)

<br/>

[📖 نظرة عامة](#-نظرة-عامة-على-المشروع) •
[🏛️ المعمارية الهندسية](#-المعمارية-الهندسية-للنظام-architecture) •
[📸 معرض الواجهات](#-معرض-شاشات-النظام-screenshots) •
[⚙️ محرك الاستدلال](#-آلية-عمل-محرك-الاستدلال-inference-engine) •
[📦 قاعدة المعرفة](#-قاعدة-المعرفة-knowledge-base) •
[🚀 دليل التشغيل](#-دليل-التشغيل-والتثبيت-quick-start) •
[📊 التقارير الهندسية](#-التقارير-والمخرجات-engineering-reports)

---

</div>

## 📌 نظرة عامة على المشروع (Project Overview)

في بيئات الأتمتة والمصانع الحديثة، يواجه مهندسو التحكم تحدياً جوهرياً يتمثل في اختيار وحدة التحكم المنطقي المبرمج (**PLC**) المناسبة لآلة محددة أو لخط إنتاج كامل. فالخطأ في الاختيار قد يقود إلى عواقب وخيمة:
1. **عجز فني وتشغيلي:** عدم كفاية المنافذ، أو غياب قنوات النبضات السريعة (PTO) لقيادة محركات السيرفو، أو غياب بروتوكولات الربط الصناعي (Profinet / Modbus).
2. **هدر مالي فادح:** شراء أجهزة من الفئات العليا (High-End) بآلاف الدولارات لتطبيقات بسيطة يمكن إنجازها بوحدات اقتصادية ذكية.

**مستشار PLC الذكي** هو نظام خبير برمجي وهندسي متكامل يحاكي عقلية وخبرة كبار استشاريي الأتمتة الصناعية. يقوم النظام باستقبال المتطلبات التفصيلية للنظام الصناعي عبر استبيان تكيفي ذكي، ثم يخضعها لمحرك استدلال أمامي (**Forward Chaining**) صارم يجمع بين قواعد الاستبعاد الحتمية (**Hard Constraints Elimination**) والتسجيل الترجيحي متعدد المعايير (**Soft Scoring**) لترشيح الخيار الأمثل هندسياً واقتصادياً مدعوماً بسجل تبرير كامل (**Explanation Facility**).

---

## 📸 معرض شاشات النظام (Screenshots)

### 1️⃣ شاشة الدخول وتسجيل بيانات المشروع (Entry & Commissioning Cockpit)
واجهة ترحيبية أنيقة بنمط تقني حديث تتيح للمهندس توثيق اسم التطبيق الصناعي واسم المنشأة وتحديد بيئة العمل.

<div align="center">
  <img src="docs/screenshots/01_entry_screen.png" alt="شاشة الدخول الرئيسية" width="900" style="border-radius: 12px; box-shadow: 0 8px 30px rgba(0,0,0,0.12);" />
</div>

---

### 2️⃣ شاشة الاستبيان التكيفي (Adaptive Questionnaire & Real-Time Telemetry)
تصميم مستوحى من أجهزة التابلت الصناعية الميدانية مع عداد تقدم ذكي ونظام القفز التلقائي (**Skip Logic**) الذي يقلص عدد الأسئلة تلقائياً بناءً على طبيعة التطبيق (من 50 سؤالاً كحد أقصى إلى الأسئلة ذات الصلة المباشرة فقط)، مدعوماً بلوحة محاكاة وتيليمتري حي (**Digital Twin HUD**).

<div align="center">
  <img src="docs/screenshots/02_questions_screen.png" alt="شاشة الاستبيان التكيفي" width="900" style="border-radius: 12px; box-shadow: 0 8px 30px rgba(0,0,0,0.12);" />
</div>

---

### 3️⃣ لوحة التوصية الهندسية ومصفوفة المقارنة (Engineering Recommendation Dashboard)
لوحة قيادة تفاعلية متطورة مستوحاة من بيئات العمل الهندسية العالمية (Siemens TIA Portal) تعرض:
- **المتحكم الفائز المعتمد** ونسبة التوافق الدقيقة ومواصفاته التفصيلية.
- **سجل الاستدلال والتبرير الهندسي (Explanation Trace)** موضحاً الأسباب المنطقية لترجيح الطراز.
- **مصفوفة مقارنة حية** مع أفضل البدائل المقترحة.
- **المخطط الشبكي والتوصيل الكهربائي**.
- أزرار التصدير الفوري للتقارير الرسمية (**Excel** و **PDF**).

<div align="center">
  <img src="docs/screenshots/03_result_dashboard.png" alt="لوحة التوصية الهندسية" width="900" style="border-radius: 12px; box-shadow: 0 8px 30px rgba(0,0,0,0.12);" />
</div>

---

## 🏛️ المعمارية الهندسية للنظام (Architecture)

تم بناء النظام وفق المعمارية الكلاسيكية الصارمة للأنظمة الخبيرة ثلاثية الطبقات:

```mermaid
graph TD
    UI[🖥️ طبقة الواجهات والعرض - UI Presentation Layer] <--> Engine[⚙️ محرك الاستدلال للأمام - Forward Chaining Engine]
    Engine <--> KB[📚 قاعدة المعرفة - Knowledge Base]
    
    subgraph UI Layer
        E1[شاشة الدخول - entry.html]
        E2[الاستبيان التكيفي - questions.html]
        E3[لوحة النتائج - result.html]
    end
    
    subgraph Expert Engine
        FC[جامع الحقائق - Facts Collector]
        HC[قواعد الاستبعاد الصارمة - Hard Constraints]
        SC[التقييم بالأوزان - Soft Scoring Engine]
        EX[سجل التبرير الهندسي - Explanation Facility]
    end
    
    subgraph Knowledge Base
        PDB[(كتالوج 30 جهاز PLC - plcs_data.json)]
        QDB[(بنك 50 سؤالاً - questions_bank.json)]
    end
    
    subgraph Exports
        XL[تقرير Excel احترافي]
        PD[تقرير PDF مجهز للطباعة]
    end
    
    Engine --> Exports
```

---

## ⚙️ آلية عمل محرك الاستدلال (Inference Engine)

يعمل محرك الاستدلال للأمام وفق مرحلتين تكامليتين تضمنان الدقة الهندسية التامة:

### المرحلة 1: الاستبعاد الصارم (Hard Constraints Filtering)
يتم فوراً شطب واستبعاد أي جهاز لا يستوفي الشروط الفيزيائية والتشغيلية الإلزامية:
* **نقص المداخل أو المخارج:** $\text{PLC}_{DI} < \text{Req}_{DI}$ أو $\text{PLC}_{DO} < \text{Req}_{DO}$.
* **عدم توافق نوع المخارج:** إذا كان التطبيق يتطلب نبضات عالية التردد (PTO) لقيادة محركات سيرفو أو ستيبر وكان خرج الجهاز ريليه ($\text{Relay}$) يُستبعد فوراً لخطر الانهيار الميكانيكي.
* **عجز الإشارات التناظرية:** نقص قنوات $AI$ (حساسات الضغط والحرارة) أو $AO$ (التحكم في العواكس ومحابس التدفق).
* **غياب الاتصال الشبكي المطلوب:** مثل طلب بروتوكول Profinet في نظام لا يدعم سوى منافذ تسلسلية RS-232/485.

### المرحلة 2: التقييم الترجيحي بالأوزان (Soft Weighted Scoring)
تخضع الأجهزة المؤهلة التي اجتازت مرحلة الاستبعاد الصارم لمصفوفة مفاضلة نقطية:
$$\text{Score} = \sum_{i=1}^{n} (W_i \times C_i)$$
حيث تشمل الأوزان ($W_i$):
* **تطابق فئة الميزانية:** (Budget / Medium / High-End / Ultra).
* **تطابق البروتوكول الشبكي المفضل:** (Profinet, Ethernet/IP, Modbus TCP, BACnet).
* **الماركة المفضلة وبلد المنشأ:** ترجيح التوافق مع معايير المصنع القائم (Siemens, Schneider, Delta, etc.).
* **قابلية التوسعة المستقبلية:** تفضيل الوحدات القابلة لإضافة بطاقات إضافية للخطوط الإنتاجية.

---

## 📦 قاعدة المعرفة (Knowledge Base)

تضم قاعدة المعرفة **30 طراز PLC معتمد عالمياً** تغطي كافة الفئات والمصنعين:

| المصنع (Brand) | السلسلة (Series) | الطرازات المضمنة | بلد المنشأ | نطاق الاستخدام |
| :--- | :--- | :--- | :--- | :--- |
| **Siemens** | S7-1200 / S7-1500 / LOGO! 8 | CPU 1211C, 1212C, 1214C, CPU 1511-1 PN, LOGO! 12/24, 230 | ألمانيا | من الآلات الصغيرة حتى المصانع الكبرى |
| **Schneider Electric** | Modicon M221 / M241 / Zelio | TM221CE16R, TM221CE24T, TM241CE24T, SR3B261BD | فرنسا | خطوط التعبئة، والتحكم الذكي بالمباني |
| **Delta Electronics** | DVP Series / AS Series | DVP-14SS2, DVP-28SV2, DVP-20SX2, AS228T | تايوان | تطبيقات السرعة الفائقة والحلول الاقتصادية |
| **Omron** | CP1E / CP1L / ZEN | CP1E-E20, CP1E-N30, CP1L-EM40, ZEN-20C1 | اليابان | الأجهزة المدمجة والأتمتة الدقيقة |
| **Mitsubishi Electric** | MELSEC FX Series | FX3S-14MT, FX3U-32MR, FX5U-32MT (iQ-F) | اليابان | خطوط الإنتاج المتزامنة ومحاور الحركة |
| **LS Electric** | Master-K / XGB Series | K10S1, XBM-DR16S, XEC-DN32H | كوريا الجنوبية | اللوحات المدمجة والتحكم المعياري |
| **Allen-Bradley** | Micro800 Family | Micro810, Micro820, Micro850 | أمريكا | المعايير الأمريكية والشبكات الصناعية |
| **Fatek** | FBs Series | FBs-14MAR2, FBs-24MCT2 | تايوان | التطبيقات التعليمية والصناعات الخفيفة |

---

## 🚀 دليل التشغيل والتثبيت (Quick Start)

### 1️⃣ التشغيل بنقرة زر عبر الملف التنفيذي الجاهز (بدون بايثون)
يحتوي مجلد `2_Executable_App/` على نسختين تنفيذيتين جاهزتين للعمل الفوري:
1. توجه إلى المجلد: `2_Executable_App/`.
2. شغّل الملف: **`Smart_PLC_Advisor.exe`** أو **`PLC_Smart_Advisor.exe`**.
3. ستفتح نافذة التطبيق فوراً دون الحاجة لتثبيت أي برامج أو بيئات تشغيل إضافية.

### 2️⃣ التشغيل عبر بيئة Python (بيئة التطوير والمصدر المفتوح)
1. استنسخ المستودع أو افتح مجلد المشروع:
   ```bash
   git clone https://github.com/your-username/smart-plc-expert-advisor.git
   cd "smart-plc-expert-advisor/plc_expert_system"
   ```
2. ثبّت المكتبات المطلوبة:
   ```bash
   pip install -r requirements.txt
   ```
3. شغّل التطبيق الرئيسي:
   ```bash
   python app.py
   ```
4. سيفتح التطبيق تلقائياً عبر نافذة مكتبية مستقلة أو عبر الرابط المحلي: `http://127.0.0.1:8055`.

### 3️⃣ تشغيل الاختبارات الآلية (Automated Test Verification)
للتأكد من سلامة جميع مسارات النظام ومحرك الاستدلال بنسبة 100%:
```powershell
# فحص محرك الاستدلال للأمام وقاعدة المعرفة
$env:PYTHONIOENCODING="utf-8"; python test_engine.py

# فحص كافة المسارات وتوليد التقارير عبر Flask Client
$env:PYTHONIOENCODING="utf-8"; python test_app_routes.py
```

---

## 📊 التقارير والمخرجات (Engineering Reports)

يوفر النظام محركاً متقدماً لتوليد وتصدير التقارير الهندسية الرسمية:
1. **تقرير جداول البيانات (Excel .xlsx):** يتضمن جدول المواصفات الفنية للـ PLC الفائز، قائمة المواد المطلوبة (**Bill of Materials - BOM**)، ومصفوفة الأجهزة البديلة ودرجات توافقها.
2. **تقرير هندسي قابل للطباعة والحفظ كـ PDF:** مجهز بنظام أنماط الطباعة الهندسية (**Print CSS**) متضمناً شعار المشروع وترويسة رسمية باسم المهندس والمصنع والمبررات الفنية للاعتماد.

---

## 📁 هيكلية مجلدات المشروع (Repository Structure)

```
PLC System/
├── docs/
│   └── screenshots/            # لقطات شاشة عالية الدقة للتوثيق
│       ├── 01_entry_screen.png
│       ├── 02_questions_screen.png
│       └── 03_result_dashboard.png
├── 2_Executable_App/           # التطبيقات التنفيذية الجاهزة للتشغيل (.exe)
│   ├── Smart_PLC_Advisor.exe
│   └── PLC_Smart_Advisor.exe
├── 3_Project_Report/           # التقارير الأكاديمية والتوثيق المكتبي (Word/PDF)
│   ├── Project_Report.md
│   └── تقرير.pdf
├── plc_expert_system/          # الكود المصدري الكامل للنظام الخبير
│   ├── app.py                  # خادم Flask والمتحكم الرئيسي ونافذة pywebview
│   ├── requirements.txt        # الحزم البرمجية المطلوبة
│   ├── test_engine.py          # اختبارات محرك الاستدلال وقاعدة المعرفة
│   ├── test_app_routes.py      # اختبارات التكامل للواجهات والـ API
│   ├── build_exe.spec          # إعدادات التجميع لـ PyInstaller
│   ├── data/
│   │   ├── plcs_data.json      # قاعدة بيانات الـ 30 جهاز PLC
│   │   └── questions_bank.json # بنك الـ 50 سؤالاً بمنطق القفز
│   ├── engine/
│   │   ├── knowledge_base.py   # إدارة وتغذية قاعدة المعرفة
│   │   ├── facts_collector.py  # معالجة وتطبيع مدخلات المستخدم لحقائق
│   │   ├── inference_engine.py # خوارزمية الاستدلال للأمام وسجل التفسير
│   │   └── report_generator.py # مولد تقارير Excel و PDF
│   ├── static/                 # الأنماط والرسومات المتجهية لجميع الأجهزة
│   └── templates/              # قوالب واجهات المستخدم (HTML5/Tailwind/CSS3)
│       ├── entry.html
│       ├── questions.html
│       └── result.html
└── README.md                   # التوثيق الشامل والرسمي للمشروع
```

---

## 👨‍🏫 الإشراف الأكاديمي والتقدير
تم تطوير هذا المشروع كنموذج تطبيقي متقدم في مادة **الأنظمة الخبيرة والذكاء الاصطناعي (Expert Systems)**، تحت الإشراف العلمي والتوجيه المستمر من:
**الدكتور الفاضل: أحمد العرشي**

---

<div align="center">
  <sub>صُمم وطُوّر بكل فخر ليواكب أعلى المعايير الهندسية في الأتمتة الصناعية والذكاء الاصطناعي ⚙️🤖</sub>
</div>

> **Note:** The 2.25 MB report .docx file is kept locally and excluded from Git tracking due to upload size constraints.
