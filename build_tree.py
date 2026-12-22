#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Half-blood family tree SVG: Falendor & the human woman -> Eira."""

W, H = 1760, 1080

p = []
A = p.append

A(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
A('<style>text{font-family:"Segoe UI","Tahoma","Arial",sans-serif;direction:rtl}'
  '.n{font-size:15px;fill:#241c12}.nb{font-size:11.5px;fill:#5a4a34}'
  '.ttl{font-size:26px;fill:#241c12}.sub{font-size:14px;fill:#5a4a34}'
  '.lg{font-size:13.5px;fill:#241c12}</style>')
A(f'<rect width="{W}" height="{H}" fill="#f6f0e2"/>')
A(f'<text class="ttl" x="{W/2:.0f}" y="40" text-anchor="middle">شجرة عائلة الهجناء — من الأمير فالندور والبشرية إلى إيرا</text>')
A(f'<text class="sub" x="{W/2:.0f}" y="64" text-anchor="middle">كل فرع ينتهي بـ † فقد في ليلة قتل الهجناء (المجزرة 322) أو حملة الصيد (322–323) — إيرا الوريثة الأخيرة</text>')

BW, BH = 168, 56

def node(x, y, name, birth, fate):
    # fate: 'm' massacre, 'p' purge, 's' survivor, 'n' natural death, 'u' unknown
    colors = {"m": ("#f2d5d5", "#7a2e2e"), "p": ("#e8c4c4", "#5c1f1f"),
              "s": ("#d5e8d0", "#2e5a2e"), "n": ("#e6ddc8", "#6b5a41"),
              "u": ("#dcdcdc", "#555555")}
    fill, stroke = colors[fate]
    A(f'<rect x="{x-BW/2:.0f}" y="{y-BH/2:.0f}" width="{BW}" height="{BH}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="2.2"/>')
    A(f'<text class="n" x="{x:.0f}" y="{y-4:.0f}" text-anchor="middle">{name}</text>')
    tag = {"m": "†322", "p": "†322–23", "s": "ناجٍ", "n": "†طبيعي", "u": "؟"}[fate]
    A(f'<text class="nb" x="{x:.0f}" y="{y+15:.0f}" text-anchor="middle">{birth} — {tag}</text>')

def edge(x1, y1, x2, y2):
    A(f'<path d="M {x1:.0f} {y1:.0f} L {x1:.0f} {(y1+y2)/2:.0f} L {x2:.0f} {(y1+y2)/2:.0f} L {x2:.0f} {y2:.0f}" fill="none" stroke="#6b5a41" stroke-width="2"/>')

def spouse(x1, x2, y):
    A(f'<line x1="{x1+BW/2:.0f}" y1="{y:.0f}" x2="{x2-BW/2:.0f}" y2="{y:.0f}" stroke="#3a2e1e" stroke-width="2"/>')
    A(f'<text class="n" x="{(x1+x2)/2:.0f}" y="{y-8:.0f}" text-anchor="middle">✕</text>')

R = {0: 120, 1: 250, 2: 380, 3: 510, 4: 640, 5: 770, 6: 900}

# G0
node(690, R[0], "الأمير فالندور", "~62", "m")
node(1010, R[0], "ريونا (البشرية)", "~75", "n")
spouse(690, 1010, R[0])

# G1
node(300, R[1], "هاريل", "98", "m")
node(690, R[1], "ثيّار", "96", "m")
node(880, R[1], "ميريسا (ضعيفة الدم)", "~110", "n")
spouse(690, 880, R[1])
node(1200, R[1], "سيلين", "100", "m")
for x in (300, 690, 1200):
    edge(690 if x != 690 else 690, R[0]+BH/2, x, R[1]-BH/2)

# G2
node(170, R[2], "آلَد", "132", "p")
node(430, R[2], "رَيْكان", "136", "m")
node(690, R[2], "ليث نورلين", "145", "s")
node(930, R[2], "هَيْرون", "148", "m")
node(1350, R[2], "سَيْفان", "138", "p")
edge(300, R[1]+BH/2, 170, R[2]-BH/2)
edge(300, R[1]+BH/2, 430, R[2]-BH/2)
edge(690, R[1]+BH/2, 690, R[2]-BH/2)
edge(690, R[1]+BH/2, 930, R[2]-BH/2)
edge(1200, R[1]+BH/2, 1350, R[2]-BH/2)
node(880, R[2], "تَيْرا (بشرية)", "~150", "n")
spouse(690, 880, R[2])

# G3
node(690, R[3], "تيمار", "190", "m")
edge(690, R[2]+BH/2, 690, R[3]-BH/2)
node(880, R[3], "هلدا (قزمة)", "~195", "m")
spouse(690, 880, R[3])

# G4
node(430, R[4], "إياس", "228", "m")
node(690, R[4], "هيمين", "235", "s")
node(950, R[4], "كَيْدان", "240", "m")
for x in (430, 690, 950):
    edge(690, R[3]+BH/2, x, R[4]-BH/2)
node(880, R[4], "بيرا", "~240", "m")
spouse(690, 880, R[4])

# G5
node(430, R[5], "ميران", "278", "m")
node(690, R[5], "ألين", "280", "s")
node(950, R[5], "فاران", "285", "m")
for x in (430, 690, 950):
    edge(690, R[4]+BH/2, x, R[5]-BH/2)
node(880, R[5], "لجين", "~288", "m")
spouse(690, 880, R[5])
node(1140, R[5], "ميثا", "292", "m")
spouse(950, 1140, R[5])

# G6
node(520, R[6], "سيلان", "305", "m")
node(760, R[6], "نور", "308", "m")
node(1050, R[6], "إيرا لينيار", "320", "s")
node(1290, R[6], "أخ إيرا", "318", "m")
edge(690, R[5]+BH/2, 520, R[6]-BH/2)
edge(690, R[5]+BH/2, 760, R[6]-BH/2)
edge(950, R[5]+BH/2, 1050, R[6]-BH/2)
edge(950, R[5]+BH/2, 1290, R[6]-BH/2)

# generation labels
for g, name in [(0, "الجذر: الجان × البشر"), (1, "G1 الدم المختلط (96–100)"),
                (2, "G2 (145)"), (3, "G3 (190)"), (4, "G4 جان-أقزام (235)"),
                (5, "G5 (280)"), (6, "G6 (320)")]:
    A(f'<text class="nb" x="{W-30}" y="{R[g]+5}" text-anchor="end">{name}</text>')

# legend
lx, ly = 40, H - 128
A(f'<rect x="{lx:.0f}" y="{ly:.0f}" width="1480" height="104" fill="#efe6d2" stroke="#6b5a41" stroke-width="2"/>')
A(f'<text class="lg" x="{lx+740:.0f}" y="{ly+26:.0f}" text-anchor="middle" font-weight="bold">المفتاح: †322 = قُتل في ليلة قتل الهجناء (ليالي السكاكين الثلاث) — †322–23 = حملة صيد المتبقين — ناجٍ = حي في الرواية</text>')
A(f'<text class="lg" x="{lx+740:.0f}" y="{ly+52:.0f}" text-anchor="middle">الشيوخ (ثيّار 226، فالندور 260) أحياء وقت المجزرة بفعل العمر الطويل — ولهذا سقطت الأجيال كلها ليلة واحدة</text>')
A(f'<text class="lg" x="{lx+740:.0f}" y="{ly+78:.0f}" text-anchor="middle">فرع فارميون: 2–3 ناجين غير مسمّين [88: أرسلوا خطباءهم لطبقات النبلاء في فارميون] — وكل الأسماء المضافة [تصميم] والتفصيل في وثيقة 93</text>')

A('</svg>')

with open("93-شجرة-عائلة-الهجناء.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(p))
print("OK: 93-شجرة-عائلة-الهجناء.svg")
