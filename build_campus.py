# -*- coding: utf-8 -*-
"""111 — خريطة الحرم (مخطط تشريحي). التشغيل: python3 build_campus.py"""
W, H = 1200, 950
P = []
def add(s): P.append(s)
def label(x, y, t, size=16, anchor="middle", weight="bold"):
    add(f'<text x="{x}" y="{y}" font-family="Amiri, Traditional Arabic, serif" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="#1a2b3c">{t}</text>')
def box(x, y, w, h, fill, stroke="#3b5566", dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2"{d}/>')

add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
add('<rect width="1200" height="950" fill="#eaf3f8"/>')
# البحيرة
add('<rect x="30" y="30" width="1140" height="890" rx="30" fill="#cfe5f0" stroke="#8fb8cc" stroke-width="3"/>')
label(70, 62, "بحيرة الضباب (ميرافيا)", 18, "start")

# ساحة الميزان + برج الحجر (المركز)
box(500, 380, 200, 190, "#d9e8d6")
label(600, 425, "ساحة الميزان", 15)
add('<rect x="565" y="440" width="70" height="100" rx="6" fill="#b7a98f" stroke="#6b5d43" stroke-width="2"/>')
label(600, 560, "برج الحجر", 16)
label(600, 580, "(السُّفل المختوم تحته)", 12, weight="normal")

# الأجنحة السبعة (قوسٌ حول المركز)
wings = [
    (180, 300, "Vos — النار"), (150, 480, "Siva — النور"),
    (260, 640, "Tema — الأرض"), (470, 720, "Myrael — الضباب"),
    (720, 720, "Lilen — الظل"), (930, 640, "Rien — الماء"),
    (1010, 470, "Vae — الرياح"),
]
for x, y, name in wings:
    box(x, y, 150, 70, "#e8d9c8")
    label(x + 75, y + 42, name, 14)

# جسور (خطوط متقطعة)
for x, y, _ in wings:
    add(f'<line x1="{x+75}" y1="{y+35}" x2="600" y2="475" stroke="#7a8f9c" stroke-width="3" stroke-dasharray="8 6"/>')

# مبانٍ خدمية
box(320, 300, 130, 80, "#dce7f0"); label(385, 346, "الخزانة", 15)
box(300, 170, 150, 80, "#dce7f0"); label(375, 216, "المائدة والمطبخ", 13)
box(480, 170, 130, 80, "#dce7f0"); label(545, 216, "بيت الماء", 14)
box(650, 300, 130, 80, "#dce7f0"); label(715, 346, "قاعة الأخلاق", 13)

# ممرّات الحديد
box(70, 90, 230, 110, "#d8d2c4"); label(185, 150, "ممرّات الحديد", 15); label(185, 172, "(الميدان والساحة)", 12, weight="normal")

# الطريق إلى الأقزام
add('<line x1="185" y1="90" x2="185" y2="45" stroke="#6b5d43" stroke-width="4"/>')
label(185, 38, "↑ أرض الأقزام", 12)

# عتبة أوريس + جسر الدخول + الرصيف الأول (المدخل)
add('<line x1="1060" y1="120" x2="1120" y2="60" stroke="#7a8f9c" stroke-width="4" stroke-dasharray="8 6"/>')
label(1010, 105, "جسر الدخول (ينسي الوصول)", 12)
add('<rect x="1040" y="120" width="34" height="34" rx="6" fill="#b7a98f" stroke="#6b5d43" stroke-width="2"/>')
label(1057, 112, "عتبة أوريس", 12)
add('<rect x="1110" y="35" width="60" height="30" rx="6" fill="#c9b892" stroke="#6b5d43" stroke-width="2"/>')
label(1140, 28, "الرصيف الأول", 12)

# البيت الصامت + جسر الوداع + رصيف الوداع
box(860, 800, 170, 80, "#d6d6d6"); label(945, 845, "البيت الصامت", 15)
add('<line x1="770" y1="800" x2="860" y2="830" stroke="#7a8f9c" stroke-width="4" stroke-dasharray="8 6"/>')
label(815, 790, "جسر الوداع", 12)
add('<rect x="1050" y="835" width="80" height="28" rx="6" fill="#c9b892" stroke="#6b5d43" stroke-width="2"/>')
label(1090, 880, "رصيف الوداع (قوارب بلا مجداف)", 12)
add('<line x1="1030" y1="845" x2="1050" y2="849" stroke="#6b5d43" stroke-width="3"/>')

# مفتاح
box(60, 760, 260, 120, "#f7f3ea")
label(190, 785, "المفتاح", 14)
label(190, 810, "خطوط متقطعة = جسور (كل جسر ينسّيك)", 11, weight="normal")
label(190, 830, "الحافٍ يمشي: لا أحذية داخل العتبة", 11, weight="normal")
label(190, 850, "المدرسة تُرى بالقُرب لا بالبصر", 11, weight="normal")

label(600, 915, "111 — خريطة الحرم الكامل: من عتبة أوريس إلى رصيف الوداع", 15)
add('</svg>')

with open("111-خريطة-الحرم.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(P))
print("OK: 111-خريطة-الحرم.svg")
