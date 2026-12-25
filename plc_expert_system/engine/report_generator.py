"""
نظام خبير لاختيار أجهزة PLC الصناعية (Smart PLC Expert Advisor)
================================================================
المكون الثاني - ج: مولد التقارير (Report Generator - PDF & Excel)
إشراف الدكتور: أحمد العرشي
================================================================
يقوم هذا الكلاس بإنشاء تقارير هندسية رسمية:
1. تقرير Excel (.xlsx / .csv) للمقارنة التفصيلية بين الجهاز الفائز والبدائل.
2. تقرير PDF / مستند طباعة معتمد يشمل المواصفات، التفسير، وشبكة الاتصال.
"""

import os
import sys
import datetime

class ReportGenerator:
    @staticmethod
    def generate_excel_report(result_data: dict, output_path: str) -> str:
        """توليد ملف Excel للمقارنة وجدول المواصفات الهندسية"""
        winner = result_data.get("winner", {})
        alternatives = result_data.get("alternatives", [])
        facts = result_data.get("facts", {})
        
        try:
            import openpyxl
            from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
            
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "توصية مستشار PLC"
            ws.views.sheetView[0].rightToLeft = True

            # ترويسة التقرير
            ws.merge_cells("A1:G1")
            ws["A1"] = f"تقرير التوصية الهندسية — مستشار PLC الذكي v2.4 (إشراف د. أحمد العرشي)"
            ws["A1"].font = Font(name="Segoe UI", size=14, bold=True, color="FFFFFF")
            ws["A1"].fill = PatternFill(start_color="1E293B", end_color="1E293B", fill_type="solid")
            ws["A1"].alignment = Alignment(horizontal="center", vertical="center")

            # بيانات المشروع
            ws["A3"] = "اسم المشروع:"
            ws["B3"] = facts.get("project_name", "-")
            ws["D3"] = "تاريخ التقييم:"
            ws["E3"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
            ws["A4"] = "الجهة المالكة:"
            ws["B4"] = facts.get("plant_engineer", "-")
            ws["D4"] = "نوع النظام:"
            ws["E4"] = facts.get("system_type", "-")

            for cell in ["A3", "D3", "A4", "D4"]:
                ws[cell].font = Font(bold=True, color="0F172A")

            # جدول المقارنة
            headers = ["المعيار الهندسي", f"الجهاز الفائز ({winner.get('brand')} {winner.get('model')})"]
            for i, alt in enumerate(alternatives, 1):
                p = alt["plc"]
                headers.append(f"البديل {i} ({p.get('brand')} {p.get('model')})")

            row = 6
            for col, h in enumerate(headers, 1):
                c = ws.cell(row=row, column=col, value=h)
                c.font = Font(bold=True, color="FFFFFF")
                c.fill = PatternFill(start_color="00965E" if col==2 else "334155", fill_type="solid")
                c.alignment = Alignment(horizontal="center")

            data_rows = [
                ("نسبة التوافق (Match Score)", f"{result_data.get('score')}%", *[f"{alt['score']}%" for alt in alternatives]),
                ("السعر التقديري بالدولار", f"${winner.get('price_usd')}", *[f"${alt['plc'].get('price_usd')}" for alt in alternatives]),
                ("فئة الميزانية", winner.get("price_tier"), *[alt["plc"].get("price_tier") for alt in alternatives]),
                ("المداخل الرقمية (DI)", f"{winner.get('di')} DI", *[f"{alt['plc'].get('di')} DI" for alt in alternatives]),
                ("المخارج الرقمية (DO)", f"{winner.get('do')} DO ({winner.get('output_type')})", *[f"{alt['plc'].get('do')} DO ({alt['plc'].get('output_type')})" for alt in alternatives]),
                ("المداخل التماثلية (AI)", f"{winner.get('ai')} AI", *[f"{alt['plc'].get('ai')} AI" for alt in alternatives]),
                ("المخارج التماثلية (AO)", f"{winner.get('ao')} AO", *[f"{alt['plc'].get('ao')} AO" for alt in alternatives]),
                ("مخارج النبضات السريعة (PTO)", f"{winner.get('pulse_outputs')} PTO", *[f"{alt['plc'].get('pulse_outputs')} PTO" for alt in alternatives]),
                ("عدادات السرعة العالية (HSC)", f"{winner.get('hsc')} HSC", *[f"{alt['plc'].get('hsc')} HSC" for alt in alternatives]),
                ("شبكات وبروتوكولات الاتصال", ", ".join(winner.get("communication", [])), *[", ".join(alt["plc"].get("communication", [])) for alt in alternatives]),
                ("جهد التغذية الكهربائية", winner.get("power_supply"), *[alt["plc"].get("power_supply") for alt in alternatives]),
                ("دعم كروت التوسعة", "نعم" if winner.get("expansion") else "مدمج فقط", *["نعم" if alt["plc"].get("expansion") else "مدمج فقط" for alt in alternatives]),
                ("بلد الصنع والمنشأ", winner.get("country"), *[alt["plc"].get("country") for alt in alternatives])
            ]

            for d in data_rows:
                row += 1
                for col, val in enumerate(d, 1):
                    c = ws.cell(row=row, column=col, value=val)
                    c.alignment = Alignment(horizontal="center" if col > 1 else "right")
                    if col == 2:
                        c.font = Font(bold=True, color="007A4D")

            # ضبط عرض الأعمدة
            for col in ws.columns:
                max_len = max(len(str(cell.value or '')) for cell in col)
                col_letter = openpyxl.utils.get_column_letter(col[0].column)
                ws.column_dimensions[col_letter].width = max(max_len + 3, 16)

            wb.save(output_path)
            return output_path
        except ImportError:
            # في حال عدم وجود openpyxl نولد ملف CSV متوافق مع Excel
            csv_path = output_path.replace(".xlsx", ".csv")
            with open(csv_path, "w", encoding="utf-8-sig") as f:
                f.write(f"المعيار الهندسي,الجهاز الفائز ({winner.get('brand')} {winner.get('model')})\n")
                f.write(f"نسبة التوافق,{result_data.get('score')}%\n")
                f.write(f"السعر التقديري,${winner.get('price_usd')}\n")
                f.write(f"المداخل الرقمية,{winner.get('di')} DI\n")
                f.write(f"المخارج الرقمية,{winner.get('do')} DO\n")
                f.write(f"شبكات الاتصال,\"{', '.join(winner.get('communication', []))}\"\n")
            return csv_path

    @staticmethod
    def generate_html_print_report(result_data: dict, output_path: str) -> str:
        """توليد ملف HTML مهيأ للطباعة وتصدير PDF بجودة عالية"""
        winner = result_data.get("winner", {})
        alternatives = result_data.get("alternatives", [])
        facts = result_data.get("facts", {})
        justifications = result_data.get("justification", [])
        trace = result_data.get("explanation_trace", {})

        just_html = "".join([f"<li style='margin-bottom:6px;'>{j}</li>" for j in justifications])
        elim_samples = trace.get("sample_eliminations", [])
        elim_html = "".join([f"<li><strong>{e.get('brand')} {e.get('model')}:</strong> {e.get('reason')}</li>" for e in elim_samples])

        html_content = f"""<!DOCTYPE html>
<html dir="rtl" lang="ar">
<head>
    <meta charset="utf-8">
    <title>تقرير التوصية الفنية — {winner.get('brand')} {winner.get('model')}</title>
    <style>
        body {{ font-family: 'Segoe UI', Tahoma, sans-serif; padding: 25px; color: #1e293b; line-height: 1.6; }}
        .header {{ border-bottom: 3px solid #00965e; padding-bottom: 12px; margin-bottom: 20px; }}
        .title {{ font-size: 24px; font-weight: bold; color: #0f172a; margin: 0; }}
        .sub {{ font-size: 13px; color: #64748b; margin-top: 4px; }}
        .card {{ background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 12px; padding: 15px; margin-bottom: 18px; }}
        .winner-box {{ background: #f0fdf4; border: 2px solid #10b981; border-radius: 12px; padding: 18px; margin-bottom: 20px; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 10px; }}
        th, td {{ border: 1px solid #cbd5e1; padding: 8px 12px; text-align: right; font-size: 13px; }}
        th {{ background: #1e293b; color: white; }}
        .badge {{ background: #00965e; color: white; padding: 3px 8px; border-radius: 6px; font-weight: bold; font-size: 12px; }}
        @media print {{ .no-print {{ display: none; }} }}
    </style>
</head>
<body>
    <div class="no-print" style="margin-bottom: 15px; text-align: left;">
        <button onclick="window.print()" style="background:#00965e; color:white; border:none; padding:10px 20px; border-radius:8px; font-weight:bold; cursor:pointer;">🖨️ طباعة أو حفظ PDF</button>
    </div>

    <div class="header">
        <h1 class="title">مستشار PLC الذكي — تقرير التوصية المعتمدة</h1>
        <div class="sub">مشروع مادة الأنظمة الخبيرة | إشراف الدكتور: أحمد العرشي | تاريخ التقرير: {datetime.datetime.now().strftime("%Y-%m-%d %H:%M")}</div>
    </div>

    <div class="card">
        <strong>بيانات المشروع:</strong> {facts.get('project_name')} &nbsp;|&nbsp; 
        <strong>الجهة المشرفة:</strong> {facts.get('plant_engineer')} &nbsp;|&nbsp; 
        <strong>نوع النظام:</strong> {facts.get('system_type')}
    </div>

    <div class="winner-box">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
                <span class="badge">التوصية المعتمدة</span>
                <h2 style="margin:8px 0 4px 0; color:#0f172a; font-size:22px;">{winner.get('brand')} {winner.get('model')}</h2>
                <div style="font-size:13px; color:#475569;">سلسلة {winner.get('series')} • صناعة {winner.get('country')} • السعر التقديري: ${winner.get('price_usd')}</div>
            </div>
            <div style="font-size:32px; font-weight:bold; color:#00965e; text-align:center;">
                {result_data.get('score')}%
                <div style="font-size:11px; color:#64748b;">نسبة التوافق الهندسي</div>
            </div>
        </div>
    </div>

    <div class="card">
        <h3 style="margin-top:0; color:#0f172a;">التبرير الهندسي المعتمد (Explanation Facility):</h3>
        <ul>{just_html}</ul>
    </div>

    <div class="card">
        <h3 style="margin-top:0; color:#0f172a;">مصفوفة المقارنة الفنية (المواصفات والبدائل):</h3>
        <table>
            <tr>
                <th>المعيار</th>
                <th style="background:#00965e;">الفائز: {winner.get('model')}</th>
                {"".join([f"<th>بديل: {alt['plc'].get('model')} ({alt['score']}%)</th>" for alt in alternatives])}
            </tr>
            <tr>
                <td>المداخل والمخارج الرقمية</td>
                <td><strong>{winner.get('di')} DI / {winner.get('do')} DO ({winner.get('output_type')})</strong></td>
                {"".join([f"<td>{alt['plc'].get('di')} DI / {alt['plc'].get('do')} DO</td>" for alt in alternatives])}
            </tr>
            <tr>
                <td>المداخل والمخارج التماثلية</td>
                <td>{winner.get('ai')} AI / {winner.get('ao')} AO</td>
                {"".join([f"<td>{alt['plc'].get('ai')} AI / {alt['plc'].get('ao')} AO</td>" for alt in alternatives])}
            </tr>
            <tr>
                <td>التحكم الحركي (HSC / PTO)</td>
                <td>{winner.get('hsc')} HSC / {winner.get('pulse_outputs')} PTO</td>
                {"".join([f"<td>{alt['plc'].get('hsc')} HSC / {alt['plc'].get('pulse_outputs')} PTO</td>" for alt in alternatives])}
            </tr>
            <tr>
                <td>شبكات الاتصال المدمجة</td>
                <td>{", ".join(winner.get('communication', []))}</td>
                {"".join([f"<td>{', '.join(alt['plc'].get('communication', []))}</td>" for alt in alternatives])}
            </tr>
            <tr>
                <td>جهد التغذية والتوسع</td>
                <td>{winner.get('power_supply')} • {"يدعم التوسعة" if winner.get('expansion') else "مدمج"}</td>
                {"".join([f"<td>{alt['plc'].get('power_supply')}</td>" for alt in alternatives])}
            </tr>
        </table>
    </div>

    <div class="card">
        <h3 style="margin-top:0; color:#0f172a;">عينة من قواعد الاستبعاد المنطقي (Hard Elimination Trace):</h3>
        <p style="font-size:12px; color:#64748b;">يوضح هذا القسم كيف قام محرك الاستدلال للأمام باستبعاد بقية الأجهزة بناءً على الشروط الصارمة:</p>
        <ul style="font-size:12px;">{elim_html}</ul>
    </div>
</body>
</html>"""

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        return output_path
