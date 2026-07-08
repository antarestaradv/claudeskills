# Document Structure & Build Skeleton

## Standard section pattern (adapt per SOP)

Every host SOP follows this skeleton so the family looks consistent:

1. **Tujuan & Ruang Lingkup** — bullets for tujuan; one paragraph for ruang lingkup (state L/P + hijab coverage).
2. **Prinsip** — 3–4 lettered principles (A/B/C/D) via `zoneHeader("A", title, ORANGE)` + a paragraph each. These are the "why it's different for live" rules (camera washes color, must last the session, product is the star).
3. **Core system** — the heart of the SOP:
   - Makeup: 2 levels (Natural Glam = default, Bold = special) + SOP per face zone (skincare → base → alis → mata → pipi → hidung → bibir → finishing). Each zone: `zoneHeader(num,title,zoneColor)` → Deskripsi look → Tujuan → Langkah (numbered) → `noteBox("STANDAR & LARANGAN", [✓ Standar, ✗ Hindari])`.
   - Outfit: layering system (infographic) + item catalog table + color palette (infographic) + recommended sets (photo + composition) + outfit anatomy (annotated photos + legend).
4. **Tabel pendukung** — kit/produk, timing, item catalog (use `table(rows, colWidths)`).
5. **Referensi Visual** — legend table (zone colors) + annotated photos and/or multi-angle chart, with captions.
6. **Do's & Don'ts** — `dosDonts([[do,dont],...])`.
7. **Checklist Sebelum Live** — `checklist([...])`.
8. **Per Gender** — Laki-laki / Perempuan (+ khusus hijab). If source lacks photos for one, add a `noteBox("STATUS DOKUMEN", [...])` placeholder and flag it.
9. **Footer line** — italic "Living document. Revisi mengikuti ...".

## Build-script skeleton (edit and run with node)

```js
const H = require("./docx_helpers");
const { SP, lbl } = H;
const Z = H.ZONE_MAKEUP; // or H.ZONE_OUTFIT
const c = [];

// COVER
c.push(...H.cover(
  "SOP <NAMA> HOST LIVESTREAMING",
  "Panduan <...> Host untuk Sesi Live Selling",
  "Versi 1.0  •  Host Live Antarestar (L/P)",
  ["Baris intro 1.", "Baris intro 2."]
));
c.push(H.pageBreak());

// 1. TUJUAN
c.push(H.h1("1. Tujuan & Ruang Lingkup"));
c.push(H.h3("Tujuan"));
c.push(H.bullet("..."));
c.push(H.h3("Ruang Lingkup"));
c.push(H.p([ SP("Berlaku untuk seluruh host live Antarestar, "), lbl("laki-laki & perempuan (termasuk berhijab)"), SP(".") ]));

// 2. PRINSIP
c.push(H.h1("2. Prinsip ..."));
c.push(H.zoneHeader("A","Judul prinsip", H.T.ORANGE));
c.push(H.p("..."));

// 3. CORE — example zone (makeup)
c.push(H.zoneHeader("1","BASE / COMPLEXION", Z.base));
c.push(H.p([ lbl("Deskripsi look: "), SP("...") ]));
c.push(H.p([ lbl("Tujuan: "), SP("...") ]));
c.push(H.p([ lbl("Langkah: ") ]));
c.push(H.num("Langkah satu.", "n1"));   // each list uses a fresh ref n1..n30 to restart numbering
c.push(H.num("Langkah dua.", "n1"));
c.push(H.noteBox("STANDAR & LARANGAN", [
  [ lbl("\u2713 Standar: ", Z.base), SP("...") ],
  [ lbl("\u2717 Hindari: ", H.T.RED), SP("...") ],
], H.T.LIGHT, Z.base));

// 4. TABLE
c.push(H.table([
  ["Kolom A","Kolom B"],
  ["isi","isi"],
], [3000, 6360]));   // widths must sum to 9360 (content width)

// 5. VISUAL — legend + image
c.push(...H.imageCentered("annot.jpg", 200, 345, "jpg", "Referensi A — frontal"));

// 6. DO/DON'T
c.push(H.h1("8. Do\u2019s & Don\u2019ts"));
c.push(H.dosDonts([["lakukan ini","hindari ini"]]));

// 7. CHECKLIST
c.push(H.h1("9. Checklist Sebelum Live"));
c.push(...H.checklist(["item 1","item 2"]));

H.save(H.buildDoc(c, { title:"SOP <Nama> Host", headerRight:"SOP <Nama> Host Livestreaming", version:"1.0" }),
       "/mnt/user-data/outputs/SOP_<Nama>_Host_Antarestar.docx");
```

## Image sizing cheatsheet

- Content width = 9360 DXA ≈ 624 px. Full-width infographic/strip: width ≈ 640, height = 640 / aspect.
- Portrait photo cards (sets/refs): width ≈ 140–200 px, height = width / aspect.
- Always `view` the rendered PNG/JPG before embedding; re-tune annotation pins for 3/4-turned faces.

## QC loop (always do before shipping)

```bash
python /mnt/skills/public/docx/scripts/office/validate.py OUT.docx        # must PASS
python /mnt/skills/public/docx/scripts/office/soffice.py --headless --convert-to pdf OUT.docx
pdftoppm -jpeg -r 88 OUT.pdf q && view the key pages                       # fix layout/overlaps
```

Common fixes: caption strips covered by figures → draw captions last; row labels overlapping → increase vertical spacing; unicode glyphs (✓ ✗ ★) render as boxes in cairosvg → use ASCII words or drawn shapes instead.
