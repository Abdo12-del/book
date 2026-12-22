#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the reference map SVG for the world of Narolin."""

W, H = 1440, 1120
MX, MY = 80, 80
S = 4.0
MAPW, MAPH = 320 * S, 240 * S

def X(x): return MX + x * S
def Y(y): return MY + MAPH - y * S

def pts(path):
    return " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in path)

p = []
A = p.append

A(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
A('<style>text{font-family:"Segoe UI","Tahoma","Arial",sans-serif;direction:rtl}'
  '.lbl{font-size:17px;fill:#241c12;paint-order:stroke;stroke:#f2e8d5;stroke-width:3.5px;stroke-linejoin:round}'
  '.lbl-s{font-size:14px;fill:#4a3b28;paint-order:stroke;stroke:#f2e8d5;stroke-width:3px;stroke-linejoin:round}'
  '.ttl{font-size:30px;fill:#241c12}.sub{font-size:16px;fill:#5a4a34}'
  '.lg{font-size:15px;fill:#241c12}</style>')
A(f'<rect width="{W}" height="{H}" fill="#e9dcc3"/>')
A(f'<rect x="{MX}" y="{MY}" width="{MAPW}" height="{MAPH}" fill="#b9d3e0" stroke="#5b4a36" stroke-width="3"/>')

# ---- land ----
land = [(58,232),(120,238),(200,236),(258,228),(300,212),(312,182),(300,150),(306,116),(296,86),
        (284,56),(256,32),(226,14),(186,8),(150,16),(126,30),(96,22),(62,36),(38,62),(30,96),
        (40,130),(32,166),(42,200)]
A(f'<polygon points="{pts(land)}" fill="#e6d7b8" stroke="#8a7150" stroke-width="2.5"/>')

# ash lands
ash = [(132,118),(120,132),(96,132),(72,120),(66,100),(80,82),(104,70),(128,72),(140,88),(140,104)]
A(f'<polygon points="{pts(ash)}" fill="#9c948a" stroke="#6e655c" stroke-width="2" opacity="0.9"/>')
A(f'<text class="lbl-s" x="{X(103):.0f}" y="{Y(100):.0f}">الأراضي الرمادية</text>')

# ---- islands: Satareath ----
for ix, iy, r in [(26,208,10),(36,218,8),(22,222,7),(32,228,6)]:
    A(f'<ellipse cx="{X(ix):.1f}" cy="{Y(iy):.1f}" rx="{r*2.2:.1f}" ry="{r*1.5:.1f}" fill="#e6d7b8" stroke="#8a7150" stroke-width="2"/>')

# ---- lake ----
A(f'<ellipse cx="{X(262):.1f}" cy="{Y(128):.1f}" rx="{18*S:.1f}" ry="{11*S:.1f}" fill="#7fb2c8" stroke="#4a7fa8" stroke-width="2.5"/>')

# ---- rivers ----
def river(path, w, color="#3d7fa6"):
    A(f'<polyline points="{pts(path)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')

elvara = [(245,205),(222,186),(200,165),(182,148),(165,132),(148,116),(130,100),(112,84),(100,68),(92,46),(85,25)]
irenya = [(290,220),(270,208),(250,195),(232,183),(210,170),(192,155),(172,138)]
elndor = [(200,228),(214,216),(228,202),(240,184),(248,168),(256,148),(262,128)]
runnew = [(178,212),(158,198),(140,182),(122,166),(104,152),(88,142),(72,132),(62,126),(55,120),(40,112),(25,105)]
oldbed = [(150,138),(134,126),(118,112),(100,104),(85,95),(70,80),(55,62),(46,45),(38,28)]

river(elvara, 6)
river(irenya, 5)
river(elndor, 3.5)
river(runnew, 5, "#2e7d8a")
A(f'<polyline points="{pts(oldbed)}" fill="none" stroke="#7d5b3c" stroke-width="4.5" stroke-dasharray="14,10" opacity="0.9"/>')

# ---- the western wall ----
wall = [(30,110),(44,117),(55,123),(70,133),(86,144)]
A(f'<polyline points="{pts(wall)}" fill="none" stroke="#2c2c2c" stroke-width="6"/>')
for (wx, wy) in wall[1:-1]:
    A(f'<rect x="{X(wx)-5:.1f}" y="{Y(wy)-12:.1f}" width="10" height="12" fill="#2c2c2c"/>')

# ---- roads ----
def road(path):
    A(f'<polyline points="{pts(path)}" fill="none" stroke="#8a5a3b" stroke-width="3" stroke-dasharray="10,8" stroke-linejoin="round"/>')

road([(210,170),(185,150),(158,124),(130,100)])
road([(130,100),(150,85),(130,72),(110,70)])
road([(130,100),(112,104),(85,95),(68,108),(55,120)])
road([(195,188),(218,172),(242,152),(262,128),(275,118)])
road([(210,170),(232,180),(255,185),(262,160),(275,150),(275,118)])
road([(130,100),(142,78),(150,55),(175,35)])
road([(210,170),(205,185),(195,188),(215,205)])
road([(25,105),(18,130),(15,165)])

# ---- mountains ----
def mnt(cx, cy, sc=1.0, tone="#b39072"):
    A(f'<path d="M {X(cx)-15*sc:.1f} {Y(cy):.1f} L {X(cx):.1f} {Y(cy)-30*sc:.1f} L {X(cx)+15*sc:.1f} {Y(cy):.1f} Z" fill="{tone}" stroke="#6b4f38" stroke-width="1.6"/>')
    A(f'<path d="M {X(cx):.1f} {Y(cy)-30*sc:.1f} L {X(cx)-5*sc:.1f} {Y(cy)-18*sc:.1f} L {X(cx)+4*sc:.1f} {Y(cy)-21*sc:.1f} Z" fill="#e8e2d2" stroke="none"/>')

for cx, cy in [(185,222),(196,227),(207,223),(182,230),(214,229),(176,224)]:
    mnt(cx, cy, 1.0)
for cx, cy in [(268,142),(278,152),(288,144),(272,160),(284,168),(292,156),(264,132)]:
    mnt(cx, cy, 1.0)
for cx, cy in [(222,20),(233,24),(244,18),(212,15)]:
    mnt(cx, cy, 0.9)

# ---- forests ----
def tree(cx, cy):
    A(f'<rect x="{X(cx)-2:.1f}" y="{Y(cy)-4:.1f}" width="4" height="10" fill="#6b4f38"/>')
    A(f'<circle cx="{X(cx):.1f}" cy="{Y(cy)-10:.1f}" r="9" fill="#6d8f60" stroke="#42613c" stroke-width="1.5"/>')

for cx, cy in [(228,208),(240,214),(250,206),(234,198),(246,198),(222,200)]:
    tree(cx, cy)
for cx, cy in [(262,152),(272,142),(282,132),(268,122)]:
    tree(cx, cy)
for cx, cy in [(208,216),(216,210)]:
    tree(cx, cy)

# ---- grid ----
for gx in range(0, 321, 20):
    A(f'<line x1="{X(gx):.1f}" y1="{Y(0):.1f}" x2="{X(gx):.1f}" y2="{Y(240):.1f}" stroke="#8a7150" stroke-width="0.6" opacity="0.35"/>')
for gy in range(0, 241, 20):
    A(f'<line x1="{X(0):.1f}" y1="{Y(gy):.1f}" x2="{X(320):.1f}" y2="{Y(gy):.1f}" stroke="#8a7150" stroke-width="0.6" opacity="0.35"/>')

# ---- places ----
def capital(x, y):
    A(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="11" fill="#c9a227" stroke="#241c12" stroke-width="2.5"/>')
    A(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4" fill="#241c12"/>')

def city(x, y):
    A(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="7.5" fill="#8a3b2f" stroke="#241c12" stroke-width="2"/>')

def fort(x, y):
    A(f'<rect x="{X(x)-8:.1f}" y="{Y(y)-8:.1f}" width="16" height="16" fill="#5b4a36" stroke="#241c12" stroke-width="2"/>')

def village(x, y):
    A(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="5" fill="#e6d7b8" stroke="#241c12" stroke-width="2"/>')

def mine(x, y):
    A(f'<rect x="{X(x)-7:.1f}" y="{Y(y)-7:.1f}" width="14" height="14" fill="#6e655c" stroke="#241c12" stroke-width="2"/>')
    A(f'<line x1="{X(x)-5:.1f}" y1="{Y(y)+5:.1f}" x2="{X(x)+5:.1f}" y2="{Y(y)-5:.1f}" stroke="#241c12" stroke-width="2"/>')
    A(f'<line x1="{X(x)-5:.1f}" y1="{Y(y)-5:.1f}" x2="{X(x)+5:.1f}" y2="{Y(y)+5:.1f}" stroke="#241c12" stroke-width="2"/>')

def label(x, y, name, dx=0, dy=-16, cls="lbl"):
    A(f'<text class="{cls}" x="{X(x)+dx:.0f}" y="{Y(y)+dy:.0f}" text-anchor="middle">{name}</text>')

capital(130, 100); label(130, 100, "القلعة الحمراء", 0, -18)
capital(210, 170); label(210, 170, "كايل", 0, -18)
capital(275, 118); label(275, 118, "ميرافيا", 30, 26)
capital(175, 35); label(175, 35, "فارميون", 0, -18)

fort(55, 120); label(55, 120, "الجدار الغربي", 4, -16, "lbl-s")
mine(150, 85); label(150, 85, "مناجم إردان", 12, -14, "lbl-s")
city(110, 70); label(110, 70, "الحقل الأسود", 0, 24, "lbl-s")
village(95, 62); label(95, 62, "عشائر الهلاك", -20, 30, "lbl-s")
city(85, 95); label(85, 95, "المدن الرمادية", -14, -14, "lbl-s")
village(105, 128); label(105, 128, "حوض القمر", 10, -14, "lbl-s")
village(195, 188); label(195, 188, "حدود إيلندور", -18, -12, "lbl-s")
village(215, 205); label(215, 205, "قرية لينيار", 30, -12, "lbl-s")
label(190, 225, "جبال كروما", 0, -26, "lbl-s")
label(240, 212, "أحراج إيلندور", 26, -30, "lbl-s")
label(275, 150, "جبال إيريث", 40, -16, "lbl-s")
label(262, 128, "بحيرة الضباب", -8, 4, "lbl-s")
city(255, 185); label(255, 185, "سيلڤاريث", 22, -12, "lbl-s")
village(245, 145); label(245, 145, "مرآة الزجاج", -12, -12, "lbl-s")
village(150, 55); label(150, 55, "السهول الجوفاء", -16, -12, "lbl-s")
label(230, 22, "قمم سيلڤاري", 0, -22, "lbl-s")
village(200, 14); label(200, 14, "وادي غرقا", 22, 6, "lbl-s")
label(120, 6, "البحر المتصدع", 0, 16, "lbl-s")
label(15, 165, "الزيفانيون", -2, -12, "lbl-s")
label(30, 212, "جزر ساتارياث", 8, -18, "lbl-s")
village(295, 118); label(295, 118, "عشائر الجبل الشرقي", -34, -14, "lbl-s")
village(18, 150); label(18, 150, "زيفيريان", 26, 8, "lbl-s")
village(60, 218); label(60, 218, "ڤلدرا", 0, -14, "lbl-s")
village(150, 232); label(150, 232, "تالسيان", 0, -14, "lbl-s")
village(100, 14); label(100, 14, "نيريث", -18, 14, "lbl-s")
village(300, 85); label(300, 85, "آرانتوس", -26, 18, "lbl-s")
village(250, 12); label(250, 12, "لورڤاث", 0, 18, "lbl-s")

# river labels
A(f'<text class="lbl-s" x="{X(178):.0f}" y="{Y(143):.0f}" transform="rotate(-38 {X(178):.0f} {Y(143):.0f})">نهر إلڤارا</text>')
A(f'<text class="lbl-s" x="{X(240):.0f}" y="{Y(192):.0f}" transform="rotate(-32 {X(240):.0f} {Y(192):.0f})">نهر إيرينيا العظيم</text>')
A(f'<text class="lbl-s" x="{X(122):.0f}" y="{Y(172):.0f}" transform="rotate(-42 {X(122):.0f} {Y(172):.0f})">النهر الهارب</text>')
A(f'<text class="lbl-s" x="{X(112):.0f}" y="{Y(112):.0f}" transform="rotate(-35 {X(112):.0f} {Y(112):.0f})">المجرى القديم (جاف)</text>')
A(f'<text class="lbl-s" x="{X(238):.0f}" y="{Y(196):.0f}" transform="rotate(-40 {X(238):.0f} {Y(196):.0f})" opacity="0">نهر إيلندور</text>')

# ---- scale bar ----
sbx, sby = X(20), Y(-14)
for i in range(4):
    fill = "#241c12" if i % 2 == 0 else "#f2e8d5"
    A(f'<rect x="{sbx + i*100:.1f}" y="{sby:.1f}" width="100" height="14" fill="{fill}" stroke="#241c12" stroke-width="1.5"/>')
A(f'<text class="lg" x="{sbx:.0f}" y="{sby+38:.0f}">0</text>')
A(f'<text class="lg" x="{sbx+400:.0f}" y="{sby+38:.0f}" text-anchor="middle">100 فرسخ ≈ 300 كم (مربع الشبكة = 20 فرسخًا)</text>')

# ---- compass ----
cx, cy = X(292), Y(222)
A(f'<g transform="translate({cx:.1f},{cy:.1f})">')
A('<path d="M 0,-46 L 9,0 L 0,46 L -9,0 Z" fill="#241c12"/>')
A('<path d="M -46,0 L 0,-9 L 46,0 L 0,9 Z" fill="#5b4a36"/>')
A('<circle r="7" fill="#c9a227" stroke="#241c12" stroke-width="1.5"/>')
A('<text class="lg" x="0" y="-56" text-anchor="middle">ش</text>')
A('</g>')

# ---- legend ----
lx, ly = X(196), Y(72)
A(f'<rect x="{lx:.0f}" y="{ly:.0f}" width="330" height="188" fill="#f2e8d5" stroke="#5b4a36" stroke-width="2" opacity="0.94"/>')
A(f'<text class="lg" x="{lx+165:.0f}" y="{ly+28:.0f}" text-anchor="middle" font-weight="bold">مفتاح الرموز</text>')
legend = [
    ("capital", "عاصمة"),
    ("city", "مدينة"),
    ("fort", "قلعة/جدار"),
    ("mine", "منجم"),
    ("village", "قرية/موقع"),
    ("river", "نهر"),
    ("bed", "مجرى جاف"),
    ("road", "طريق"),
]
yy = ly + 56
for kind, name in legend:
    if kind == "capital":
        A(f'<circle cx="{lx+300:.0f}" cy="{yy-5:.0f}" r="8" fill="#c9a227" stroke="#241c12" stroke-width="2"/>')
    elif kind == "city":
        A(f'<circle cx="{lx+300:.0f}" cy="{yy-5:.0f}" r="6" fill="#8a3b2f" stroke="#241c12" stroke-width="2"/>')
    elif kind == "fort":
        A(f'<rect x="{lx+292:.0f}" y="{yy-13:.0f}" width="14" height="14" fill="#5b4a36" stroke="#241c12" stroke-width="2"/>')
    elif kind == "mine":
        A(f'<rect x="{lx+293:.0f}" y="{yy-12:.0f}" width="12" height="12" fill="#6e655c" stroke="#241c12" stroke-width="2"/>')
    elif kind == "village":
        A(f'<circle cx="{lx+300:.0f}" cy="{yy-5:.0f}" r="4.5" fill="#e6d7b8" stroke="#241c12" stroke-width="2"/>')
    elif kind == "river":
        A(f'<line x1="{lx+284:.0f}" y1="{yy-5:.0f}" x2="{lx+316:.0f}" y2="{yy-5:.0f}" stroke="#3d7fa6" stroke-width="5"/>')
    elif kind == "bed":
        A(f'<line x1="{lx+284:.0f}" y1="{yy-5:.0f}" x2="{lx+316:.0f}" y2="{yy-5:.0f}" stroke="#7d5b3c" stroke-width="4" stroke-dasharray="8,6"/>')
    elif kind == "road":
        A(f'<line x1="{lx+284:.0f}" y1="{yy-5:.0f}" x2="{lx+316:.0f}" y2="{yy-5:.0f}" stroke="#8a5a3b" stroke-width="3" stroke-dasharray="7,5"/>')
    A(f'<text class="lg" x="{lx+265:.0f}" y="{yy:.0f}" text-anchor="end">{name}</text>')
    yy += 22

# ---- title ----
A(f'<text class="ttl" x="{W/2:.0f}" y="46" text-anchor="middle">خريطة نارولين — الممالك والطرق والأنهار</text>')
A(f'<text class="sub" x="{W/2:.0f}" y="70" text-anchor="middle">المقياس: 1 فرسخ = 3 كم — شبكة 20 فرسخًا — الأسماء ذات العلامات من المصادر، والمواضع تصميم موثق في الوثيقة المرافقة</text>')

A('</svg>')

with open("خريطة-نارولين.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(p))
print("OK: خريطة-نارولين.svg")
