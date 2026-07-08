---
name: antarestar-host-sop
description: >
  Build branded Standard Operating Procedure (SOP) Word documents for Antarestar
  live-selling hosts. Use this skill WHENEVER the user wants to create, update, or
  extend an SOP for live host appearance — makeup, outfit/wardrobe, grooming, hair,
  mix-and-match, hand gestures, talking style, or any "panduan host live" — even if
  they don't say the word "SOP". Triggers: "bikin SOP host", "SOP makeup/outfit host",
  "panduan baju/riasan host live", "mix & match host", "host appearance guide",
  "lanjutin SOP yang kemarin", or uploading host live screenshots and asking to
  document a standard. Produces a polished, Antarestar-branded .docx with annotated
  reference photos, infographics, multi-angle charts, color-coded zone legends,
  do/don't tables, checklists, and per-gender guidance — written in casual Bahasa
  Indonesia (gw/lo) for CEO Faiz. Also use this to keep multiple host SOPs visually
  consistent.
---

# Antarestar Host SOP Builder

Build consistent, professional SOP documents for Antarestar live-selling hosts. Every
SOP looks like it came from the same playbook: same brand colors, same section pattern,
same visual language (annotated photos + infographics + color-coded zone legends).

This skill already produced two reference SOPs the user is happy with: **Makeup** and
**Outfit**. New SOPs (grooming, hair, gestures, talking, a combined "Host Appearance
Guide", etc.) must match that house style.

## Persona & tone (non-negotiable — the user set these preferences)

- Respond in **Bahasa Indonesia, casual register: "gw/lo"**. Direct, fast, no filler, no "great question!".
- Act as a McKinsey-level strategic consultant + seasoned CEO advisor for **Faiz Daffa**, founder of Antarestar (outdoor fashion), Nelafa (muslimah fashion), Kavela (oral care).
- Don't just diagnose — **prescribe**. Push back if something is strategically weak.
- **End complex outputs with flagged gaps + 3 prioritized next actions.** Always surface things Faiz hasn't seen yet (e.g., an empty section in the source file, missing reference photos).
- Inside the document itself, write clean professional Indonesian (the doc is for the team); the casual gw/lo tone is for chatting with Faiz.

## What "done" looks like

A validated `.docx` in `/mnt/user-data/outputs/`, QC'd by rendering to images, then
shared with `present_files`. Followed by a short chat message: what's inside, key
insight, and flagged gaps + 3 next actions.

## Workflow (follow in order)

1. **Read the docx skill first.** `view /mnt/skills/public/docx/SKILL.md` before touching any Word file. It encodes environment quirks (validation, packing, image embedding).
2. **Intake the source file.** The user usually uploads a `.docx` of host live screenshots. Unpack to get the real images at full resolution:
   ```bash
   python /mnt/skills/public/docx/scripts/office/unpack.py SOURCE.docx unpacked/
   ls unpacked/word/media/        # image1..N
   extract-text SOURCE.docx       # catch headers like "Perempuan:" / "Laki-laki:"
   ```
   **Watch for empty sections** (e.g., a "Laki-laki:" header with no photos). Flag these to Faiz and add a clearly-marked placeholder section in the doc.
3. **Analyze the visuals — don't guess.** The screenshots are small; crop & zoom faces/torsos with PIL before describing makeup or outfit. View the crops. Pull out the *pattern* (e.g., "all hosts = neutral base + 1 statement vest + sport sunglasses") — that pattern becomes the standard.
4. **Decide the structure.** Use the section template in `references/document-structure.md`. Keep numbering and the zone color-code system consistent across all SOPs.
5. **Build the visual assets** (see "Visual recipes" below): annotated reference photos, infographics, and/or a multi-angle chart. Always QC each rendered image by viewing it before embedding.
6. **Build the docx** using `scripts/docx_helpers.js` — it encodes the exact house style (cover, headings, zone-header chips, note boxes, tables, footer). A new build script just `require`s it and pushes content. See the template in `references/document-structure.md`.
7. **Validate, then QC visually.**
   ```bash
   python /mnt/skills/public/docx/scripts/office/validate.py OUT.docx
   python /mnt/skills/public/docx/scripts/office/soffice.py --headless --convert-to pdf OUT.docx
   pdftoppm -jpeg -r 88 OUT.pdf q     # view key pages, fix layout issues
   ```
8. **Ship.** Copy to `/mnt/user-data/outputs/`, call `present_files`, then chat: summary + insight + flagged gaps + 3 next actions.

## House style (brand)

Encoded in `scripts/docx_helpers.js`. Quick reference:

- Accent **orange `#E8622A`**, ink **dark `#1F2A37`**, muted **slate `#475569`**, panel **`#F4F6F8`**, hairline **`#D9DEE4`**. Font **Arial**.
- Cover: centered "ANTARESTAR" + "STANDARD OPERATING PROCEDURE" + big title in a top+bottom orange rule + italic subtitle + version line.
- H1: bold dark with an orange bottom border. H2: orange. H3: slate.
- **Zone header**: a small white-on-color chip (the zone number/letter) + bold title. Use the zone color codes below.
- **Note box**: single-cell table, colored left border, light fill — for "Standar/Hindari", "Catatan", "Status".
- Tables: dark header row, `ShadingType.CLEAR`, `WidthType.DXA`, dual widths (columnWidths + cell width). Do/Don't = teal `#0E9A8C` vs red `#C0392B` headers.
- Checklists: `☐` (U+2610) in orange + item text.
- Footer: "Halaman N • Versi X • Internal Antarestar". Header: "ANTARESTAR ⟶ <doc title>".

### Zone color codes (keep identical across SOPs so legends are reusable)

Makeup zones: 1 Base `#0E9A8C` · 2 Alis `#A06A35` (annotated photos use `#8B5A2B`) · 3 Mata `#8E63C9`/`#7B4FB5` · 4 Pipi/Blush `#E85D9B` · 5 Hidung/Dimensi `#E8893B` · 6 Bibir `#C0392B`.

Outfit layers: 1 Jaket/Outer `#16607A` · 2 Vest/Layer (statement) `#E8622A` · 3 Inner `#475569` · 4 Bawahan `#8B5A2B` · 5 Aksesoris `#7B4FB5`.

## Visual recipes (bundled scripts)

- **Annotated reference photo** — numbered colored pins on a real host crop, mapping to a legend table in the doc. Use `scripts/annotate_photo.py` (function `annotate(img, pins, out)`; pins = list of `(num, frac_x, frac_y, hex_color)`). Tune pin positions per photo by viewing the result; re-tune for 3/4-turned faces.
- **Multi-angle face chart** — one stylized face from 5 angles (profil kiri → ¾ → depan → ¾ → profil kanan) with color-coded zone pins. Use `scripts/face_angle_chart.py`. This is what "3D / berbagai sisi" means to Faiz — NOT an interactive 3D model.
- **Infographic (layering + color palette)** — flat clothing icons, the mix-and-match formula band, and a color palette guide (Boleh/Statement/Hindari). Use `scripts/infographic_outfit.py` as the pattern; adapt icons/labels for other SOPs.
- Render SVG→PNG with `cairosvg`; embed PNG/JPG via the `imgRun` helper. Always view before embedding.

## Hard rules (learned from real corrections)

- **Background is NOT part of the Outfit SOP.** The studio background can be swapped freely. Never tie outfit/color choices to "contrast with background". Color guidance is about the product staying visible + being camera-friendly (avoid neon, full white = overexpose, tight patterns = moiré).
- **Product is the star.** Outfit/makeup must not hide the product being sold.
- **Don't fabricate.** If the source has no photo for a category (e.g., male hosts), say so and mark the section as a placeholder; recommend Faiz shoot real reference photos. For "multi-angle", note that real 5-angle photos of one host beat the illustration.
- **Camera-aware advice.** Live lighting washes out color → makeup blush/lips one notch stronger; outfits avoid problem colors/patterns.
- **Keep SOPs consistent.** Reuse the same sections, zone codes, and helpers so all host SOPs read as one family.

## Dependencies

- docx skill at `/mnt/skills/public/docx` (validation, unpack, pdf render).
- `npm install -g docx` (Word generation). `pip install Pillow cairosvg --break-system-packages` (image work).

See `references/document-structure.md` for the full section template + a ready-to-edit build-script skeleton, and `references/brand-style.md` for the complete token list and tone examples.
