---
name: ttms-analytics
description: >
  Expert guide for TikTok Market Scope (TTMS) analytics platform at marketscope.tiktok.com.
  Use this skill whenever the user asks about TTMS, TikTok Market Scope, Brand Diagnosis,
  ACC Audience, Audience Penetration, Brand Perception, Search Insights, Tentpole Strategy,
  Merchandise Mart, or any TTMS module/metric. Also trigger when interpreting TTMS data outputs,
  explaining metric definitions (NSR, ACC funnel, search volume, CTR post-search, impressions share),
  or helping plan TikTok brand strategy using TTMS tools. Includes all metric glossaries,
  ACC model rules (TTS, Web, App, Gaming), and actionable analysis frameworks.
---

# TTMS Analytics Skill

**Platform URL:** https://marketscope.tiktok.com  
**Last Playbook Update:** March 2026

---

## MODULE MAP

TTMS terdiri dari 8 modul utama. Baca reference file yang relevan sesuai pertanyaan user.

| Module | Use When | Reference File |
|---|---|---|
| **Brand Diagnosis** | Analisis funnel brand (Awareness→Conversion), benchmark, BLS | `references/brand-diagnosis.md` |
| **ACC Audience** | Funnel audience size, audience transition, touchpoint/creator/video insights | `references/acc-audience.md` |
| **ACC Audience Penetration** | Brand vs vertical penetration rate, opportunity personas, creator bank | `references/acc-penetration.md` |
| **Brand Perception – Brand Insights** | NSR, impressions, engagements, comment analysis, creative/creator ranking | `references/brand-perception-insights.md` |
| **Brand Perception – Vertical Insights** | Top trends, hot videos, keywords, hashtags, creator ranking per vertical | `references/brand-perception-search-vertical-tentpole.md` (Module A) |
| **Brand Perception – Search Insights** | Brand search volume, search query analysis, post-search clicked videos | `references/brand-perception-search-vertical-tentpole.md` (Module B) |
| **Brand Perception – Tentpole Strategy** | Event-based traffic planning, peak/surge analysis, market benchmarks | `references/brand-perception-search-vertical-tentpole.md` (Module C) |
| **Merchandise Mart** | TikTok Shop market insight, brand product/buyer/channel/KOL performance | `references/merchandise-mart.md` |

---

## QUICK REFERENCE: KEY METRICS

### Universal Metrics
| Metric | Definition |
|---|---|
| **NSR (Net Sentiment Rate)** | (Positive + Neutral − Negative comments) ÷ Total comments. Range: −1 to 1. Based on PV (page views), not UV. |
| **Impressions** | Total views of videos mentioning the brand (paid + organic). |
| **Engagements** | 100% video views + Search volume + Shares + Comments + Likes + Clicks + 6s video views + Product card clicks. |
| **Search Volume** | Total search queries mentioning the brand across all TikTok channels incl. TTS. |
| **Vertical Share** | Brand's share of a metric vs. all TTMS-onboarded brands in same vertical & market. |
| **Benchmark** | Average performance of top 5/10/25/50 brands by selected metric. Min. 5 brands required. |

### ACC Funnel Metrics
| Metric | Definition |
|---|---|
| **Awareness Audience** | Users who saw brand-related content (limited exposure) in last 15 days. |
| **Consideration Audience** | Users with deeper engagement: brand video views, searches, ad clicks, etc. — last 15 days. |
| **Conversion Audience** | Users who purchased via TTS (last 180d), web (last 180d), or app (last 180d). |
| **ACC Penetration Rate** | Brand's ACC audience ÷ Total vertical ACC audience (all TTMS brands in vertical). |
| **Awareness→Consideration Transition Rate** | % of Awareness audience that moved to Consideration within 15 days. |
| **Consideration→Conversion Transition Rate** | % of Consideration audience that moved to Conversion within 30 days. |

---

## ANALYTICAL FRAMEWORKS

### Framework 1: Brand Funnel Health Check
1. Open **Brand Diagnosis** → check Premium Reach, Massive Reach, Consideration, Conversion sections
2. Compare vs. benchmark (top 5/10/25/50)
3. Identify which funnel stage is underperforming vs. benchmark
4. Read automated diagnosis recommendations per section
5. Cross-check with **ACC Audience → Audience Overview** for audience scale

### Framework 2: Audience Growth Analysis
1. **ACC Audience → Audience Overview**: Check funnel shape & audience scale vs. benchmark
2. **ACC Audience → Audience Transition**: Identify where audience drops out (New Consideration rate, Consideration→Conversion rate)
3. **Actionable Insights – Touchpoints**: Which touchpoints drive the most transitions?
4. **Actionable Insights – Creators**: Which creators drive highest transition rates?
5. **Actionable Insights – Videos**: Which video types/keywords drive transitions?

### Framework 3: Market Opportunity Mapping (Penetration)
1. **ACC Penetration → Penetration Funnel**: Where does brand stand vs. vertical?
2. **Penetration Matrix**: Plot audience personas on Brand Penetration Rate (X) vs. Vertical Penetration Rate (Y)
   - Top-Right → Core Personas (defend & scale)
   - Top-Left → Opportunity Personas (grow here)
   - Bottom-Right → Unique Personas (niche owned)
   - Bottom-Left → Monitor Personas (future watch)
3. **Actionable Insights – Touchpoints**: Which touchpoints does vertical use but brand underutilizes?
4. **Actionable Insights – Creators**: Which vertical creators has brand not tapped?

### Framework 4: Content & Search Strategy
1. **Brand Perception – Search Insights**: What keywords drive brand searches? What's trending?
2. **Brand Perception – Vertical Insights**: What are top keywords/hashtags in vertical overall?
3. Cross-reference: Does brand "own" key vertical keywords, or are competitors dominating?
4. **Post-search clicked videos**: What content converts after brand searches? (sort by CTR or Impressions)

### Framework 5: Tentpole Event Planning
1. **Tentpole Strategy**: Select upcoming event (e.g., Harbolnas/12.12, Ramadan, etc.)
2. Review Search Volume Trend from last cycle (T-1 month to T+1 month)
3. Identify peak point 🚩 and top 3 surge points 🔝
4. Plan content & media release around surge points — typically 1-2 weeks pre-event
5. Check Market Benchmarks: Compare brand's premium reach impressions share vs. top 5/10 competitors

---

## COMMON QUESTIONS

**Q: Data freshness?**  
A: T-2 lag. If today is 23 Aug, latest data = 21 Aug. Updated daily.

**Q: Why does brand count differ across metrics?**  
A: For audience metrics → only brands with same ACC model are counted. For other metrics → all ACC models included.

**Q: Why CTR > 100% in post-search videos?**  
A: Measurement methodology difference for clicks vs. impressions. Treat as 100% actual CTR.

**Q: Which ACC model applies to TikTok Shop brands?**  
A: **TTS Purchase Model** (closed loop). Conversion = TTS purchase ≥1 in last 180 days.

**Q: US & EU specific limits?**  
A: "Unique search users" customized audience and metric removed from US & EU due to legal compliance.

---

## READING GUIDE

Untuk jawaban detail per modul, baca reference file yang sesuai:

- **Metric definitions detail** → baca reference file modul yang relevan
- **ACC model rules lengkap** (TTS, Web, App, Gaming) → `references/acc-audience.md`
- **Ad campaign mapping** (Premium Reach/Massive Reach/Consideration/Conversion classification) → `references/brand-diagnosis.md`
- **Merchandise Mart product types** (New/Potential/Hero/Superhero) → `references/merchandise-mart.md`
