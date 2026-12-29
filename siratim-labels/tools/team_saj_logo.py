"""Vector redraw of the Team Saj Charity Foundation logo (from the client's shirt photo).

logo_svg(cx, top, scale, ...) returns an SVG group. Native box is 200 x 200.
Replace with the client's original logo file when they send it.
"""

NAVY = "#1C2B4B"
PINK = "#F27AB0"
WHITE = "#FFFFFF"

HEART = ("M100,112 C84,100 62,84 62,64 C62,50 72,42 83,42 "
         "C91,42 97,47 100,54 C103,47 109,42 117,42 C128,42 138,50 138,64 "
         "C138,84 116,100 100,112Z")

# left hand, palm up, fingers curling up at the outer end; the right hand mirrors it
PALM = ("M97,146 C82,146 60,138 45,124 C36,116 33,108 39,104 "
        "C45,100 54,105 62,111 C64,104 68,97 73,94 C78,92 82,96 80,101 "
        "C79,108 88,118 97,124 Z")
THUMB_HOLE = ""
FINGERS = [  # (cx, cy, rx, ry, angle)
    (37, 99, 4.4, 11.5, -30),
    (45.5, 96.5, 4.4, 12.5, -22),
    (54, 99, 4.2, 11.5, -14),
]


def _hand(stroke_w):
    g = ""
    for cx, cy, rx, ry, a in FINGERS:
        g += (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({a} {cx} {cy})" '
              f'fill="{WHITE}" stroke="{NAVY}" stroke-width="{stroke_w}"/>')
    g += f'<path d="{PALM}" fill="{WHITE}" stroke="{NAVY}" stroke-width="{stroke_w}" stroke-linejoin="round"/>'
    return g


def logo_svg(cx, top, scale=1.0, uid="a", tagline=True, wordmark=True, text_fill=WHITE):
    sw = 3
    ts = "none" if text_fill == NAVY else NAVY  # no outline when text is already navy
    arc_id = f"arc-{uid}"
    hands = _hand(sw)
    parts = [f'<g id="team-saj-logo-{uid}" transform="translate({cx - 100*scale},{top}) scale({scale})">']
    if tagline:
        parts.append(f'<path id="{arc_id}" d="M28,92 A72,72 0 0 1 172,92" fill="none"/>')
        parts.append(
            f'<text font-family="Fredoka" font-weight="700" font-size="14.5" letter-spacing="0.6" '
            f'fill="{text_fill}" stroke="{ts}" stroke-width="3.2" paint-order="stroke" stroke-linejoin="round">'
            f'<textPath href="#{arc_id}" startOffset="50%" text-anchor="middle">GIVE A HAND, CHANGE A LIFE</textPath></text>')
    parts.append(f'<path d="{HEART}" fill="{PINK}" stroke="{NAVY}" stroke-width="{sw}" stroke-linejoin="round"/>')
    parts.append(f'<g>{hands}</g>')
    parts.append(f'<g transform="translate(200 0) scale(-1 1)">{hands}</g>')
    if wordmark:
        parts.append(
            f'<text x="100" y="178" text-anchor="middle" font-family="Bree Serif" font-size="34" letter-spacing="0.5" '
            f'fill="{text_fill}" stroke="{ts}" stroke-width="4" paint-order="stroke" stroke-linejoin="round">TEAM SAJ</text>')
        parts.append(
            f'<text x="100" y="198" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="13.5" letter-spacing="0.4" '
            f'fill="{text_fill}" stroke="{ts}" stroke-width="3" paint-order="stroke" stroke-linejoin="round">CHARITY FOUNDATION</text>')
    parts.append("</g>")
    return "".join(parts)


if __name__ == "__main__":
    import sys
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="0 -10 200 215">'
           f'<rect y="-10" width="200" height="215" fill="#5CC3C8"/>{logo_svg(100, 0)}</svg>')
    open(sys.argv[1], "w").write(svg)
