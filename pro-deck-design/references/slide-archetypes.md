# Slide Archetypes

A catalog of recurring layouts. Pick the archetype that fits the *shape of the idea* (not the topic), then fill it. Archetypes are grouped by theme affinity — but most are portable; re-theme by swapping tokens.

- **Sections A–N** = `bold-brand` theme. Pre-built ones (✅) live in `assets/theme-bold-antarestar.html`.
- **Sections V–Z** = `brand-consulting` theme. Pre-built ones (✅) live in `assets/theme-brand-consulting.html`.
- **Sections P–U** = **portable layouts** (originally the retired consulting theme). No ready template — re-skin to your theme by swapping tokens to the `brand-consulting` palette (navy `#1A294D` + orange `#E27336`).

Copy the matching `<section class="slide">` block from the template and edit it. The rest are described precisely enough to build from the same tokens. Match the *shape of the idea* to the archetype — don't force everything into cards.

---

## bold-brand archetypes (A–N)

---

## A. Cover ✅ (template slide 1)
Big stacked hero title + brand + tagline. Two cover styles:
- **Angled split**: orange gradient panel left + photo panel right, diagonal `clip-path` seam, halftone dot cluster on the seam, chevrons, "Let's Go Out" navy badge bottom-right. (CEO Direction cover)
- **Full-photo overlay**: full-bleed photo with a teal→transparent gradient on the left third, white logo top-left, huge white title. (Marui TownHall cover)
Use for: deck opener only.

## B. Content header + icon row ✅ (template slide 2)
Header bar → centered pill title → 3 (or 5) centered columns, each = orange circle badge + bold label (+ optional caption).
Use for: "3 pillars", "5 steps of a mindset", before/after value sets. (CEO Statement, Execute Fast, Affiliate Community Loop, What Success Looks Like)

## C. Navy cards grid ✅ (template slide 3)
2×2 (or 3-col) navy cards, each with an orange badge to its left or on top, + bottom KEY-LESSON banner.
Use for: lists of findings/principles where each needs a line of explanation. (What We Learned, Empower People, Core Focus 2026)

## D. Full-orange statement / divider ✅ (template slide 4)
Full orange gradient, white flowing lines, centered logo, one big white box with huge italic punch line (red or navy).
Use for: emotional beats / section breaks. (BUSINESS IS ALL ABOUT PEOPLE!, SIAP SALAH!!!!, closing manifesto). The closing variant skips the white box and sets multi-line italic white text directly on orange.

## E. Process flow ✅ (template slide 5)
Header → pill title → horizontal row of 3–4 circle badges joined by `chevron-right`, each with label + caption, + bottom banner. First node can be navy (anchor), last can be orange squircle (result).
Use for: pipelines, funnels, cause→effect chains. (KOL Marketing Brand→KOL→Trust→Conversion, Purchasing FORECAST→PO→STOCK→SALES, Live Streaming, Market Insight→Launch)

---

## F. Two-column compare (navy vs orange + VS)
Two big rounded panels side by side: left navy "current/wrong", right orange "target/right", a navy circle **VS** badge straddling the gap. Each panel: icon + big label + sub-label. Bottom warning banner.
Use for: state-shift framing. (IT & DATA "SISTEM ADA" vs "SISTEM AKTIF")
Variant — **Needed vs Blocking**: two outlined cards, left lists green-check rows, right lists orange-prohibit rows. (Middle Leader 2026, B2B Excellence)

## G. X-formula (A × B = C)
Three navy boxes with orange operator glyphs (`×`, `=`) between them; top of each box an orange circle icon breaking the border; bottom banner with the consequence.
Use for: multiplier logic. (OPERATIONAL: ERROR KECIL × VOLUME BESAR = KERUGIAN BESAR)

## H. Numbered cards (ghost 01/02/03)
Row of navy cards, each with a large faint ghost number in the corner, an orange squircle icon, bold title + caption. Optional row of small navy "anti-pattern" chips above. 
Use for: ordered priorities / mandates. (Warehouse Excellence 01-02-03)

## I. North-star / KPI hero
Left: big outline line-art illustration (chart/coins). Right: solid pill label ("PROFIT STRATEGY: BALANCED") + two huge stat lines with orange numbers ("TARGET GMV **200M**") + 2–3 driver rows (orange squircle icon + navy bar: label left, caption right in orange).
Use for: the headline target slide. (NORTH STAR 2026)

## J. Two-panel focus (FOKUS vs PRINSIP)
Two large outlined rounded panels, each titled with an emoji/3D icon + heading (one navy heading, one orange), each holding 3 pill-rows (badge + title + caption). Left panel = navy rows, right = orange rows.
Use for: "main focus / execution principle" pairings. (Sales Online slides)

## K. Data / table slide
Header → pill title "...Track Base" → real data table or chart screenshots placed on white cards. Headers in navy with white text, alternating row tint, conditional-format cells (red/green) allowed since it's data. Keep chrome minimal; the data is the hero.
Use for: dashboards, performance tables, P&L. (Company Preview, Marketing Performance Track Base, Monitoring System)

## L. Photo grid / gallery
Header → pill title → grid of photos in white frames with bold navy captions underneath, on the mountain watermark. Mix 1-up and 3-up frames.
Use for: facility tours, event recaps, live-room showcases. (Our Reflection, Brand Activation, Beyond Livestreaming)

## M. Milestone timeline
Dark navy bg, ascending stair of year flags (2024→2028) as folded-ribbon banners in alternating brand colors, each with a bullet list, connected by a dotted rising path with colored nodes; faint dot-grid + orange wave decoration.
Use for: multi-year roadmaps. (Antarestar Group Milestone 2025-2030)

## N. Split context (orange panel + white data)
Header → left ~58% orange panel with 3 icon+title+caption rows on white floating cards; right ~42% white with a "GROWTH PATH" label and a rising arrow connecting two big targets (2025 → 2026).
Use for: narrative context + a single climbing metric. (CEO Context)

---

---

## portable layouts (P–U) — re-skin to brand-consulting/bold-brand

These are theme-agnostic layout patterns (no shipped template). Build them inside the `brand-consulting` chrome (rail + brandmark + tab-nav + page title + footer) using its palette, or adapt to `bold-brand`. Originally the consulting theme; kept because the *shapes* are reusable.

## Q. Tab-nav content: header-bar cards (re-skin to brand-consulting)
Two-column body of white cards, each topped by a colored header strip: blue for neutral ("Overview"), bright-blue for callouts ("Current Milestone", "Important Metrics" → can hold a 2-col table), teal for positive. Dashed-border box for "Product Portfolio / inventory".
Use for: company/overview slides, "X at a glance", any block-of-blocks content. This is the consulting workhorse layout.

## R. SWOT (2×2 quadrant) (re-skin to brand-consulting)
Four equal panels: Strength=primary navy, Weakness=teal, Opportunity=teal, Threat=primary navy. Each = bold white quadrant title + a white inner card with 1–3 bold-keyword bullets.
Use for: SWOT, 2×2 matrices, BCG-style quadrants, before/after pairs.

## S. Horizontal workflow (Start → … → Finish) (re-skin to brand-consulting)
A horizontal line with a navy node at each end ("Start"/"Finish") and a row of teal circle icon-badges + labels between them, joined by thin connector lines. Optional explainer card below.
Use for: value chains, process pipelines, journeys with many (5–8) steps. (Raw Material → Designer → Maklon → Gudang → Promotion → Logistics → Customer Feedback)

## T. Target-audience infographic + sidebar (re-skin to brand-consulting)
Left: teal "Target Audience" header + stacked bordered rows (teal icon circle + label + accent-colored value: Gender / Age / Location / Spending / Interest). Right: navy "Unique Selling Proposition" header + navy icon circles next to bold-keyword USP lines.
Use for: persona/ICP slides, attribute lists, "who + why us".

## U. Metrics table / data card
A bright-blue header bar + white card holding a clean 2-column table (label | value) or a chart screenshot. Navy header row, 1px row separators, no heavy gridlines. Conditional red/green cells allowed (it's data).
Use for: KPI tables, P&L, performance summaries, milestone metrics.

---

---

## brand-consulting archetypes (V–Z)

Theme `brand-consulting` — consulting structure + brand palette + casual voice. Both ship in `assets/theme-brand-consulting.html` (slide 1 = diagnosis, slide 2 = fix). Copy those blocks. All share chrome: **navy rail (full company name) + 6-tab nav + navy title + orange kicker subtitle + confidential footer**, and a two-card body (`barhead` strip + white card).

## V. Status-pill data table ✅ (template slide 1, left)
A real table (`Sinyal | Kondisi | Baca`) with a navy header row, zebra rows, and a **verdict column rendered as colored stadium pills** — amber pill for neutral/flat, red pill for negative (JENUH/MAHAL/EROSI…). Ends with a bottom **callout strip** ("Pola: …") summarizing the pattern.
Use for: diagnosis grids, signal scans, audits where each row earns a one-word verdict. The pills do the "so what" at a glance.

## W. Narrative + do/don't ✅ (template slide 1, right)
A white card: 2 short explanatory paragraphs (with an analogy), a hairline, then two **do/don't rows** — orange ✗ circle "Yang salah dilakuin" + navy ✓ circle "Yang bener". Verdict text colored (red wrong / green right).
Use for: the "why / what to do instead" half of a diagnosis slide; any wrong-vs-right contrast that needs prose, not just chips.

## X. Numbered-step paragraphs ✅ (template slide 2, left)
A white card with 3 **numbered navy circle badges**, each next to a bold lead-in + a full explanatory sentence (not a bullet fragment). `justify-content:space-between` so the steps fill the card height; close with an orange-left-border "Aturan main" callout.
Use for: a 3-step mechanism/playbook where each step needs real explanation. This is the substance-rich alternative to a bare numbered list.

## Y. Metric card + nested sub-card ✅ (template slide 2, right)
A white card defining one metric (e.g. CPNB), a tinted **verdict box** (✓ good condition / ✗ bad condition, colored), then a bordered **nested sub-card** ("Benchmark sukses") for the secondary detail, and an italic footnote.
Use for: "the one number we watch" slides; any definition + pass/fail rule + benchmark stack.

## Z. Paired footer boxes ✅ (template slide 2, right-bottom)
Two solid rounded boxes side by side under a card: **green** "Outcome diharapkan" + **navy** "Window evaluasi". Title + one line each.
Use for: closing a fix/plan slide with expected result + timing. Reusable as any 2-up summary footer (target/owner, before/after, cost/benefit).

---

### Filling guidance
- brand-consulting deck spine: **title+kicker cover → V (signal/data table) → W (why + do/don't) → R (SWOT/positioning, re-skinned) → X (3-step fix) → Y (metric + benchmark) → Z (outcome/window)** — for a Diagnosis→Fix flow.
- bold-brand deck spine: **A → D (hook) → C/B (state) → E/F/G (mechanism) → I/N (target) → L (proof) → D (closing manifesto)**.
- Keep 5–9 words max in card/quadrant titles; push detail to captions.
- Every mechanism slide earns a one-line bottom banner takeaway.
- Reuse the exact same header + footer markup on every content slide so the deck feels like one system.

### Substance per card — never title-only
A card or quadrant must carry more than a headline, or the slide reads empty and "point-only":
- **Each card = title (≤9 words) + one supporting line (≈8–16 words) + an optional micro-stat/number** in the accent color. The navy-cards template (C) ships this shape — copy it; don't strip it back to a bare title.
- An icon/pillar column = badge + bold label + **a one-line caption** under it. A bare badge+label leaves the lower half of the slide empty.
- A process/flow node = badge + label + **a short caption** of what happens there, plus a bottom takeaway banner.
- If you genuinely have only headlines (e.g. 4 one-word principles), use bigger badges and fewer, larger cards rather than small cards floating in space — or add the missing support line. Thin content is a signal to enrich, not to whitespace-pad.
- Prefer a real number wherever one exists (%, count, Rp, ×, target) over a vague phrase — it adds density and credibility at the same time.
