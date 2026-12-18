# VIESTA — visual identity

One ribbon folds into a V. The left arm loops like a ticket stub; the right arm
rises into a crown-topped ticket edge, pierced by three perforation dashes. The
ribbon carries a single continuous gradient from electric blue through violet
and magenta to coral, while the lowercase wordmark answers in deep indigo.

The mark is drawn as one silhouette with a loop counter and three perforation
holes cut out, then painted with a horizontal gradient, radial colour zones and
offset-band ribbon facets that trace the fold. The identity is built to carry
both the energy of live events and the clarity of an organising platform.

## Palette

| Name | Hex | Role |
| --- | --- | --- |
| Deep indigo | `#1A1147` | Wordmark, mono mark, app-icon ground |
| Electric blue | `#3D60F0` | Gradient start — outer left arm |
| Violet | `#7C3AC6` | Gradient mid — fold and connector |
| Magenta | `#C9439F` | Gradient mid-late — inner V and ticket body |
| Coral | `#FC7C64` | Gradient end — ticket top and loop bottom |
| Slate | `#3C394D` | Tagline on light grounds |
| Paper | `#FFFFFF` | Primary ground, reversed wordmark |
| Mist | `#F4F3FA` | Soft surface |
| Lavender | `#CFC8E8` | Reversed tagline |
| Hairline | `#E6E3F2` | Rules and borders on light grounds |

The gradient direction is fixed left to right:

`#3D60F0 → #7C3AC6 → #C9439F → #FC7C64`

Pairs: gradient mark + indigo word + slate tag on paper (primary); gradient
mark + white word + lavender tag on indigo (reversed). The mono variants render
the whole lockup in `#1A1147` (or white for reversed-mono) for single-colour
reproduction.

## Construction

The mark is drawn on a **400 × 367.3 unit** box.

- **Silhouette:** one outer contour, one loop counter and three perforation
  dashes, cut with the even-odd rule. Counter and dashes are true holes.
- **Ribbon:** a constant-width folded band; the left arm doubles back into the
  loop, the right arm opens into the crown ticket at the top right.
- **Crown ticket:** notched top edge with three perforation dashes across the
  ticket body.
- **Colour:** horizontal blue → coral base, zone radials over the loop, fold,
  valley and ticket end, then explicit offset-band facets (`holeA`, `holeB`,
  `vc1`, `vc2`, `left`, `front`) and a clipped outer-bottom stroke to keep the
  fold edges crisp. The ticket-bearing stroke's `front` facet is painted last,
  so it passes over the descending loop arm at the crossing.
- **Mono variant:** the same silhouette filled flat; no gradient, no facets.

## Lockup

The horizontal lockup is built on the same grid:

- Mark occupies `0 → 400`; mark height `367.3`.
- **Gap** from mark to word ink `31.44`.
- Wordmark `viesta` set in Urbanist ExtraBold at `215.61` on the 400 grid;
  ink width `583.96`; baseline `y = 250.42`; tallest ink (the `i` dot) reaches
  `y = 100.25`.
- Tagline `DISCOVER. ATTEND. ORGANIZE` in Inter Medium at `36.27`, tracked to
  an ink width of `550.25`, right-aligned to the word ink right; baseline
  `y = 306.57`.
- Resulting primary logo: **1015.41 × 367.32** units.

The stacked lockup centres a `300`-unit mark above a `420`-unit wordmark, with
the tagline scaled proportionally.

Everything ships **as outlines**: the SVGs render with no fonts installed.

## Typography

- **Wordmark — Urbanist ExtraBold.** A heavy geometric sans with a low
  x-height, open apertures and a tall `t` and `i`; closest open face to the
  reference lockup. Lowercase: **viesta**.
- **Tagline — Inter Medium.** Spaced uppercase with period separators:
  `DISCOVER. ATTEND. ORGANIZE`.
- Urbanist: SIL Open Font License 1.1 — `fonts/Urbanist-OFL.txt`.
- Inter: SIL Open Font License 1.1 — `fonts/Inter-OFL.txt`.

## Files

**Vector masters — transparent, no font dependency**

| File | Contents |
| --- | --- |
| `viesta-logo.svg` | Primary horizontal lockup, gradient mark + indigo word + slate tagline |
| `viesta-logo-mono.svg` | All-indigo lockup, for single-colour use |
| `viesta-logo-reversed.svg` | Reversed lockup for indigo grounds |
| `viesta-wordmark.svg` | Wordmark + tagline, no mark |
| `viesta-mark.svg` | Mark only, gradient |
| `viesta-mark-mono.svg` | Mark only, all indigo |
| `viesta-mark-reversed.svg` | Mark only, all white |
| `viesta-lockup-stacked.svg` | Stacked lockup (mark above word) |

**Raster**

| File | Size / use |
| --- | --- |
| `viesta-identity-sheet.png` | Presentation sheet, 2200 × 1620 |
| `viesta-logo-1600.png` | Primary lockup on paper, padded |
| `viesta-logo-reversed-1600.png` | Reversed lockup on indigo, padded |
| `viesta-mark-1024.png` | Gradient mark, transparent, 1024 high |
| `viesta-mark-mono-1024.png` | Mono mark, transparent |
| `viesta-mark-reversed-1024.png` | Reversed mark, transparent |
| `viesta-wordmark-1200.png` | Wordmark on paper |

**Web kit — `web/`**

| File | Use |
| --- | --- |
| `favicon.svg` | Modern browsers (SVG, rounded indigo tile) |
| `favicon.ico` | 16 / 32 / 48 |
| `favicon-16/32/48.png` | PNG fallbacks; 16 px uses a slightly larger mark |
| `apple-touch-icon.png` | 180 × 180, full-bleed indigo (iOS masks it) |
| `icon-192.png`, `icon-512.png` | PWA / Android |
| `icon-maskable-512.png` | Maskable, mark inside the safe zone |
| `icon.svg`, `icon-maskable.svg` | Vector sources |
| `og-image.png` | 1200 × 630 social card |
| `site.webmanifest` | Name, colours, icons |
| `tokens.css` | Colour and font custom properties |

**Social — `social/`**

| File | Use |
| --- | --- |
| `avatar-512.png` | Profile image, indigo ground |
| `banner-1500x500.png` | Profile banner, reversed lockup |

## Use on the site

```html
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#1A1147">
<meta property="og:image" content="https://example.com/og-image.png">
```

```css
@import url("/tokens.css");
```

Use the primary lockup on paper, the reversed lockup on indigo. The mark alone
is the compact form for the nav, app and favicon.

## Rules

- **Clear space:** `32u` (roughly the ribbon thickness) on all sides of any
  lockup or mark. Nothing enters it.
- **Minimum sizes:** mark `24 px`; full horizontal lockup `480 px` wide; below
  that use the mark alone or the wordmark without the tagline.
- **Do not:** rotate, stretch, condense, outline, add shadows/glows, mirror the
  mark, re-space the perforation dashes, or flatten the gradient into a solid
  colour except in the supplied mono variants.
- **One-colour use:** use `viesta-logo-mono.svg` / `viesta-mark-mono.svg` where
  colour is restricted (print, engraving, embroidery); never introduce a
  second accent.
- **Contrast:** keep the indigo wordmark on light grounds and the white
  wordmark on indigo or darker; the gradient mark is designed for both.

## Regenerate

```bash
python3 build_v1.py
```

- `build_v1.py` — geometry, SVG outlines, icons, web kit, social cards, sheet
- `mark_data.py` — traced mark silhouette, outer contour and fold-band polygons
- `ttf.py` — minimal TrueType outline reader, including composite glyphs
- Needs `google-chrome` for SVG → PNG rasterisation and Pillow for the sheet.
