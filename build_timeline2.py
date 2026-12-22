#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Timeline v2: long-lived elves & real generations (author decision)."""

W, H = 1860, 1160
L, R = 110, 1800
Y0, Y1 = -215.0, 352.0

def X(year):
    return L + (year - Y0) / (Y1 - Y0) * (R - L)

p = []
A = p.append

A(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
A('<style>text{font-family:"Segoe UI","Tahoma","Arial",sans-serif;direction:rtl}'
  '.t{font-size:15px;fill:#241c12;paint-order:stroke;stroke:#f6f0e2;stroke-width:3.5px;stroke-linejoin:round}'
  '.ts{font-size:12.5px;fill:#4a3b28;paint-order:stroke;stroke:#f6f0e2;stroke-width:3px;stroke-linejoin:round}'
  '.ttl{font-size:27px;fill:#241c12}.sub{font-size:15px;fill:#5a4a34}.yr{font-size:13px;fill:#3a2e1e}'
  '.lg{font-size:14px;fill:#241c12}</style>')
A(f'<rect width="{W}" height="{H}" fill="#f6f0e2"/>')
A(f'<text class="ttl" x="{W/2:.0f}" y="42" text-anchor="middle">الخط الزمني المعتمد لنارولين — أجيال بيولوجية والعمر الطويل (قرار المؤلف)</text>')
A(f'<text class="sub" x="{W/2:.0f}" y="68" text-anchor="middle">ع.م = العام الملكي — ب.س N = ع.م N — فاصل النسلة ~45 سنة — إيرا وُلدت بعد 5 نسلات من أول الهجناء — التفصيل في وثيقة 92</text>')

AX, AH = 138, 46
eras = [
    (-200, -100, "#c9b896", "العصر الأول"),
    (-100, -50, "#dcd3c0", "فجوة"),
    (-50, 0, "#b9a67e", "التأسيس الخفي"),
    (0, 95, "#d8c98a", "العصر الذهبي"),
    (95, 115, "#cfa277", "التراجع"),
    (115, 320, "#a8b893", "قرون اللينيار (115–320)"),
    (322, 334, "#b57f7f", "العهد الدموي"),
    (334, 338, "#8fa8b8", "عصر التحوّل"),
    (338, 342, "#7d8fa0", "الحرب"),
]
for a, b, col, name in eras:
    A(f'<rect x="{X(a):.1f}" y="{AX}" width="{X(b)-X(a):.1f}" height="{AH}" fill="{col}" stroke="#6b5a41" stroke-width="1.5"/>')
    if b - a >= 40 or b > 320:
        A(f'<text class="ts" x="{(X(a)+X(b))/2:.1f}" y="{AX+AH/2+5:.0f}" text-anchor="middle">{name}</text>')

AY = 222
A(f'<line x1="{L}" y1="{AY}" x2="{R}" y2="{AY}" stroke="#3a2e1e" stroke-width="3"/>')
for yr in range(-200, 351, 50):
    A(f'<line x1="{X(yr):.1f}" y1="{AY}" x2="{X(yr):.1f}" y2="{AY+8}" stroke="#3a2e1e" stroke-width="2"/>')
    A(f'<text class="yr" x="{X(yr):.1f}" y="{AY+26}" text-anchor="middle">{yr}</text>')

events = [
    (-50, "أكاديمية الضباب", 1),
    (75, "الخشبيون", 2),
    (85, "الأوكتاري", 3),
    (88, "المرآة المكسورة", 1),
    (95, "تسميم إيريثال", 2),
    (98, "أول الهجناء G1", 3),
    (110, "تسمية لينيار", 1),
    (115, "حلف الأقمار القديم", 2),
    (145, "ميلاد ليث G2", 3),
    (190, "ميلاد G3", 1),
    (235, "ميلاد هيمين G4", 2),
    (280, "ميلاد ألين G5", 3),
    (320, "ميلاد إيرا G6", 1),
    (322, "المجزرة ومقتل آرون", 2),
    (331, "الاكتشاف (عمرها 10)", 3),
    (332, "وفاة كايل", 1),
    (333, "ممرات الحديد", 2),
    (334, "نوريا / †ميرينا", 3),
    (335, "قمة القمر", 1),
    (337, "الرشد الملكي (17)", 2),
    (338, "الحرب / †هيمين / القلادة +18", 3),
    (339, "تتويج إيرا (19)", 1),
]
for yr, lab, lane in events:
    x = X(yr)
    ytop = AY + 38 + (lane - 1) * 32
    A(f'<line x1="{x:.1f}" y1="{AY}" x2="{x:.1f}" y2="{ytop:.0f}" stroke="#8a5a3b" stroke-width="1.6"/>')
    A(f'<circle cx="{x:.1f}" cy="{AY:.0f}" r="4.5" fill="#8a3b2f" stroke="#241c12" stroke-width="1.5"/>')
    A(f'<text class="ts" x="{x:.1f}" y="{ytop+13:.0f}" text-anchor="middle">{lab}</text>')

CY = 400
A(f'<text class="t" x="{R}" y="{CY-14}" text-anchor="end">أشرطة الحياة (× = وفاة) — التقاء الأجيال في الزمن نفسه بسبب طول العمر</text>')

def lifespan(y, birth, death, label):
    x1 = X(birth)
    x2 = X(death) if death is not None else X(346)
    A(f'<rect x="{x1:.1f}" y="{y:.0f}" width="{max(x2-x1,4):.1f}" height="15" fill="#8fa8b8" stroke="#3a2e1e" stroke-width="1.4" rx="3"/>')
    if death is not None:
        A(f'<text class="ts" x="{x2:.1f}" y="{y+12:.0f}" text-anchor="middle">×</text>')
    A(f'<text class="ts" x="{x1-8:.1f}" y="{y+12:.0f}" text-anchor="end">{label}</text>')

lifespan(CY + 8, 145, None, "ليث G2 (145– …193 عامًا عند الحرب)")
lifespan(CY + 38, 235, 338, "هيمين G4 †338")
lifespan(CY + 68, 280, None, "ألين G5")
lifespan(CY + 98, 320, None, "إيرا G6")
lifespan(CY + 128, 255, 332, "كايل †332")
lifespan(CY + 158, 270, 334, "ميرينا †334")
lifespan(CY + 188, 62, None, "فالندور (الجد الأسطوري — قد يكون حيًا)")
lifespan(CY + 218, 302, None, "كارڤن (بشري)")

SY = 720
A(f'<text class="t" x="{R}" y="{SY-14}" text-anchor="end">الأجيال الستة — فاول النسلة ~45 سنة (إنجاب متأخر) — إيرا بعد خمس نسلات</text>')
strains = [
    (96, 112, "G1 الدم المختلط (96–100)", "#c9a227"),
    (145, 161, "G2 البصيرة — ليث (~145)", "#b98a4a"),
    (190, 206, "G3 [فجوة] (~190)", "#c7c7c7"),
    (235, 251, "G4 جان-أقزام — هيمين (~235)", "#a8763f"),
    (280, 296, "G5 — ألين (~280)", "#8a5a3b"),
    (320, 336, "G6 — إيرا (~320)", "#8a3b2f"),
]
for i, (a, b, name, col) in enumerate(strains):
    y = SY + i * 33
    A(f'<rect x="{X(a):.1f}" y="{y:.0f}" width="{X(b)-X(a):.1f}" height="19" fill="{col}" stroke="#241c12" stroke-width="1.4" rx="3" opacity="0.9"/>')
    A(f'<text class="ts" x="{X(b)+9:.1f}" y="{y+14:.0f}" text-anchor="start">{name}</text>')

A(f'<line x1="{X(322):.1f}" y1="{AX}" x2="{X(322):.1f}" y2="{SY+215:.0f}" stroke="#7a2e2e" stroke-width="2.5" stroke-dasharray="8,6"/>')
A(f'<text class="ts" x="{X(322)+8:.1f}" y="{AX+AH+18}" fill="#7a2e2e">السقوط: المجزرة (322)</text>')
A(f'<line x1="{X(322):.1f}" y1="{AY}" x2="{X(322+18):.1f}" y2="{AY}" stroke="#2e5a7a" stroke-width="3"/>')
A(f'<text class="ts" x="{X(331):.1f}" y="{AY-10}" fill="#2e5a7a" text-anchor="middle">القلادة: 18 سنة ← 338 = الحرب تمامًا ✓</text>')

lx, ly = L, H - 110
A(f'<rect x="{lx:.0f}" y="{ly:.0f}" width="1300" height="86" fill="#efe6d2" stroke="#6b5a41" stroke-width="2"/>')
A(f'<text class="lg" x="{lx+650:.0f}" y="{ly+26:.0f}" text-anchor="middle" font-weight="bold">قرار المؤلف: الجان يعيشون طويلاً — الأجيال بيولوجية متعاقبة — إيرا وُلدت بعد أجيال</text>')
A(f'<text class="lg" x="{lx+650:.0f}" y="{ly+54:.0f}" text-anchor="middle">التحقق: 5 نسلات × ~45 سنة = 224 سنة (96→320) — قرون من السلام ✓ — قلادة 18 سنة ✓ — تعايش الأجيال ✓</text>')
A(f'<text class="lg" x="{lx+650:.0f}" y="{ly+76:.0f}" text-anchor="middle">قاعدة الحساب: العمر = سنة الحدث − سنة الميلاد — كل التفاصيل في وثيقة 92</text>')

A('</svg>')

with open("92-الخط-الزمني-المعتمد.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(p))
print("OK: 92-الخط-الزمني-المعتمد.svg")
