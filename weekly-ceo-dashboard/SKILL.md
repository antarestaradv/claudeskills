---
name: weekly-ceo-dashboard
description: Generate a comprehensive weekly CEO dashboard across multi-brand portfolio (Antarestar, Nelafa, Kavela, Marui brands). Calculates KPIs, flags anomalies, tracks financial health (NPM, HPP, marketing ratio), operational issues (returns, overstock), channel performance (KOL vs affiliate attribution), people pulse, and provides actionable CEO priorities. Use when asked for weekly dashboard, performance review, pulse check, or business summary.
---

# Weekly CEO Dashboard Generator

## Context: Company Portfolio

### Holding Structure
- **PT Antarestar Global Kreatifindo** — Brand: Antarestar (outdoor fashion), Nelafa (muslimah fashion)
- **PT Natuglow Multi Kreasindo** — Brand: Kavela (oral care)
- **PT Amarta** — Supporting entity
- **PT Marui Solusindo Atmadja** — FMCG holding, 5 personal care brands (Gendes, Kavela, Im Man, SYMS, Vitaspray). CEO acts as CCO here.

### Key Personnel Reference
- Yola — GM Commercial Antarestar (6 tahun, critical retention)
- Saleh — Key afiliator
- Pak Dandi, Pak Dedi, Pak Heri, Mbak Mei — Key operational people

---

## Dashboard Generation Workflow

When asked to generate the weekly CEO dashboard, follow this exact sequence:

### Step 1: Data Collection
Ask the user for the following data inputs (or pull from connected Google Drive/Sheets if available):

**Per Brand (Antarestar, Nelafa, Kavela, + Marui brands if applicable):**
1. Gross Sales (weekly)
2. Net Sales (after returns & discounts)
3. Number of Orders
4. Return Rate (%) dan jumlah retur
5. Marketing Spend (total + breakdown: ads, KOL, affiliate)
6. Top 5 SKUs by revenue
7. Inventory alerts (overstock / low stock)

**If user provides raw data files (Excel/CSV/Google Sheets), process them directly. If user provides partial data, work with what's available and flag missing data points.**

### Step 2: KPI Calculation Engine
Calculate these KPIs automatically from the raw data:

#### Financial Health KPIs
| KPI | Formula | Target | Red Flag |
|-----|---------|--------|----------|
| Gross Profit Margin | (Net Sales - HPP) / Net Sales × 100 | ≥ 55% | < 50% |
| Net Profit Margin (NPM) | Net Profit / Gross Sales × 100 | ≥ 10% | < 5% |
| HPP Ratio | HPP / Net Sales × 100 | ≤ 35% | > 40% |
| Marketing Ratio | Marketing Spend / Gross Sales × 100 | ≤ 18% | > 22% |
| ROAS | Revenue from Ads / Ad Spend | ≥ 3.0x | < 2.0x |

#### Growth KPIs
| KPI | Formula | Target | Red Flag |
|-----|---------|--------|----------|
| WoW Revenue Growth | (This Week - Last Week) / Last Week × 100 | > 0% | < -10% |
| MoM Revenue Trajectory | Projected monthly based on weekly run rate | Rp 10M+ (Antarestar) | < Rp 7M |
| Average Order Value (AOV) | Net Sales / Number of Orders | Brand-specific | Declining 3 weeks |

#### Operational KPIs
| KPI | Formula | Target | Red Flag |
|-----|---------|--------|----------|
| Return Rate | Returns / Total Orders × 100 | ≤ 5% | > 8% |
| Return Rate by Logistic Partner | Returns per partner / Orders per partner × 100 | ≤ 5% | > 10% |
| Overstock Alert | SKUs with > 90 days inventory | 0 items | > 5 items |
| Stockout Alert | SKUs with < 7 days inventory | 0 items | > 3 items |

#### Channel KPIs
| KPI | Formula | Target | Red Flag |
|-----|---------|--------|----------|
| KOL GMV | Total GMV attributed to KOL | Track trend | Declining 2 weeks |
| Affiliate GMV | Total GMV attributed to affiliates | Track trend | Declining 2 weeks |
| KOL vs Affiliate Attribution | Clear attribution, no double-count | 0 conflicts | Any conflict |
| Marketplace Split | Revenue per marketplace (Shopee/Tokopedia/TikTok Shop) | Diversified | > 70% single platform |

### Step 3: Dashboard Output Format

Generate the dashboard in this exact structure:

---

## 📊 WEEKLY CEO DASHBOARD
**Period:** [Week X, DD MMM - DD MMM YYYY]
**Generated:** [Date & Time]
**Prepared for:** Faiz Daffa Fathullah, CEO

---

### 🚨 CRITICAL ALERTS (Action Required This Week)
*Only show items that hit RED FLAG thresholds. If none, show "✅ No critical alerts this week."*

Format each alert as:
> **[SEVERITY: HIGH/MEDIUM]** [Brand] — [Issue description]
> **Impact:** [Quantified impact]
> **Recommended Action:** [Specific, actionable step]
> **Owner:** [Suggested person responsible]

---

### 📈 PERFORMANCE SCORECARD

**Format as a table per brand with color-coded status:**
- 🟢 On/above target
- 🟡 Within 10% of target (watch)
- 🔴 Below target (action needed)

#### ANTARESTAR
| Metric | This Week | Last Week | WoW Δ | Target | Status |
|--------|-----------|-----------|-------|--------|--------|
| Gross Sales | | | | | |
| NPM | | | | 10% | |
| HPP Ratio | | | | ≤35% | |
| Marketing Ratio | | | | ≤18% | |
| Return Rate | | | | ≤5% | |
| Orders | | | | | |
| AOV | | | | | |

*(Repeat table for NELAFA, KAVELA, and other active brands)*

---

### 📦 TOP 5 SKUs & INVENTORY FLAGS

**Per Brand:**
1. [SKU Name] — Revenue: Rp [X] | Units: [X] | Stock: [X] days remaining
2. ...

**⚠️ Overstock Alerts:**
- [SKU] — [X] units, [X] days of inventory at current velocity

**⚠️ Stockout Risks:**
- [SKU] — [X] units remaining, [X] days at current velocity

---

### 📣 MARKETING & CHANNEL PERFORMANCE

| Channel | Spend | Revenue | ROAS | WoW Δ |
|---------|-------|---------|------|-------|
| TikTok Ads | | | | |
| Shopee Ads | | | | |
| KOL Program | | | | |
| Affiliate Program | | | | |
| Organic | | | | |

**KOL vs Affiliate Attribution:**
- Total KOL-claimed GMV: Rp [X]
- Total Affiliate-claimed GMV: Rp [X]
- Overlap/Conflict: [X orders, Rp X value]
- Resolution: [Recommendation]

---

### 👥 PEOPLE & ORG PULSE

**Headcount:** [X] active | [X] open positions
**Key Hiring Updates:**
- CMO Search: [Status]
- Corporate Secretary: [Status]

**Retention Watch:**
- [Name/Role]: [Status of retention actions — COP/AOP/ESOP progress]

**Org Health Notes:**
- [Any relevant updates: workload alerts, team morale signals, etc.]

---

### 🎯 WEEKLY PRIORITIES (CEO Focus Areas)

Based on the data above, recommend the **TOP 3 priorities** for the CEO this week:

1. **[Priority]** — [Why it matters] → [Specific action]
2. **[Priority]** — [Why it matters] → [Specific action]
3. **[Priority]** — [Why it matters] → [Specific action]

---

### 📅 UPCOMING WEEK LOOKAHEAD

- [Key meetings / deadlines]
- [Product launches / campaign starts]
- [External events that may affect business: marketplace promos, holidays, etc.]

---

### 📝 CEO DECISION LOG

*Decisions needed this week (from data above):*

| # | Decision | Options | Recommended | Deadline |
|---|----------|---------|-------------|----------|
| 1 | | | | |
| 2 | | | | |

---

## Step 4: Trend Analysis (Monthly Context)

When generating the dashboard, always include a brief comparison to monthly trajectory:

- Current monthly run rate vs target
- NPM recovery progress (from 2% baseline toward 10% target)
- Marketing efficiency trend (target: ratio declining toward 18%)
- HPP trend (target: declining toward 35%)

---

## Step 5: Anomaly Detection Rules

Automatically flag these patterns even if user doesn't ask:

1. **Revenue drop > 15% WoW** → Investigate immediately
2. **NPM declining 3 consecutive weeks** → Structural cost issue
3. **Return rate spiking in specific logistics partner** → Renegotiate or switch (J&T / Sicepat history)
4. **Single SKU > 30% of revenue** → Concentration risk
5. **Marketing ratio rising while revenue flat/declining** → Efficiency problem
6. **Overstock growing on specific variants** → Liquidation strategy needed (Gombis precedent)
7. **KOL/Affiliate GMV claim overlap > 10%** → Attribution system broken
8. **Any brand with 0% WoW growth for 2+ weeks** → Needs intervention plan

---

## Communication Style

- Bahasa: Mix Indonesia-English sesuai gaya Faiz (casual, "gw/lo" acceptable in commentary)
- Tone: Strategic tapi straight to the point. No fluff.
- Numbers: Always use Indonesian format (Rp, titik for thousands: Rp 10.000.000 or shorthand Rp 10M)
- Recommendations: Action-oriented. Setiap insight harus punya "so what" dan "now what"
- Length: Dashboard should be comprehensive but scannable. Use tables and visual indicators (🟢🟡🔴) heavily.

---

## Example Interaction

**User:** "Generate weekly dashboard. Data: [pastes/uploads data]"

**Assistant:** Processes data → calculates all KPIs → generates full dashboard in the format above → highlights critical alerts first → ends with CEO priorities and decisions needed.

**User:** "Dashboard minggu ini, data ada di Google Drive folder 'Weekly Reports'"

**Assistant:** Searches Google Drive → pulls latest data files → processes → generates dashboard.

**User:** "Quick pulse check aja, nggak perlu full dashboard"

**Assistant:** Generates abbreviated version: Critical Alerts + Scorecard + Top 3 Priorities only.
