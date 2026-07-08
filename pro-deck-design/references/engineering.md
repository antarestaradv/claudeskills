# Engineering (theme-agnostic)

The shared mechanics every deck uses, regardless of theme. Read `themes.md` for palettes/structure and `slide-archetypes.md` for layouts.

## Canvas
- 16:9 only. Default `.slide` = **1280×720**; render at `device_scale_factor=2` for retina. Use 1920×1080 only if asked.
- One `<section class="slide">` per slide. The template's `@media print` + `@page` rules already make the PDF one-slide-per-page with full backgrounds.

## Type scale (at 1280×720) — bigger is the default
This is a full-screen canvas, not a paper memo. Err large. Minimums below are floors, not targets.
- Cover hero: 92–104px / 800–900
- Page title (consulting) / pill title (bold): 44–52px / 800
- Section header bar: 24–30px / 700; card/quadrant title: 25–36px / 800
- **Body / description: 18–21px / 400–700** (never below 17px on a content slide)
- Supporting caption under an icon/label: 16–18px
- Micro-stat / number callout inside a card: 24–34px / 900, accent color
- Footnote / footer: 13px
Headings are the theme's display font; body is the theme's body font. Keep titles ≤9 words; push detail to captions. If text feels safe-small, it is too small — bump it.

## Density — fill the canvas, don't float content in the middle
The #1 quality failure is a short block of content stranded in the vertical center with dead space above and below. Prevent it:
- **Make the body region claim the whole slide.** Put body content in a flex column that spans from just under the header/title to just above the footer (bold-brand: `.body-pad{top:108px;bottom:64px;display:flex;flex-direction:column}`; brand-consulting: `.bodyzone{top:170px;bottom:34px}`). Then let the main block take `flex:1`.
- **Cards/columns stretch to equal height** (`align-items:stretch`, card `flex:1`, or a grid whose children are `height:100%`) so a 2×2 or 2-column layout reaches the bottom instead of hugging the top.
- **A flow/icon row is vertically centered** inside the leftover space (`justify-content:center`), with an explainer card or takeaway banner below to use the bottom third — never a lone thin line mid-slide.
- Target ~85–90% of the body region filled. If a slide looks <70% full, the content is too thin: enlarge type, add the support line/stat each card should have, or merge it with another slide. Don't pad with whitespace.
- Margins: keep ~56–60px side gutters; the top of the body should sit close under the title/header (≤24px gap), not 120–150px below it.

## Icon system
White line icons on colored badges — never flat clip-art. Use **Lucide** via CDN (`<i data-lucide="name"></i>` then `lucide.createIcons()`), or inline `<svg>` with `stroke:#fff; stroke-width:1.6; fill:none`. Common names: `users, user-round, brain, trending-up, bar-chart-3, target, star, shopping-cart, building-2, truck, megaphone, warehouse, settings, pen-tool, map-pin, hand-coins, sparkles, tag, layout-grid, refresh-cw, shield-check, clipboard-check, alert-triangle, rocket, gift`.
Keep one badge shape per group; contrast shape only to mark a special node (e.g. the result step).

**Put an icon on anything you explain.** Visuals make content scannable, so every section-header bar, card title, numbered step, do/don't row, callout, and key concept gets a small leading white-line icon badge — don't leave explanatory text bare. brand-consulting ships this: icon inside each `barhead` (e.g. `activity`/`help-circle`/`list-checks`/`gauge`), an icon chip (`.pchip`) leading each narrative paragraph, and a brand mark (`mountain` star in the rail). Match the icon to the meaning (data→`activity/bar-chart-3`, why→`help-circle`, steps→`list-checks`, metric→`gauge`, harvest→`zap`, pool→`waves`, win→`check`, wrong→`x`, warning→`alert-triangle`). One icon per block — don't litter.

**Brand mark / logo:** drop a small brand mark (icon in a rounded accent square, or the user's logo file) top of the rail (brand-consulting) or top-left of the cover. Ask for the real logo if the deck is external; otherwise the icon mark is fine.

## Highlighting
Bold the keyword and/or color it in the theme accent inside body copy — never color a whole sentence. Use the alert color only for genuine warnings, the positive color only for wins.

## Render pipeline (Playwright + Chromium, available here)
```python
from playwright.sync_api import sync_playwright
OUT = "/mnt/user-data/outputs"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width":1280,"height":720}, device_scale_factor=2)
    pg.goto("file:///abs/path/deck.html")
    pg.wait_for_timeout(1500)                 # let fonts + Lucide icons load (else icons = empty boxes)
    for i, s in enumerate(pg.query_selector_all(".slide")):
        s.screenshot(path=f"{OUT}/slide_{i+1:02d}.png")
    pg.pdf(path=f"{OUT}/deck.pdf", width="1280px", height="720px", print_background=True)
    b.close()
```
- Always `wait_for_timeout` ≥1.2s before capture.
- If the Lucide/Fonts CDN is blocked, embed inline SVG icons and a system-font fallback stack; keep the same wrappers so layout is unaffected.

## Photos
Covers/galleries needing real images: ask the user for the file/URL, or use a neutral placeholder block (`background:#cfcfcf` + the `PHOTO_URL_HERE` token in the templates) and tell them where to drop it. Never fabricate brand photography. Preserve framing (angled `clip-path` seam for bold-brand covers; bordered rectangle for consulting covers).

## Output & handoff
Save `.html` + PNG slides + `deck.pdf` to `/mnt/user-data/outputs`, then `present_files` with the **PDF first** (most useful), then the HTML (editable source for re-rendering or print-to-PDF by the user).

## Canva path (optional)
The user has Canva connected. If they explicitly want the deck *inside Canva* to hand-edit, generate via the Canva tools — but accept that Canva won't reproduce the exact rails/tabs/angled-headers/badges. Default to the HTML pipeline for fidelity; offer Canva only for in-Canva editing.
