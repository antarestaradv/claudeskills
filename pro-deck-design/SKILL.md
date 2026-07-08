---
name: pro-deck-design
description: Build agency-grade decks, slides, pitch decks, and one-pagers from a two-theme house-style system. `brand-consulting` (consulting tab-nav structure in brand palette + casual gw/lo voice, with icon-headed cards, status-pill data tables, do/don't rows, numbered-step paragraphs, metric+subcard, outcome/window footer boxes — default for internal strategy/diagnosis/report decks) and `bold-brand` (brand colors, angled header, navy cards, icon badges, statement slides — rally/CEO-message look). Palette swaps for any brand (Antarestar, Nelafa, Kavela, Marui, generic). Both enforce filled-canvas density, large type, substance-rich cards (never title-only), and an icon on every section header / explanatory block. Use WHENEVER the user wants to create, "bikin", or restyle ANY deck, presentation, pitch/strategy/CEO/board/diagnosis deck, marketing plan, report, or single slide — incl. "bikinin deck/slide/PPT", "bikin presentasi", or pasting content into slides. Match reference quality, not a generic template.
---

# Pro Deck Design

Produces decks at agency/consulting quality as self-contained HTML (16:9) rendered to PNG slides + a print-ready PDF — the same format the reference decks ship in. The look is driven by **themes** (palette + type + persistent chrome) applied to a shared **archetype** library, so the same engine produces a clean consulting report or a bold internal-rally deck without looking like a default Office template.

## Read the system first (always)
1. `references/themes.md` — the two theme presets (`brand-consulting`, `bold-brand`), their tokens + structural signatures, brand-palette swaps, and how to choose. **Pick the theme before building.**
2. `references/slide-archetypes.md` — the layout catalog (A–N bold-brand, V–Z brand-consulting, P–U portable re-skinnable layouts). Pick by the shape of the idea.
3. `references/engineering.md` — canvas, type scale, icon system, the Playwright render/export pipeline, photos, handoff.

Templates (copy, don't rebuild CSS):
- `assets/theme-bold-antarestar.html` — angled header, mountain watermark, navy cards, icon rows, statement divider, process flow.
- `assets/theme-brand-consulting.html` — **consulting structure + Antarestar palette + casual gw/lo voice** (the GMV-Max-diagnosis look). Ships the status-pill data table, do/don't rows, numbered-step paragraphs, metric+nested-subcard, and paired outcome/window footer boxes. **Default for Faiz's internal strategy/diagnosis decks.**

## Workflow
1. **Pick the theme.** From the brief decide `brand-consulting` (strategy/diagnosis/report — the default) vs `bold-brand` (rally/CEO-message/manifesto); themes.md has the decision rule. For an external/neutral client, use brand-consulting with the generic-corporate palette swap. If a specific brand is named, pick the closest theme and note the palette swap. State the choice in one line; only ask if genuinely ambiguous.
2. **Outline the spine** — a short slide list, each mapped to an archetype by the *shape of the idea* (overview→Q, SWOT→R, pipeline→S/E, comparison→F, big number→I/U, photos→L, emotional beat→D). Don't force everything into cards.
3. **Copy the theme template**, duplicate the matching `<section class="slide">` block per slide, fill content. Keep the persistent chrome identical on every content slide; edit the footer/brand tokens once.
4. **Apply voice**: keyword highlights in the accent color, ≤9-word titles, one idea per slide, a takeaway line where it helps. Bilingual EN+ID where the deck calls for it.
5. **Render** to PNG (+PDF) with the Playwright snippet in engineering.md.
6. **Present** the PNGs inline + the PDF (first) and editable HTML, then ask what to tune.

## Guardrails (don't drift)
- 16:9 only; two colors carry the design; a third color must mean alert/positive, never decoration.
- Keep the theme's persistent chrome on every content slide (brand-consulting: rail+brandmark+tabs+footer; bold-brand: angled header+footer). Covers/dividers may drop it but keep the footer.
- White-line-on-badge icons only — no flat clip-art.
- One idea per slide; lead with the takeaway.
- If a slide starts looking like a generic template, stop and re-anchor to themes.md + slide-archetypes.md.

### Density, type & substance (the three failure modes — enforce every slide)
1. **Fill the canvas.** No block of content stranded in the vertical middle with dead space above/below. The body region spans header→footer as a flex column; the main block takes `flex:1`; cards/columns stretch to equal height; flow rows are vertically centered with an explainer/banner using the bottom third. Aim ~85–90% of the body filled; <70% means the content is too thin — enrich, don't whitespace-pad. (Full rules: engineering.md §Density.)
2. **Type runs large.** Body 18–21px (never <17px on a content slide), captions 16–18px, card titles 25–36px, number callouts 24–34px. If text feels safe-small, bump it. (engineering.md §Type scale.)
3. **No title-only cards.** Every card = title + one supporting line + optional accent micro-stat; every icon/pillar = badge + label + caption; every flow node = badge + label + caption. Use a real number wherever one exists. (slide-archetypes.md §Substance per card.)
The shipped templates already encode all three — copy them as-is and keep the shape; don't strip cards back to bare headlines or push content to the middle.
