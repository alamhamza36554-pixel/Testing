"""Team Saj Charity Foundation 500ml labels, built around the client's own logo.

Three directions in the Siratim formula, trim 7.86in x 2.8in with 0.125in bleed.
"""
import os
from team_saj_labels import W, H, BLEED, BG, qr_block, minerals_block, svg_wrap
from team_saj_logo import logo_svg, NAVY, PINK, WHITE

TEAL, TEAL_D, TEAL_L = "#5CC3C8", "#2E9AA3", "#E6F6F7"
OUT = os.path.join(os.path.dirname(__file__), "..", "team-saj-charity")


def heart(x, y, s, fill, op):
    return (f'<path transform="translate({x},{y}) scale({s})" d="M0,8 C-4,5 -10,1 -10,-4 '
            f'C-10,-8 -7,-10 -4.5,-10 C-2.5,-10 -0.8,-8.8 0,-7 C0.8,-8.8 2.5,-10 4.5,-10 '
            f'C7,-10 10,-8 10,-4 C10,1 4,5 0,8Z" fill="{fill}" opacity="{op}"/>')


def heart_pattern(x0, x1, color, op):
    g, row = "", 0
    for y in range(-6, H + 20, 26):
        for x in range(x0 + (13 if row % 2 else 0), x1, 26):
            g += heart(x, y, 0.55, color, op)
        row += 1
    return g


def right_tagline(cx, l1, l2, c1, c2, accent):
    return f"""
  <text x="{cx}" y="84" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="21" fill="{c1}">{l1}</text>
  <text x="{cx}" y="110" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="21" fill="{c2}">{l2}</text>
  {heart(cx, 128, 0.6, accent, 1)}
  <line x1="{cx-34}" y1="128" x2="{cx-12}" y2="128" stroke="{accent}" stroke-width="1.4"/>
  <line x1="{cx+12}" y1="128" x2="{cx+34}" y2="128" stroke="{accent}" stroke-width="1.4"/>"""


# ------------------------------------------------ Option 1: Teal Signature
def option1():
    """Matches the shirt: teal everywhere, jersey-style swooshes, logo full size."""
    defs = f"""
  <linearGradient id="t1" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#6CCDD1"/><stop offset="1" stop-color="{TEAL_D}"/>
  </linearGradient>"""
    sw = ""
    for dx, w, op in [(0, 6, 0.55), (14, 2.5, 0.4), (-16, 2, 0.3)]:
        sw += (f'<path d="M{205+dx},{-BLEED} C{250+dx},90 {200+dx},190 {250+dx},{H+BLEED}" fill="none" stroke="{WHITE}" stroke-width="{w}" opacity="{op}"/>')
        sw += (f'<path d="M{581-dx},{-BLEED} C{536-dx},90 {586-dx},190 {536-dx},{H+BLEED}" fill="none" stroke="{WHITE}" stroke-width="{w}" opacity="{op}"/>')
    body = f"""
  <rect {BG} fill="url(#t1)"/>
  {sw}
  {qr_block(106, 60, NAVY, WHITE, "SCAN &amp; DONATE", WHITE, WHITE, radius=10)}
  {logo_svg(393, 18, 1.1, uid="o1")}
  <rect x="300" y="245" width="186" height="20" rx="10" fill="{NAVY}"/>
  <text x="393" y="258.5" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="9.5" letter-spacing="1.6" fill="{WHITE}">PURE DRINKING WATER · 500 ML</text>
  {right_tagline(680, "Every Drop,", "A Good Deed", WHITE, NAVY, PINK)}
  {minerals_block(680, 170, NAVY, WHITE, WHITE)}
"""
    return body, defs


# ------------------------------------------------ Option 2: Clean White
def option2():
    """Premium white centre, teal side panels with a soft heart pattern, pink accents."""
    defs = ""
    body = f"""
  <rect {BG} fill="{WHITE}"/>
  <path d="M{-BLEED},{-BLEED} H222 Q200,{H/2} 222,{H+BLEED} H{-BLEED}Z" fill="{TEAL}"/>
  <path d="M{W+BLEED},{-BLEED} H564 Q586,{H/2} 564,{H+BLEED} H{W+BLEED}Z" fill="{TEAL}"/>
  <path d="M222,{-BLEED} Q200,{H/2} 222,{H+BLEED}" fill="none" stroke="{PINK}" stroke-width="3"/>
  <path d="M564,{-BLEED} Q586,{H/2} 564,{H+BLEED}" fill="none" stroke="{PINK}" stroke-width="3"/>
  <g>{heart_pattern(-10, 205, WHITE, 0.16)}</g>
  <g>{heart_pattern(585, W + 14, WHITE, 0.16)}</g>
  {qr_block(104, 60, NAVY, WHITE, "SCAN &amp; DONATE", WHITE, WHITE, radius=10)}
  {logo_svg(393, 22, 1.0, uid="o2", text_fill=NAVY)}
  <text x="393" y="244" text-anchor="middle" font-family="Montserrat" font-weight="600" font-size="8.5" letter-spacing="4.5" fill="{NAVY}">PURE DRINKING WATER</text>
  <line x1="334" y1="254" x2="452" y2="254" stroke="{PINK}" stroke-width="1"/>
  <text x="393" y="268" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="10" letter-spacing="1.5" fill="{TEAL_D}">500 ML</text>
  {right_tagline(682, "Every Drop,", "A Good Deed", WHITE, NAVY, PINK)}
  {minerals_block(682, 170, NAVY, WHITE, WHITE)}
"""
    return body, defs


# ------------------------------------------------ Option 3: Navy Premium
def option3():
    """Deep navy, logo on a teal medallion with a pink ring, heart pattern sides."""
    navy_l = "#26375C"
    defs = f"""
  <radialGradient id="med" cx="0.5" cy="0.4" r="0.6">
    <stop offset="0" stop-color="#7DD6DA"/><stop offset="1" stop-color="{TEAL_D}"/>
  </radialGradient>"""
    body = f"""
  <rect {BG} fill="{NAVY}"/>
  {heart_pattern(-10, W + 14, navy_l, 0.9)}
  <rect x="226" y="{-BLEED}" width="334" height="{H+2*BLEED}" fill="{NAVY}"/>
  <line x1="226" y1="{-BLEED}" x2="226" y2="{H+BLEED}" stroke="{TEAL}" stroke-width="1.5"/>
  <line x1="560" y1="{-BLEED}" x2="560" y2="{H+BLEED}" stroke="{TEAL}" stroke-width="1.5"/>
  <circle cx="393" cy="117" r="100" fill="url(#med)"/>
  <circle cx="393" cy="117" r="105" fill="none" stroke="{PINK}" stroke-width="2.5"/>
  {logo_svg(393, 27, 0.88, uid="o3")}
  <rect x="331" y="236" width="124" height="20" rx="10" fill="{PINK}"/>
  <text x="393" y="249.5" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="9.5" letter-spacing="1.4" fill="{NAVY}">PURE WATER · 500 ML</text>
  {qr_block(110, 60, NAVY, WHITE, "SCAN &amp; DONATE", TEAL, WHITE, radius=10)}
  {right_tagline(675, "Every Drop,", "A Good Deed", WHITE, TEAL, PINK)}
  {minerals_block(675, 170, TEAL, WHITE, WHITE)}
"""
    return body, defs


# ------------------------------------------------ Layout A: Double Logo
def double_logo():
    """Logo on both sides (seen from any angle), info card in the middle."""
    navy_l = "#26375C"
    card_x, card_w = 296, 194
    body = f"""
  <rect {BG} fill="{NAVY}"/>
  {heart_pattern(-10, W + 14, navy_l, 0.9)}
  <rect x="{-BLEED}" y="{-BLEED}" width="{W+2*BLEED}" height="{BLEED+8}" fill="{TEAL}"/>
  <rect x="{-BLEED}" y="272" width="{W+2*BLEED}" height="{BLEED+8}" fill="{TEAL}"/>
  {logo_svg(150, 18, 1.0, uid="dl")}
  {logo_svg(636, 18, 1.0, uid="dr")}
  <rect x="70" y="236" width="160" height="20" rx="10" fill="{PINK}"/>
  <text x="150" y="249.5" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="9.5" letter-spacing="1.2" fill="{NAVY}">PURE DRINKING WATER</text>
  <rect x="586" y="236" width="100" height="20" rx="10" fill="{TEAL}"/>
  <text x="636" y="249.5" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="10" letter-spacing="1.4" fill="{NAVY}">500 ML</text>
  <rect x="{card_x}" y="22" width="{card_w}" height="240" rx="18" fill="{WHITE}" stroke="{PINK}" stroke-width="2" stroke-dasharray="7 4"/>
  {qr_block(393, 42, NAVY, WHITE, "SCAN &amp; DONATE", TEAL_D, NAVY, radius=8)}
  {minerals_block(393, 214, TEAL_D, NAVY, NAVY)}
"""
    return body, ""


# ------------------------------------------------ Layout C: Horizontal Lockup
def lockup():
    """Mark beside a big wordmark, info in a full-width bottom strip."""
    body = f"""
  <rect {BG} fill="{WHITE}"/>
  <rect x="{-BLEED}" y="{-BLEED}" width="{W+2*BLEED}" height="{BLEED+12}" fill="{TEAL}"/>
  <rect x="{-BLEED}" y="12" width="{W+2*BLEED}" height="3" fill="{PINK}"/>
  <rect x="{-BLEED}" y="230" width="{W+2*BLEED}" height="{50+BLEED}" fill="{NAVY}"/>
  <rect x="{-BLEED}" y="227" width="{W+2*BLEED}" height="3" fill="{PINK}"/>
  {qr_block(96, 36, NAVY, WHITE, "SCAN &amp; DONATE", TEAL_D, NAVY, radius=8)}
  {logo_svg(300, -4, 1.25, uid="lk", tagline=False, wordmark=False)}
  <text x="396" y="116" font-family="Bree Serif" font-size="46" fill="{NAVY}">TEAM SAJ</text>
  <text x="398" y="140" font-family="Fredoka" font-weight="600" font-size="16.5" letter-spacing="1.6" fill="{TEAL_D}">CHARITY FOUNDATION</text>
  <line x1="398" y1="152" x2="600" y2="152" stroke="{PINK}" stroke-width="1.2"/>
  <text x="398" y="170" font-family="Fredoka" font-weight="600" font-size="11.5" letter-spacing="1" fill="{PINK}">GIVE A HAND, CHANGE A LIFE</text>
  <rect x="398" y="182" width="196" height="20" rx="10" fill="{TEAL}"/>
  <text x="496" y="195.5" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="9.5" letter-spacing="1.4" fill="{NAVY}">PURE DRINKING WATER · 500 ML</text>
  <text x="706" y="96" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="20" fill="{NAVY}">Every Drop,</text>
  <text x="706" y="121" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="20" fill="{TEAL_D}">A Good Deed</text>
  {heart(706, 140, 0.6, PINK, 1)}
  <text x="24" y="256" font-family="Oswald" font-weight="500" font-size="8.5" letter-spacing="1.4" fill="{TEAL}">MINERAL CONTENT</text>
  <text x="110" y="256" font-family="Montserrat" font-weight="500" font-size="7.4" fill="{WHITE}">Mg 7 · K 5 · Na 40 · Cl 35 · Ca 15 mg/L · pH 7.5 · aDS 7–8 · TDS 160–180 mg/L</text>
  <text x="762" y="256" text-anchor="end" font-family="Montserrat" font-weight="500" font-size="7.2" fill="{WHITE}">Processed &amp; Packed by <tspan font-weight="800" letter-spacing="0.8">SIRATIM</tspan>  |  0339-0101119</text>
"""
    return body, ""


# ------------------------------------------------ Layout D: Diagonal Split
def diagonal():
    """Teal and navy split on a diagonal, logo off-centre, info grouped on the right."""
    defs = f"""
  <linearGradient id="dg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#6CCDD1"/><stop offset="1" stop-color="{TEAL_D}"/>
  </linearGradient>"""
    body = f"""
  <rect {BG} fill="{NAVY}"/>
  <polygon points="{-BLEED},{-BLEED} 520,{-BLEED} 450,{H+BLEED} {-BLEED},{H+BLEED}" fill="url(#dg)"/>
  <polygon points="520,{-BLEED} 532,{-BLEED} 462,{H+BLEED} 450,{H+BLEED}" fill="{WHITE}"/>
  <polygon points="538,{-BLEED} 543,{-BLEED} 473,{H+BLEED} 468,{H+BLEED}" fill="{PINK}"/>
  {heart(110, 150, 13, WHITE, 0.10)}
  {logo_svg(300, 14, 1.1, uid="dg")}
  <rect x="203" y="248" width="194" height="20" rx="10" fill="{NAVY}"/>
  <text x="300" y="261.5" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="9.5" letter-spacing="1.2" fill="{WHITE}">PURE DRINKING WATER · 500 ML</text>
  <text x="652" y="56" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="21" fill="{WHITE}">Every Drop, <tspan fill="{TEAL}">A Good Deed</tspan></text>
  {heart(652, 74, 0.6, PINK, 1)}
  <line x1="600" y1="74" x2="640" y2="74" stroke="{PINK}" stroke-width="1.3"/>
  <line x1="664" y1="74" x2="704" y2="74" stroke="{PINK}" stroke-width="1.3"/>
  {qr_block(574, 104, NAVY, WHITE, "SCAN &amp; DONATE", TEAL, WHITE, radius=8)}
  {minerals_block(702, 152, TEAL, WHITE, WHITE, split=True)}
"""
    return body, defs


OPTIONS = [
    ("option-1-double-logo", "Option 1 — Double Logo", "Logo on both sides so it shows from any angle · info card in the middle", double_logo),
    ("option-2-classic-three-panel", "Option 2 — Classic Three Panel", "QR left, logo centre, tagline right · white centre with teal heart sides", option2),
    ("option-3-horizontal-lockup", "Option 3 — Horizontal Lockup", "Hearts-and-hands mark beside a big TEAM SAJ · details in a bottom strip", lockup),
    ("option-4-diagonal-split", "Option 4 — Diagonal Split", "Teal and navy diagonal · logo off-centre, all details grouped on the right", diagonal),
]

if __name__ == "__main__":
    import shutil
    for d in ("svg", "preview-svg", "print-pdf", "png"):
        shutil.rmtree(os.path.join(OUT, d), ignore_errors=True)
    os.makedirs(os.path.join(OUT, "svg"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "preview-svg"), exist_ok=True)
    for slug, _, _, fn in OPTIONS:
        body, defs = fn()
        open(os.path.join(OUT, "svg", f"{slug}.svg"), "w").write(svg_wrap(body, defs))
        open(os.path.join(OUT, "preview-svg", f"{slug}.svg"), "w").write(svg_wrap(body, defs, preview=True))
    print("done")
