# ACC Audience Module Reference

## Overview
ACC (Awareness–Consideration–Conversion) module helps advertisers measure, track, and analyze audience behavior across the funnel. Three main capabilities:
1. Visualize audience distribution across funnel stages
2. Build and manage audience segments for targeting
3. Uncover insights on touchpoints, creatives, creators

**Navigation:** Audience → Audience Overview / Audience Transition

---

## Tab 1: Audience Overview

### Key Sections

**Benchmark & Date Selection**
- Date = snapshot date (T-2 lag, daily update)
- Benchmark = avg of selected brands (min 5 brands required, same market + vertical + ACC model)
- Rankings = externally onboarded brands only, same ACC model
- Min audience size = 1,000 to be calculated/displayed
- Secondary Vertical Filter available (excludes Search, BA Page, Live touchpoints)

**Audience Funnel**
- Visualizes funnel shape vs. benchmark
- Benchmark for each stage = avg of TOP 5 brands for that stage (not same top 5 across all)

**Audience Contribution Analysis** *(TTS ACC only, requires web offsite event postback)*
- Thresholds: GMV ≥$500, Orders ≥100, Conversion Audience ≥100
- Individual contribution: based on user's deepest ACC stage in 30 days before purchase
- ACC Contribution % = ACC audience share of total GMV/Orders (including Untapped audiences as denominator)
- Toggle: GMV / Orders / Conversions

**ACC Scale & Trend**
- New Audience = users entering stage today who were NOT in that stage yesterday
- Total Audience = daily snapshot of total users in each stage
- Outflow ACC = users in funnel yesterday but exited today
- + button → Add to Audience Bank

**Audience Profile**
- Toggle: Audience Persona / Location / Gender & Age / Device / Interests
- High Spending Power: US & METAP = TTAM tagging; SEA & AU = top ~30-45% device price tier

---

## Tab 2: Audience Transition

**Purpose:** Analyze audience movement across funnel

**Transition Types:**
- New ACC: Untapped → any ACC stage
- New Awareness: Untapped → Awareness
- New Consideration: Untapped or Awareness → Consideration
- New Conversion: Untapped/Awareness/Consideration → Conversion
- Consideration → Conversion: Consideration → Conversion

**Date Selection Tip:** Audience stages update end of day. If campaign starts Jan 2, use Jan 1 as start date.

### Actionable Insights

**1. Touchpoints**
- Time windows: past 7/15/30 days only
- Transition Scale = # users who moved to specified stage after touchpoint exposure
- Transition Rate = Transition Scale ÷ # users exposed to touchpoint in Untapped/Awareness at D1
- Contribution is counted per touchpoint individually (duplicated if multiple touchpoints)

**2. Creators**
- Refers to TikTok One or TikTok Shop Affiliate creators
- Thailand & US: also includes potentially collaborated creators (brand-related outside official partnerships)
- Transition Scale/Rate same logic as touchpoints

**3. Videos**
- "Brand-related" = content matching brand keywords or captured via TTAM IDs/BA IDs
- Keywords from top 50 videos by highest audience transition scale
- Ad videos: time analysis available to find hero moment
- CVR/Conversion metrics = TTAM-sourced, consistent with TTAM standards

---

## ACC Models

7 models available for different business types:

### 1. TTS Purchase Model
- **For:** TikTok Shop brands (closed loop, CPG)
- **Conversion:** TTS purchase ≥1 in last 180 days
- **Time Windows:** Awareness/Consideration = last 15 days; Conversion = last 180 days
- **Key rules summary:**
  - Ads: 1-10 impressions = Awareness; ≥11 impressions + completion = Consideration; TTS buy = Conversion
  - Search: → Consideration (search ≥1)
  - Livestreams (Affiliate/Brand/Self-operated): view ≤5 = Awareness; view ≥6 or engagement = Consideration
  - Product Act: product show = Awareness; click/add to cart/detail view/order submit = Consideration

### 2. Web Payment Model
- **For:** Web shopping, travel websites (open loop)
- **Conversion:** External website purchase (Complete Payment / Place Order)
- **Time Windows:** Awareness/Consideration = last 15 days; Conversion = last 180 days
- **External pixel events (Consideration):** Add Billing, Initiate Checkout, Add to Cart, Wishlist, View Content, Search, Page View, Contact
- **External pixel events (Conversion):** Complete Payment, Place Order

### 3. Web Payment & Registration Model
- **For:** Telcos, Media & Entertainment, Local Services
- **Conversion:** Registration, Contact, Form Submission, Subscription, Purchase
- **Extra Conversion events:** Subscribe, Complete Registration, Contact, Lead (form)

### 4. Web Ticketing Model
- **For:** Movie studios (ticket purchases)
- **Time Windows:** Conversion = last 60 days (shorter than standard)

### 5. App Payment Model
- **For:** E-commerce apps, travel apps (open loop)
- **Conversion:** Purchase (active_pay), Checkout (in_app_order)
- **Consideration external events:** Launch App, View Content, Search, Add to Wishlist, Add Payment Info, Add to Cart, Active (Install)
- **Note:** iOS privacy = if user clicks "Do Not Allow Tracking", data unavailable

### 6. App Payment & Registration Model
- **For:** Finance apps
- **Extra Conversion events:** Loan Approval (loan_completion/loan_credit), Loan Apply, Registration, Subscribe

### 7. App Gaming Model
- **For:** Gaming apps
- **Time Windows:** Awareness/Consideration = last 7 days; Conversion = last 60 days
- **Conversion:** Active (Install app), Purchase (active_pay)
- **Rules differ:** Awareness threshold = 1-5 impressions (not 1-10)

---

## Internal Touchpoint Rules (All Models except Gaming)
**Ads (Awareness):** Impression 1-10; OR ≥11 impressions + incomplete view; OR view duration ≤180s; OR 1 like; OR 1 click
**Ads (Consideration):** ≥11 impressions + view completion ≥1; OR view duration >180s + completion; OR click ≥2; OR like ≥2; OR comment ≥1; OR share ≥1
**UGC (Consideration):** Same impression thresholds, plus comment/share ≥1
**BGC (Consideration):** View duration >90s + completion; like/comment/share ≥2/1/1
**Search:** → Consideration (search ≥1)
**Business Account:** → Consideration (page view ≥1)
