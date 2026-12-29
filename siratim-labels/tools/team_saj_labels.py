"""Team Saj 500ml label concepts for Siratim.

Generates 4 vector label concepts (SVG) at 7.86" x 2.8" trim with 0.125" bleed.
Units: 100 user units = 1 inch. Trim area is (0,0)-(786,280).
Layout follows the Siratim formula: left = QR + socials, center = logo hero,
right = tagline + mineral content + "Processed & Packed by Siratim".
"""
import os
import qrcode

W, H = 786, 280
BLEED = 12.5
OUT = os.path.join(os.path.dirname(__file__), "..", "team-saj")

MINERAL_1 = "Mg 7 · K 5 · Na 40 · Cl 35 · Ca 15 mg/L"
MINERAL_2 = "pH 7.5 · aDS 7–8 · TDS 160–180 mg/L"
CONTACT = "0300 0000000 · teamsaj.pk"
HANDLE = "@teamsaj"


def qr_path(data="https://teamsaj.pk", size=74):
    q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_H)
    q.add_data(data)
    q.make(fit=True)
    m = q.get_matrix()
    n = len(m)
    c = size / n
    d = []
    for y, row in enumerate(m):
        for x, v in enumerate(row):
            if v:
                d.append(f"M{x*c:.2f},{y*c:.2f}h{c:.2f}v{c:.2f}h{-c:.2f}z")
    return "".join(d)


QR_D = qr_path()


def qr_block(cx, top, fg, card, label, label_color, text_color, radius=8):
    s = 74
    x = cx - s / 2
    return f"""
  <g id="qr-panel">
    <text x="{cx}" y="{top}" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="10" letter-spacing="3" fill="{label_color}">{label}</text>
    <rect x="{x-8}" y="{top+9}" width="{s+16}" height="{s+16}" rx="{radius}" fill="{card}"/>
    <path transform="translate({x},{top+17})" d="{QR_D}" fill="{fg}"/>
    <rect x="{cx-15}" y="{top+17+s/2-6}" width="30" height="12" rx="2" fill="{card}"/>
    <text x="{cx}" y="{top+17+s/2+3.5}" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="8" fill="{fg}">DEMO</text>
    {socials(cx, top + s + 40, text_color)}
    <text x="{cx}" y="{top+s+62}" text-anchor="middle" font-family="Montserrat" font-weight="500" font-size="7.5" fill="{text_color}">{CONTACT}</text>
  </g>"""


def socials(cx, cy, color):
    """Three small outline icons: web, Instagram, Facebook, then the handle."""
    r = 7
    xs = [cx - 44, cx - 26, cx - 8]
    g = f'<g fill="none" stroke="{color}" stroke-width="0.9">'
    # globe
    x = xs[0]
    g += f'<circle cx="{x}" cy="{cy}" r="{r}"/><ellipse cx="{x}" cy="{cy}" rx="3" ry="{r}"/><line x1="{x-r}" y1="{cy}" x2="{x+r}" y2="{cy}"/>'
    # instagram
    x = xs[1]
    g += f'<circle cx="{x}" cy="{cy}" r="{r}"/><rect x="{x-3.6}" y="{cy-3.6}" width="7.2" height="7.2" rx="2"/><circle cx="{x}" cy="{cy}" r="1.7"/>'
    # facebook
    x = xs[2]
    g += f'<circle cx="{x}" cy="{cy}" r="{r}"/></g>'
    g += f'<text x="{x}" y="{cy+3.4}" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="9" fill="{color}">f</text>'
    g += f'<text x="{cx+2}" y="{cy+3}" font-family="Montserrat" font-weight="600" font-size="8.5" fill="{color}">{HANDLE}</text>'
    return g


def minerals_block(cx, top, head_color, text_color, packed_color, split=False):
    if split:  # packed-by on two shorter lines, for narrow panels
        return f"""
  <g id="mineral-panel">
    <text x="{cx}" y="{top}" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="8.5" letter-spacing="1.6" fill="{head_color}">MINERAL CONTENT</text>
    <text x="{cx}" y="{top+12}" text-anchor="middle" font-family="Montserrat" font-weight="500" font-size="7.2" fill="{text_color}">{MINERAL_1}</text>
    <text x="{cx}" y="{top+22}" text-anchor="middle" font-family="Montserrat" font-weight="500" font-size="7.2" fill="{text_color}">{MINERAL_2}</text>
    <text x="{cx}" y="{top+38}" text-anchor="middle" font-family="Montserrat" font-weight="500" font-size="6.8" fill="{packed_color}">Processed &amp; Packed by <tspan font-weight="800" letter-spacing="0.8">SIRATIM</tspan></text>
    <text x="{cx}" y="{top+48}" text-anchor="middle" font-family="Montserrat" font-weight="500" font-size="6.8" fill="{packed_color}">0339-0101119</text>
  </g>"""
    return f"""
  <g id="mineral-panel">
    <text x="{cx}" y="{top}" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="8.5" letter-spacing="1.6" fill="{head_color}">MINERAL CONTENT</text>
    <text x="{cx}" y="{top+12}" text-anchor="middle" font-family="Montserrat" font-weight="500" font-size="7.2" fill="{text_color}">{MINERAL_1}</text>
    <text x="{cx}" y="{top+22}" text-anchor="middle" font-family="Montserrat" font-weight="500" font-size="7.2" fill="{text_color}">{MINERAL_2}</text>
    <text x="{cx}" y="{top+38}" text-anchor="middle" font-family="Montserrat" font-weight="500" font-size="6.8" fill="{packed_color}">Processed &amp; Packed by <tspan font-weight="800" letter-spacing="0.8">SIRATIM</tspan>  |  0339-0101119</text>
  </g>"""


def svg_wrap(body, defs="", preview=False):
    if preview:
        vb, w, h = f"0 0 {W} {H}", "7.86in", "2.8in"
    else:
        vb = f"{-BLEED} {-BLEED} {W+2*BLEED} {H+2*BLEED}"
        w, h = f"{(W+2*BLEED)/100}in", f"{(H+2*BLEED)/100}in"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}">
<!-- Team Saj 500ml · trim 7.86in x 2.8in · bleed 0.125in · Siratim -->
<defs>{defs}</defs>
{body}
</svg>"""


BG = f'x="{-BLEED}" y="{-BLEED}" width="{W+2*BLEED}" height="{H+2*BLEED}"'


# ---------------------------------------------------------------- Option 1
def option1():
    """Minimal Luxury: ivory, navy and gold, monogram, lots of space."""
    ivory, navy, gold = "#F6F1E6", "#15233F", "#B08D4A"
    defs = f"""
  <pattern id="pin" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <line x1="0" y1="0" x2="0" y2="7" stroke="{gold}" stroke-width="0.5" opacity="0.28"/>
  </pattern>"""
    body = f"""
  <rect {BG} fill="{ivory}"/>
  <rect x="{-BLEED}" y="{-BLEED}" width="{218+BLEED}" height="{H+2*BLEED}" fill="url(#pin)"/>
  <rect x="568" y="{-BLEED}" width="{218+BLEED}" height="{H+2*BLEED}" fill="url(#pin)"/>
  <!-- fine double rules -->
  <g stroke="{gold}" fill="none">
    <line x1="{-BLEED}" y1="18" x2="{W+BLEED}" y2="18" stroke-width="1.2"/>
    <line x1="{-BLEED}" y1="22" x2="{W+BLEED}" y2="22" stroke-width="0.5"/>
    <line x1="{-BLEED}" y1="258" x2="{W+BLEED}" y2="258" stroke-width="0.5"/>
    <line x1="{-BLEED}" y1="262" x2="{W+BLEED}" y2="262" stroke-width="1.2"/>
    <line x1="218" y1="22" x2="218" y2="258" stroke-width="0.6"/>
    <line x1="568" y1="22" x2="568" y2="258" stroke-width="0.6"/>
  </g>
  <rect x="226" y="22" width="334" height="236" fill="{ivory}"/>
  {qr_block(109, 62, navy, "#FFFFFF", "SCAN &amp; ORDER", gold, navy, radius=4)}
  <!-- logo: monogram -->
  <g id="logo">
    <circle cx="393" cy="88" r="36" fill="none" stroke="{gold}" stroke-width="1.3"/>
    <circle cx="393" cy="88" r="31.5" fill="none" stroke="{gold}" stroke-width="0.5"/>
    <text x="393" y="104" text-anchor="middle" font-family="Cormorant Garamond" font-weight="600" font-size="50" fill="{navy}">S</text>
    <path d="M393,46 c3,4 5,7 5,9.5 a5,5 0 0 1 -10,0 c0,-2.5 2,-5.5 5,-9.5z" fill="{gold}"/>
    <text x="393" y="170" text-anchor="middle" font-family="Cinzel" font-weight="600" font-size="38" letter-spacing="10" fill="{navy}">TEAM SAJ</text>
    <line x1="246" y1="193" x2="270" y2="193" stroke="{gold}" stroke-width="0.8"/>
    <line x1="516" y1="193" x2="540" y2="193" stroke="{gold}" stroke-width="0.8"/>
    <text x="393" y="196" text-anchor="middle" font-family="Montserrat" font-weight="500" font-size="8.5" letter-spacing="4" fill="{navy}">PURE DRINKING WATER</text>
    <text x="393" y="228" text-anchor="middle" font-family="Cormorant Garamond" font-weight="600" font-size="14" letter-spacing="2" fill="{gold}">500 ml</text>
  </g>
  <text x="677" y="90" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-weight="500" font-size="27" fill="{navy}">Purity,</text>
  <text x="677" y="118" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-weight="500" font-size="27" fill="{navy}">Refined.</text>
  <line x1="655" y1="134" x2="699" y2="134" stroke="{gold}" stroke-width="1.4"/>
  {minerals_block(677, 176, gold, navy, navy)}
"""
    return body, defs


# ---------------------------------------------------------------- Option 2
def option2():
    """Bold Modern: deep cobalt, aqua accent, giant cropped wordmark."""
    deep, cobalt, aqua, white = "#071E46", "#0B3D91", "#22C3D6", "#FFFFFF"
    defs = f"""
  <linearGradient id="bg2" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{cobalt}"/><stop offset="1" stop-color="{deep}"/>
  </linearGradient>
  <linearGradient id="drop2" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#7BE6F0"/><stop offset="1" stop-color="{aqua}"/>
  </linearGradient>"""
    body = f"""
  <rect {BG} fill="url(#bg2)"/>
  <!-- giant background wordmark -->
  <text x="393" y="262" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="300" letter-spacing="-6" fill="none" stroke="{white}" stroke-width="1.2" opacity="0.09">SAJ</text>
  <!-- angled aqua slashes -->
  <polygon points="214,{-BLEED} 224,{-BLEED} 204,{H+BLEED} 194,{H+BLEED}" fill="{aqua}"/>
  <polygon points="230,{-BLEED} 233,{-BLEED} 213,{H+BLEED} 210,{H+BLEED}" fill="{aqua}" opacity="0.6"/>
  <polygon points="562,{-BLEED} 572,{-BLEED} 592,{H+BLEED} 582,{H+BLEED}" fill="{aqua}"/>
  <polygon points="553,{-BLEED} 556,{-BLEED} 576,{H+BLEED} 573,{H+BLEED}" fill="{aqua}" opacity="0.6"/>
  {qr_block(102, 62, deep, white, "SCAN &amp; ORDER", aqua, white, radius=10)}
  <g id="logo">
    <path d="M393,44 C406,62 418,76 418,92 A25,25 0 1 1 368,92 C368,76 380,62 393,44Z" fill="url(#drop2)"/>
    <text x="393" y="104" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="30" fill="{deep}">S</text>
    <text x="393" y="146" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="11" letter-spacing="9" fill="{aqua}">TEAM</text>
    <text x="393" y="196" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="58" letter-spacing="4" fill="{white}">SAJ</text>
    <text x="393" y="216" text-anchor="middle" font-family="Montserrat" font-weight="500" font-size="8.5" letter-spacing="4" fill="{white}" opacity="0.85">PURE DRINKING WATER</text>
    <rect x="364" y="226" width="58" height="18" rx="9" fill="{aqua}"/>
    <text x="393" y="238.5" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="9.5" letter-spacing="1" fill="{deep}">500 ML</text>
  </g>
  <text x="684" y="84" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="22" letter-spacing="1" fill="{white}">STAY FRESH.</text>
  <text x="684" y="110" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="22" letter-spacing="1" fill="{aqua}">STAY PURE.</text>
  <rect x="664" y="124" width="40" height="3" rx="1.5" fill="{aqua}"/>
  {minerals_block(684, 170, aqua, white, white)}
"""
    return body, defs


# ---------------------------------------------------------------- Option 3
def option3():
    """Royal Crest: deep teal and gold, Islamic star pattern, cream cartouche."""
    teal, teal_d, gold, cream, ink = "#0D4C4E", "#083436", "#C6A14B", "#F7EFD9", "#0B3A3C"
    defs = f"""
  <pattern id="star" width="34" height="34" patternUnits="userSpaceOnUse">
    <g fill="none" stroke="{gold}" stroke-width="0.6" opacity="0.32">
      <rect x="7" y="7" width="20" height="20"/>
      <rect x="7" y="7" width="20" height="20" transform="rotate(45 17 17)"/>
      <circle cx="17" cy="17" r="3"/>
      <circle cx="0" cy="0" r="3"/><circle cx="34" cy="0" r="3"/><circle cx="0" cy="34" r="3"/><circle cx="34" cy="34" r="3"/>
    </g>
  </pattern>
  <radialGradient id="cart" cx="0.5" cy="0.45" r="0.6">
    <stop offset="0" stop-color="#FFF9EA"/><stop offset="1" stop-color="{cream}"/>
  </radialGradient>"""
    # cartouche with concave corners
    def cart(x0, y0, x1, y1, k):
        return (f"M{x0+k},{y0} H{x1-k} Q{x1-k},{y0+k} {x1},{y0+k} V{y1-k} "
                f"Q{x1-k},{y1-k} {x1-k},{y1} H{x0+k} Q{x0+k},{y1-k} {x0},{y1-k} "
                f"V{y0+k} Q{x0+k},{y0+k} {x0+k},{y0}Z")
    body = f"""
  <rect {BG} fill="{teal}"/>
  <rect {BG} fill="url(#star)"/>
  <!-- top and bottom bands -->
  <rect x="{-BLEED}" y="{-BLEED}" width="{W+2*BLEED}" height="{BLEED+16}" fill="{teal_d}"/>
  <rect x="{-BLEED}" y="264" width="{W+2*BLEED}" height="{BLEED+16}" fill="{teal_d}"/>
  <line x1="{-BLEED}" y1="16" x2="{W+BLEED}" y2="16" stroke="{gold}" stroke-width="1.4"/>
  <line x1="{-BLEED}" y1="264" x2="{W+BLEED}" y2="264" stroke="{gold}" stroke-width="1.4"/>
  <!-- cartouche -->
  <path d="{cart(232, 30, 554, 250, 26)}" fill="url(#cart)" stroke="{gold}" stroke-width="2"/>
  <path d="{cart(240, 38, 546, 242, 22)}" fill="none" stroke="{gold}" stroke-width="0.6"/>
  {qr_block(110, 60, ink, cream, "SCAN &amp; ORDER", gold, cream, radius=6)}
  <g id="logo">
    <!-- crest -->
    <path d="M393,46 L421,55 V82 C421,100 409,111 393,118 C377,111 365,100 365,82 V55 Z" fill="{teal}" stroke="{gold}" stroke-width="1.6"/>
    <path d="M393,51 L416,58.5 V82 C416,97 406,106 393,112 C380,106 370,97 370,82 V58.5 Z" fill="none" stroke="{gold}" stroke-width="0.5"/>
    <text x="393" y="91" text-anchor="middle" font-family="Cinzel" font-weight="700" font-size="22" fill="{gold}">TS</text>
    <path d="M378,100 l7,-7 l5,4 l3,-3 l5,4 l3,-3 l8,7" fill="none" stroke="{gold}" stroke-width="0.9"/>
    <g fill="{gold}">
      <path d="M352,90 c-6,-4 -8,-11 -6,-18 c5,4 7,11 6,18z"/><path d="M350,104 c-7,-2 -11,-8 -11,-15 c6,2 10,8 11,15z"/>
      <path d="M434,90 c6,-4 8,-11 6,-18 c-5,4 -7,11 -6,18z"/><path d="M436,104 c7,-2 11,-8 11,-15 c-6,2 -10,8 -11,15z"/>
    </g>
    <text x="393" y="166" text-anchor="middle" font-family="Cinzel" font-weight="700" font-size="36" letter-spacing="7" fill="{ink}">TEAM SAJ</text>
    <text x="393" y="188" text-anchor="middle" font-family="Montserrat" font-weight="600" font-size="8.5" letter-spacing="4.5" fill="{gold}">PURE DRINKING WATER</text>
    <path d="M343,204 H381 M405,204 H443" stroke="{gold}" stroke-width="0.8"/>
    <path d="M393,198 l6,6 l-6,6 l-6,-6z" fill="{gold}"/>
    <text x="393" y="230" text-anchor="middle" font-family="Cinzel" font-weight="600" font-size="12" letter-spacing="2" fill="{ink}">500 ML</text>
  </g>
  <text x="674" y="88" text-anchor="middle" font-family="Great Vibes" font-size="30" fill="{gold}">A Legacy</text>
  <text x="674" y="118" text-anchor="middle" font-family="Great Vibes" font-size="30" fill="{gold}">of Purity</text>
  <line x1="650" y1="134" x2="698" y2="134" stroke="{gold}" stroke-width="1.2"/>
  {minerals_block(674, 172, gold, cream, cream)}
"""
    return body, defs


# ---------------------------------------------------------------- Option 4
def option4():
    """Fresh Nature: white center, line-art peaks emblem, topo contour sides."""
    green, sky, mint, white, ink = "#1E6B4F", "#7EC4E4", "#E8F4EF", "#FFFFFF", "#173B33"
    contours = ""
    for i in range(9):
        y = 20 + i * 30
        contours += (f'<path d="M{-BLEED},{y} C40,{y-18} 90,{y+22} 140,{y+2} '
                     f'S190,{y-14} 206,{y+6}" fill="none" stroke="{green}" stroke-width="0.7" opacity="0.22"/>')
    contours_r = contours.replace('M', 'M', 1)
    defs = f"""
  <linearGradient id="side4" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{mint}"/><stop offset="1" stop-color="#D3ECF6"/>
  </linearGradient>"""
    body = f"""
  <rect {BG} fill="{white}"/>
  <path d="M{-BLEED},{-BLEED} H226 C206,90 236,190 214,{H+BLEED} H{-BLEED}Z" fill="url(#side4)"/>
  <path d="M{W+BLEED},{-BLEED} H560 C580,90 550,190 572,{H+BLEED} H{W+BLEED}Z" fill="url(#side4)"/>
  <g>{contours}</g>
  <g transform="translate({W} 0) scale(-1 1)">{contours_r}</g>
  <rect x="{-BLEED}" y="266" width="{W+2*BLEED}" height="{14+BLEED}" fill="{green}"/>
  <text x="393" y="276" text-anchor="middle" font-family="Montserrat" font-weight="600" font-size="7" letter-spacing="5" fill="{white}">NATURAL · PURE · FRESH</text>
  {qr_block(104, 58, ink, white, "SCAN &amp; ORDER", green, ink, radius=12)}
  <g id="logo">
    <circle cx="393" cy="86" r="38" fill="none" stroke="{green}" stroke-width="1.6"/>
    <circle cx="406" cy="70" r="6" fill="none" stroke="{sky}" stroke-width="1.4"/>
    <path d="M362,100 L380,72 L389,84 L399,64 L424,100" fill="none" stroke="{green}" stroke-width="2" stroke-linejoin="round"/>
    <path d="M395,72 L399,64 L403,72" fill="none" stroke="{sky}" stroke-width="2" stroke-linejoin="round"/>
    <path d="M366,108 q6.75,-5 13.5,0 t13.5,0 t13.5,0 t13.5,0" fill="none" stroke="{sky}" stroke-width="1.6"/>
    <path d="M372,115 q5.25,-4 10.5,0 t10.5,0 t10.5,0 t10.5,0" fill="none" stroke="{sky}" stroke-width="1.2"/>
    <text x="393" y="172" text-anchor="middle" font-family="Playfair Display" font-weight="700" font-size="40" letter-spacing="2" fill="{ink}">Team Saj</text>
    <text x="393" y="194" text-anchor="middle" font-family="Montserrat" font-weight="600" font-size="8.5" letter-spacing="4.5" fill="{green}">PURE DRINKING WATER</text>
    <rect x="363" y="208" width="60" height="18" rx="9" fill="none" stroke="{green}" stroke-width="1"/>
    <text x="393" y="220.5" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="9" letter-spacing="1" fill="{green}">500 ML</text>
  </g>
  <text x="680" y="86" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-weight="500" font-size="22" fill="{ink}">From Nature,</text>
  <text x="680" y="112" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-weight="500" font-size="22" fill="{green}">With Care</text>
  <line x1="660" y1="128" x2="700" y2="128" stroke="{sky}" stroke-width="1.6"/>
  {minerals_block(680, 168, green, ink, ink)}
"""
    return body, defs


OPTIONS = [
    ("option-1-minimal-luxury", "Option 1 — Minimal Luxury", "Ivory · Navy · Gold", option1),
    ("option-2-bold-modern", "Option 2 — Bold Modern", "Cobalt · Aqua · White", option2),
    ("option-3-royal-crest", "Option 3 — Royal Crest", "Deep Teal · Gold · Cream", option3),
    ("option-4-fresh-nature", "Option 4 — Fresh Nature", "White · Forest Green · Sky", option4),
]

if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "svg"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "preview-svg"), exist_ok=True)
    for slug, _, _, fn in OPTIONS:
        body, defs = fn()
        with open(os.path.join(OUT, "svg", f"{slug}.svg"), "w") as f:
            f.write(svg_wrap(body, defs))
        with open(os.path.join(OUT, "preview-svg", f"{slug}.svg"), "w") as f:
            f.write(svg_wrap(body, defs, preview=True))
    print("done")
