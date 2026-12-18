# Viesta identity refresh

Use the two reference images in `v1/guide/` as the visual source of truth:

- `file_0000000012b882108c5d32539e8f8129.png` — full lockup / banner reference.
- `file_00000000c29082108ba0faedf9f04468.png` — mark reference. Use this as the basis for the new logo banner.

Do not modify anything inside `v1/guide/`.

## Palette

Replace the old palette across all generated assets, CSS tokens, manifest, and docs:

```css
:root {
  /* Brand */
  --color-primary: #08083F;
  --color-blue: #0865FF;
  --color-purple: #6410E8;
  --color-pink: #E90091;
  --color-coral: #FF493E;
  --color-orange: #FF941C;

  /* Backgrounds */
  --bg-primary: #FFFFFF;
  --bg-secondary: #F8F9FC;
  --bg-card: #F1F2F7;

  /* Typography */
  --text-primary: #08083F;
  --text-secondary: #686980;

  /* Borders */
  --border-color: #E6E7EF;

  /* Brand gradient */
  --brand-gradient: linear-gradient(
    110deg,
    #0865FF,
    #6410E8,
    #E90091,
    #FF493E,
    #FF941C
  );
}
```

Apply the new brand colours everywhere the old palette was used, including `v1/web/tokens.css`, `v1/web/site.webmanifest`, `v1/README.md`, hard-coded SVG fills, and generator code in `v1/build_v1.py` / `v1/mark_data.py`.

## Scope

Update every existing logo, favicon, and SVG asset outside `v1/guide/`, including:

- Root SVGs in `v1/`
- Web icons/favicons in `v1/web/`
- Social assets in `v1/social/`
- Raster exports generated from them

Prefer updating `build_v1.py` / `mark_data.py` and regenerating (`python3 build_v1.py`), rather than editing generated files directly.

## Size and legibility

Every asset must remain recognisable and clean at all intended sizes, especially favicon sizes (16, 32, 48 px). Simplify small-size variants where needed while preserving the mark silhouette and brand gradient. Ensure no clipped details, no invisible perforation gaps, and sufficient contrast on light and dark grounds.

## Banner

Create/update the logo banner from the second guide image, matching the brand gradient and palette. Include the full lockup where the format allows and keep decorative background elements consistent with the first reference image.

## Done when

- `python3 build_v1.py` succeeds.
- All SVGs, favicons, PNGs, social banner, and tokens use the new palette.
- Favicon remains legible at 16, 32, and 48 px.
- `README.md` and `web/tokens.css` reflect the new colours.
- Existing mono, reversed, maskable, and transparent variants remain valid.
