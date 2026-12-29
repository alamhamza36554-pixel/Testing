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


OPTIONS = [
    ("option-1-teal-signature", "Option 1 — Teal Signature", "Matches your shirt and logo colours · bold and recognisable", option1),
    ("option-2-clean-white", "Option 2 — Clean White", "White centre, teal sides with soft hearts · clean and premium", option2),
    ("option-3-navy-premium", "Option 3 — Navy Premium", "Deep navy, logo on a teal medallion · stands out at events", option3),
]

if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "svg"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "preview-svg"), exist_ok=True)
    for slug, _, _, fn in OPTIONS:
        body, defs = fn()
        open(os.path.join(OUT, "svg", f"{slug}.svg"), "w").write(svg_wrap(body, defs))
        open(os.path.join(OUT, "preview-svg", f"{slug}.svg"), "w").write(svg_wrap(body, defs, preview=True))
    print("done")
