# 課程樹（社群宣傳圖，1080×1350，zh／en 兩版）
# 樹形：短粗樹幹分出三根枝，頂著深綠圓頂樹冠與白花；顆粒質感由 SVG 濾鏡模擬手繪
# 結構：左枝＝逆境線（綠）、中枝＝實驗室線（橘）、右枝＝恆定線（紫），在專題研究匯成樹幹，根在 Cho 實驗室
# 只用綠、橘、紫、灰（含深淺）；定案配色 PALETTE=swap：淺紫上半部、白色土壤
import os, re, math, json

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
GREEN, ORANGE, PURPLE, GRAY = "#2E9E5B", "#E57B32", "#7C5CC4", "#8A9096"
INK = "#1F2326"  # 內文用近黑
FONTSET = os.environ.get("FONTSET", "round")   # noto / round / book
PALETTE = os.environ.get("PALETTE", "swap")    # swap：淺紫上半部＋白土（定案）；dark：深紫上半部＋深灰土（網站深色模式）；tint：白底＋淺紫土；flat：純四色不分深淺
SUFFIX = os.environ.get("SUFFIX", "")
FONTS = {
    "noto":  dict(zh="Noto Sans TC", en="Nunito Sans", files=["noto-sans-tc/500.css", "noto-sans-tc/700.css", "noto-sans-tc/900.css",
                  "nunito-sans/600.css", "nunito-sans/700.css", "nunito-sans/800.css", "nunito-sans/900.css"]),
    "round": dict(zh="Chiron GoRound TC", en="Nunito", files=["chiron-goround-tc/500.css", "chiron-goround-tc/700.css", "chiron-goround-tc/900.css",
                  "nunito/600.css", "nunito/700.css", "nunito/800.css", "nunito/900.css"]),
    "book":  dict(zh="LXGW WenKai TC", en="Fraunces", files=["lxgw-wenkai-tc/400.css", "lxgw-wenkai-tc/700.css",
                  "fraunces/600.css", "fraunces/700.css", "fraunces/900.css"]),
}[FONTSET]
P = {
    "tint": dict(BG="#FFFFFF", LEAF="#1F6E40", BARK="#4A4F55", BARKLINE="#666C73", SOIL="#E2D9F2", BUD="#DADCDE",
                 PILL="#6B6F73", MUTED="#5E656B", UNI="#3D4247", LOW="#1F2326", LOWMUTED="#5E656B", SEP="#C9C0DE"),
    "flat": dict(BG="#FFFFFF", LEAF=GREEN, BARK=GRAY, BARKLINE=None, SOIL=PURPLE, BUD="#FFFFFF",
                 PILL=GRAY, MUTED=GRAY, UNI=INK, LOW="#FFFFFF", LOWMUTED="#FFFFFF", SEP="#FFFFFF"),
}
P["tint"]["ORANGE_TXT"] = "#A84A14"
P["flat"]["ORANGE_TXT"] = ORANGE
P["swap"] = dict(P["tint"], BG="#E2D9F2", SOIL="#FFFFFF", SEP="#D9DADC")
# 深色版：版面同 swap；葉、樹皮、文字提亮，綠與紫改用淺色調，讓小字在深底上對比 ≥ 4.5:1
P["dark"] = dict(BG="#231C35", SOIL="#16181B", LEAF="#2A8550", BARK="#767C83", BARKLINE="#8E949A", BUD="#3A3F45",
                 PILL="#5E656B", MUTED="#A9AEB4", UNI="#C3C7CC", LOW="#EEF0F2", LOWMUTED="#A9AEB4", SEP="#3A3F45",
                 ORANGE_TXT=ORANGE, INK="#F2EFF8", C={GREEN: "#4CC07E", PURPLE: "#A891E8"})
P = P[PALETTE]
P.setdefault("INK", INK)
C = {GREEN: GREEN, ORANGE: ORANGE, PURPLE: PURPLE, **P.get("C", {})}  # 線條、節點、標籤小字用色
BG, MUTED, BARK = P["BG"], P["MUTED"], P["BARK"]

# 樹冠：多個圓的聯集（cx, cy, r）
CROWN = [(540, 440, 100), (430, 470, 90), (650, 470, 90), (540, 590, 190), (395, 580, 105), (685, 580, 105),
         (360, 665, 66), (720, 665, 66), (450, 715, 66), (630, 715, 66)]

J = (540, 868)    # 三枝匯流（專題研究）
PB, LK_S = (372, 560), (352, 470)
CT, LK_L = (546, 640), (532, 735)
PL, PH, OB, LK_H = (655, 745), (700, 660), (722, 560), (728, 470)
PP = (548, 968)
BASE = (540, 1048)

# 主要枝幹：(路徑點, 起點寬, 末端寬)
LIMBS = [
    ([BASE, PP, (532, 915), J], 84, 62),                                           # 樹幹（微扭）
    ([J, (478, 808), (425, 745), (392, 660), PB, LK_S], 42, 10),                     # 左枝：逆境線
    ([J, (602, 808), PL, PH, OB, LK_H], 42, 10),                                     # 右枝：恆定線
    ([J, (536, 800), LK_L, CT, (538, 540), (542, 420)], 36, 9),                      # 中枝：實驗室線
]
# 樹冠裡的分叉細枝（裝飾，讓枝條像原圖一樣多叉彎曲）
TWIGS = [
    ([(392, 660), (338, 622), (300, 600)], 14, 4), ([(372, 560), (418, 488), (428, 410)], 13, 4),
    ([(538, 540), (482, 470), (468, 395)], 13, 4), ([(546, 640), (610, 585), (636, 505)], 14, 4),
    ([(722, 560), (742, 535), (750, 515)], 11, 4), ([(700, 660), (748, 642), (772, 625)], 12, 4),
    ([(636, 505), (600, 440), (612, 380)], 9, 3), ([(428, 410), (462, 382)], 7, 3),
    ([(425, 745), (380, 720), (352, 690)], 12, 4), ([(655, 745), (700, 722), (735, 700)], 11, 4),
    ([(542, 420), (520, 370)], 8, 3), ([(542, 420), (580, 372)], 8, 3),
]
ROOTS = [([(540, 1030), (500, 1058), (452, 1070)], 28, 5), ([(540, 1030), (584, 1058), (632, 1070)], 28, 5),
         ([(526, 1040), (480, 1066), (420, 1076)], 15, 3), ([(556, 1040), (606, 1066), (664, 1075)], 15, 3)]

# 節點：(座標, 顏色, key)；x_ 開頭為未開課芽苞
STOPS = [(LK_S, GREEN, "x_s"), (PB, GREEN, "pb"), (LK_H, PURPLE, "x_h"), (OB, PURPLE, "ob"),
         (PH, PURPLE, "ph"), (PL, PURPLE, "pl"), (CT, ORANGE, "ct"), (LK_L, ORANGE, "x_l"),
         (J, ORANGE, "ur"), (PP, GREEN, "pp")]

# 標籤版位：key → (錨點 x, 上緣 y, 對齊, 是否畫引線)
LX, RX = 262, 818
PLACE = {
    "pb": (LX, 526, "right", True), "ct": (LX, 604, "right", True),
    "ob": (RX, 526, "left", True), "ph": (RX, 628, "left", True), "pl": (RX, 716, "left", True),
    "ur": (586, 892, "left", False), "pp": (PP[0] - 46, 938, "right", False),
}

TEXT = {
  "zh": dict(
    lang="zh-Hant", pill="BFN", title="課程樹", sub="Course Tree｜全英語授課", new="新課",
    labels=dict(
      pb=("植物生物學", "大二下", True), ob=("胞器生物學", "大二下", True),
      ph=("蛋白質恆定概論", "大三上", False), pl=("植物脂質", "大三下", True),
      ct=("生物技術\n核心實驗", "大三上・必修\nRyan：DNA＋全部實習", False),
      ur=("專題研究", "大三・大四｜在 Cho 實驗室", False),
      pp=("植物生理與逆境反應", "研究所", False),
    ),
    dest="Cho 實驗室", dest_sub="碩士班・博士班", locked="未來開課",
    tag="從逆境到恆定，根都在實驗室", tag_en="From stress to homeostasis, all rooted in the lab",
    cols=[("逆境線", "植物如何面對環境逆境", GREEN), ("實驗室線", "從實驗技術到研究", ORANGE), ("恆定線", "內質網・膜脂・蛋白質", PURPLE)],
  ),
  "en": dict(
    lang="en", pill="BFN", title="Course Tree", sub="All taught in English", new="NEW",
    labels=dict(
      pb=("Plant Biology", "Year 2 · Spring", True), ob=("Organelle\nBiology", "Year 2 · Spring", True),
      ph=("Protein\nHomeostasis", "Year 3 · Fall", False), pl=("Plant Lipids", "Year 3 · Spring", True),
      ct=("Biotechnology\nCore Techniques", "Year 3 · Fall · Required\nRyan: DNA + all labs", False),
      ur=("Undergraduate research", "Years 3–4 · in the Cho lab", False),
      pp=("Plant Physiology & Stress", "Graduate", False),
    ),
    dest="The Cho lab", dest_sub="MS and PhD", locked="Coming later",
    tag="From stress to homeostasis", tag_en="All rooted in the lab",
    cols=[("Stress", "How plants face a harsh world", GREEN), ("Lab", "From bench skills to research", ORANGE), ("Homeostasis", "ER, lipids, and proteins", PURPLE)],
  ),
}
EN_PLACE = {"ob": (RX, 500, "left", True), "ph": (RX, 610, "left", True), "pl": (RX, 724, "left", True)}

def cr_points(points, steps=20):
    # Catmull-Rom 曲線取樣成折線點
    pts = [points[0]] + points + [points[-1]]
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        for k in range(steps):
            t = k / steps
            a, b, c, d = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t ** 2, t ** 3
            out.append((a * p1[0] + b * c1[0] + c * c2[0] + d * p2[0], a * p1[1] + b * c1[1] + c * c2[1] + d * p2[1]))
    out.append(points[-1])
    return out

def taper(points, w0, w1, color=BARK):
    # 由粗漸細的枝條多邊形，兩端補圓頭
    P = cr_points(points)
    L = [0.0]
    for i in range(1, len(P)):
        L.append(L[-1] + math.dist(P[i], P[i - 1]))
    total = L[-1] or 1
    left, right, nprev = [], [], (0, 1)
    for i, p in enumerate(P):
        a, b = P[max(i - 1, 0)], P[min(i + 1, len(P) - 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]
        n = math.hypot(tx, ty)
        nx, ny = (-ty / n, tx / n) if n > 1e-6 else nprev
        nprev = (nx, ny)
        w = (w0 + (w1 - w0) * L[i] / total) / 2
        left.append((p[0] + nx * w, p[1] + ny * w)); right.append((p[0] - nx * w, p[1] - ny * w))
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in left + right[::-1]) + " Z"
    return (f'<path d="{d}" fill="{color}"/>'
            f'<circle cx="{P[0][0]:.1f}" cy="{P[0][1]:.1f}" r="{w0/2:.1f}" fill="{color}"/>'
            f'<circle cx="{P[-1][0]:.1f}" cy="{P[-1][1]:.1f}" r="{w1/2:.1f}" fill="{color}"/>')

def icon(name, size, color):
    svg = open(os.path.join(HERE, "node_modules/lucide-static/icons", f"{name}.svg"), encoding="utf-8").read()
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    svg = re.sub(r'<svg[^>]*>', f'<svg x="{-size/2}" y="{-size/2}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">', svg, count=1)
    return svg

def bird(x, y, flip=False, s=1.0):
    f = " scale(-1,1)" if flip else ""
    return (f'<g transform="translate({x},{y}){f} scale({s})">'
            f'<path d="M-20 2 L-30 -6 L-27 6 Z" fill="#5A5F64"/>'
            f'<ellipse cx="-4" cy="2" rx="18" ry="12" fill="#6B6F73"/>'
            f'<ellipse cx="-6" cy="6" rx="11" ry="6" fill="#9AA0A6"/>'
            f'<circle cx="12" cy="-8" r="9" fill="#6B6F73"/>'
            f'<path d="M20 -10 L29 -7 L20 -4 Z" fill="{ORANGE}"/>'
            f'<circle cx="14" cy="-10" r="2.2" fill="#fff"/>'
            f'<path d="M-6 13 L-8 20 M2 13 L2 20" stroke="#4A4F55" stroke-width="2.2" stroke-linecap="round"/></g>')

def flying(x, y, s=1.0):
    return (f'<path transform="translate({x},{y}) scale({s})" d="M-20 -6 Q-10 -8 0 5 Q10 -8 20 -6" fill="none" '
            f'stroke="#5A5F64" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>')

def grain_filter(fid, freq, scale, seed, light=0.38, dark=0.22):
    # 先用低頻雜訊讓輪廓抖動，再疊上白、黑細點（只落在圖形內）
    return (f'<filter id="{fid}" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}" color-interpolation-filters="sRGB">'
            f'<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="2" seed="{seed}" result="wob"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="wob" scale="{scale}" xChannelSelector="R" yChannelSelector="G" result="shape"/>'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="1" seed="{seed + 7}" result="g"/>'
            f'<feColorMatrix in="g" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  7 0 0 0 -4.4" result="hi"/>'
            f'<feComposite in="hi" in2="shape" operator="in" result="hi2"/>'
            f'<feComponentTransfer in="hi2" result="hi3"><feFuncA type="linear" slope="{light}"/></feComponentTransfer>'
            f'<feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -7 0 0 0 2.6" result="lo"/>'
            f'<feComposite in="lo" in2="shape" operator="in" result="lo2"/>'
            f'<feComponentTransfer in="lo2" result="lo3"><feFuncA type="linear" slope="{dark}"/></feComponentTransfer>'
            f'<feMerge><feMergeNode in="shape"/><feMergeNode in="hi3"/><feMergeNode in="lo3"/></feMerge></filter>')

PAPER = (f'<filter id="paper" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
         f'<feTurbulence type="fractalNoise" baseFrequency="0.7" numOctaves="2" seed="11" result="n"/>'
         f'<feColorMatrix in="n" type="matrix" values="0 0 0 0 0.3  0 0 0 0 0.3  0 0 0 0 0.3  0 0 0 -3.2 1.75"/>'
         f'<feComponentTransfer><feFuncA type="linear" slope="0.06"/></feComponentTransfer></filter>')

def bark_line(points, w0, w1, side=0.26, t0=0.06, t1=0.8, width=3.2, color="#666C73"):
    # 枝幹上的亮面筆觸：沿枝條一側畫一條細線
    P = cr_points(points)
    L = [0.0]
    for i in range(1, len(P)):
        L.append(L[-1] + math.dist(P[i], P[i - 1]))
    total = L[-1] or 1
    out, nprev = [], (0, 1)
    for i, p in enumerate(P):
        a, b = P[max(i - 1, 0)], P[min(i + 1, len(P) - 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]
        n = math.hypot(tx, ty)
        nx, ny = (-ty / n, tx / n) if n > 1e-6 else nprev
        nprev = (nx, ny)
        f = L[i] / total
        if t0 <= f <= t1:
            w = (w0 + (w1 - w0) * f) / 2
            out.append((p[0] + nx * w * side * 2, p[1] + ny * w * side * 2))
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in out)
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>'

def tree_svg():
    o = [f'<svg class="art" width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    o.append('<defs>' + PAPER + grain_filter("bark", 0.022, 7, 3, light=0.30, dark=0.30)
             + grain_filter("leaf", 0.06, 3.5, 5) + grain_filter("soft", 0.05, 3, 9, light=0.30, dark=0.18) + '</defs>')
    o.append(f'<rect width="{W}" height="{H}" fill="#000" filter="url(#paper)"/>')  # 紙紋
    o.append(f'<g filter="url(#soft)"><path d="M0 1070 C180 1060 360 1080 540 1066 S900 1058 1080 1071 L1080 1350 L0 1350 Z" fill="{P['SOIL']}"/></g>')  # 土壤
    o.append('<g id="branches" filter="url(#bark)">')
    for pts, w0, w1 in ROOTS + LIMBS + TWIGS:
        o.append(taper(pts, w0, w1))
    if P["BARKLINE"]:  # 樹幹扭紋與亮面筆觸（純四色版不畫）
        o.append(f'<path d="M522 1030 C548 990 552 960 528 918 S530 878 548 860" fill="none" stroke="{P["BARKLINE"]}" stroke-width="5" stroke-linecap="round"/>')
        o.append(f'<path d="M560 1024 C572 990 566 950 548 930" fill="none" stroke="{P["BARKLINE"]}" stroke-width="4" stroke-linecap="round"/>')
        for pts, w0, w1 in LIMBS[1:]:
            o.append(bark_line(pts, w0, w1, color=P["BARKLINE"]))
    o.append('</g><g id="leaves" filter="url(#leaf)"></g><g id="leaders"></g>')
    o.append('<g id="pins">')
    for (x, y), col, k in STOPS:
        if k.startswith("x_"):
            o.append(f'<circle cx="{x}" cy="{y}" r="21" fill="{P['BUD']}" stroke="{GRAY}" stroke-width="5"/>')
            o.append(f'<g transform="translate({x},{y})">{icon("lock", 21, GRAY)}</g>')
        else:
            o.append(f'<circle cx="{x}" cy="{y}" r="21" fill="#fff" stroke="{C[col]}" stroke-width="8"/>')
            o.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{C[col]}"/>')
    ex, ey = BASE[0], BASE[1] - 6
    o.append(f'<circle cx="{ex}" cy="{ey}" r="30" fill="{ORANGE}" stroke="#fff" stroke-width="6"/>')
    o.append(f'<g transform="translate({ex},{ey})">{icon("flag", 30, "#fff")}</g>')
    o.append('</g></svg>')
    return "\n".join(o)

LEAF_JS = r"""
// 依固定種子撒葉：樹冠圓聯集內均勻取樣，邊緣參差；靠近主枝的位置少放葉，讓枝條從葉縫露出
(async () => {
  await document.fonts.ready;
  let seed = 7110;
  const rnd = () => (seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296;
  const ns = 'http://www.w3.org/2000/svg';
  const boxes = [...document.querySelectorAll('.lb .nm, .lb .tg, .dest, .title, .sub, .pill, .uni')].map(e => e.getBoundingClientRect());
  const inBox = (x, y, r, pad = 6) => boxes.some(b => x > b.left - pad - r && x < b.right + pad + r && y > b.top - pad - r && y < b.bottom + pad + r);
  const nearPin = (x, y, r) => PINS.some(([px, py]) => Math.hypot(x - px, y - py) < 33 + r);
  const inCrown = (x, y, rag) => CROWN.some(([cx, cy, cr]) => Math.hypot(x - cx, y - cy) < cr + rag);
  // 到主枝中心線的距離（扣掉該處半寬）
  const limbGap = (x, y) => { let m = 1e9; for (const [px, py, hw] of LIMBPTS) m = Math.min(m, Math.hypot(x - px, y - py) - hw); return m; };
  const greens = Array(8).fill('LEAFCOL');  // 樹葉單色
  const leafD = 'M0 -10 C5.5 -4 5.5 4 0 10 C-5.5 4 -5.5 -4 0 -10 Z';
  const leafDs = [leafD,
    'M0 -11 C6.5 -6 7 3 0 11 C-7 3 -6.5 -6 0 -11 Z',        // 卵形
    'M0 -12 C3.8 -6 4 5 0 12 C-4 5 -3.8 -6 0 -12 Z',        // 披針形
    'M0 -11 C7 -5 5 6 -1.5 11 C-5.5 4 -6 -5 0 -11 Z',       // 歪斜
    'M0 -10 C6 -7 6.5 2 1 10 C-4 6 -6.5 -3 0 -10 Z'];
  // 葉簇中心：樹冠內的抖動網格
  const clumps = [];
  for (let i = 0; i < 4000 && clumps.length < 70; i++) {
    const cx = 280 + rnd() * 520, cy = 340 + rnd() * 440, r = 34 + rnd() * 22;
    if (!inCrown(cx, cy, -12)) continue;
    if (clumps.some(([x, y, rr]) => Math.hypot(cx - x, cy - y) < (r + rr) * 0.62)) continue;
    clumps.push([cx, cy, r]);
  }
  const leaves = [];
  for (let i = 0; i < 12000 && leaves.length < 3900; i++) {
    const x = 270 + rnd() * 540, y = 330 + rnd() * 470;
    if (!inCrown(x, y, rnd() * 20) || y < 334) continue;
    const s = 0.8 + rnd() * 0.55;
    if (nearPin(x, y, 8 * s) || inBox(x, y, 8 * s)) continue;
    if (limbGap(x, y) < 10 && y > 470 && rnd() < 0.8) continue;   // 主枝附近留縫
    let ci = 0, dm = 1e9;
    clumps.forEach(([cx, cy, r], k) => { const d = Math.hypot(x - cx, y - cy) / r; if (d < dm) { dm = d; ci = k; } });
    const [ccx, ccy, cr] = clumps[ci];
    const lit = ((y - ccy) + 0.35 * (x - ccx)) / cr;   // 光從左上來：簇的左上亮、右下暗
    const tone = Math.max(0, Math.min(7, Math.round(3.8 + lit * 2.4 + (rnd() - 0.5) * 2.0)));
    const tr = `translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${(rnd() * 360).toFixed(0)}) scale(${s.toFixed(2)})`;
    const shape = leafDs[Math.floor(rnd() * leafDs.length)];
    const vein = (s > 1.05 && rnd() < 0.35) ? `<path d="M0 -7 L0 8" stroke="${greens[Math.max(tone - 2, 0)]}" stroke-width="1.3" stroke-linecap="round"/>` : '';
    leaves.push([clumps[ci][1], -tone, `<g transform="${tr}"><path d="${shape}" fill="${greens[tone]}"/>${vein}</g>`]);
  }
  // 上方的簇先畫，下方的簇疊在前面；同一簇內暗葉先畫、亮葉在上
  leaves.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const n = leaves.length;
  let html = leaves.map(l => l[2]).join('');
  // 小花：橘色系，散在樹冠上
  let f = 0;
  for (let i = 0; i < 400 && f < 46; i++) {
    const x = 285 + rnd() * 510, y = 340 + rnd() * 420;
    if (!inCrown(x, y, -14) || nearPin(x, y, 8) || inBox(x, y, 8)) continue;
    const col = '#FFFFFF';
    let petals = '';
    for (let k = 0; k < 5; k++) { const a = k * 2 * Math.PI / 5; petals += `<circle cx="${(Math.cos(a) * 4.2).toFixed(1)}" cy="${(Math.sin(a) * 4.2).toFixed(1)}" r="3.6" fill="${col}"/>`; }
    html += `<g transform="translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${(rnd() * 72).toFixed(0)})">${petals}<circle r="2.2" fill="#FFFFFF"/></g>`;
    f++;
  }
  // 飄落的葉子
  for (const [x, y, a, c] of FALLING) html += `<path d="${leafD}" fill="${c}" transform="translate(${x},${y}) rotate(${a}) scale(1.15)"/>`;
  document.getElementById('leaves').innerHTML = html;
  // 引線：從標籤邊緣連到節點，底下墊一條米白寬線，壓在葉子上也看得清楚
  let lh = '';
  for (const [key, x1, y1, x2, y2, col] of LEADERS) {
    lh += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${BGC}" stroke-width="8" stroke-linecap="round"/>`;
    lh += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${col}" stroke-width="3" stroke-linecap="round"/>`;
    lh += `<circle cx="${x1}" cy="${y1}" r="5" fill="${col}" stroke="${BGC}" stroke-width="2.5"/>`;
  }
  document.getElementById('leaders').innerHTML = lh;
  window.__leaves = n; window.__flowers = f; window.__done = true;
})();
"""

def html(key):
    t = TEXT[key]
    zh = key == "zh"
    place = dict(PLACE, **(EN_PLACE if not zh else {}))
    ZHF, ENF = FONTS["zh"], FONTS["en"]
    sans = f"'{ZHF}', sans-serif" if zh else f"'{ENF}', '{ZHF}', sans-serif"
    fonts = FONTS["files"]
    css = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:{BG}}}
body{{position:relative;font-family:{sans};color:{P['INK']}}}
.art{{position:absolute;left:0;top:0}}
.pill{{position:absolute;left:72px;top:58px;height:56px;padding:0 30px;border-radius:28px;background:{P['PILL']};color:#fff;
  font-family:'{ENF}',sans-serif;font-weight:900;font-size:27px;letter-spacing:5px;display:flex;align-items:center}}
.uni{{position:absolute;right:72px;top:74px;font-family:'{ENF}',sans-serif;font-weight:800;font-size:25px;color:{P['UNI']}}}
.title{{position:absolute;left:68px;top:128px;font-weight:900;font-size:{'112px' if zh else '100px'};line-height:1.05;letter-spacing:{'10px' if zh else '-1px'}}}
.sub{{position:absolute;left:74px;top:{'250px' if zh else '244px'};font-weight:800;font-size:{'40px' if zh else '38px'};color:{MUTED}}}
.lb{{position:absolute;white-space:nowrap}}
.lb .nm{{font-weight:900;font-size:{'29px' if zh else '26px'};line-height:1.15}}
.lb .tg{{font-weight:{'700' if zh else '800'};font-size:{'19px' if zh else '18px'};line-height:1.3;margin-top:4px}}
.lb .new{{display:inline-block;margin-left:8px;padding:1px 8px;border-radius:12px;background:{ORANGE};color:#fff;font-weight:900;
  font-size:{'14px' if zh else '12px'};vertical-align:2px;letter-spacing:1px}}
.right{{text-align:right}}
.dest{{position:absolute;left:596px;top:1004px;display:flex;align-items:baseline;gap:16px}}
.dest .nm{{font-weight:900;font-size:{'44px' if zh else '42px'};color:{ORANGE}}}
.dest .tg{{font-weight:800;font-size:{'22px' if zh else '21px'};color:{MUTED}}}
.locked{{position:absolute;left:72px;top:1022px;font-weight:700;font-size:18px;color:{MUTED};display:flex;align-items:center;gap:8px}}
.locked i{{display:inline-block;width:18px;height:18px;border-radius:50%;background:{P['BUD']};box-shadow:0 0 0 3px {GRAY}}}
.tag{{position:absolute;left:72px;top:1096px;line-height:1.25;color:{P['LOW']};font-weight:900;font-size:{'38px' if zh else '36px'}}}
.tag2{{position:absolute;left:74px;top:1146px;font-weight:{'500' if zh else '600'};font-size:24px;color:{P['LOWMUTED']};font-family:'{ENF}','{ZHF}',sans-serif}}
.cols{{position:absolute;left:72px;right:72px;top:1190px;border-top:3px solid {P['LOW']};color:{P['LOW']};display:grid;grid-template-columns:1fr 1fr 1fr}}
.col{{padding:14px 0 0 0}}
.col+.col{{border-left:1.5px solid {P['SEP']};padding-left:22px}}
.col .h{{font-weight:900;font-size:{'26px' if zh else '25px'};display:flex;align-items:center;gap:10px}}
.col .h b{{display:inline-block;width:26px;height:10px;border-radius:5px;box-shadow:0 0 0 2px {'#fff' if PALETTE == 'flat' else 'transparent'}}}
.col .d{{font-weight:{'500' if zh else '600'};font-size:{'20px' if zh else '19px'};color:{P['LOWMUTED']};margin-top:4px}}
.foot{{position:absolute;left:72px;right:72px;top:1286px;color:{P['LOW']};display:flex;justify-content:space-between;align-items:baseline}}
.foot .a{{font-family:'{ENF}',sans-serif;font-weight:900;font-size:24px}}
.foot .b{{font-family:'{ENF}',sans-serif;font-weight:800;font-size:21px;color:{P['LOWMUTED']};letter-spacing:0.3px}}
"""
    o = [f'<!DOCTYPE html><html lang="{t["lang"]}"><head><meta charset="UTF-8">']
    for f in fonts:
        o.append(f'<link rel="stylesheet" href="node_modules/@fontsource/{f}">')
    o.append(f'<style>{css}</style></head><body>')
    o.append(tree_svg())
    o.append(f'<div class="pill">{t["pill"]}</div><div class="uni">National Taiwan University</div>')
    o.append(f'<div class="title">{t["title"]}</div><div class="sub">{t["sub"]}</div>')
    nodes = {k: (p, c) for p, c, k in STOPS}
    for k, (ax, top, align, _) in place.items():
        nm, tg, new = t["labels"][k]
        col = nodes[k][1]
        nm, tg = nm.replace("\n", "<br>"), tg.replace("\n", "<br>")
        new_html = f'<span class="new">{t["new"]}</span>' if new else ''
        tcol = P["ORANGE_TXT"] if col == ORANGE else C[col]
        inner = f'<div class="nm">{nm}</div><div class="tg" style="color:{tcol}">{tg}{new_html}</div>'
        pos = f"right:{W - ax}px" if align == "right" else f"left:{ax}px"
        o.append(f'<div class="lb {align}" data-k="{k}" style="{pos};top:{top}px">{inner}</div>')
    o.append(f'<div class="dest"><div class="nm">{t["dest"]}</div><div class="tg">{t["dest_sub"]}</div></div>')
    o.append(f'<div class="locked"><i></i>{t["locked"]}</div>')
    o.append(f'<div class="tag">{t["tag"]}</div><div class="tag2">{t["tag_en"]}</div>')
    cols = "".join(f'<div class="col"><div class="h"><b style="background:{C[c]}"></b>{h}</div><div class="d">{d}</div></div>' for h, d, c in t["cols"])
    o.append(f'<div class="cols">{cols}</div>')
    o.append('<div class="foot"><span class="a">Yueh Cho Lab · yuehcho@ntu.edu.tw</span><span class="b">yuehryancho.github.io/teaching</span></div>')
    # 引線端點：標籤課名那一行的垂直中點，水平落在標籤外側 10px
    leaders = []
    for k, (ax, top, align, lead) in place.items():
        if not lead:
            continue
        (nx, ny), col = nodes[k]
        x1 = ax + 12 if align == "right" else ax - 12
        y1 = top + (19 if zh else 17)
        leaders.append([k, x1, y1, nx, ny, C[col]])
    # 主枝取樣點與半寬，讓葉子在枝條附近留縫
    limbpts = []
    for pts, w0, w1 in LIMBS[1:]:
        PTS = cr_points(pts, 10)
        for i, (x, y) in enumerate(PTS):
            limbpts.append([round(x, 1), round(y, 1), round((w0 + (w1 - w0) * i / (len(PTS) - 1)) / 2, 1)])
    pins = [list(p) for p, *_ in STOPS] + [list(BASE)]
    falling = [[835, 430, 30, P["LEAF"]], [868, 470, -40, P["LEAF"]], [232, 445, 70, P["LEAF"]], [826, 812, 15, P["LEAF"]]]
    js = (LEAF_JS.replace("PINS", json.dumps(pins)).replace("CROWN", json.dumps(CROWN))
          .replace("LIMBPTS", json.dumps(limbpts)).replace("LEADERS", json.dumps(leaders))
          .replace("FALLING", json.dumps(falling)).replace("${BGC}", BG).replace("LEAFCOL", P["LEAF"]))
    o.append(f'<script>window.CROWN_DEF={json.dumps(CROWN)};{js}</script></body></html>')
    return "\n".join(o)

for key in ("zh", "en"):
    with open(os.path.join(HERE, f"course_tree_{key}{SUFFIX}.html"), "w", encoding="utf-8") as f:
        f.write(html(key))
    print("wrote", key)
