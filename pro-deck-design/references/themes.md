# Themes

A theme = a color/type/structure preset. **Pick the theme first**, then build slides from the archetypes. Each theme has a ready template in `assets/` — copy that file and edit. Never mix two themes in one deck.

How to choose (two themes):
- **Internal strategy / analysis / diagnosis / structured report (tab-nav, tables, cards) in brand colors with casual gw/lo voice** → `brand-consulting`. **The default** for Faiz's decks. For an external/neutral client, swap the palette to "generic corporate" (§3).
- **Internal rally, CEO direction/message, town hall, manifesto, hype/marketing, bold single-message slides** → `bold-brand` (angled brand header, statement dividers).

If unsure, ask one line: "Brand-consulting (struktur tab/tabel/kartu, analitis) atau bold-brand (header miring, statement gede)?" Default to `brand-consulting`.

---

## 1. Theme: `bold-brand` — template `assets/theme-bold-antarestar.html`
The Antarestar internal-direction look: high-contrast, motivational, one big idea per slide.

```css
--navy:#0B3742; --navy-2:#0E2A38;
--orange:#F04700; --orange-deep:#DE3500;
--red:#ED1C24; --green:#5FB52B; --cream:#FCEBE1;
--ink:#16252B; --muted:#5B6B71; --light:#ECECEA;
```
Fonts: **Montserrat** (800–900) headings, **Poppins** body.
Structural signatures:
- **Angled header bar**: orange-gradient left (deck-name kicker) interlocking with navy right (brand wordmark) at a diagonal clip.
- **Mountain watermark** backdrop on content slides; **full-orange** gradient on dividers/statements with white flowing-line decoration.
- **Pill section titles** (navy outline stadium), **navy cards** with **orange white-line icon badges**, **bottom takeaway banner** (navy/orange + orange tag).
- **Footer**: centered `© 2026 PT. Antarestar Kreatifindo • All Rights reserved` (set via `--foot`).
Best archetypes: icon-row, navy-cards-grid, statement-divider, process-flow, VS-compare, X-formula, numbered-cards, north-star.

---

## 2. Theme: `brand-consulting` — template `assets/theme-brand-consulting.html`
The internal-strategy look: consulting **structure** (left rail + tab-nav + page title + header-bar cards + confidential footer) carrying the **brand palette** (Antarestar navy + orange) and a **casual gw/lo Bahasa Indonesia voice**. This is the format Faiz actually uses for diagnosis/fix decks (e.g. the GMV Max audience-pool playbook). Highest-density of the three themes — built to carry tables, verdict chips, do/don't logic, and outcome boxes without feeling busy.

```css
--navy:#1A294D;     /* rail, active tab, table head, step badges, dark boxes, titles */
--navy-2:#253968;   /* right header bar */
--orange:#E27336;   /* left header bars, subtitle kicker, X badge, accent */
--amber:#ECA651;    /* secondary header bars, FLAT/neutral pill */
--green:#3E9B55;    /* success outcome / good verdict */
--red:#C65048;      /* alert verdict text */
--pill-red:#F6E1E0; --pill-amber:#F6E6C9;   /* status-chip backgrounds */
--tab-off:#C8CCD3;
```
Fonts: **Poppins** (800–900) headings, **Lato** body.
Structural signatures (all required on content slides):
- **Left brand rail**: 50px navy bar, rotated full company name (`PT ANTARESTAR GLOBAL KREATIFINDO`).
- **Top tab navigation** = the 6-section map (e.g. Diagnosis · Root Cause · The Fix · Eksekusi · Metrik & Target · Risiko); active tab navy, rest grey. Same tabs every slide.
- **Big navy title (≤1 line) + orange kicker subtitle** directly under it.
- **Two header-bar cards** side by side: orange/amber/navy header strip on a white rounded card. Left card usually the data/mechanism, right card the explanation/metric.
- **Confidential footer** bottom-right (`Antarestar · Internal Commercial · Strictly confidential`).
- Background: light blue-white with faint diagonal streaks.
Signature components (see slide-archetypes.md V–Z): status-pill data table, do/don't rows, nested sub-card, bottom callout strip, paired outcome/window footer boxes, numbered-step-with-paragraph.
Voice: casual gw/lo, keyword bolded in navy, verdicts colored (green good / red bad). Big readable body (16–20px) — never bullet-only.

---

## 3. Brand variants (swap palette on either theme)
The structure stays; only tokens change. Confirm exact brand hex if not given.

| Brand | Swap to | Notes |
|---|---|---|
| **Antarestar** | orange `#F04700` + navy `#0B3742` | `bold-brand` (rally) / `brand-consulting` `#E27336`+`#1A294D` (strategy) |
| **Nelafa** (muslimah fashion) | brand color + keep a deep neutral | softer/elegant; optional elegant serif display |
| **Kavela** (oral care) | mint/teal `#2BC4B6` + clean navy | fresh/clinical, lighter |
| **Marui** (holding) | navy/teal + yellow·pink·cyan logo dots | "Move Fast, Empower People"; photo-overlay covers |
| **Gendes** (Marui brand) | magenta `#EC3B83` + cyan `#39C0DC` | playful rounded display; white-outline "sticker" cover text |
| **Generic corporate** | one primary + one accent on `consulting` | safest default for unknown clients |

To re-theme: copy the chosen template, replace the `:root` token values, swap the heading/body font links, and update the footer text. Keep all structure/markup intact.

## 4. Hard rules (all themes)
1. 16:9 only. Canvas 1280×720 (×2 device scale on export) or 1920×1080.
2. Two colors carry the design (primary + accent). A third color must mean something (alert/positive), never decoration.
3. Content slides keep the theme's persistent chrome every time (brand-consulting: rail+brandmark+tabs+footer; bold-brand: angled header+footer). Covers/dividers may drop it but keep the footer.
4. White-line-on-colored-badge icons only (Lucide / inline SVG). No flat clip-art.
5. One idea per slide; lead with the takeaway.
6. Match the reference quality — if a slide drifts toward a generic Office template, re-anchor to the theme + archetype.
