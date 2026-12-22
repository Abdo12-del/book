#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the reference timeline SVG for the world of Narolin."""

W, H = 1760, 1120
L, R = 110, 1700      # axis margins
Y0, Y1 = -210.0, 148.0

def X(year):
    return L + (year - Y0) / (Y1 - Y0) * (R - L)

p = []
A = p.append

A(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
A('<style>text{font-family:"Segoe UI","Tahoma","Arial",sans-serif;direction:rtl}'
  '.t{font-size:15px;fill:#241c12;paint-order:stroke;stroke:#f6f0e2;stroke-width:3.5px;stroke-linejoin:round}'
  '.ts{font-size:12.5px;fill:#4a3b28;paint-order:stroke;stroke:#f6f0e2;stroke-width:3px;stroke-linejoin:round}'
  '.ttl{font-size:28px;fill:#241c12}.sub{font-size:15px;fill:#5a4a34}.yr{font-size:13px;fill:#3a2e1e}'
  '.lg{font-size:14px;fill:#241c12}</style>')
A(f'<rect width="{W}" height="{H}" fill="#f6f0e2"/>')
A(f'<text class="ttl" x="{W/2:.0f}" y="44" text-anchor="middle">الخط الزمني لنارولين — ع.م / ب.س (العام الملكي وبعد السقوط)</text>')
A(f'<text class="sub" x="{W/2:.0f}" y="70" text-anchor="middle">السالب قبل الصفر — ع.م 0 = بداية العصر الذهبي [تصميم] — ب.س N = ع.م N للسنوات ≥ 131 — التفصيل في وثيقة 91</text>')

# ---------- era bands ----------
AX = 150  # band top y
AH = 46
eras = [
    (-200, -100, "#c9b896", "العصر الأول"),
    (-100, -50, "#dcd3c0", "فجوة وثائق"),
    (-50, 0, "#b9a67e", "التأسيس الخفي"),
    (0, 95, "#d8c98a", "العصر الذهبي"),
    (95, 122, "#cfa277", "عهد التسميم"),
    (122, 134, "#b57f7f", "العهد الدموي"),
    (134, 138, "#8fa8b8", "عصر التحوّل"),
    (138, 142, "#7d8fa0", "الحرب الكبرى"),
]
for a, b, col, name in eras:
    A(f'<rect x="{X(a):.1f}" y="{AX}" width="{X(b)-X(a):.1f}" height="{AH}" fill="{col}" stroke="#6b5a41" stroke-width="1.5"/>')
    A(f'<text class="ts" x="{(X(a)+X(b))/2:.1f}" y="{AX+AH/2+5:.0f}" text-anchor="middle">{name}</text>')

# axis line
AY = 235
A(f'<line x1="{L}" y1="{AY}" x2="{R}" y2="{AY}" stroke="#3a2e1e" stroke-width="3"/>')
for yr in range(-200, 141, 20):
    A(f'<line x1="{X(yr):.1f}" y1="{AY}" x2="{X(yr):.1f}" y2="{AY+8}" stroke="#3a2e1e" stroke-width="2"/>')
    A(f'<text class="yr" x="{X(yr):.1f}" y="{AY+26}" text-anchor="middle">{yr}</text>')
A(f'<text class="yr" x="{X(148):.1f}" y="{AY+26}" text-anchor="middle">ب.س</text>')

# ---------- events ----------
# (year, label, lane)  lanes: 0 = above axis small, 1..4 alternate
events = [
    (-50, "تأسيس أكاديمية الضباب", 1),
    (75, "ظهور الخشبيين", 2),
    (85, "تفرّع الأوكتاري", 3),
    (88, "المرآة المكسورة", 1),
    (95, "تسميم الوريث", 2),
    (97, "أول الهجناء", 3),
    (100, "ليث + الليانا", 4),
    (107, "ولادة ألين", 1),
    (110, "تسمية «لينيار»", 2),
    (115, "حلف الأقمار الخفية", 3),
    (120, "ولادة إيرا", 4),
    (122, "المجزرة ومقتل آرون", 1),
    (123, "الحداد 12 سنة", 2),
    (131, "كايل يعثر على إيرا (10)", 3),
    (132, "وفاة كايل / الأكاديمية", 4),
    (133, "تدريبات ممرات الحديد", 1),
    (134, "نهاية الحداد / نوريا", 2),
    (135, "قمة القمر البنفسجي", 3),
    (137, "الرشد الملكي (17)", 4),
    (138, "الحرب الكبرى / †هيمين", 1),
    (139, "تتويج إيرا / بوابة القمر", 2),
    (116, "كارثة المنجم [~]", 3),
]
for yr, lab, lane in events:
    x = X(yr)
    ytop = AY + 40 + (lane - 1) * 34
    A(f'<line x1="{x:.1f}" y1="{AY}" x2="{x:.1f}" y2="{ytop:.0f}" stroke="#8a5a3b" stroke-width="1.6"/>')
    A(f'<circle cx="{x:.1f}" cy="{AY:.0f}" r="4.5" fill="#8a3b2f" stroke="#241c12" stroke-width="1.5"/>')
    anchor = "middle"
    A(f'<text class="ts" x="{x:.1f}" y="{ytop+14:.0f}" text-anchor="{anchor}">{lab}</text>')

# ---------- character lifespans ----------
CY = 470
A(f'<text class="t" x="{R}" y="{CY-18}" text-anchor="end">أعمار الشخصيات (أشرطة الحياة — الوفاة بعلامة ×)</text>')

def lifespan(y, birth, death, label, note=""):
    x1 = X(birth) if birth is not None else L
    x2 = X(death) if death is not None else X(142)
    A(f'<rect x="{x1:.1f}" y="{y:.0f}" width="{max(x2-x1,4):.1f}" height="16" fill="#8fa8b8" stroke="#3a2e1e" stroke-width="1.5" rx="3"/>')
    if death is not None:
        A(f'<text class="ts" x="{x2:.1f}" y="{y+13:.0f}" text-anchor="middle">×</text>')
    lab = label + (f" ({note})" if note else "")
    A(f'<text class="ts" x="{x1-8:.1f}" y="{y+13:.0f}" text-anchor="end">{lab}</text>')

lifespan(CY + 10, 120, None, "إيرا لينيار", "120")
lifespan(CY + 44, 100, None, "ليث نورلين", "100")
lifespan(CY + 78, 107, None, "ألين", "107")
lifespan(CY + 112, 112, 138, "هيمين †138", "~112")
lifespan(CY + 146, 102, None, "كارڤن", "~102")
lifespan(CY + 180, 55, 132, "كايل †132", "~55")
lifespan(CY + 214, 70, 134, "ميرينا †134", "~70")
lifespan(CY + 248, 62, None, "فالندور", "~62")
lifespan(CY + 282, -80, None, "أوريس فلاكورن", "~−80")

# ---------- half-blood strains ----------
SY = 850
A(f'<text class="t" x="{R}" y="{SY-16}" text-anchor="end">أطياف الهجناء الستة («الأجيال» = أطياف دم لا نسب ولادي)</text>')
strains = [
    (96, 100, "الأول: جان×بشر", "#c9a227"),
    (100, 108, "الثاني: البصيرة", "#b98a4a"),
    (108, 112, "الثالث: [فجوة]", "#c7c7c7"),
    (112, 120, "الرابع: جان×أقزام", "#a8763f"),
    (107, 115, "الخامس: خماسي", "#8a5a3b"),
    (120, 130, "السادس: نسل لينيار", "#8a3b2f"),
]
for i, (a, b, name, col) in enumerate(strains):
    y = SY + i * 34
    A(f'<rect x="{X(a):.1f}" y="{y:.0f}" width="{X(b)-X(a):.1f}" height="20" fill="{col}" stroke="#241c12" stroke-width="1.5" rx="3" opacity="0.9"/>')
    A(f'<text class="ts" x="{X(b)+10:.1f}" y="{y+15:.0f}" text-anchor="start">{name} ({a}–{b})</text>')

# key marks
A(f'<line x1="{X(122):.1f}" y1="{AX}" x2="{X(122):.1f}" y2="{SY+200:.0f}" stroke="#7a2e2e" stroke-width="2.5" stroke-dasharray="8,6"/>')
A(f'<text class="ts" x="{X(122)+8:.1f}" y="{AX+AH+18}" fill="#7a2e2e">السقوط: مجزرة ليالي السكاكين الثلاث (122)</text>')
A(f'<line x1="{X(131):.1f}" y1="{AY}" x2="{X(131):.1f}" y2="{SY+200:.0f}" stroke="#2e5a7a" stroke-width="2" stroke-dasharray="6,5"/>')
A(f'<text class="ts" x="{X(131)+8:.1f}" y="{AX+AH+38}" fill="#2e5a7a">بداية الرواية الرئيسية (ع.م 131 = ب.س 131)</text>')

# legend
lx, ly = L, H - 120
A(f'<rect x="{lx:.0f}" y="{ly:.0f}" width="1180" height="92" fill="#efe6d2" stroke="#6b5a41" stroke-width="2"/>')
A(f'<text class="lg" x="{lx+590:.0f}" y="{ly+26:.0f}" text-anchor="middle" font-weight="bold">مفتاح: الدوائر = أحداث موثقة [88] — «~» تقدير [تصميم] — الخط الأحمر = السقوط 122 — الأزرق = بداية الرواية 131 — «؟» في الوثيقة = غير محسوم</text>')
A(f'<text class="lg" x="{lx+590:.0f}" y="{ly+56:.0f}" text-anchor="middle">مسائل معلقة: ميلاد إيرا (120/123) — أسماء إلثارون/إيلثاريون/آرون — قلادة الـ18 سنة (122+18=140) — كلها في قسم 7 من وثيقة 91</text>')
A(f'<text class="lg" x="{lx+590:.0f}" y="{ly+80:.0f}" text-anchor="middle">قاعدة العمر: العمر في السنة Y = Y − سنة الميلاد</text>')

A('</svg>')

with open("91-الخط-الزمني-لنارولين.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(p))
print("OK: 91-الخط-الزمني-لنارولين.svg")
