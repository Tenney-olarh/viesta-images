#!/usr/bin/env python3
"""
VIESTA — folded-ribbon V / crown-ticket identity.

A single ribbon folds into a geometric V: the left arm loops like a ticket
stub, the right arm rises into a ticket top edged with crown notches and three
perforation dashes. The ribbon carries a continuous electric-blue -> violet ->
magenta -> coral gradient, while the lowercase wordmark sits in deep indigo on
white.

Palette
  deep indigo    #1A1147
  electric blue  #3D60F0
  violet         #7C3AC6
  magenta        #C9439F
  coral          #FC7C64
  slate          #3C394D   (tagline)

Wordmark: Urbanist ExtraBold, outlined so the SVGs have no font dependency.
Tagline:  Inter Medium, outlined, spaced uppercase with period separators.

Run:  python3 build_v1.py
Needs google-chrome for SVG -> PNG rasterisation and Pillow for the sheet.
"""

import os
import re
import shutil
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont

from ttf import TTF
from mark_data import MARK_D, OUTER_D, BANDS

HERE = os.path.dirname(os.path.abspath(__file__))

F_WORD = os.path.join(HERE, "fonts", "Urbanist-ExtraBold.ttf")
F_WORD_B = os.path.join(HERE, "fonts", "Urbanist-Bold.ttf")
F_TAG = os.path.join(HERE, "fonts", "Inter-Medium.ttf")
F_TAG_R = os.path.join(HERE, "fonts", "Inter-Regular.ttf")

INDIGO = "#1A1147"
BLUE = "#3D60F0"
VIOLET = "#7C3AC6"
MAGENTA = "#C9439F"
CORAL = "#FC7C64"
SLATE = "#3C394D"
PAPER = "#FFFFFF"
MIST = "#F4F3FA"
REV_TAG = "#CFC8E8"
SHEET_BG = "#F7F6FC"
HAIR = "#E6E3F2"

# --------------------------------------------------------------------- mark
# Traced mark lives in reference pixel coordinates; map it onto a clean
# 400-unit artboard.
REF_X0, REF_Y0 = 218.8, 214.5
REF_W, REF_H = 356.2, 327.1
MARK_W = 400.0
S_MARK = MARK_W / REF_W                  # 1.1229646...
MARK_H = REF_H * S_MARK                  # 367.3
TX_MARK, TY_MARK = -REF_X0 * S_MARK, -REF_Y0 * S_MARK

MARK_DEFS = '''<defs>
  <clipPath id="vs-mk" clipPathUnits="userSpaceOnUse">
    <path d="__MARK__" clip-rule="evenodd"/>
  </clipPath>
  <clipPath id="vs-clipLB" clipPathUnits="userSpaceOnUse">
    <polygon points="301,402 392,402 392,456 301,456"/>
  </clipPath>
  <linearGradient id="vs-base" gradientUnits="userSpaceOnUse" x1="225" y1="300" x2="565" y2="300">
    <stop offset="0" stop-color="#3D60F0"/>
    <stop offset="0.09" stop-color="#4259EB"/>
    <stop offset="0.17" stop-color="#5352E4"/>
    <stop offset="0.25" stop-color="#6745DA"/>
    <stop offset="0.33" stop-color="#7A3DCB"/>
    <stop offset="0.41" stop-color="#8D3CC0"/>
    <stop offset="0.50" stop-color="#A541B9"/>
    <stop offset="0.58" stop-color="#BD4BB1"/>
    <stop offset="0.66" stop-color="#D258A0"/>
    <stop offset="0.74" stop-color="#DB6198"/>
    <stop offset="0.82" stop-color="#E77287"/>
    <stop offset="0.90" stop-color="#F17D79"/>
    <stop offset="1" stop-color="#FA8B66"/>
  </linearGradient>
  <radialGradient id="vs-gTopLeft" gradientUnits="userSpaceOnUse" cx="238" cy="292" r="68">
    <stop offset="0" stop-color="#4260F0"/>
    <stop offset="0.55" stop-color="#455CEC" stop-opacity="0.8"/>
    <stop offset="1" stop-color="#4858E8" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vs-gLeftMid" gradientUnits="userSpaceOnUse" cx="286" cy="382" r="44">
    <stop offset="0" stop-color="#5F3DD2"/>
    <stop offset="0.6" stop-color="#5C41D6" stop-opacity="0.7"/>
    <stop offset="1" stop-color="#5C41D6" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vs-gRightUpper" gradientUnits="userSpaceOnUse" cx="368" cy="340" r="40">
    <stop offset="0" stop-color="#A246BE"/>
    <stop offset="0.55" stop-color="#9B44C0" stop-opacity="0.85"/>
    <stop offset="1" stop-color="#9B44C0" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vs-gBottomRight" gradientUnits="userSpaceOnUse" cx="386" cy="390" r="46">
    <stop offset="0" stop-color="#E46086"/>
    <stop offset="0.45" stop-color="#E25688" stop-opacity="0.9"/>
    <stop offset="0.75" stop-color="#DE528A" stop-opacity="0.5"/>
    <stop offset="1" stop-color="#DC4D8E" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vs-gLoopBottom" gradientUnits="userSpaceOnUse" cx="328" cy="432" r="58">
    <stop offset="0" stop-color="#FE7C62"/>
    <stop offset="0.5" stop-color="#FD7A64"/>
    <stop offset="0.74" stop-color="#F56B73"/>
    <stop offset="0.9" stop-color="#EE6182"/>
    <stop offset="1" stop-color="#E85986" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vs-gFold" gradientUnits="userSpaceOnUse" cx="352" cy="326" r="44">
    <stop offset="0" stop-color="#8739C4"/>
    <stop offset="0.6" stop-color="#8D3EC2" stop-opacity="0.75"/>
    <stop offset="1" stop-color="#8D3EC2" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vs-gVLeft" gradientUnits="userSpaceOnUse" cx="338" cy="486" r="48">
    <stop offset="0" stop-color="#4F50E2"/>
    <stop offset="0.5" stop-color="#524CDD" stop-opacity="0.92"/>
    <stop offset="0.8" stop-color="#5646DA" stop-opacity="0.5"/>
    <stop offset="1" stop-color="#5842D6" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vs-gVValley" gradientUnits="userSpaceOnUse" cx="401" cy="529" r="44">
    <stop offset="0" stop-color="#B245EA"/>
    <stop offset="0.45" stop-color="#A141E4" stop-opacity="0.95"/>
    <stop offset="0.75" stop-color="#9640DC" stop-opacity="0.55"/>
    <stop offset="1" stop-color="#8C3ED4" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vs-gVArm" gradientUnits="userSpaceOnUse" cx="460" cy="462" r="52">
    <stop offset="0" stop-color="#E25C92"/>
    <stop offset="0.45" stop-color="#DB559A" stop-opacity="0.85"/>
    <stop offset="1" stop-color="#D34F9E" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vs-gConnector" gradientUnits="userSpaceOnUse" cx="436" cy="330" r="74">
    <stop offset="0" stop-color="#C24FB8"/>
    <stop offset="0.45" stop-color="#C652B4" stop-opacity="0.85"/>
    <stop offset="0.78" stop-color="#CC56AC" stop-opacity="0.4"/>
    <stop offset="1" stop-color="#D258A0" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vs-gJunction" gradientUnits="userSpaceOnUse" cx="382" cy="366" r="26">
    <stop offset="0" stop-color="#86289F" stop-opacity="0.85"/>
    <stop offset="0.55" stop-color="#8A2CA6" stop-opacity="0.55"/>
    <stop offset="1" stop-color="#8D30AA" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vs-gVLeftDark" gradientUnits="userSpaceOnUse" cx="362" cy="524" r="34">
    <stop offset="0" stop-color="#6A31C0" stop-opacity="0.85"/>
    <stop offset="0.6" stop-color="#7436C8" stop-opacity="0.45"/>
    <stop offset="1" stop-color="#7A3AD0" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vs-gTicketEnd" gradientUnits="userSpaceOnUse" cx="556" cy="272" r="46">
    <stop offset="0" stop-color="#FB8B66"/>
    <stop offset="0.6" stop-color="#F9866E" stop-opacity="0.8"/>
    <stop offset="1" stop-color="#F58174" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="vs-fHoleA" gradientUnits="userSpaceOnUse" x1="269.3" y1="306" x2="372.8" y2="391">
    <stop offset="0" stop-color="#4B3CC0"/>
    <stop offset="0.18" stop-color="#5435C5"/>
    <stop offset="0.38" stop-color="#6232BE"/>
    <stop offset="0.54" stop-color="#6E2FB6"/>
    <stop offset="0.7" stop-color="#742FB4"/>
    <stop offset="0.86" stop-color="#742BA8"/>
    <stop offset="1" stop-color="#76279F"/>
  </linearGradient>
  <linearGradient id="vs-fHoleB" gradientUnits="userSpaceOnUse" x1="372.8" y1="391" x2="269.3" y2="306">
    <stop offset="0" stop-color="#F66D75"/>
    <stop offset="0.1" stop-color="#FB7572"/>
    <stop offset="0.17" stop-color="#FD7C64"/>
    <stop offset="0.215" stop-color="#FA7A66"/>
    <stop offset="0.235" stop-color="#C65596"/>
    <stop offset="0.26" stop-color="#6C2494"/>
    <stop offset="0.30" stop-color="#6227A8"/>
    <stop offset="0.35" stop-color="#662FC1"/>
    <stop offset="0.425" stop-color="#632FBF"/>
    <stop offset="0.54" stop-color="#5E31C2"/>
    <stop offset="0.66" stop-color="#5B35C6"/>
    <stop offset="0.80" stop-color="#5339C1"/>
    <stop offset="0.93" stop-color="#5139CB"/>
    <stop offset="1" stop-color="#4D3CC4"/>
  </linearGradient>
  <linearGradient id="vs-fOuterBottom" gradientUnits="userSpaceOnUse" x1="382" y1="428" x2="296" y2="428">
    <stop offset="0" stop-color="#D84792"/>
    <stop offset="0.22" stop-color="#E0508A"/>
    <stop offset="0.42" stop-color="#EC5F7D"/>
    <stop offset="0.64" stop-color="#F66B72"/>
    <stop offset="0.86" stop-color="#EE7268"/>
    <stop offset="1" stop-color="#E8706C"/>
  </linearGradient>
  <linearGradient id="vs-fCounter1" gradientUnits="userSpaceOnUse" x1="455" y1="326" x2="398" y2="511">
    <stop offset="0" stop-color="#BC4FB6"/>
    <stop offset="0.06" stop-color="#CF56A2"/>
    <stop offset="0.13" stop-color="#D65896"/>
    <stop offset="0.31" stop-color="#D44A96"/>
    <stop offset="0.55" stop-color="#C8449C"/>
    <stop offset="0.66" stop-color="#C842A1"/>
    <stop offset="0.78" stop-color="#C03CA9"/>
    <stop offset="0.89" stop-color="#BC40B6"/>
    <stop offset="0.96" stop-color="#AA3EC4"/>
    <stop offset="1" stop-color="#9C40D4"/>
  </linearGradient>
  <linearGradient id="vs-fCounter2" gradientUnits="userSpaceOnUse" x1="407.9" y1="509" x2="355" y2="467">
    <stop offset="0" stop-color="#8A38CC"/>
    <stop offset="0.05" stop-color="#5F23A9"/>
    <stop offset="0.15" stop-color="#5B2AAA"/>
    <stop offset="0.30" stop-color="#5931AE"/>
    <stop offset="0.45" stop-color="#5B34BC"/>
    <stop offset="0.65" stop-color="#583CC8"/>
    <stop offset="0.85" stop-color="#5242D2"/>
    <stop offset="1" stop-color="#5044D4"/>
  </linearGradient>
  <linearGradient id="vs-fLeftCounter" gradientUnits="userSpaceOnUse" x1="383" y1="432" x2="450" y2="325">
    <stop offset="0" stop-color="#D64992"/>
    <stop offset="0.14" stop-color="#D2448E"/>
    <stop offset="0.3" stop-color="#CC4594"/>
    <stop offset="0.48" stop-color="#C343A0"/>
    <stop offset="0.65" stop-color="#B841AA"/>
    <stop offset="0.82" stop-color="#B341B2"/>
    <stop offset="0.93" stop-color="#A94AB8"/>
    <stop offset="1" stop-color="#A941B8"/>
  </linearGradient>
  <linearGradient id="vs-front" gradientUnits="userSpaceOnUse" x1="364.87" y1="416.63" x2="418.82" y2="320.40">
    <stop offset="0" stop-color="#F96F6D"/>
    <stop offset="0.08" stop-color="#F46C70"/>
    <stop offset="0.125" stop-color="#F46777"/>
    <stop offset="0.25" stop-color="#EA657A"/>
    <stop offset="0.375" stop-color="#E86287"/>
    <stop offset="0.5" stop-color="#E16096"/>
    <stop offset="0.625" stop-color="#D653A3"/>
    <stop offset="0.75" stop-color="#CC4FAA"/>
    <stop offset="0.875" stop-color="#C053B0"/>
    <stop offset="1" stop-color="#BB4EB7" stop-opacity="0"/>
  </linearGradient>
</defs>'''


def mark_layers():
    return '''
  <rect x="219" y="214" width="357" height="328" fill="url(#vs-base)"/>
  <rect x="219" y="214" width="357" height="328" fill="url(#vs-gTopLeft)"/>
  <rect x="219" y="214" width="357" height="328" fill="url(#vs-gConnector)"/>
  <rect x="219" y="214" width="357" height="328" fill="url(#vs-gTicketEnd)"/>
  <rect x="219" y="214" width="357" height="328" fill="url(#vs-gLeftMid)"/>
  <rect x="219" y="214" width="357" height="328" fill="url(#vs-gBottomRight)"/>
  <rect x="219" y="214" width="357" height="328" fill="url(#vs-gLoopBottom)"/>
  <rect x="219" y="214" width="357" height="328" fill="url(#vs-gRightUpper)"/>
  <rect x="219" y="214" width="357" height="328" fill="url(#vs-gFold)"/>
  <rect x="219" y="214" width="357" height="328" fill="url(#vs-gVLeft)"/>
  <rect x="219" y="214" width="357" height="328" fill="url(#vs-gVValley)"/>
  <rect x="219" y="214" width="357" height="328" fill="url(#vs-gVArm)"/>
  <rect x="219" y="214" width="357" height="328" fill="url(#vs-gJunction)"/>
  <rect x="219" y="214" width="357" height="328" fill="url(#vs-gVLeftDark)"/>
  <g clip-path="url(#vs-clipLB)">
    <path d="__OUTER__" fill="none" stroke="url(#vs-fOuterBottom)" stroke-width="32" stroke-linejoin="round"/>
  </g>
  <path d="__HOLEA__" fill="url(#vs-fHoleA)"/>
  <path d="__HOLEB__" fill="url(#vs-fHoleB)"/>
  <path d="__VC1__" fill="url(#vs-fCounter1)"/>
  <path d="__VC2__" fill="url(#vs-fCounter2)"/>
  <path d="__LEFT__" fill="url(#vs-fLeftCounter)"/>
  <path d="__FRONT__" fill="url(#vs-front)"/>'''


def mark_defs():
    return MARK_DEFS.replace("__MARK__", MARK_D)


def mark_grad(placement=""):
    """Gradient mark element in canonical 400 x 367.3 coordinates."""
    layers = (mark_layers()
              .replace("__OUTER__", OUTER_D)
              .replace("__HOLEA__", BANDS["holeA"])
              .replace("__HOLEB__", BANDS["holeB"])
              .replace("__VC1__", BANDS["vc1"])
              .replace("__VC2__", BANDS["vc2"])
              .replace("__LEFT__", BANDS["left"])
              .replace("__FRONT__", BANDS["front"]))
    inner = (
        f'<g transform="translate({TX_MARK:.3f} {TY_MARK:.3f}) scale({S_MARK:.6f})">'
        f'<g clip-path="url(#vs-mk)">{layers}</g></g>'
    )
    return f'<g transform="{placement}">{inner}</g>' if placement else inner


def mark_flat(color, placement=""):
    inner = (
        f'<g transform="translate({TX_MARK:.3f} {TY_MARK:.3f}) scale({S_MARK:.6f})">'
        f'<path d="{MARK_D}" fill="{color}" fill-rule="evenodd"/></g>'
    )
    return f'<g transform="{placement}">{inner}</g>' if placement else inner


# ------------------------------------------------------------------ wordmark
# Reference pixel positions of the six letter x-starts, baseline and tagline.
WORD = "viesta"
REF_WORD_XS = [603.0, 714.0, 759.0, 865.0, 949.0, 1020.3]
REF_WORD_BASE = 437.5
REF_WORD_SIZE = 192.0
REF_TAG_SIZE = 32.3
REF_TAG_BASE = 487.5
REF_TAG_W = 490.0
TAG = "DISCOVER. ATTEND. ORGANIZE"

WORD_XS = [(x - REF_X0) * S_MARK for x in REF_WORD_XS]
WORD_BASE = (REF_WORD_BASE - REF_Y0) * S_MARK
WORD_SIZE = REF_WORD_SIZE * S_MARK
TAG_SIZE = REF_TAG_SIZE * S_MARK
TAG_BASE = (REF_TAG_BASE - REF_Y0) * S_MARK
TAG_TARGET_W = REF_TAG_W * S_MARK
WORD_PAD = 8.0


def _glyph_bounds(t, ch):
    p = t.glyph_path(ch)
    nums = [float(v) for v in re.findall(r"-?\d+\.?\d*", p)]
    xs, ys = nums[0::2], nums[1::2]
    return p, min(xs), max(xs), min(ys), max(ys)


_WORD_GLYPH_CACHE = None


def _word_glyphs():
    """Per-glyph metrics at WORD_SIZE: (ch, path, xmin, xmax, ymin, ymax, scale)."""
    global _WORD_GLYPH_CACHE
    if _WORD_GLYPH_CACHE is None:
        t = TTF(F_WORD)
        s = WORD_SIZE / t.units_per_em
        rows = []
        for ch in WORD:
            p, xmin, xmax, ymin, ymax = _glyph_bounds(t, ch)
            rows.append((ch, p, xmin, xmax, ymin, ymax, s))
        _WORD_GLYPH_CACHE = rows
    return _WORD_GLYPH_CACHE


def word_ink_width(size=None):
    """Ink width of the whole word at size (default WORD_SIZE)."""
    size = WORD_SIZE if size is None else size
    t = TTF(F_WORD)
    s = size / t.units_per_em
    k = size / WORD_SIZE
    _, _, xmin_v, _, _, _, _ = _word_glyphs()[0]
    _, _, xmin_a, xmax_a, _, _, _ = _word_glyphs()[-1]
    return (WORD_XS[-1] - WORD_XS[0]) * k + (xmax_a - xmin_a) * s


def word_top_offset(size=None):
    """Distance from word baseline up to the tallest ink (the i dot)."""
    size = WORD_SIZE if size is None else size
    s = size / TTF(F_WORD).units_per_em
    top = min(ymin for _, _, _, _, ymin, _, _ in _word_glyphs())
    return -top * s


def word_bottom_offset(size=None):
    size = WORD_SIZE if size is None else size
    s = size / TTF(F_WORD).units_per_em
    bottom = max(ymax for _, _, _, _, _, ymax, _ in _word_glyphs())
    return bottom * s


def word_markup(color, x_left=None, baseline=None, size=None, dx=0.0, dy=0.0):
    """Wordmark outlines; x_left is the ink-left of the v, baseline the type baseline."""
    size = WORD_SIZE if size is None else size
    k = size / WORD_SIZE
    base = WORD_BASE if baseline is None else baseline
    left = WORD_XS[0] if x_left is None else x_left
    rows = _word_glyphs()
    parts = []
    for i, (ch, p, xmin, xmax, ymin, ymax, _) in enumerate(rows):
        s = size / TTF(F_WORD).units_per_em
        rel = (WORD_XS[i] - WORD_XS[0]) * k
        xpos = left + rel - xmin * s
        parts.append(
            f'<path transform="translate({(xpos + dx):.2f} {base + dy:.2f}) '
            f'scale({s:.6f})" d="{p}"/>'
        )
    return f'<g fill="{color}">\n    ' + "\n    ".join(parts) + "\n  </g>"


def tag_layout(size, target_w):
    """Fit the tagline to target_w; return glyph list and total ink box relative to pen 0."""
    t = TTF(F_TAG)
    s = size / t.units_per_em
    advs = [t.advance(ch) * s for ch in TAG]
    pen = 0.0
    pens = []
    for a in advs:
        pens.append(pen)
        pen += a
    _, d_l, _, _, _ = _glyph_bounds(t, "D")
    _, _, e_r, _, _ = _glyph_bounds(t, "E")
    natural_ink = (pens[-1] + e_r * s) - (pens[0] + d_l * s)
    gaps = len(TAG) - 1
    track = (target_w - natural_ink) / gaps
    pos = [pens[i] + i * track for i in range(len(TAG))]
    ink_l = pos[0] + d_l * s
    ink_r = pos[-1] + e_r * s
    glyphs = []
    for ch, x in zip(TAG, pos):
        if ch == " ":
            continue
        p, _, _, ymin, ymax = _glyph_bounds(t, ch)
        glyphs.append((p, x, s, ymin * s, ymax * s))
    return glyphs, ink_l, ink_r


def tag_markup(color, right=None, size=TAG_SIZE, target_w=None,
               dx=0.0, dy=0.0, baseline=TAG_BASE):
    if right is None:
        right = WORD_RIGHT
    if target_w is None:
        target_w = TAG_TARGET_W * (size / TAG_SIZE)
    glyphs, ink_l, ink_r = tag_layout(size, target_w)
    x0 = right - ink_r
    parts = []
    for p, x, s, _, _ in glyphs:
        parts.append(
            f'<path transform="translate({(x0 + x + dx):.2f} {baseline + dy:.2f}) '
            f'scale({s:.6f})" d="{p}"/>'
        )
    return f'<g fill="{color}">\n    ' + "\n    ".join(parts) + "\n  </g>"


# logo artboard
WORD_INK_W = word_ink_width()
WORD_LEFT = WORD_XS[0]
WORD_RIGHT = WORD_LEFT + WORD_INK_W
ART_W = round(WORD_RIGHT, 2)
ART_H = round(MARK_H, 2)

# -------------------------------------------------------------------- palettes
PAL = {
    "primary": dict(mark="gradient", word=INDIGO, tag=SLATE),
    "mono": dict(mark=INDIGO, word=INDIGO, tag=INDIGO),
    "reversed": dict(mark="gradient", word="#FFFFFF", tag=REV_TAG),
    "reversed-mono": dict(mark="#FFFFFF", word="#FFFFFF", tag="#DDD8F0"),
}


def f(v):
    return f"{v:.2f}"


def svg_doc(w, h, body, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{f(w)}" height="{f(h)}" '
        f'viewBox="0 0 {f(w)} {f(h)}" role="img" aria-label="{title}">\n'
        f'  <title>{title}</title>\n'
        f'{body}\n'
        f'</svg>\n'
    )


# --------------------------------------------------------------- svg builders
def logo_svg(pal="primary", with_tag=True):
    p = PAL[pal]
    grad = p["mark"] == "gradient"
    parts = []
    if grad:
        parts.append(mark_defs())
    parts.append(mark_grad() if grad else mark_flat(p["mark"]))
    parts.append(word_markup(p["word"]))
    if with_tag:
        parts.append(tag_markup(p["tag"]))
    h = ART_H if with_tag else round(WORD_BASE + word_bottom_offset(), 2)
    return svg_doc(ART_W, h, "\n  ".join(parts), "Viesta")


def wordmark_svg(pal="primary"):
    p = PAL[pal]
    w = WORD_INK_W + 2 * WORD_PAD
    top = WORD_BASE - word_top_offset()
    bottom = max(WORD_BASE + word_bottom_offset(), TAG_BASE + 0.8)
    h = bottom - top + 2 * WORD_PAD
    dx = WORD_PAD - WORD_LEFT
    dy = WORD_PAD - (WORD_BASE - word_top_offset())
    body = "\n  ".join([
        word_markup(p["word"], dx=dx, dy=dy),
        tag_markup(p["tag"], right=WORD_RIGHT, dx=dx, dy=dy),
    ])
    return svg_doc(w, h, body, "Viesta wordmark")


def mark_svg(pal="primary"):
    if pal in ("primary", "reversed"):
        body = mark_defs() + "\n  " + mark_grad()
    elif pal == "mono":
        body = mark_flat(INDIGO)
    elif pal == "white":
        body = mark_flat("#FFFFFF")
    else:
        raise ValueError(pal)
    return svg_doc(MARK_W, MARK_H, body, "Viesta mark")


def stacked_svg(pal="primary"):
    PAD = 10.0
    total_w = 440.0
    mark_sw = 300.0
    mark_sh = MARK_H * mark_sw / MARK_W
    word_w = 420.0
    k = word_w / WORD_INK_W
    word_left = PAD
    word_right = word_left + word_w
    word_size = WORD_SIZE * k
    top_off = word_top_offset(word_size)
    gap = 28.0
    word_base = mark_sh + gap + top_off
    tag_size = TAG_SIZE * k
    tag_w = TAG_TARGET_W * k
    tag_base = word_base + (TAG_BASE - WORD_BASE) * k
    total_h = tag_base + 2.0 + PAD

    p = PAL[pal]
    grad = p["mark"] == "gradient"
    parts = []
    if grad:
        parts.append(mark_defs())
    mx = PAD + (total_w - mark_sw) / 2.0
    placement = f"translate({f(mx)} 0) scale({mark_sw / MARK_W:.6f})"
    parts.append(mark_grad(placement) if grad else mark_flat(p["mark"], placement))
    parts.append(word_markup(p["word"], x_left=word_left, baseline=word_base, size=word_size))
    parts.append(tag_markup(p["tag"], right=word_right, size=tag_size,
                            target_w=tag_w, baseline=tag_base))
    return svg_doc(total_w, total_h, "\n  ".join(parts), "Viesta stacked lockup")


# ---------------------------------------------------------------------- icons
def icon_svg(size=1024, rounded=True, safe=False, frac=None):
    if frac is None:
        frac = 0.54 if safe else 0.66
    mark_w = size * frac
    mark_h = MARK_H * mark_w / MARK_W
    mx = (size - mark_w) / 2.0
    my = (size - mark_h) / 2.0
    radius = 0.225 * size if rounded else 0
    bg_def = (
        '<defs>'
        f'<linearGradient id="vs-icbg" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#26156C"/>'
        '<stop offset="0.55" stop-color="#1A1147"/>'
        '<stop offset="1" stop-color="#140D3B"/>'
        '</linearGradient>'
        '</defs>'
    )
    rect = (f'<rect width="{f(size)}" height="{f(size)}" rx="{f(radius)}" fill="url(#vs-icbg)"/>'
            if rounded else
            f'<rect width="{f(size)}" height="{f(size)}" fill="url(#vs-icbg)"/>')
    placement = f"translate({f(mx)} {f(my)}) scale({mark_w / MARK_W:.6f})"
    body = "\n  ".join([
        bg_def,
        mark_defs(),
        rect,
        mark_grad(placement),
    ])
    return svg_doc(size, size, body, "Viesta app icon")


# --------------------------------------------------------------------- raster
def chrome_png(svg_path, out_png, w, h, scale=1):
    cmd = [
        "google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars",
        f"--window-size={int(round(w))},{int(round(h))}",
        "--default-background-color=00000000",
        f"--force-device-scale-factor={scale}",
        "--virtual-time-budget=1500",
        f"--screenshot={out_png}",
        "file://" + svg_path,
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)


def load(p):
    return Image.open(p).convert("RGBA")


def trim(im):
    b = im.getbbox()
    return im.crop(b) if b else im


def save_on(im, bg, path, pad=0):
    if pad:
        canvas = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), bg)
        canvas.alpha_composite(im, (pad, pad))
        im = canvas
    else:
        canvas = Image.new("RGBA", im.size, bg)
        canvas.alpha_composite(im)
        im = canvas
    im.convert("RGB").save(path)


def rgba(hexv, a=255):
    h = hexv.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


# ---------------------------------------------------------------------- sheet
def tracked(d, xy, text, font, fill, track_em=0.0):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill, anchor="ls")
        x += font.getlength(ch) + track_em * font.size
    return x


def tracked_width(text, font, track_em=0.0):
    return sum(font.getlength(c) for c in text) + track_em * font.size * max(0, len(text) - 1)


def label(d, xy, text, size=16, color="#7C7896", font=F_TAG, track=0.16):
    return tracked(d, xy, text.upper(), ImageFont.truetype(font, size), color, track)


def construction(im_mark, bg=SHEET_BG):
    """Light construction diagram around the mono mark."""
    Wc, Hc = 600, 372
    im = Image.new("RGB", (Wc, Hc), bg)
    d = ImageDraw.Draw(im)
    m = im_mark
    ox = (Wc - m.width) // 2
    oy = 48
    im.paste(m, (ox, oy), m)
    cx = ox + m.width / 2
    top, bot = oy, oy + m.height
    left, right = ox, ox + m.width
    guide = "#C9C4E4"

    def dashed_h(y, x0, x1):
        for x in range(int(x0), int(x1), 12):
            d.line([(x, y), (min(x + 6, x1), y)], fill=guide, width=1)

    def dashed_v(x, y0, y1):
        for y in range(int(y0), int(y1), 12):
            d.line([(x, y), (x, min(y + 6, y1))], fill=guide, width=1)

    dashed_h(top, left - 16, right + 16)
    dashed_h(bot, left - 16, right + 16)
    dashed_v(left, top - 14, bot + 14)
    dashed_v(right, top - 14, bot + 14)
    dashed_v(cx, top - 14, bot + 14)

    fs = ImageFont.truetype(F_TAG_R, 13)
    d.text((cx + 8, top - 22), "axis", font=fs, fill="#7C7896")
    d.text((cx - 22, bot + 16), "400 u", font=fs, fill="#7C7896")
    d.text((right + 10, (top + bot) / 2 - 8), "367 u", font=fs, fill="#7C7896")
    d.text((left - 16, bot + 36), "folded ribbon V", font=fs, fill="#7C7896")
    d.text((right - 92, top - 22), "crown ticket", font=fs, fill="#7C7896")
    return im


def sheet(assets):
    Ws, Hs = 2200, 1620
    im = Image.new("RGB", (Ws, Hs), SHEET_BG)
    d = ImageDraw.Draw(im)

    # header ----------------------------------------------------------------
    tracked(d, (96, 96), "VIESTA", ImageFont.truetype(F_TAG, 15), INDIGO, 0.28)
    tracked(d, (96, 118), "VISUAL IDENTITY  /  01", ImageFont.truetype(F_TAG, 12), "#8B87A0", 0.18)
    w26 = tracked_width("2026", ImageFont.truetype(F_TAG, 12), 0.18)
    tracked(d, (Ws - 96 - w26, 118), "2026", ImageFont.truetype(F_TAG, 12), "#8B87A0", 0.18)

    logo = assets["logo"]
    lw = 840
    lk = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    im.paste(lk, (96, 164), lk)
    label(d, (100, 164 + lk.height + 26), "Primary lockup")
    d.text((100, 164 + lk.height + 52),
           "Folded-ribbon V, crown ticket and indigo wordmark.",
           font=ImageFont.truetype(F_TAG_R, 16), fill="#6E6A82")

    # palette ----------------------------------------------------------------
    chips = (
        ("Deep indigo", INDIGO, "#1A1147", "#FFFFFF"),
        ("Violet", VIOLET, "#7C3AC6", "#FFFFFF"),
        ("Coral", CORAL, "#FC7C64", INDIGO),
        ("Electric blue", BLUE, "#3D60F0", "#FFFFFF"),
        ("Slate", SLATE, "#3C394D", "#FFFFFF"),
        ("Mist", MIST, "#F4F3FA", INDIGO),
    )
    for i, (name, col, hexv, ink) in enumerate(chips):
        cx = 1500 + (i % 2) * 246
        cy = 168 + (i // 2) * 150
        d.rounded_rectangle([cx, cy, cx + 210, cy + 104], radius=12, fill=col,
                            outline=HAIR if col == MIST else None, width=2)
        tracked(d, (cx + 16, cy + 86), name.upper(),
                ImageFont.truetype(F_TAG, 11), ink, 0.10)
        d.text((cx, cy + 124), hexv, font=ImageFont.truetype(F_TAG_R, 13), fill="#8B87A0")

    # mark row ---------------------------------------------------------------
    y = 640
    ms = 300
    label(d, (96, y - 42), "The mark")
    mk = assets["mark"].resize((ms, round(assets["mark"].height * ms / assets["mark"].width)), Image.LANCZOS)
    im.paste(mk, (96, y + (ms - mk.height) // 2), mk)
    label(d, (100, y + ms + 38), "Primary")

    tile = Image.new("RGBA", (ms, ms), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    td.rounded_rectangle([0, 0, ms - 1, ms - 1], radius=round(ms * 0.225), fill=rgba(INDIGO))
    m2 = assets["mark"]
    kk = (ms * 0.78) / m2.width
    rv = m2.resize((round(m2.width * kk), round(m2.height * kk)), Image.LANCZOS)
    tile.alpha_composite(rv, ((ms - rv.width) // 2, (ms - rv.height) // 2))
    im.paste(tile, (430, y), tile)
    label(d, (434, y + ms + 38), "On indigo")

    ic = assets["icon"].resize((ms, ms), Image.LANCZOS)
    im.paste(ic, (764, y), ic)
    label(d, (768, y + ms + 38), "App icon")

    fx = 1152
    d.rounded_rectangle([fx - 24, y, fx + 300, y + ms], radius=18, fill="#FFFFFF",
                        outline=HAIR, width=2)
    lab = ImageFont.truetype(F_TAG, 11)
    yy = y + 48
    for name, key, sz in (("48", "fav48", 48), ("32", "fav32", 32), ("16", "fav16", 16)):
        fi = assets[key].resize((sz, sz), Image.LANCZOS)
        im.paste(fi, (fx + 20, yy), fi)
        tracked(d, (fx + 100, yy + sz - 6), f"FAVICON {name}", lab, "#8B87A0", 0.14)
        yy += sz + 52
    label(d, (1128, y + ms + 38), "Browser icons")

    con = assets["construction"]
    im.paste(con, (1490, y - 46))
    label(d, (1536, y + ms + 44), "Construction")

    # lockup row -------------------------------------------------------------
    y = 1130
    label(d, (96, y - 42), "Lockups")
    lg2 = assets["logo"].resize((610, round(assets["logo"].height * 610 / assets["logo"].width)), Image.LANCZOS)
    im.paste(lg2, (96, y + 6), lg2)
    label(d, (100, y + 6 + lg2.height + 30), "Horizontal / light")

    card = (860, y - 18, 1700, y + 232)
    d.rounded_rectangle(card, radius=22, fill=INDIGO)
    rev2 = assets["logo_rev"].resize((620, round(assets["logo_rev"].height * 620 / assets["logo_rev"].width)), Image.LANCZOS)
    im.paste(rev2, (card[0] + (card[2] - card[0] - rev2.width) // 2,
                    card[1] + (card[3] - card[1] - rev2.height) // 2), rev2)
    label(d, (864, card[3] + 36), "Horizontal / indigo")

    st2 = assets["stacked"]
    sh2 = 240
    st2 = st2.resize((round(st2.width * sh2 / st2.height), sh2), Image.LANCZOS)
    im.paste(st2, (1762, y - 18), st2)
    label(d, (1766, y - 18 + sh2 + 36), "Stacked")

    # social previews --------------------------------------------------------
    og = assets["og"]
    ogx, ogy, ogw = 1500, 1400, 340
    og2 = og.resize((ogw, round(og.height * ogw / og.width)), Image.LANCZOS)
    d.rectangle([ogx - 1, ogy - 1, ogx + og2.width, ogy + og2.height], outline=HAIR, width=1)
    im.paste(og2, (ogx, ogy))
    label(d, (ogx + 4, 1596), "Social card / 1200 × 630")

    av = assets["avatar"].resize((120, 120), Image.LANCZOS)
    im.paste(av, (1880, 1429))
    label(d, (1884, 1596), "Avatar")

    # type specimen ----------------------------------------------------------
    label(d, (96, 1436), "Typography")
    d.text((94, 1452), "viesta", font=ImageFont.truetype(F_WORD, 46), fill=INDIGO)
    tracked(d, (100, 1524), "DISCOVER. ATTEND. ORGANIZE",
            ImageFont.truetype(F_TAG, 15), SLATE, 0.02)
    tracked(d, (100, 1560), "URBANIST EXTRABOLD  /  INTER MEDIUM",
            ImageFont.truetype(F_TAG, 12), "#8B87A0", 0.16)

    d.text((96, Hs - 30),
           "One ribbon, one fold: blue-violet to coral, deep-indigo wordmark.  "
           "Mark 400 × 367 units; wordmark 584 units wide on a 1016-unit lockup grid.",
           font=ImageFont.truetype(F_TAG_R, 15), fill="#8B87A0")

    im.save(os.path.join(HERE, "viesta-identity-sheet.png"))
    return im


# ----------------------------------------------------------------------- main
def main():
    out = lambda n: os.path.join(HERE, n)
    web = lambda n: os.path.join(HERE, "web", n)
    social = lambda n: os.path.join(HERE, "social", n)
    os.makedirs(os.path.join(HERE, "web"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "social"), exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="vs1-")

    # SVG masters ------------------------------------------------------------
    svgs = {
        "logo": ("viesta-logo.svg", logo_svg("primary")),
        "logo_mono": ("viesta-logo-mono.svg", logo_svg("mono")),
        "logo_rev": ("viesta-logo-reversed.svg", logo_svg("reversed")),
        "wordmark": ("viesta-wordmark.svg", wordmark_svg("primary")),
        "mark": ("viesta-mark.svg", mark_svg("primary")),
        "mark_mono": ("viesta-mark-mono.svg", mark_svg("mono")),
        "mark_rev": ("viesta-mark-reversed.svg", mark_svg("white")),
        "stacked": ("viesta-lockup-stacked.svg", stacked_svg("primary")),
    }
    for key, (name, s) in svgs.items():
        open(out(name), "w").write(s)

    open(web("favicon.svg"), "w").write(icon_svg(64, rounded=True, frac=0.70))
    open(web("icon.svg"), "w").write(icon_svg(1024, rounded=True))
    open(web("icon-maskable.svg"), "w").write(icon_svg(1024, rounded=False, safe=True))

    def render_svg(svg_text, name, w, h, scale=2):
        p = os.path.join(tmp, name + ".svg")
        open(p, "w").write(svg_text)
        png = os.path.join(tmp, name + ".png")
        chrome_png(p, png, w, h, scale)
        return trim(load(png))

    wm_w = WORD_INK_W + 2 * WORD_PAD
    wm_top = WORD_BASE - word_top_offset()
    wm_bottom = max(WORD_BASE + word_bottom_offset(), TAG_BASE + 0.8)
    wm_h = wm_bottom - wm_top + 2 * WORD_PAD
    marker = stacked_svg("primary")
    st_h = float(re.search(r'height="([\d.]+)"', marker).group(1))
    st_w = float(re.search(r'width="([\d.]+)"', marker).group(1))

    logo_png = render_svg(svgs["logo"][1], "logo", ART_W, ART_H, 2)
    logo_mono_png = render_svg(svgs["logo_mono"][1], "logo_mono", ART_W, ART_H, 2)
    logo_rev_png = render_svg(svgs["logo_rev"][1], "logo_rev", ART_W, ART_H, 2)
    wordmark_png = render_svg(svgs["wordmark"][1], "wordmark", wm_w, wm_h, 2)
    mark_png = render_svg(svgs["mark"][1], "mark", MARK_W, MARK_H, 3)
    mark_mono_png = render_svg(svgs["mark_mono"][1], "mark_mono", MARK_W, MARK_H, 2)
    mark_rev_png = render_svg(svgs["mark_rev"][1], "mark_rev", MARK_W, MARK_H, 2)
    stacked_png = render_svg(svgs["stacked"][1], "stacked", st_w, st_h, 2)

    # icons at native px sizes from their own SVG masters
    def render_icon(svg_text, name, size):
        p = os.path.join(tmp, name + ".svg")
        open(p, "w").write(svg_text)
        png = os.path.join(tmp, name + ".png")
        chrome_png(p, png, size, size, 1)
        return load(png)

    icon_png = render_icon(icon_svg(1024, rounded=True), "icon", 1024)
    apple_png = render_icon(icon_svg(1024, rounded=False), "apple", 1024)
    mask_png = render_icon(icon_svg(1024, rounded=False, safe=True), "mask", 1024)

    # PNG deliverables -------------------------------------------------------
    logo1600 = logo_png.resize((1600, round(logo_png.height * 1600 / logo_png.width)), Image.LANCZOS)
    save_on(logo1600, PAPER, out("viesta-logo-1600.png"), pad=60)
    rev1600 = logo_rev_png.resize((1600, round(logo_rev_png.height * 1600 / logo_rev_png.width)), Image.LANCZOS)
    save_on(rev1600, INDIGO, out("viesta-logo-reversed-1600.png"), pad=60)

    mk1024 = mark_png.resize((1024, round(mark_png.height * 1024 / mark_png.width)), Image.LANCZOS)
    mk1024.save(out("viesta-mark-1024.png"))
    mm1024 = mark_mono_png.resize((1024, round(mark_mono_png.height * 1024 / mark_mono_png.width)), Image.LANCZOS)
    mm1024.save(out("viesta-mark-mono-1024.png"))
    mr1024 = mark_rev_png.resize((1024, round(mark_rev_png.height * 1024 / mark_rev_png.width)), Image.LANCZOS)
    mr1024.save(out("viesta-mark-reversed-1024.png"))
    wm1200 = wordmark_png.resize((1200, round(wordmark_png.height * 1200 / wordmark_png.width)), Image.LANCZOS)
    save_on(wm1200, PAPER, out("viesta-wordmark-1200.png"), pad=30)

    # web icons --------------------------------------------------------------
    icon_png.resize((512, 512), Image.LANCZOS).save(web("icon-512.png"))
    icon_png.resize((192, 192), Image.LANCZOS).save(web("icon-192.png"))
    icon_png.resize((48, 48), Image.LANCZOS).save(web("favicon-48.png"))
    icon_png.resize((32, 32), Image.LANCZOS).save(web("favicon-32.png"))
    small_png = render_icon(icon_svg(256, rounded=True, frac=0.72), "small", 256)
    small_png.resize((16, 16), Image.LANCZOS).save(web("favicon-16.png"))
    apple_png.resize((180, 180), Image.LANCZOS).save(web("apple-touch-icon.png"))
    mask_png.resize((512, 512), Image.LANCZOS).save(web("icon-maskable-512.png"))

    ico = [load(web(f"favicon-{s}.png")) for s in (16, 32, 48)]
    ico[2].save(web("favicon.ico"), format="ICO",
                sizes=[(16, 16), (32, 32), (48, 48)],
                append_images=[ico[0], ico[1]])

    # OG + social ------------------------------------------------------------
    og_w, og_h = 1200, 630
    og = Image.new("RGB", (og_w, og_h), PAPER)
    og_w_logo = 840
    og_logo = logo_png.resize((og_w_logo, round(logo_png.height * og_w_logo / logo_png.width)), Image.LANCZOS)
    og.paste(og_logo, ((og_w - og_logo.width) // 2, (og_h - og_logo.height) // 2), og_logo)
    og.save(web("og-image.png"))

    av = Image.new("RGB", (512, 512), INDIGO)
    ak = 0.66 * 512 / mark_png.width
    avm = mark_png.resize((round(mark_png.width * ak), round(mark_png.height * ak)), Image.LANCZOS)
    av.paste(avm, ((512 - avm.width) // 2, (512 - avm.height) // 2), avm)
    av.save(social("avatar-512.png"))

    banner = Image.new("RGB", (1500, 500), INDIGO)
    bk = 820 / logo_rev_png.width
    bl = logo_rev_png.resize((820, round(logo_rev_png.height * bk)), Image.LANCZOS)
    banner.paste(bl, ((1500 - bl.width) // 2, (500 - bl.height) // 2), bl)
    banner.save(social("banner-1500x500.png"))

    # sheet ------------------------------------------------------------------
    con_mark = mark_mono_png.resize((280, round(mark_mono_png.height * 280 / mark_mono_png.width)), Image.LANCZOS)
    con = construction(con_mark)
    assets = dict(
        logo=logo_png, logo_rev=logo_rev_png, mark=mark_png, icon=icon_png,
        fav48=load(web("favicon-48.png")), fav32=load(web("favicon-32.png")),
        fav16=load(web("favicon-16.png")), stacked=stacked_png, wordmark=wordmark_png,
        construction=con, og=load(web("og-image.png")), avatar=load(social("avatar-512.png")),
    )
    sheet(assets)

    # manifest + tokens ------------------------------------------------------
    open(web("site.webmanifest"), "w").write(
        '{\n'
        '  "name": "Viesta",\n'
        '  "short_name": "Viesta",\n'
        '  "description": "Discover, attend and organize events.",\n'
        '  "start_url": "/",\n'
        '  "display": "standalone",\n'
        '  "background_color": "#FFFFFF",\n'
        '  "theme_color": "#1A1147",\n'
        '  "icons": [\n'
        '    { "src": "/icon-192.png", "sizes": "192x192", "type": "image/png" },\n'
        '    { "src": "/icon-512.png", "sizes": "512x512", "type": "image/png" },\n'
        '    { "src": "/icon-maskable-512.png", "sizes": "512x512",\n'
        '      "type": "image/png", "purpose": "maskable" }\n'
        '  ]\n'
        '}\n'
    )

    open(web("tokens.css"), "w").write(
        ":root {\n"
        "  --vs-indigo: #1A1147;\n"
        "  --vs-blue: #3D60F0;\n"
        "  --vs-violet: #7C3AC6;\n"
        "  --vs-magenta: #C9439F;\n"
        "  --vs-coral: #FC7C64;\n"
        "  --vs-slate: #3C394D;\n"
        "  --vs-paper: #FFFFFF;\n"
        "  --vs-mist: #F4F3FA;\n"
        "  --vs-lavender: #CFC8E8;\n"
        "  --vs-hairline: #E6E3F2;\n"
        "  --vs-gradient: linear-gradient(90deg, #3D60F0 0%, #7C3AC6 45%, "
        "#C9439F 72%, #FC7C64 100%);\n"
        "  --vs-font-display: \"Urbanist\", \"Inter\", system-ui, sans-serif;\n"
        "  --vs-font-ui: \"Inter\", system-ui, -apple-system, \"Segoe UI\", sans-serif;\n"
        "}\n"
    )

    shutil.rmtree(tmp, ignore_errors=True)
    print("done")


if __name__ == "__main__":
    main()
