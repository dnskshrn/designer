---
name: figma-icon-cutout-recolor
description: >-
  Cut white backgrounds from black-fill icon/logo PNGs, invert or recolor, and
  deliver as a flat IMAGE rectangle in Figma (default). Also covers ALPHA-mask
  live recolor when needed. Use for вырезание фона, инверсия лого, белое лого,
  recolor, cutout, mask, scalable logo (not mask-frame).
---

# Figma: cutout + recolor icons / logos

For **black-fill icons on white** (Magnific, brand logos, etc.). Prefer cutout PNG over SVG tracing.

## Default deliverable (LOCKED)

**Always bake a flat colored PNG and place a single RECTANGLE with IMAGE fill.**

Do **not** leave ALPHA-mask frames as the final logo in posts/layouts — scaling the frame fights the children; the user cannot scale “just the logo”.

| Goal | Deliver |
|------|---------|
| Logo/icon in a post or layout | Flat baked PNG → one `RECTANGLE` + `IMAGE` fill |
| Still need live recolor in Figma | ALPHA-mask frame (optional), **plus** flat bake next to it |

## When to use

- Remove white/near-white background from B&W icons/logos
- Invert to white (or brand color) for dark backgrounds
- Recolor Magnific / generated icons
- User asks for cutout, invert, «сделай белым», scalable logo

## Do not

- Hand-draw SVG paths or invent `createNodeFromSvg` path data
- Use `upload_assets` for SVG (PNG/JPG/GIF/WebP only)
- Trace to SVG only to change color
- Ship mask-only logos as the final asset in a layout

## Pipeline

### 1. Cut white background (local)

```bash
python3 .cursor/skills/figma-icon-cutout-recolor/scripts/cutout.py input.png output-cutout.png
```

Or equivalent Pillow: luminance `> 200` → transparent; else black opaque.

For dirty photos use `rembg`; for clean B&W icons threshold is enough.

### 2. Bake color locally (required for final placement)

Black cutout → target RGB (white / lime / brand), **keep alpha**. Upload **this** file.

```python
import numpy as np
from PIL import Image

arr = np.array(Image.open('cutout.png').convert('RGBA'))
out = np.zeros_like(arr)
m = arr[:, :, 3] > 10
out[m, 0] = 255  # white; or brand R
out[m, 1] = 255  # brand G
out[m, 2] = 255  # brand B
out[:, :, 3] = arr[:, :, 3]
Image.fromarray(out, 'RGBA').save('logo-white.png')
```

### 3. Upload + place as one layer

```
upload_assets({ fileKey, count: 1 }) → POST colored PNG → imageHash
```

```js
const logo = figma.createRectangle()
logo.name = 'Logo / <Name> · flat'
logo.resize(W, H)
logo.fills = [{ type: 'IMAGE', scaleMode: 'FIT', imageHash }]
// optional: dark plate behind white logos so they stay visible on the canvas
```

One layer → resize/scale works normally.

### 4. ALPHA-mask live recolor (optional only)

Use **only** if the user still needs to swap color in Figma without re-export. Prefer also dropping a flat bake beside it.

Plugin child order (bottom → top):

1. **Mask first** — rectangle, IMAGE fill = **black** cutout hash, `isMask = true`, `maskType = 'ALPHA'`
2. **Color second** — rectangle, SOLID fill = desired color

```js
plate.appendChild(maskRect)  // isMask=true, IMAGE cutout, maskType:'ALPHA'
plate.appendChild(colorRect) // SOLID brand color
```

Solid color square = wrong mask order → mask must be the first child.

### Colors (CBL / Cyber)

| Token | Hex | RGB 0–1 |
|-------|-----|---------|
| Lime / Signal | `#CCFF00` / `#BBFF00` | `~0.8, 1, 0` |
| Orange | `#FD5B12` | `0.992, 0.357, 0.071` |
| White / Black | `#FFF` / `#000` | — |

## QA

- Flat white logo on light canvas: nearly invisible — preview on a dark plate, or place on dark artboard
- Cutout (black) on dark: nearly invisible — expected before bake
- After bake: silhouette must be the target color, transparent outside
- Mask path: silhouette visible, not a solid square

## SVG (optional, later)

- Trace only if editable vectors are required (`potrace` / `vtracer`)
- Insert via `figma.createNodeFromSvg(svgString)` — not `upload_assets`
- Large path strings are painful in agent/`use_figma` payloads; keep SVG small or prefer flat bake / mask

## Lessons

1. Figma MCP has no Remove BG / Image Trace
2. Final logos after invert/recolor → **flat IMAGE rect**, not mask frame
3. Live recolor without re-export → ALPHA mask + solid (mask first)
4. Mask order wrong → solid square; swap so mask is first child
5. `upload_assets` ≠ SVG; vectors only through `createNodeFromSvg`
6. White flat logos need a dark preview plate on the canvas or they look “missing”
