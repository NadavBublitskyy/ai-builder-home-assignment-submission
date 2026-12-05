````ai-chat
@chat Weekly & daily reports | Claude

@me
create an interactive HTML explaining each sheet, its columns and their relation

@html weekly-and-daily-reports-explained.html | How the nine sheets in the weekly and daily reports fit together | 4900

@me
I really want a graph to show with arrows and formulas how, from the minimum stuff to fill in, all the other tables and columns are calculated. Make sure that for the brand that has only weekly reporting, you can't invent the daily rows you have to use formats that are already filled manually.

@html minimal-columns.html | What must be stored to rebuild each brand's sheets | 3300

@me
I noticed that the week columns don't need any formula of their own. Every Start Date lines up exactly with the real first day of that week in the year, so Year, Week # and End Date can all be calculated just from the Start Date. Please update the graph so the week columns come only from the start date.

@html minimal-columns-v2.html | What must be stored to rebuild each brand's sheets (week columns from Start Date) | 3300

@me
what is the difference beween weekly inputs to weekly manual to i have to fill both?

@ai
You don't fill both for the same thing. They hold different data and are needed for different reasons:

| | `weekly_inputs` | `weekly_manual` |
|---|---|---|
| What's in it | `top_up`, `our_costs`, `comment` | The 7 performance measures: spend, impressions, link clicks, Meta purchases, orders, new customers, revenue |
| Why it's typed | No feed will ever provide it: payments, your own costs, and notes | It would come from Meta and the store, but there's no daily data for these weeks |
| Which weeks | Every week, every brand, permanently | Only weeks with no daily rows |
| Who fills it | The account manager, every week | Mostly nobody, see below |

@me
so in ideal wourld the weekly manual wont exist in the brands that have daily reports if they would had have a perfect daily reports right?

@ai
Right. If Nordwell and Lumera had complete daily data from their first day (7 Sep), `weekly_manual` would have no rows for them, and every weekly measure would be the sum of the daily rows. They need it today only because the daily data starts on 26 Oct, so Weeks 37–43 have nothing to sum.

The same goes for Peak & Pine: with a daily feed, it wouldn't need `weekly_manual` either. In the ideal system the table disappears completely, and the only things typed by hand are:

- `brands`: once per brand, when the account starts.
- `weekly_inputs`: top-up, our costs and comment, every week. No data feed can provide these, so they stay even in the ideal world.

The ideal setup is therefore 25 stored columns: `brands` (10) + `daily_performance` (10) + `weekly_inputs` (5). `weekly_manual` is only a patch for gaps in this file's history.

@me
I want to understand why the top_up and our_cost can't be computed from the daily reports

@ai
Because the daily reports only measure the ads, while those two columns record money moving outside the ads. Each one comes from a different source.

**top_up: what the brand paid in**

The daily reports say how much was spent on Meta. A top-up is how much the brand transferred to the agency, and the brand decides when and how much to send. Spending doesn't determine that. Your data shows it:

- Nordwell paid a round $25,000 in Weeks 37, 40, 43 and 46. That's a payment schedule, not a reflection of each week's spend.
- Peak & Pine kept spending $5,000–6,800 a week after Week 45 but paid nothing. The agency asked for a top-up on 12 Nov and got no answer, which is why its balance went negative.

The relationship runs the other way: the balance is calculated from the top-ups and the spend. Spend can tell you how much money was used, never how much was paid.

**our_costs: what the account costs the agency**

Meta and the store know nothing about the agency's internal costs, such as staff time, creative production and tools. The costs also don't follow spend:

| Nordwell week | Spend | Our costs |
|---|---|---|
| 37 | $1,501.23 | $391 |
| 39 | $6,102.65 | $369 |
| 46 | $6,043.54 | $345 |

Four times the spend in Week 39, yet a lower cost. Lumera's costs run higher ($432–571 a week) because of its weekly creative refresh, as the Brands sheet notes, not because it spends more.

**They can still be automated, just not from the daily reports**

- `top_up` could come from the bank account or the billing system, as a payments log with exact dates.
- `our_costs` could come from timesheets or the accounting system.

So "typed by hand" here means the daily reports don't contain these values, not that a person must always type them. The comment is the only one of the three that needs a person.

@me
I want an interactive HTML that explain each missing entries you found in the data and what should be treaded as the source of truth
including mistakes
i want the source of truth to be harsh and clear and mentioning clearly what we discard and what we keep

@html data-issues.html | 14 problems in the workbook, and which value to trust for each | 3400

@me
for this mission i thought about submitting the 3 things that are not the interface (the video, the history of conversations with ai tools, the what you found in the data, what you did about it,and what you would build next.

in another repo that has 3 screens 1 for each. what do u think of this idea?

@ai
I think it's a good idea.

**Why it works**

- **It ties the three items together.** Usually the video, the one-pager and the chat logs arrive as three separate attachments. Here they're one story the reviewers can move through.
- **It fits the role.** For an "AI Builder" job, a tidy way to show your work with AI is itself a signal.
- **The cross-links are the strongest part.** Each finding on the one-pager has two buttons: one jumps to the message in the AI chat where you found it, the other jumps to the second in the video where you show it. This tells them you checked the AI's output rather than pasting it. Try clicking one in the sketch.

**Three changes I'd make**

1. **Make this the "Start here" page, with the live interface on the cover.** The interface is item 1 and the thing they grade most. If the hub is a separate repo with only three tabs, the interface becomes one more link they might miss. In the sketch, the "Open the live interface" button is always at the top.
2. **Keep the conversations complete, with the raw files there too.** They wrote that they can't review a submission without the full conversations. A nice viewer helps them read, but it must not trim or summarise anything. Put a download of the original export files right below it.
3. **Keep the one-pager to one page.** Show it on screen as a page, and also as a PDF. The sketch has a "fits on one page" bar so you'll notice if it gets too long.

@chat Admin and brand views | Claude

@me
Attached: `AI-Builder-home-assignment.pdf`, `weekly-and-daily-reports.xlsx`

For this mission. I want to present me What do u think is the best options to really achieve the goal on the admin side:
is Someone who opens it in the morning should
understand within a minute how each brand is doing and what needs attention today.

and on the brand side:
 what is right for a brand to see.

present alternatives and the reason for each

I need your suggestions to be deterministic based on the fields in the excel. you can't make assumptions by just looking in the data and inferring on your own

I want you to to create an interactive HTML that explains what are the deterministic graphs and matrixes you think are most important for each side

@ai
Cross-checking the Excel's totals, ratios and INT-vs-BRAND tabs so every metric I propose rests on verified field definitions.

@me
I dont care about the data mistakes i have decided how to treat them in here

@ai
Understood — I'll drop the data-quality section and the "sheet checks" signal, and focus the page only on the graphs and matrices for each side. Values are read as they appear in the sheet; the only handling left is math (division by zero shows as "—") and the partial current week, which is timing, not a mistake.

Charts and the matrix render with no console errors. Now fixing layout: giving the matrix the full width and putting four key figures in one row.

The brand preview works too. Publishing the page as a private link.

@html admin-and-brand-views.html | Two views, built only from the sheet's own columns | 9500
I've built the interactive page: **[Admin and Brand Views](https://claude.ai/artifact/HKU8LhL4XHAP2kMVJZr7ft)**. It's private until you share it, and a local copy is in view-options.html. Every number on it is a formula on a named Excel column plus a threshold you set with a slider. I left out the data-quality section, as you asked, and the page reads the values as they are in the sheet.

## Admin side

My recommendation is a **status matrix** at the top and a **"today" list** under it.

The matrix has one row per brand and four signals. Each cell is coloured by a threshold and shows its formula when you click it:

| Signal | Formula | Red / amber (sliders) |
|---|---|---|
| Budget runway | `Brand Balance ÷ (Total Spend × 1.15 ÷ days)` | under 7 / under 14 days, or balance ≤ 0 |
| CPA (new) vs target | `(Total Spend ÷ New Customers) ÷ Target CPA` | over 1.20× / over 1.00× |
| CPA trend | last full week vs Σ spend ÷ Σ new customers of the 4 weeks before | rising more than 10% |
| Agency margin | `Our profit ÷ Management fee` | under 0 / under 25% |

Under the matrix, each rule that fires becomes one sentence with its numbers. This list also includes campaigns from the Daily tab whose 7-day CPA is above the red threshold.

With the default thresholds:
- **Peak & Pine:** the balance is overdrawn (−$4,477), and CPA is 1.60× its target.
- **Lumera:** about 3.2 days of budget are left.
- **Nordwell:** the Prospecting | Video campaign runs at 2.06× target. Overall, Nordwell is flagged "room to scale".

I also compared four other layouts. Brand cards with sparklines are better as a drill-down. A scatter of runway against CPA vs target is only useful at 15+ brands. A copy of the spreadsheet is worth keeping as an export only.

Four charts sit under the matrix for drilling down:
- CPA ÷ target by week, for each brand.
- Balance by week, with top-ups marked.
- CPA per campaign against target.
- Agency profit per week (admin only).

## Brand side

**The rule is per field, the same for every brand.** A brand sees anything about its own money and results: top-ups, balance, spend, fee, orders, new customers, revenue, its Target CPA and its campaigns. It never sees:
- Our costs and Our profit
- Internal comment and Internal notes
- any other brand's rows

My recommended brand screen has three parts:
1. **Results against their own target:** new customers, cost per new customer, revenue per $1 of spend, and balance. Below these, a weekly chart with the target line.
2. **A budget statement:** top-up, spend, fee and balance for each week.
3. **Campaign table:** only for brands that have a Daily tab, which leaves out Peak & Pine.

A copy of the full weekly tab can sit behind a "Full table" tab. I rejected benchmarks against other brands, because the brief says each brand sees only its own data.

## Two decisions that are yours

- **CPA basis.** The sheet calculates CPA as spend ÷ new customers. But the fee also comes out of the brand's budget, so spend + fee is an equally valid basis, and it changes the colours: Nordwell goes from 0.76× to 0.88× its target and loses the "room to scale" flag. The page has a toggle for this.
- **Lumera's CPA trend depends on your week 45 rule.** That week recorded 0 new customers, so its spend counts with no customers behind it. The trend then reads −20%. The page flags this next to the number.

Which CPA basis should be the default: spend only, or spend + fee?

@me
I want you now to research in the marketing world which matrixes are important (ones that exists in the excel file i sent or can be computed from it) explain why on each

@ai
The standard performance-marketing metrics follow the path from an ad being seen to money made. **14 of them can be computed from your file's columns.** Below, each one has its formula on your fields, why marketers use it, and who should see it. The numbers in the last section are Week 48, the last full week, calculated from the sheet.

## 1. Delivery: what it costs to be seen and clicked

| Metric | Formula (your fields) | Why it matters | Who sees it |
|---|---|---|---|
| **CPM** | Total Spend ÷ Impressions × 1,000 | The price of entering the Meta auction. Higher CPM means a competitive audience or weak ad relevance. It also rises with the season (Q4 / Black Friday). It explains a CPA change that isn't the campaign's fault. | Both (secondary) |
| **CTR (link)** | Link Clicks ÷ Impressions | Whether the creative and targeting make people click. A low CTR usually points to a creative problem. | Both (secondary) |
| **CPC (link)** | Total Spend ÷ Link Clicks | CPM and CTR combined into one cost. It's the cost of getting one visitor to the site. | Admin |

## 2. Conversion: whether clicks become buyers

| Metric | Formula | Why it matters | Who sees it |
|---|---|---|---|
| **Conversion rate** | Orders ÷ Link Clicks | Connects the ad to the site. High CTR with low conversion points to the landing page or offer, not the ad. | Admin |
| **New-customer share** | New Customers ÷ Orders | Shows whether spend buys growth or resells to existing customers. MER guides recommend splitting out new customers, because returning-customer revenue makes efficiency look better than it is. | Both |
| **Meta Purchases ÷ Orders** | Meta Purchases ÷ Orders | Meta counts purchases in its own attribution window, so it never matches the store exactly. A stable ratio is normal. A sudden jump means a tracking problem rather than a performance change. | Admin |

## 3. Efficiency: the main KPI

| Metric | Formula | Why it matters | Who sees it |
|---|---|---|---|
| **CPA (new customers)** | Total Spend ÷ New Customers | **The main KPI here**, because each brand's target is defined as a price per new customer. Guides recommend CPA over ROAS when there is a fixed target cost per customer. | Both (headline) |
| **CPA vs target** | CPA (new) ÷ Target CPA | The only number that compares brands fairly. A $56 CPA is fine for Lumera (target $55) and bad for Peak (target $40). | Both |
| **All-in CPA** | (Total Spend + Management fee) ÷ New Customers | The fee comes out of the brand's budget, so this is the brand's real cost per new customer. It's a decision for you whether the target means this or the sheet's version. | Brand |
| **CPA (all orders)** | Total Spend ÷ Orders | The cost per sale including returning customers. Watch it next to CPA (new): if it improves while CPA (new) gets worse, spend is moving toward existing customers. | Admin |
| **ROAS** | Revenue ÷ Total Spend | Revenue per $1 of ads, the most common efficiency number. Whether it's "good" depends on the brand's margin, and margin isn't in the file. | Both |
| **AOV** | Revenue ÷ Orders | Average order value. It explains ROAS: the same CPA earns more back when orders are bigger. | Both |

## 4. Money and the agency (specific to your business model)

| Metric | Formula | Why it matters | Who sees it |
|---|---|---|---|
| **Budget runway** | Brand Balance ÷ (Total Spend × 1.15 ÷ days) | The brand prepays, so this is the number that stops campaigns. Agency reporting guides put spend against budget and pace near the top. | Both |
| **Agency margin** | Our profit ÷ Management fee (Our profit = fee − Our costs) | Shows which accounts pay for themselves. | Admin only |

> [!IMPORTANT]
> Industry sources point out a conflict of interest in percentage-of-spend fees: the agency earns more whenever spend rises, whether or not results improve. Your file has a live case. Peak's internal note says management wants it scaled to hit a spend goal, while its CPA is 1.6× target and its balance is negative. This is why I'd put CPA vs target next to spend on the admin screen, never spend alone.

## Week 48 values from the sheet

| Metric | Nordwell | Lumera Skin | Peak & Pine |
|---|---|---|---|
| CPM | $23.97 | $32.59 | $21.80 |
| CTR | 2.17% | 1.41% | 1.67% |
| CPC | $1.11 | $2.31 | $1.30 |
| Conversion rate | 4.09% | 5.45% | 3.79% |
| New-customer share | 79% | 76% | 54% |
| Meta Purchases ÷ Orders | 1.11 | 1.13 | 1.12 |
| CPA (new) / target | $34.37 / $45 | $56.05 / $55 | $64.17 / $40 |
| All-in CPA | $39.52 | $64.46 | $73.80 |
| ROAS | 2.34 | 2.19 | 0.98 |
| AOV | $63.23 | $93.06 | $33.77 |
| Agency margin | 62% | 16% | 68% |

How this reads, using only the formulas:
- **Lumera's cost problem is upstream.** Its CPM and CPC are the highest, yet it converts best. Its above-target CPA comes from the price of traffic, not the site.
- **Peak's ROAS of 0.98 comes from small orders and few new customers.** Its AOV is $34 and only 54% of its orders are new customers.

## Common metrics your file can't support

- **Frequency, reach, hook rate:** need Reach and video-view fields, which the file doesn't have.
- **Break-even ROAS, POAS, contribution margin:** need product costs or gross margin.
- **LTV and LTV:CAC:** need repeat purchases over time. This matters most for Peak, a coffee subscription, where first-order ROAS understates what a customer is worth.
- **True MER:** needs total store revenue from all channels. Also check with the team whether the Revenue column is all store revenue or only ad-driven orders. AOV = Revenue ÷ Orders fits either reading, and it changes what ROAS means.

## Sources

- [Flighted: 12 most important Meta Ads metrics](https://www.flighted.co/blog/the-most-important-meta-ads-metrics-to-track): formulas, benchmarks, diagnosing by symptom.
- [Automate AI: Meta Ads metrics explained](https://theautomate.ai/blog/meta-ads-metrics/): Meta's own definitions of CPM, link CTR and ROAS.
- [Admetrics: MER vs ROAS](https://www.admetrics.io/post/mer-vs-roas): MER, new-customer splits, break-even on margin.
- [AnyTrack: Meta vs Shopify purchase gap](https://anytrack.io/blog/meta-ads-fewer-purchases-than-shopify): why Meta Purchases and store Orders differ.
- [Growth Loops: flat fee vs % of spend](https://teamai.com/insights/digital-marketing-agency-pricing/): the incentive problem in percentage fees.

Should I add this metrics guide to the interactive page, yes or not now?

@me
for what time duration it is accepted to view those matrixes?  weekly? daily?

@ai
**Weekly is the accepted unit for judging results. Daily is for watching money and delivery, not for judging.** The usual practice is to check a few guardrails every morning, judge efficiency on a rolling 7-day window, report on full calendar weeks, and use 28 days for anything with low volume.

## Why not judge daily

- **Purchases arrive late.** Meta credits a purchase up to 7 days after the click, and conversions can take 24 hours or more to show in Ads Manager. Yesterday's CPA isn't final yet. ([Five Nine Strategy](https://fiveninestrategy.com/meta-attribution-lag-explained/))
- **Daily ROAS is noisy.** It can swing 50%+ from attribution lag alone, so the advice is to use 7-day ROAS for budget and scaling decisions. ([ROASPIG](https://roaspig.com/blog/meta-ads-metrics-track-daily-vs-weekly/))
- **Meta itself works in weeks.** An ad set leaves its learning phase after about 50 results in the week after its last significant edit. ([Meta Help Center](https://www.facebook.com/business/help/112167992830700))

Your Daily tab shows this. From 9 Nov to 2 Dec, one campaign's daily CPA (new) swung from $63 to $130 on the same campaign, because it gets only 2–4 new customers a day:

| Campaign | New customers per day | Daily CPA range | New customers per week |
|---|---|---|---|
| Nordwell Prospecting UGC | 10–28 | $17–$40 | ~136 |
| Nordwell Prospecting Video | 2–4 | $63–$130 | ~21 |
| Nordwell Retargeting | 3–6 | $22–$45 | ~31 |
| Lumera Prospecting Broad | 6–11 | $45–$76 | ~56 |
| Lumera Retargeting | 3–5 | $35–$66 | ~29 |

At the brand level every brand has enough volume for weekly: Nordwell ~170, Lumera ~85 and Peak ~106 new customers a week. Most campaigns, though, are below ~50 a week, so a single week of one campaign is still noisy.

## Which window for each metric

| Window | Metrics | Why this window |
|---|---|---|
| **Daily (morning check)** | Spend vs yesterday's pace, Brand Balance and runway, CPM against its 7-day average | These are about money and delivery. They don't wait for attribution, and a negative balance or a stopped campaign costs money every day. |
| **Rolling 7 days, ending yesterday, updated daily** | CPA (new), CPA vs target, CTR, CPC, conversion rate, ROAS | One full attribution cycle and one full set of weekdays, without waiting for the week to end. Only possible for Nordwell and Lumera, which have a Daily tab. |
| **Full calendar week (Mon–Sun)** | The brand report: spend, fee, top-ups, balance statement, new customers, CPA vs target, AOV; agency margin; CPA trend against the 4 weeks before | The sheet records Top-up received, Our costs and the fee only per week. It's also the reporting rhythm the brief describes ("reports to the brand every week"). |
| **28 days / month** | Per-campaign CPA for campaigns under ~50 new customers a week, new-customer share, AOV trend, account profitability, spend against a monthly spend goal | Small campaigns need four weeks of volume before a number can be trusted. Margin and spend goals are monthly business questions. |

## What this means for your file

- **The current week (Week 49) is 3 of 7 days.** Show it as week-to-date only, never next to full weeks. The page I built already does this.
- **Peak & Pine has no Daily tab.** It can only get the weekly and monthly views. Its runway uses the week-to-date spend.
- **Lumera's 3.2 days of runway and Peak's negative balance are daily items.** They belong in the morning check whatever the CPA says.

One change follows for the page: the matrix judges CPA on the last full week (Week 48). For Nordwell and Lumera, a rolling 7 days ending 2 Dec would be fresher and match the practice above.

@me
the decision by campaign is important as well right? answer shortly

@ai
Yes. Budget is moved, paused and scaled campaign by campaign, so that's where the decisions are made. The brand total can hide a bad campaign.

Nordwell shows it. The brand as a whole is at 0.76× its $45 target and looks healthy. But its Prospecting | Video campaign spends about $250 a day at roughly $85–93 per new customer, about 2× target. Its other two campaigns, UGC and Retargeting, are well under target and carry the total.

Two limits from the file:
- **Use a longer window per campaign.** Most campaigns get fewer than ~50 new customers a week, so judge them on 28 days, with the last 7 days as an early warning.
- **Only Nordwell and Lumera can be judged this way.** They have a Daily tab, which breaks results down by campaign. Peak & Pine only has weekly totals, so it can't be judged by campaign.

@me
let's create the sketch dashboard for both sides in an interactive HTML.
I want graphs for each measurement we mentioned before with its relation perioud
On the clients side

I want the metrixes and graphs to be presented for each client by the categories you said earlier: Delivery, Conversion, Efficiency, Money and the agency

make sure each client see only what we discussed earlier it should view

make it minimal and clear remove all the unnecessary stuff

@ai
The admin view renders cleanly with no errors. Now checking the brand views.

Brand view shows only the allowed metrics. Publishing.

@html dashboard-sketch.html | Meta Ads Dashboard Sketch | 6000
The dashboard sketch is ready: **[Meta Ads Dashboard Sketch](https://claude.ai/artifact/4fBW1XpyXqLy91AqYZcxiS)**. It's private until you share it, and a local copy is in [dashboard-sketch.html](dashboard-sketch.html). The switch at the top moves between **Admin** and a view for each brand.

## Admin view

- **At the top:** the headline "2 of 3 brands need action", a status table (runway, CPA vs target, ROAS, agency margin), and a "Needs attention" list.
- **Below:** pick a brand to see every metric, grouped into the four categories. Metrics only the team should see carry an "admin only" tag.

## Brand view

Each brand sees the same four categories, without the admin-only metrics:

| Category | What the brand sees |
|---|---|
| Delivery | CPM, CTR |
| Conversion | New-customer share |
| Efficiency | CPA (new) against its target, all-in CPA, ROAS, AOV, campaign CPA (only brands with a Daily tab) |
| Money | Budget runway with a weekly balance chart, budget statement (top-up, spend, fee, balance) |

A brand never sees CPC, conversion rate, Meta Purchases ÷ Orders, CPA (all orders), agency margin or other brands. Peak & Pine has no campaign card, because it has no daily data.

## Time window for each chart

- **Rolling 7 days** (a point per day): CPM, CTR, CPC, conversion rate, Meta Purchases ÷ Orders, the three CPAs and ROAS. For CPM, the faint dots show each single day. Peak & Pine has no daily data, so it shows these per full week instead, and the chart says so.
- **Rolling 4 weeks:** new-customer share and AOV, which move slowly.
- **28 days, with 7 days as an early warning:** campaign CPA.
- **Full weeks:** agency margin, the balance chart and the budget statement.
- **The current week** (3 of 7 days) appears only as the latest balance and in the budget statement, marked "to date".

## Checks

- I opened the admin view and the Peak & Pine brand view in the browser. Both drew with no errors.
- The Peak & Pine view listed exactly the allowed metrics.
- I didn't open the Nordwell and Lumera brand views. They use the same code, but I haven't looked at them.

> [!NOTE]
> This is a sketch, so all the data is inside one page, including the admin-only numbers. Brand views just don't display them. In a real system, the server should send each brand only the fields it's allowed to see.

@me
the Budget statement should be in a graph as well and minimal like the other matrixes

the clients that does not have daily data should not know it remove the () that states that

add a hover on each matrix that explains how it is calculated and its meaning in one sentence

i want  that each brand can see all the matrixes per campaign and not just over all

@html dashboard-sketch-v2.html | Meta Ads Dashboard Sketch (second round) | 6000
I've updated the dashboard at the same link: **[Meta Ads Dashboard Sketch](https://claude.ai/artifact/4fBW1XpyXqLy91AqYZcxiS)**.

## What changed

- **Budget statement is now a chart.** Each week shows stacked bars of ad spend (dark) and fee (grey). A blue marker sits above each week with a top-up. The large number is the total spent against the total paid in (Nordwell: $75,772 of $100,000).
- **No hint of missing daily data.** Peak & Pine's cards now just say "Weekly", and it has no campaign selector. Nothing on its page mentions daily data.
- **Hover explanations.** Hovering a metric's name (dotted underline) shows one sentence with the formula and what it means. For example, CPM shows "Ad spend ÷ impressions × 1,000: what 1,000 views of the ads cost in the Meta auction." The four column headings of the admin status table have the same hover.
- **Every metric per campaign.** Nordwell and Lumera have a Campaign selector: All campaigns, or one campaign. Choosing one recalculates every Delivery, Conversion and Efficiency chart for that campaign only. The admin view has the same selector under each brand.

## How the campaign view works

- **Charts that normally use a rolling 4-week window** (new-customer share, AOV) switch to rolling 28 days. That's because the weekly tabs don't break results down by campaign.
- **Budget runway and the budget statement stay account-level**, labelled "whole account". The balance and top-ups belong to the brand, not to a campaign.
- **The campaign comparison bars** appear only under "All campaigns".

For example, Nordwell's Prospecting | Video campaign on its own shows a CPA (new) of $92.79 against the $45 target, and a ROAS of 0.68×.

## Checks

- In the browser, every view loaded with no errors.
- On Nordwell, switching to a campaign recalculated all the cards, and the hover box appeared.
- Peak & Pine's page has no daily-data wording and no campaign selector.

The copy in your vault (`dashboard-sketch.html`) is still the previous version, the one embedded in your conversation note. I left it alone so the note shows the page as it was at that point.

@me
Where the needs attention comes from?

where is the internal comments in the admin dashboards?

@ai
## Where "Needs attention" comes from

Nobody writes the "Needs attention" list. The page builds it from five fixed rules. Each rule compares the sheet's numbers with a set threshold:

| Rule | Source fields | When it's added |
|---|---|---|
| Budget runway | Brand Balance, Spend, Management fee | Red if the balance is 0 or below, or under 7 days of budget are left. Amber if under 14 days are left. |
| CPA (new) vs target | Spend, New Customers, Target CPA | Red above 1.2× the target, amber above 1.0×. It uses the last 7 days, or the last full week for Peak & Pine. |
| Agency margin | Our profit ÷ Management fee | Red if below 0, amber if below 25%. It uses the last full week. |
| Campaign CPA (Nordwell and Lumera only) | Daily rows per campaign | Red if a campaign's CPA over 28 days is above 1.2× the target. Amber if only its last 7 days are above that. |
| Room to scale (blue) | CPA vs target, runway | CPA at 0.8× the target or better, and runway is green. |

The list is sorted red, then amber, then blue. The headline count ("X of 3 brands need action") counts the brands that have at least one red item. The thresholds are in one place in the page's code.

## Internal comments: missing

You're right, they aren't in the admin dashboard. When I put the data in the page, I left out both text fields: the weekly **Internal comment** from the INT tabs, and the **Internal notes** from the Brands sheet. That's a gap. Both fields are admin-only, and the admin view should show them.

These are what's missing:

- **Nordwell:** W41 "Video campaign launched." The brand note says it's the best account and nobody has asked the brand about a bigger budget yet.
- **Lumera Skin:** W45 "Brand moved to a new checkout page this week." W47 "New creative batch live." The brand note says it's slow to pay and has a thin margin because of the weekly creative refresh.
- **Peak & Pine Coffee:** W46 "Asked brand for top-up 12 Nov." W48 "Still no top-up. Budget raised again as planned." The brand note says not to tell the brand we keep spending on credit, and that management wants the account scaled.

I'd add them in the admin view only, in two places:

- The brand note goes under each brand's name.
- Each weekly comment becomes a marker on that week in the charts, with the text on hover.

The brand view would stay unchanged.

Should I add the internal comments and brand notes to the admin view: yes, add them, or not now?

@me
yes add them and document all in the note

@html dashboard-sketch-v3.html | Meta Ads Dashboard Sketch (internal notes and comments) | 6000
I added the internal notes and comments to the admin view, at the same link: **[Meta Ads Dashboard Sketch](https://claude.ai/artifact/4fBW1XpyXqLy91AqYZcxiS)**.

## What's new in the admin view

- **Under the brand selector** there are now two short blocks, both tagged "admin only":
  - **Internal note:** the brand's note from the Brands sheet, as typed.
  - **Internal comments:** every weekly comment from the INT tab, listed by week.
- **On the charts**, each comment is a dotted vertical line with a dot on top. Hovering it shows the week and the comment, for example "W47 · New creative batch live."
  - On weekly charts, the line sits on that week.
  - On daily charts, it sits on the first day of that week.
  - Nordwell's W41 comment is before its daily data starts (26 Oct). So it shows only on the weekly charts and in the list.

## What didn't change

- **Brand views:** no notes, no comments, no markers. I checked all three, and none of the note text appears.
- **"Needs attention":** still only the five fixed rules. The comments are context for the reader. They don't add items or change colours, because they're free text and can't be turned into a rule without guessing.

## Checks

- In the browser, the admin view showed the right note and comments for each of the three brands, with no console errors.
- Hovering a marker on Lumera's CPM chart showed "W47 · New creative batch live." inside the chart.
- The vault copy of this version is `dashboard-sketch-v3.html`. The earlier versions are unchanged.

@me
In the admin panel add an option on each brand to add internal comments and  add the option on each brand to add data manually as detailed in here (the minimum fields to fill in each brand)

(with a screenshot of "What must be stored to rebuild each brand's sheets", showing `weekly_inputs`)

@html dashboard-sketch-v4.html | Meta Ads Dashboard Sketch (admin data entry) | 6500
The admin view now has an **Add data** section for each brand, at the same link: **[Meta Ads Dashboard Sketch](https://claude.ai/artifact/4fBW1XpyXqLy91AqYZcxiS)**.

## What you can add

The section opens under the brand's internal note and comments. It's tagged "admin only" and has two forms:

- **Internal comment:** pick a week and type the comment. It joins the comments list and appears as a marker on the charts. If the week already has a comment, the new one is added after it.
- **Weekly inputs:** the fields the minimum-columns model says must be typed by hand:

| Brand | Fields | Why |
|---|---|---|
| Nordwell, Lumera | Week, Top-up received, Our costs | `weekly_inputs`. Spend, orders and the other results come from the Daily tab, so they aren't typed. |
| Peak & Pine | Week, Top-up received, Our costs, plus the 7 results (Total Spend, Impressions, Link Clicks, Meta Purchases, Orders, New Customers, Revenue) | `weekly_inputs` plus `weekly_manual`: it has no Daily tab, so the week's results are typed. It can also add the next week (W50). |

The form opens on the latest week, filled with its current values. Picking another week loads that week's values. Every field is required, so nothing is saved as a blank or a guessed 0.

## What happens on save

- **Calculated, not typed:** management fee (Spend × 15%), our profit (fee − our costs) and the balance. The balance moves by the change in that week and every later week. That keeps the workbook's existing balances as they are.
- **Everything updates at once:** the status table, "Needs attention", the charts and the brand's own view (balance, runway, statement). Our costs and comments stay admin-only.
- **Example from my test:** a $8,000 top-up for Lumera in W49 moved its runway from 3.2 to 14.0 days, and the runway item left "Needs attention".

## Limits of the sketch

- **Entries are saved only in the browser that typed them.** There's no shared database, so a colleague won't see them. A "Remove my entries" link puts the page back to the workbook's data.
- **Nordwell and Lumera can't add a new week.** Their results would have to come from the Daily tab, and the sketch has no feed.

## Checks

- **Peak & Pine:** I added a comment and a new week. The comment appeared in the list, and the balance changed from −$4,477 to −$227 (+$10,000 top-up − $5,000 spend − $750 fee). The brand view showed the new balance with no comment text.
- **Lumera:** the form showed only the week, top-up and our-costs fields. The top-up changed the runway as expected.
- **Reload and reset:** after a reload, the entries were still there. "Remove my entries" brought back the original numbers. There were no console errors.
- **Vault copy:** `dashboard-sketch-v4.html`. The earlier versions are unchanged.

@me
you completely discarded the option to add daily reports look at the HTML itself in the note don't just assume from the screenshot. For each brand it is different

@html dashboard-sketch-v5.html | Meta Ads Dashboard Sketch (per-brand data entry) | 7000
You're right. I worked from the screenshot and left out `daily_performance` and `brands`. In the minimum-columns page, each brand stores a different set of tables. The admin section now follows that page brand by brand, at the same link: **[Meta Ads Dashboard Sketch](https://claude.ai/artifact/4fBW1XpyXqLy91AqYZcxiS)**.

## Forms per brand

| Stored table | Nordwell | Lumera Skin | Peak & Pine |
|---|---|---|---|
| `daily_performance`: date, campaign, the 7 results | Yes, its 3 campaigns | Yes, its 2 campaigns | None (no daily rows) |
| `weekly_manual`: the 7 results for a week | W37–W43 only (before the daily rows start on 26 Oct) | W37–W43 only | Every week, plus the next one (W50) |
| `weekly_inputs`: top-up received, our costs | Every week | Every week | Every week |
| `weekly_inputs` comment | Every week | Every week | Every week |
| `brands`: vertical, market, live since, target CPA, fee %, account manager, brand contact, payment terms, internal notes | Yes | Yes | Yes |

A line at the top of the section names what's stored for that brand. For Nordwell it reads: `daily_performance`, `weekly_inputs`, `weekly_manual` (W37–W43 only), `brands`.

Each form opens filled with the current values. Changing the date, campaign or week loads that row. A date or week with no data opens blank, and every field is required.

## What a save changes

- **A daily row** (new or edited) changes its week's totals by exactly its own difference. I kept that difference rule because Nordwell's typed W44 and W47 totals don't equal the sum of their daily rows, and recomputing would quietly change those weeks. The fee, profit and balance follow, as do the rolling 7-day charts and the campaign figures. A new day after 2 Dec moves the charts' last point to that day.
- **A weekly_manual week** replaces that week's 7 results. The fee, profit and balance are recalculated from that week on.
- **weekly_inputs** works the same way for top-up and our costs.
- **brands:** a new target CPA changes the target lines and the CPA status. A new fee % recalculates every week's fee, profit and balance.

## Checks

- **Nordwell:** I added a Prospecting | UGC row for 3 Dec ($500). The balance dropped by $575 ($500 + 15% fee), from $23,168 to $22,593, and the CPM chart's last point became Dec 3. Runway rose from 24.3 to 26.3 days, because 3 Dec has only that one campaign so far, which lowers the average daily spend.
- **Lumera:** setting the fee to 20% recalculated every week. W48 margin went from 16% to 37%, and the balance went to −$331. Adding $1,000 to W37's spend then took off another $1,200.
- **Peak & Pine:** raising the target from $40 to $70 changed its CPA status from 1.60× to 0.92×.
- **Reload, reset and privacy:** entries were still there after a reload. The brand view showed the new balance but none of the forms, contacts or notes. "Remove my entries" restored the original numbers, and there were no console errors.

Entries are still saved only in the browser that typed them. The vault copy is `dashboard-sketch-v5.html`.

@chat Decisions board and data entry | Claude

@me
read both in my obsidian vault. and i want to add to the Why I built the dashboard this way
board the () of the initials of everything and i want an explanation there how i decided to להזין the data why did u chose that way what hapenns if there is daily reports and a weekly reports to the same week, why the categories were devided that way, sections of the rules of when its green, red orange and such

and anything u think is relevant keep it short and in the same structure

in addition, i want u to give sources of why i chose this specific metrixes and their order

(with screenshots of the "Why I built the dashboard this way" board and the admin view of the dashboard sketch)

@html dashboard-decisions.html | Why I built the dashboard this way | 5900
I updated the "Why I built the dashboard this way" board in your vault. It went from 8 questions to 12 and keeps the same layout: a bold answer, short bullets, then a "Dropped" line. All 12 opened without errors in a browser check. I also raised the page height in the note so the bottom isn't cut off.

## What's new

- **Full names for the abbreviations:** each one gets its full name in brackets the first time it appears: CPA (cost per acquisition), CPM (cost per mille), CTR (click-through rate), AOV (average order value), ROAS (return on ad spend), CPC (cost per click), LTV (lifetime value) and MER (marketing efficiency ratio).
- **03 How does data get into the dashboard?** A table of the four stored tables, what goes into each and when, and why the account manager only types what no data feed can provide.
- **04 What if a week has both a daily and a weekly report?** The daily rows win, and the typed week is thrown away and rebuilt from them, with Nordwell Weeks 44 and 47 as proof.
- **07 Why those four groups?** They follow one ad dollar: Delivery (seen and clicked), Conversion (bought), Efficiency (at what cost), Money (what's left).
- **11 When is a brand green, amber, red or blue?** A table with the limits for runway, CPA vs target, agency margin and campaign CPA, each with its time window, plus the blue "room to scale" rule, why ROAS has no colour, and how the headline count and the "Needs attention" order work.
- **12 What backs these metrics and their order?** A table that matches each decision to its source: Flighted and Karola Karlson (CPA first), Mediaboostr and Admetrics (new customers only), Meta's help pages and ROASPIG (7-day window, weekly verdict), AnyTrack (tracking check), Growth Loops (CPA next to spend) and Stephen Few (the most important number goes top-left).

## Things to check

- **The "why" behind each limit is my wording.** Your conversations only set the numbers, not the reasons.
- **The dashboard doesn't fully follow the daily-rows-win rule yet.** Nordwell Weeks 44 and 47 still show the sheet's typed numbers.
- **One source link couldn't be checked:** Growth Loops (teamai.com) blocks automated checks.

@me
I want that every brand will be able to be filled daily and weekly as well. with a clear order of hirachy:
stated in the dashboard as well

daily rows are taken over when all of the days of the week are filled

brands that has only weekly history would be able to feed retroactively daily reports and further daily reports

the system will give a warning or something if a weekly report is being submitted that all the daily rows of that day is already filled

There is a 2 sections of this in the screenshot make it in one card that has a note

add a feature that when i hover with my mouse on a point in a graph i will see its daily dot and if it does not have a daily the weekly one

update the decision note, the full conversation with ai note accordingly

(with a screenshot of the `weekly_inputs` and `weekly_inputs · comment` cards)

@html dashboard-sketch-v6.html | Meta Ads Dashboard Sketch (daily and weekly entry for every brand) | 7400
Every brand can now be filled both daily and weekly, at the same link: **[Meta Ads Dashboard Sketch](https://claude.ai/artifact/4fBW1XpyXqLy91AqYZcxiS)**. The order that decides which numbers count is written in the admin view, and hovering a chart shows each point's own values.

## The order of priority

It's at the top of each brand's "Add data" section:

1. **Daily rows**, once every day of the week is filled. In the current week, every day so far counts.
2. **Otherwise the weekly report.** Daily rows typed for that week are kept, and take over when its last day is in.
3. **Otherwise the daily rows so far**, marked incomplete. Nothing is guessed or set to 0.

A line under it shows where each week's numbers come from, for example "Nordwell now: W37–W43 weekly report · W44–W49 daily rows".

## What changed

- **Every brand has both forms.** Daily rows can be typed for any day since the account started, so Peak & Pine can fill past weeks and then continue daily. Typing a new campaign name adds a campaign.
- **Each form says what a save will do,** for example "After saving, W40 has daily rows for 1 of 7 days. Its weekly report is still used until all are in."
- **The weekly report warns you.** If you pick a week whose days are all filled, a yellow warning appears and the button changes to "Save anyway". The report is stored but not shown.
- **One card for weekly inputs:** week, top-up, our costs and an optional note. The week's existing note is shown under it.
- **Hovering a chart:**
  - On a day with daily rows, you see the 7-day value, plus that day alone as a blue dot.
  - On a week with only a weekly report, you see that week.
  - The admin view also names the source. The brand view doesn't, so Peak & Pine still gets no hint about its data.
- **Charts now start at Week 37.** A week from a weekly report is one point on its Sunday. Weeks from daily rows show a rolling 7-day point for every day.

## Numbers that moved

Under the new rule, Nordwell Weeks 44 and 47 come from their daily rows, which is what the data rules always said:
- Week 47 spend is $6,117.14 instead of $5,195.32, and its fee is $917.57.
- Fee, profit and balance are now recalculated from the first week. Every recalculated balance matches the sheet to the cent.
- The status table and "Needs attention" are the same as before.

## Checks

- **Peak & Pine:** with daily rows for 6 days of Week 40, the weekly report was still used and the balance didn't move. The 7th day switched Week 40 to daily rows, and a campaign selector appeared.
- **Nordwell:** the Week 44 weekly report showed the warning and "Save anyway". Saving it didn't change the balance. A row for 3 Dec moved runway from 24.3 to 26.3 days, the same as in v5.
- **Notes and privacy:** a note saved from the merged card appeared in the comments list. The brand views showed no notes and nothing about where the data came from.
- **Reload:** entries were still there after a reload, and there were no console errors. I removed my test entries afterwards.

The vault copy is `dashboard-sketch-v6.html`, and v5 is unchanged. Entries are still saved only in the browser that typed them.

@chat Dashboard in the repo | Claude Code

@me
Build in the repo for the dashboard that is in here in the last comment

i want the reports results to be saved in a separate file with each change that the dashboard takes the data from that file only

(with a screenshot of this note, "Full conversations with ai tools")

@ai
The dashboard is now in the repo, and it gets all its data from one file: `dashboard/data/reports.json`. Every save in the admin "Add data" forms rewrites that file, and the page reads only that file when it loads. Nothing is kept in the browser any more.

I built it from the last version in your conversation note, `dashboard-sketch-v6.html`.

## What's in the repo

- **`dashboard/index.html`** is the v6 dashboard with the embedded data and browser storage taken out. It loads the data file on start and sends the whole file back after each save.
- **`dashboard/data/reports.json`** stores only what someone types in or what a data feed provides, using your table names:
  - the brand setup fields
  - `daily_performance`
  - `weekly_manual`
  - `weekly_inputs`

  Fee, profit and balance are always calculated by the page, never stored, as in your minimum-columns design.
- **`server.py`** is a small server written only with Python's standard library, so there's nothing to install. It serves the page and saves the file. It refuses anything that isn't valid report data, and it writes to a temporary file first and then swaps it in, so a crash mid-save can't leave a half-written file.
- **`test_server.py`** checks that a good save rewrites the file and a bad one leaves it unchanged.
- **`README.md`** now has how to run and test it, and what each table in the data file holds.

To run it:

```bash
python3 server.py
```

Then open http://localhost:8000. It's running now in the background, and the browser pane is showing it.

## What I checked

- **Loading:** the page opened from the file with the same numbers as v6 (Nordwell 24.3 days of runway, Lumera 3.2, Peak & Pine −$4,477) and no console errors.
- **Saves reach the file:** I added a $10,000 top-up for Peak & Pine in W49. The file changed in exactly those two values and nothing else. After a reload, the brand view showed a $5,523 balance read back from the file, and no comment text.
- **Daily row:** a Nordwell row for 3 Dec was added to the file, and runway moved from 24.3 to 26.3 days, the same as in your v6 test.
- **Failed save:** I made the data folder read-only, and the form then showed "NOT SAVED" instead of pretending it worked.
- **Test:** `python3 test_server.py` passes.

I then put the data file back to its original contents.

## Review and limits

- **Over-engineering review:** nothing to cut.
- **Codebase graph:** updated with `graphify update .`, which created a new `graphify-out/` folder.
- **Two people saving at once:** the last save wins, since each save sends the whole file.
- **Not committed yet:** to undo test saves later with `git checkout dashboard/data/reports.json`, the file has to be committed first.
- **Brand view sees everything:** it still downloads the whole file, including admin-only notes and other brands' data. It just doesn't display them. The brief says each brand sees only its own data.

Should I make the server send each brand only its own allowed fields?

@ai
The full code from this step, as it is in the repo. The data file, `dashboard/data/reports.json`, is data rather than code, so it isn't copied here.

### server.py

```python
"""Serve the dashboard and save its data file. Run: python3 server.py, then open http://localhost:8000"""
import json
import os
from functools import partial
from http.server import HTTPServer, SimpleHTTPRequestHandler

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dashboard')
DATA = os.path.join(ROOT, 'data', 'reports.json')


class Handler(SimpleHTTPRequestHandler):
    # GET serves dashboard/ as static files, so the page reads data/reports.json like any file.
    def do_PUT(self):
        if self.path != '/data/reports.json':
            return self.send_error(404)
        try:
            data = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        except (TypeError, ValueError):
            data = None
        if not isinstance(data, dict) or not isinstance(data.get('brands'), list):
            return self.send_error(400, 'Body must be the reports JSON')
        tmp = DATA + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        os.replace(tmp, DATA)  # atomic: a crash mid-write never leaves a half-written file
        self.send_response(204)
        self.end_headers()


if __name__ == '__main__':
    # ponytail: single-threaded server and last save wins; add per-entry writes if several people edit at once
    print('Dashboard on http://localhost:8000')
    HTTPServer(('127.0.0.1', 8000), partial(Handler, directory=ROOT)).serve_forever()
```

### test_server.py

```python
"""Run: python3 test_server.py. A save rewrites the data file; a bad body leaves it untouched."""
import json
import os
import tempfile
import threading
import urllib.error
import urllib.request
from functools import partial
from http.server import HTTPServer

import server

with tempfile.TemporaryDirectory() as root:
    os.mkdir(os.path.join(root, 'data'))
    server.DATA = os.path.join(root, 'data', 'reports.json')
    with open(server.DATA, 'w') as f:
        json.dump({'brands': []}, f)
    httpd = HTTPServer(('127.0.0.1', 0), partial(server.Handler, directory=root))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    url = f'http://127.0.0.1:{httpd.server_port}/data/reports.json'

    def put(body):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, body.encode(), method='PUT')).status
        except urllib.error.HTTPError as e:
            return e.code

    assert put(json.dumps({'brands': [{'name': 'Café'}]})) == 204
    saved = json.loads(urllib.request.urlopen(url).read())
    assert saved == {'brands': [{'name': 'Café'}]}, saved
    for bad in ('not json', '[]', '{"brands": 1}'):
        assert put(bad) == 400, bad
    assert json.loads(urllib.request.urlopen(url).read()) == saved, 'a rejected save changed the file'
    httpd.shutdown()
print('ok')
```

### dashboard/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Meta Ads reporting</title>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
/* VOICE work: a calm, minimal reporting sketch
   IDEA a printed weekly ad report, reduced to one card per metric
   PICTURE the admin status matrix; on the brand side, the metric cards themselves
   COLOUR white, ink #101418, yellow #ffd84a for the one key slab, red/amber/green only for status
   TYPE Manrope throughout
   LAYOUT view switch on top, matrix then four category bands of cards; one column on phones */
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#101418);--ink:light-dark(#101418,#eef1f4);--sl:light-dark(#5a6470,#9aa6b2);--ln:light-dark(#e4e7eb,#2a3038);--pn:light-dark(#f5f6f8,#171c22);--yel:#ffd84a;--red:light-dark(#c9372c,#ff6b5f);--amb:light-dark(#b07800,#f0b429);--grn:light-dark(#23845a,#4cc38a);--blu:light-dark(#2563c9,#6ea0ff)}
:root[data-theme=light]{color-scheme:light}
:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Manrope,system-ui,sans-serif;overflow-x:clip}
.wrap{max-width:1240px;margin:0 auto;padding:0 max(4vw,16px)}
header{border-bottom:1px solid var(--ln);padding:18px 0}
header .wrap{display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center;justify-content:space-between}
h1{font-size:22px;margin:0;font-weight:800;letter-spacing:-.01em}
h2{font-size:clamp(26px,3.2vw,36px);line-height:1.08;letter-spacing:-.02em;margin:28px 0 4px;font-weight:800}
h3{font-size:19px;margin:30px 0 2px;font-weight:800}
.sl{color:var(--sl)}
.small{font-size:14px}
.seg{display:inline-flex;flex-wrap:wrap;border:1px solid var(--ln);border-radius:8px;overflow:hidden}
.seg button{font:600 15px Manrope,sans-serif;padding:0 14px;min-height:42px;border:0;border-right:1px solid var(--ln);background:var(--bg);color:var(--ink);cursor:pointer}
.seg button:last-child{border-right:0}
.seg button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
button:focus-visible,tr:focus-visible{outline:3px solid var(--blu);outline-offset:2px}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%}
th,td{text-align:left;padding:10px;border-bottom:1px solid var(--ln)}
th{font-size:13px;color:var(--sl);font-weight:600}
.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.mx tbody tr{cursor:pointer}
.mx td b{font-size:18px;white-space:nowrap}
.mx td span{display:block;font-size:13px;color:var(--sl)}
.mx tr.on th{box-shadow:inset 4px 0 0 var(--ink)}
.r{background:color-mix(in srgb,var(--red) 13%,var(--bg))}
.a{background:color-mix(in srgb,var(--amb) 15%,var(--bg))}
.g{background:color-mix(in srgb,var(--grn) 10%,var(--bg))}
.chip{display:inline-block;font-size:12px;font-weight:700;padding:2px 8px;border-radius:999px;white-space:nowrap}
.chip.r{color:var(--red)}.chip.a{color:var(--amb)}.chip.g{color:var(--grn)}.chip.b{color:var(--blu);background:color-mix(in srgb,var(--blu) 12%,var(--bg))}
.chip.adm{color:var(--sl);border:1px solid var(--ln)}
.top{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:24px;align-items:start}
@media(max-width:880px){.top{grid-template-columns:minmax(0,1fr)}}
ol.q{list-style:none;padding:0;margin:6px 0 0}
ol.q li{display:grid;grid-template-columns:12px minmax(0,1fr);gap:10px;padding:9px 0;border-bottom:1px solid var(--ln);font-size:15px}
ol.q i{width:10px;height:10px;border-radius:50%;margin-top:7px}
i.r{background:var(--red)}i.a{background:var(--amb)}i.b{background:var(--blu)}
.brandbar{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;margin-top:34px;padding:14px 16px;background:var(--pn);border-radius:10px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:14px;margin-top:12px}
.card{border:1px solid var(--ln);border-radius:10px;padding:14px 14px 8px;display:flex;flex-direction:column}
.card.wide{grid-column:1/-1}
.ct{display:flex;justify-content:space-between;gap:8px;align-items:baseline;flex-wrap:wrap}
.ct b{font-size:15px}
.per{font-size:12px;color:var(--sl);white-space:nowrap}
.val{font-size:28px;font-weight:800;line-height:1.15;margin-top:4px;white-space:nowrap}
.val.bad{color:var(--red)}.val.ok{color:var(--grn)}
.sub{font-size:13px;color:var(--sl);min-height:20px}
.fig{position:relative;height:150px;margin-top:6px}
.fig>svg{position:absolute;inset:0;width:100%;height:100%}
svg text{font:11px Manrope,sans-serif;fill:var(--sl);paint-order:stroke;stroke:var(--bg);stroke-width:3px}
.key{display:inline-block;padding:2px 10px;background:var(--yel);color:#101418;border-radius:6px;font-weight:800}
.bars .row{display:grid;grid-template-columns:minmax(10em,1.2fr) minmax(0,2fr) 5.6em 5.6em;gap:10px;align-items:center;padding:8px 0;border-bottom:1px solid var(--ln);font-size:14px}
.track{position:relative;height:12px;background:var(--pn);border-radius:3px}
.fill{position:absolute;inset:0 auto 0 0;border-radius:3px}
.tick{position:absolute;top:-4px;bottom:-4px;width:2px;background:var(--ink)}
@media(max-width:600px){.bars .row{grid-template-columns:minmax(0,1fr) 4.8em 4.8em}.track{grid-column:1/-1;order:5}table{font-size:13px}th,td{padding:7px 5px}.val{font-size:24px}}
footer{margin:40px 0 24px;font-size:13px;color:var(--sl)}
.ct,.ht{position:relative}
.ht{display:inline-block}
b.h{text-decoration:underline dotted var(--sl);text-underline-offset:3px;cursor:help}
.tipbox{display:none;position:absolute;left:0;top:calc(100% + 6px);z-index:5;width:min(300px,85vw);background:var(--ink);color:var(--bg);padding:8px 10px;border-radius:8px;font-size:13px;line-height:1.4;font-weight:400;text-align:left;white-space:normal}
.ct:hover .tipbox,.ct:focus .tipbox,.ht:hover .tipbox,.ht:focus .tipbox{display:block}
.ct:focus,.ht:focus{outline:none}
th:nth-last-child(-n+2) .tipbox{left:auto;right:0}
.campbar{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;margin-top:14px}
.sw{display:inline-block;width:10px;height:10px;border-radius:2px;vertical-align:-1px;margin-right:3px}
.cm{position:absolute;top:0;bottom:20px;width:13px;margin-left:-6px;z-index:2;cursor:help}
.cm i{position:absolute;top:4px;bottom:0;left:6px;border-left:1.5px dashed var(--sl)}
.cm i::before{content:"";position:absolute;top:-4px;left:-4.5px;width:7px;height:7px;border-radius:50%;background:var(--ink)}
.notes{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px 24px;margin-top:10px;padding:0 16px}
.notes ul{margin:2px 0 0;padding-left:18px}
@media(max-width:600px){.notes{grid-template-columns:minmax(0,1fr)}}
.entry{margin-top:14px;padding:0 16px}
.entry summary{cursor:pointer;font-weight:700;min-height:32px}
.forms{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,360px),1fr));gap:16px;margin-top:8px;align-items:start}
.forms form{border:1px solid var(--ln);border-radius:10px;padding:12px;display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:10px;align-content:start}
.forms .full{grid-column:1/-1}
.forms label{display:flex;flex-direction:column;gap:3px;font-size:13px;color:var(--sl)}
.forms input,.forms select,.forms textarea{font:15px Manrope,sans-serif;padding:8px;min-height:40px;border:1px solid var(--ln);border-radius:6px;background:var(--bg);color:var(--ink)}
.btn{font:700 15px Manrope,sans-serif;min-height:42px;padding:0 16px;border:0;border-radius:8px;background:var(--ink);color:var(--bg);cursor:pointer;justify-self:start}
.lnk{font:inherit;background:none;border:0;padding:0;color:var(--blu);text-decoration:underline;cursor:pointer}
.rule{border:1px solid var(--ln);border-radius:10px;padding:12px 14px;margin-top:10px;background:var(--pn);font-size:15px}
.rule ol{margin:6px 0 4px;padding-left:22px}.rule li{margin:2px 0}
.st{font-size:13px;color:var(--sl)}
.st.warn{color:var(--ink);background:color-mix(in srgb,var(--amb) 18%,var(--bg));border-left:3px solid var(--amb);padding:8px 10px;border-radius:6px}
.fig{touch-action:pan-y}
.ptip{display:none;position:absolute;bottom:calc(100% - 4px);z-index:6;width:max-content;max-width:min(250px,100%);background:var(--ink);color:var(--bg);padding:7px 10px;border-radius:8px;font-size:12.5px;line-height:1.45;pointer-events:none}
.ptip .s2{opacity:.72}
.ptip i.bd{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--blu);margin-right:5px}
</style>
</head>
<body>
<header><div class="wrap"><h1>Meta Ads reporting</h1><div class="seg" id="view" role="group" aria-label="View"></div></div></header>
<main class="wrap" id="app"></main>
<footer class="wrap">Data from dashboard/data/reports.json, through Wed 2 Dec 2026. Each metric uses its own window: rolling 7 days for efficiency, rolling 4 weeks for slow-moving shares, full weeks for money. Hover a chart for each point: its day as a blue dot, or its week.</footer>
<script type="module">
{
const FILE='data/reports.json';
const D=await fetch(FILE,{cache:'no-store'}).then(r=>{if(!r.ok)throw r.status;return r.json()}).catch(e=>{document.getElementById('app').textContent='Could not load '+FILE+'. Start the server (python3 server.py) and open http://localhost:8000.';throw e});
const B=D.brands,$=s=>document.querySelector(s);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const ok=v=>v!=null&&isFinite(v);
const $f=(d=2)=>v=>!ok(v)?'—':(v<0?'−$':'$')+Math.abs(v).toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
const pf=(d=1)=>v=>!ok(v)?'—':(v*100).toFixed(d)+'%';
const xf=v=>!ok(v)?'—':v.toFixed(2)+'×';
const MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
const dl=d=>MON[+d.slice(5,7)-1]+' '+(+d.slice(8));
const T={cpaA:1,cpaR:1.2,runR:7,runA:14,mar:.25,scale:.8};
const K=['spend','impr','clicks','metaP','orders','newC','rev'];
const zero=()=>Object.fromEntries(K.map(k=>[k,0]));
const add=rs=>{const s=zero();rs.forEach(r=>K.forEach(k=>s[k]+=r[k]));return s};
const DAY=864e5,tms=d=>Date.parse(d+'T00:00Z'),addD=(d,n)=>new Date(tms(d)+n*DAY).toISOString().slice(0,10);
const mon0=d=>addD(d,-((new Date(tms(d)).getUTCDay()+6)%7));
const isoW=d=>{const th=tms(mon0(d))+3*DAY;return 1+Math.floor((th-Date.UTC(new Date(th).getUTCFullYear(),0,1))/(7*DAY))};
const ASOF=D.asOf,TODAY='2026-12-03';
const LBL={daily:'daily rows',weekly:'weekly report',partial:'daily rows, incomplete'};
// stored tables per brand, as in the data file: daily_performance, weekly_manual, weekly_inputs. Everything else is derived.
const reset=b=>['_W','_b','_ds'].forEach(k=>delete b[k]);
// which numbers count for a week: 1 daily rows once every day is filled (current week: every day so far), 2 else the weekly report, 3 else the daily rows so far (incomplete)
function weeks(b){
 if(b._W)return b._W;
 const R=b.daily_performance.rows,end=b._end=R.reduce((a,r)=>r[0]>a?r[0]:a,ASOF),dm={};
 R.forEach(r=>{const s=mon0(r[0]),o=dm[s]||(dm[s]={n:new Set,...zero()});o.n.add(r[0]);K.forEach((k,i)=>o[k]+=r[i+2])});
 let bal=0;
 return b._W=[...new Set([...Object.keys(b.weekly_manual),...Object.keys(dm)])].sort().map(s=>{
  const exp=Math.max(0,Math.min(7,(tms(end)-tms(s))/DAY+1)),dd=dm[s],nd=dd?dd.n.size:0,ty=b.weekly_manual[s];
  const src=nd&&nd>=exp?'daily':ty?'weekly':'partial',v=src==='weekly'?ty:dd,inp=b.weekly_inputs[s]||{top:0,costs:0,comment:''};
  const w={w:isoW(s),start:s,src,nd,exp,days:src==='weekly'?ty.days:nd,top:inp.top,costs:inp.costs,comment:inp.comment};
  K.forEach(k=>w[k]=v[k]);w.fee=w.spend*b.feeP;w.profit=w.fee-w.costs;bal+=w.top-w.spend-w.fee;w.bal=bal;return w});
}
const useWeeks=b=>new Set(weeks(b).filter(w=>w.src!=='weekly').map(w=>w.start));
// daily values per day, only for weeks whose numbers come from the daily rows; c = campaign index or -1
function dayVals(b,c){
 const C=b._ds||(b._ds={});if(C[c])return C[c];
 const use=useWeeks(b),m={};
 b.daily_performance.rows.forEach(r=>{if(!use.has(mon0(r[0])))return;const o=m[r[0]]||(m[r[0]]=zero());if(c<0||r[1]===c)K.forEach((k,i)=>o[k]+=r[i+2])});
 return C[c]=m;
}
function base(b){
 if(b._b)return b._b;
 const W=weeks(b),full=W.filter(w=>w.days===7),cur=W.at(-1),burn=cur.spend*(1+b.feeP)/cur.days;
 return b._b={W,full,cur,burn,run:cur.bal<=0?0:cur.bal/burn};
}
// period engines
let CAMP=-1;
// one point per day: n days of daily rows ending that day; a week from its weekly report gives one point, on its Sunday
function winPts(b,m,n,lab){
 const W=weeks(b),ds=dayVals(b,CAMP),wk={};W.forEach(w=>wk[w.start]=w);
 let st=W[0].start,en=b._end;
 if(CAMP<0)W.forEach(w=>{if(w.src==='weekly'&&w.days===7&&addD(w.start,6)>en)en=addD(w.start,6)});
 else st=Object.keys(ds).sort()[0]||en;
 const P=[];
 for(let d=st;d<=en;d=addD(d,1)){
  const win=[];for(let j=0;j<n;j++){const v=ds[addD(d,-j)];if(!v)break;win.push(v)}
  const dv=ds[d],w=wk[mon0(d)],p={d,x:dl(d),w,dy:dv?m.f(dv,b):null,lab};
  if(win.length===n){p.y=m.f(add(win),b);p.src='daily'}
  else if(CAMP<0&&n===7&&w&&w.src==='weekly'&&w.days===7&&d===addD(w.start,6)){p.y=m.f(w,b);p.src='weekly'}
  else{p.y=null;p.skip=!!dv||!!w&&w.src==='weekly'}
  P.push(p)}
 while(P.length&&!ok(P.at(-1).y)&&!ok(P.at(-1).dy))P.pop();
 while(P.length&&!ok(P[0].y)&&!ok(P[0].dy))P.shift();
 return P;
}
function series(b,m){
 const x=base(b);let P,label;
 if(m.per==='r7'){P=winPts(b,m,7,'7 days to this day');label=P.some(p=>p.src==='daily')?'Rolling 7 days':'Weekly'}
 else if(m.per==='r4w'&&CAMP>=0){P=winPts(b,m,28,'28 days to this day');label='Rolling 28 days'}
 else if(m.per==='r4w'){const F=x.full;P=[];for(let i=3;i<F.length;i++)P.push({x:'W'+F[i].w,w:F[i],y:m.f(add(F.slice(i-3,i+1)),b),wy:m.f(F[i],b),lab:'4 weeks to this week'});label='Rolling 4 weeks'}
 else{P=x.full.map(w=>({x:'W'+w.w,w,y:m.f(w,b),lab:'This week'}));label='Weekly'}
 let li=P.length-1;while(li>=0&&!ok(P[li].y))li--;
 const lp=P[li],step=lp&&lp.d?7:1;
 return {pts:P,li,last:lp?.y,label,cmp:P[li-step]?.y,cmpTxt:step===7&&lp.src==='daily'?'7 days earlier':step===7||m.per==='w'?'previous week':'a week earlier'};
}
const CPAT=b=>b.target;
const M=[
 {cat:'Delivery',k:'cpm',t:'CPM',who:'both',per:'r7',daily:1,f:s=>s.spend/s.impr*1000,fmt:$f(2),tip:'Ad spend ÷ impressions × 1,000: what 1,000 views of the ads cost in the Meta auction.'},
 {cat:'Delivery',k:'ctr',t:'CTR (link)',who:'both',per:'r7',f:s=>s.clicks/s.impr,fmt:pf(2),tip:'Link clicks ÷ impressions: the share of people who saw an ad and clicked through to the site.'},
 {cat:'Delivery',k:'cpc',t:'CPC (link)',who:'admin',per:'r7',f:s=>s.spend/s.clicks,fmt:$f(2),tip:'Ad spend ÷ link clicks: what one visitor to the site costs.'},
 {cat:'Conversion',k:'cvr',t:'Conversion rate',who:'admin',per:'r7',f:s=>s.orders/s.clicks,fmt:pf(2),tip:'Orders ÷ link clicks: how many visitors from the ads went on to buy.'},
 {cat:'Conversion',k:'ncs',t:'New-customer share',who:'both',per:'r4w',f:s=>s.newC/s.orders,fmt:pf(0),tip:'New customers ÷ orders: how much of the sales come from first-time buyers rather than returning ones.'},
 {cat:'Conversion',k:'mpo',t:'Meta Purchases ÷ Orders',who:'admin',per:'r7',f:s=>s.metaP/s.orders,fmt:xf,tip:'Meta purchases ÷ store orders: how far Meta\'s own count runs from the store\'s; a sudden jump points to tracking, not performance.'},
 {cat:'Efficiency',k:'cpan',t:'CPA (new customers)',who:'both',per:'r7',f:s=>s.spend/s.newC,fmt:$f(2),tgt:CPAT,tip:'Ad spend ÷ new customers: what one new customer costs, compared with the target (dashed line).'},
 {cat:'Efficiency',k:'cpai',t:'All-in CPA',who:'both',per:'r7',f:(s,b)=>s.spend*(1+b.feeP)/s.newC,fmt:$f(2),tgt:CPAT,tip:'(Ad spend + management fee) ÷ new customers: the full cost of one new customer out of the budget.'},
 {cat:'Efficiency',k:'cpaa',t:'CPA (all orders)',who:'admin',per:'r7',f:s=>s.spend/s.orders,fmt:$f(2),tip:'Ad spend ÷ orders: the cost of one sale, counting returning customers too.'},
 {cat:'Efficiency',k:'roas',t:'ROAS',who:'both',per:'r7',f:s=>s.rev/s.spend,fmt:xf,tip:'Revenue ÷ ad spend: how many dollars of sales each ad dollar brought back.'},
 {cat:'Efficiency',k:'aov',t:'AOV',who:'both',per:'r4w',f:s=>s.rev/s.orders,fmt:$f(2),tip:'Revenue ÷ orders: the average value of one order.'},
 {cat:'Efficiency',k:'camp',t:'Campaigns: CPA (new)',who:'both',special:'camp',tip:'Ad spend ÷ new customers for each campaign: shows which campaigns carry the account and which cost more than the target.'},
 {cat:'Money',k:'run',t:'Budget runway',who:'both',special:'run',tip:'Balance ÷ daily spend including the fee: how many days the remaining budget lasts at the current pace.'},
 {cat:'Money',k:'mar',t:'Agency margin',who:'admin',per:'w',f:s=>s.profit/s.fee,fmt:pf(0),tip:'(Management fee − our costs) ÷ management fee: the share of the fee the agency keeps.'},
 {cat:'Money',k:'stmt',t:'Budget statement',who:'brand',special:'stmt',tip:'Each week, top-ups add to the budget while ad spend and the management fee come out of it.'}];
const TIP=(t,tip)=>`<b class="h">${t}</b><span class="tipbox" role="tooltip">${tip}</span>`;
const TH={run:'Balance ÷ daily spend including the fee: days of budget left at the current pace.',cpa:'(Ad spend ÷ new customers) ÷ target CPA: above 1.00× costs more than the brand wants to pay.',roas:'Revenue ÷ ad spend: dollars of sales per ad dollar.',mar:'(Management fee − our costs) ÷ management fee: the share of the fee the agency keeps.'};
const CATS=[['Delivery','What it costs to be seen and clicked.'],['Conversion','Whether clicks become buyers.'],['Efficiency','What a customer costs and what comes back.'],['Money','Money in, money out, and what is left.']];
// campaigns: last n days of daily rows that count
function camp(b,n){
 const use=useWeeks(b),st=addD(b._end,-(n-1)),m={};
 b.daily_performance.rows.forEach(r=>{if(r[0]<st||!use.has(mon0(r[0])))return;const o=m[r[1]]||(m[r[1]]={sp:0,nc:0});o.sp+=r[2];o.nc+=r[7]});
 return b.daily_performance.campaigns.map((c,i)=>{const o=m[i];return {c,i,has:!!o,sp:o?o.sp:0,nc:o?o.nc:0,cpa:o&&o.nc?o.sp/o.nc:null}});
}
// hover text for a chart point: its day (the daily dot), or its week when the week comes from a weekly report
const rng=s=>{const e=addD(s,6);return dl(s)+'–'+(e.slice(5,7)===s.slice(5,7)?+e.slice(8):dl(e))};
const wkHead=(w,admin)=>`<b>W${w.w} · ${rng(w.start)}</b>${w.days<7?` · ${w.days} of 7 days`:''}${admin?`<br><span class="s2">Source: ${LBL[w.src]}${w.src==='weekly'&&w.nd?` (daily rows for ${w.nd} of ${w.exp} days)`:''}</span>`:''}`;
function tipOf(p,f,admin){
 if(!p.d)return wkHead(p.w,admin)+`<br>${p.lab}: <b>${f(p.y)}</b>`+(ok(p.wy)?`<br>This week alone: <b>${f(p.wy)}</b>`:'');
 if(p.src==='weekly')return wkHead(p.w,admin)+`<br>This week: <b>${f(p.y)}</b>`;
 return `<b>${dl(p.d)}</b>`+(ok(p.y)?`<br>${p.lab}: <b>${f(p.y)}</b>`:'')+(ok(p.dy)?`<br><i class="bd"></i>This day alone: <b>${f(p.dy)}</b>`:'')+(admin&&p.w?`<br><span class="s2">Source: ${LBL[p.w.src]}${ok(p.y)?'':' · not enough days of daily rows yet for the rolling value'}</span>`:'');
}
// chart
const NS='http://www.w3.org/2000/svg',OBS=new ResizeObserver(es=>es.forEach(e=>e.target._d&&e.target._d()));
const nice=r=>{const e=10**Math.floor(Math.log10(r||1)),f=r/e;return (f<=1?1:f<=2?2:f<=5?5:10)*e};
function chart(fig,c){
 const s=document.createElementNS(NS,'svg');fig.appendChild(s);
 const tip=document.createElement('div');tip.className='ptip';fig.appendChild(tip);
 const hide=()=>{const h=s.querySelector('.hv');if(h)h.innerHTML='';tip.style.display='none'};
 s._d=()=>{const W=s.clientWidth,H=s.clientHeight;if(!W)return;
  const L=46,R=10,Tp=10,Bt=20,iw=W-L-R,ih=H-Tp-Bt,P=c.pts,n=P.length,bd=iw/n;
  const vals=P.map(p=>ok(p.y)?p.y+(p.y2||0):null).concat(c.dots?P.map(p=>p.dy):[]).concat(c.ref!=null?[c.ref]:[]).concat(c.zero?[0]:[]).filter(ok);
  if(!vals.length){s.innerHTML='';return}
  let lo=Math.min(...vals),hi=Math.max(...vals);const pd=(hi-lo)*.1||Math.abs(hi)*.1||1;hi+=pd;if(!(c.zero&&lo>=0))lo-=pd;
  const st=nice((hi-lo)/3),y=v=>Tp+ih*(1-(v-lo)/(hi-lo)),x=i=>L+bd*(i+.5);
  let o='';
  for(let t=Math.ceil(lo/st)*st;t<=hi;t+=st)o+=`<line x1="${L}" x2="${W-R}" y1="${y(t)}" y2="${y(t)}" stroke="var(--ln)"/><text x="${L-5}" y="${y(t)+4}" text-anchor="end">${c.ax(t)}</text>`;
  const step=Math.ceil(46/bd);
  P.forEach((p,i)=>{if((n-1-i)%step===0)o+=`<text x="${x(i)}" y="${H-5}" text-anchor="middle">${p.x}</text>`});
  if(c.ref!=null)o+=`<line x1="${L}" x2="${W-R}" y1="${y(c.ref)}" y2="${y(c.ref)}" stroke="var(--ink)" stroke-dasharray="4 4"/><text x="${W-R}" y="${y(c.ref)-4}" text-anchor="end" style="fill:var(--ink)">${c.refL}</text>`;
  if(c.kind==='bar'){P.forEach((p,i)=>{if(!ok(p.y))return;const a=y(0),b2=y(p.y);o+=`<rect x="${x(i)-bd*.3}" width="${bd*.6}" y="${Math.min(a,b2)}" height="${Math.max(1,Math.abs(b2-a))}" fill="${p.y<0?'var(--red)':'var(--ink)'}" opacity="${p.h?.35:.8}"/>`;if(p.y2)o+=`<rect x="${x(i)-bd*.3}" width="${bd*.6}" y="${y(p.y+p.y2)}" height="${Math.max(1,b2-y(p.y+p.y2))}" fill="var(--sl)" opacity=".45"/>`});(c.marks||[]).forEach(k=>{const p=P[k.i],t=y(p.y+(p.y2||0))-4;o+=`<path d="M${x(k.i)-5} ${t-8} l5 8 l5 -8z" fill="var(--blu)"/>`})}
  else{
   if(c.dots)P.forEach((p,i)=>{if(ok(p.dy))o+=`<circle cx="${x(i)}" cy="${y(p.dy)}" r="2.2" fill="var(--sl)" opacity=".55"/>`});
   let d='',pen=0;P.forEach((p,i)=>{if(!ok(p.y)){if(!p.skip)pen=0;return}d+=(pen?'L':'M')+x(i).toFixed(1)+' '+y(p.y).toFixed(1);pen=1});
   o+=`<path d="${d}" fill="none" stroke="var(--ink)" stroke-width="2" stroke-linejoin="round"/>`;
   let li=n-1;while(li>=0&&!ok(P[li].y))li--;if(li>=0)o+=`<circle cx="${x(li)}" cy="${y(P[li].y)}" r="4" fill="${P[li].h?'var(--bg)':'var(--ink)'}" stroke="var(--ink)" stroke-width="2"/>`;
   (c.marks||[]).forEach(k=>{o+=`<path d="M${x(k.i)-4} ${Tp+ih} l4 -7 l4 7z" fill="var(--blu)"/>`})}
  s.innerHTML=o+'<g class="hv"></g>';
  fig.querySelectorAll('.cm').forEach(e=>e.remove());
  const tw=Math.min(300,W);(c.notes||[]).forEach(k=>{const l=x(k.i)-6;fig.insertAdjacentHTML('beforeend',`<span class="cm ht" tabindex="0" style="left:${x(k.i)}px"><i></i><span class="tipbox" role="tooltip" style="width:${tw}px;left:${Math.max(-l,Math.min(0,W-tw-l))}px">${esc(k.t)}</span></span>`)});
  // hover: the nearest point, its own day as a blue dot, and its values
  s._hv=mx=>{let bi=-1,best=1e9;P.forEach((p,i)=>{if(!ok(p.y)&&!ok(p.dy))return;const q=Math.abs(x(i)-mx);if(q<best){best=q;bi=i}});
   if(bi<0)return hide();
   const p=P[bi],X=x(bi);let h=`<line x1="${X}" x2="${X}" y1="${Tp}" y2="${Tp+ih}" stroke="var(--sl)" stroke-dasharray="2 3"/>`;
   if(c.kind!=='bar'&&ok(p.y))h+=`<circle cx="${X}" cy="${y(p.y)}" r="5.5" fill="none" stroke="var(--ink)" stroke-width="2"/>`;
   if(ok(p.dy)){const Y=y(p.dy);h+=Y<Tp?`<path d="M${X-5} ${Tp+7} l5 -7 l5 7z" fill="var(--blu)"/>`:Y>Tp+ih?`<path d="M${X-5} ${Tp+ih-7} l5 7 l5 -7z" fill="var(--blu)"/>`:`<circle cx="${X}" cy="${Y}" r="4.5" fill="var(--blu)" stroke="var(--bg)" stroke-width="1.5"/>`}
   s.querySelector('.hv').innerHTML=h;
   if(!p.tip)return;tip.innerHTML=p.tip;tip.style.display='block';const w=tip.offsetWidth;tip.style.left=Math.max(0,Math.min(W-w,X-w/2))+'px'};
 };
 const mv=e=>{if(e.target.closest('.cm')||!s._hv)return hide();s._hv(e.clientX-s.getBoundingClientRect().left)};
 fig.addEventListener('pointermove',mv);fig.addEventListener('pointerdown',mv);fig.addEventListener('pointerleave',hide);
 OBS.observe(s);s._d();
}
// internal comments: the week's note, placed on that week's first point
const wk7=d=>addD(d,7);
const noteMarks=(b,P)=>weeks(b).filter(w=>w.comment).map(w=>{const e=wk7(w.start),i=P.findIndex(p=>p.x==='W'+w.w||p.d>=w.start&&p.d<e);return i<0?null:{i,t:`W${w.w} · ${w.comment}`}}).filter(Boolean);
// manual entries (admin): every brand can type daily rows and weekly reports; kept in this browser
const MF=[['spend','Total Spend','number',.01],['impr','Impressions','number',1],['clicks','Link Clicks','number',1],['metaP','Meta Purchases','number',1],['orders','Orders','number',1],['newC','New Customers','number',1],['rev','Revenue','number',.01]];
const FD={brand:[['vertical','Vertical','text'],['market','Market','text'],['live','Live since','date'],['target','Target CPA (new customer)','number',.01],['feeP','Management fee %','number',.1],['am','Account manager','text'],['contact','Brand contact','email'],['terms','Payment terms','text'],['notes','Internal notes','area']],
 daily:MF,man:MF,in:[['top','Top-up received','number',.01],['costs','Our costs','number',.01],['note','Note (internal comment, optional)','area']]};
let OPEN=false,MSG='';
function apply(e){
 const b=B[e.b];
 if(e.t==='brand')Object.assign(b,e.v);
 else if(e.t==='daily'){const C=b.daily_performance.campaigns;let ci=C.indexOf(e.c);if(ci<0)ci=C.push(e.c)-1;const R=b.daily_performance.rows,row=[e.d,ci,...K.map(k=>e.v[k])],i=R.findIndex(r=>r[0]===e.d&&r[1]===ci);if(i<0)R.push(row);else R[i]=row;R.sort((p,q)=>p[0]<q[0]?-1:p[0]>q[0]?1:p[1]-q[1])}
 else if(e.t==='man'){weeks(b);const ty=b.weekly_manual[e.start],n=(tms(b._end)-tms(e.start))/DAY+1;b.weekly_manual[e.start]={days:ty?ty.days:n>=1&&n<7?n:7,...e.v}}
 else if(e.t==='in'){const o=b.weekly_inputs[e.start]||(b.weekly_inputs[e.start]={top:0,costs:0,comment:''});o.top=e.v.top;o.costs=e.v.costs;if(e.v.note)o.comment=o.comment?o.comment+' · '+e.v.note:e.v.note}
 reset(b);
}
const srcRuns=W=>{const o=[];W.forEach(w=>{const l=o.at(-1);if(l&&l.s===w.src)l.b=w.w;else o.push({s:w.src,a:w.w,b:w.w})});return o.map(r=>`${r.a===r.b?'W'+r.a:`W${r.a}–W${r.b}`} ${LBL[r.s]}`).join(' · ')};
function entry(b){
 const W=weeks(b),l=W.at(-1),nx=addD(l.start,7),wo=W.map(w=>[w.start,`W${w.w} · ${dl(w.start)}`]),man=wo.concat([[nx,`W${isoW(nx)} · ${dl(nx)} (new)`]]);
 const wsel=ws=>`<label class="full">Week<select name="start">${ws.map(([v,t])=>`<option value="${v}"${v===l.start?' selected':''}>${t}</option>`).join('')}</select></label>`;
 const inp=([k,t,ty,st])=>ty==='area'?`<label class="full">${t}<textarea name="${k}" rows="2" maxlength="300"></textarea></label>`:`<label>${t}<input name="${k}" type="${ty}"${ty==='number'?` min="0" step="${st}"`:''} required></label>`;
 const F=(t,title,desc,keys)=>`<form data-t="${t}"><div class="full"><b><code>${title}</code></b><div class="sl small">${desc}</div></div>${keys}${FD[t].map(inp).join('')}<div class="full st" data-st aria-live="polite"></div><button class="btn full">Save</button></form>`;
 const dailyF=F('daily','daily_performance','One row per campaign and day, for any day since the account started. Normally pulled from Meta Ads and the store. Type a new name to add a campaign.',`<label>Date<input name="d" type="date" min="${b.live}" max="${TODAY}" value="${b._end}" required></label><label>Campaign<input name="c" list="cl${SEL}" value="${esc(b.daily_performance.campaigns[0]||'')}" placeholder="e.g. Prospecting | Broad" maxlength="60" required></label><datalist id="cl${SEL}">${b.daily_performance.campaigns.map(c=>`<option value="${esc(c)}">`).join('')}</datalist>`);
 const manF=F('man','weekly_manual','The 7 results for a whole week. Never split into days.',wsel(man));
 const inF=F('in','weekly_inputs','Typed every week: no feed provides them. Fee, profit and balance are calculated. A note is added after any note already on that week.',wsel(wo));
 const brF=F('brand','brands','Typed once when the account starts. A new fee rate recalculates every week\'s fee and balance.',`<div class="full sl small">Brand: <b>${esc(b.name)}</b></div>`);
 return `<details class="entry"${OPEN?' open':''}><summary>Add data for ${esc(b.name)} <span class="chip adm">admin only</span></summary>
 <div class="rule"><b>Which numbers count for a week</b><ol><li><b>Daily rows</b>, once every day of the week is filled (in the current week, every day so far).</li><li><b>Otherwise the weekly report.</b> Daily rows typed for that week are kept and take over when its last day is in.</li><li><b>Otherwise the daily rows so far</b>, marked incomplete. Nothing is guessed or set to 0.</li></ol><div class="sl small">Top-up, our costs and the note are always typed per week. Fee, profit and balance are always calculated.</div><div class="small" style="margin-top:6px"><b>${esc(b.name)} now:</b> ${srcRuns(W)}</div></div>
 <div class="forms">${dailyF}${manF}${inF}${brF}</div>
 <p class="sl small">${MSG?esc(MSG)+' · ':''}Every save is written to <code>dashboard/${FILE}</code>.</p></details>`;
}
function cur(b,f){const t=f.dataset.t,E=f.elements;
 if(t==='brand')return {...b,feeP:b.feeP*100};
 if(t==='daily'){const ci=b.daily_performance.campaigns.indexOf(E.c.value.trim()),r=b.daily_performance.rows.find(r=>r[0]===E.d.value&&r[1]===ci);return r&&Object.fromEntries(K.map((k,j)=>[k,r[j+2]]))}
 if(t==='man')return b.weekly_manual[E.start.value];
 return b.weekly_inputs[E.start.value]&&{...b.weekly_inputs[E.start.value],note:''}}
// the status line under a form: what this entry will do under the hierarchy
function stat(f){
 const b=B[SEL],t=f.dataset.t,E=f.elements,el=f.querySelector('[data-st]'),W=weeks(b),find=s=>W.find(w=>w.start===s);let h='',warn=false;
 if(t==='daily'&&E.d.value){const d=E.d.value,s=mon0(d),w=find(s),end=d>b._end?d:b._end,exp=Math.min(7,(tms(end)-tms(s))/DAY+1),n=(w?w.nd:0)+(b.daily_performance.rows.some(r=>r[0]===d)?0:1),wk='W'+isoW(s);
  h=n>=exp?`After saving, ${wk} has daily rows for all ${exp} days${exp<7?' so far':''}: <b>the daily rows are used</b>.`:`After saving, ${wk} has daily rows for ${n} of ${exp} days. ${b.weekly_manual[s]?'<b>Its weekly report is still used</b> until all are in.':'<b>Shown as incomplete</b> until all are in.'}`}
 if(t==='man'){const w=find(E.start.value),wk=E.start.selectedOptions[0].text.split(' ·')[0];
  if(w&&w.nd&&w.nd>=w.exp){warn=true;h=`<b>Daily rows already cover all ${w.exp} days of ${wk}${w.exp<7?' so far':''}.</b> They are used, so this weekly report would be stored but not shown.`}
  else h=w&&w.nd?`${wk} has daily rows for ${w.nd} of ${w.exp} days. This weekly report is used until all are in.`:`No daily rows for ${wk}. This weekly report is used.`}
 if(t==='in'){const w=find(E.start.value);h=w&&w.comment?`Note on this week now: ${esc(w.comment)}`:'No note on this week yet.'}
 if(el){el.innerHTML=h;el.classList.toggle('warn',warn);f.querySelector('.btn').textContent=warn?'Save anyway':'Save'}
}
function fill(f){const v=cur(B[SEL],f);FD[f.dataset.t].forEach(([k,,ty])=>f.elements[k].value=v&&v[k]!=null?(ty==='number'?+(+v[k]).toFixed(2):v[k]):'');stat(f)}
const short=v=>Math.abs(v)>=1000?(v<0?'−':'')+'$'+(Math.abs(v)/1000).toFixed(0)+'k':$f(0)(v);
// cards
function card(b,m,admin){
 const tag=admin&&m.who==='admin'?' <span class="chip adm">admin only</span>':'';
 const acct=CAMP>=0&&m.cat==='Money'?' · whole account':'';
 const head=per=>`<div class="ct" tabindex="0">${TIP(m.t,m.tip)}${tag}<span class="per">${per}${acct}</span></div>`;
 if(m.special==='camp'){
  if(CAMP>=0)return '';
  const a=camp(b,28).filter(r=>r.has);if(!a.length)return '';
  const z=camp(b,7),mx=Math.max(...a.map(r=>r.cpa||0),...a.map(r=>z[r.i].cpa||0),b.target)*1.08;
  return `<div class="card wide">${head(`Last 28 days (bar) · last 7 days · line = target ${$f(0)(b.target)}`)}<div class="bars">${a.map(r=>{const q=r.cpa/b.target,col=q>T.cpaR?'var(--red)':q>T.cpaA?'var(--amb)':'var(--grn)';return `<div class="row"><span>${esc(r.c)}</span><span class="track"><span class="fill" style="width:${((r.cpa||0)/mx*100).toFixed(1)}%;background:${col}"></span><span class="tick" style="left:${(b.target/mx*100).toFixed(1)}%"></span></span><span class="num"><b>${$f(2)(r.cpa)}</b><br><span class="sl small">28 days</span></span><span class="num">${$f(2)(z[r.i].cpa)}<br><span class="sl small">7 days</span></span></div>`}).join('')}</div></div>`}
 if(m.special==='run'){
  const x=base(b);
  return `<div class="card" data-chart="run">${head('Today · balance by week')}<div class="val ${x.cur.bal<=0||x.run<T.runR?'bad':''}">${x.cur.bal<=0?'Overdrawn':x.run.toFixed(1)+' days'}</div><div class="sub">Balance ${$f(0)(x.cur.bal)} · spending ${$f(0)(x.burn)}/day incl. fee · ▲ top-up</div><div class="fig"></div></div>`}
 if(m.special==='stmt'){
  const W=weeks(b),paid=W.reduce((a,w)=>a+w.top,0),used=W.reduce((a,w)=>a+w.spend+w.fee,0);
  return `<div class="card" data-chart="stmt">${head('Weekly')}<div class="val">${$f(0)(used)}</div><div class="sub">spent of ${$f(0)(paid)} paid in · <span class="sw" style="background:var(--ink)"></span>ad spend <span class="sw" style="background:var(--sl);opacity:.5"></span>fee · ▼ top-up</div><div class="fig"></div></div>`}
 const S=series(b,m),last=S.last,cmp=S.cmp;
 const tg=m.tgt?m.tgt(b):null,cls=tg&&ok(last)?(last>tg?'bad':'ok'):'';
 const dlt=ok(last)&&ok(cmp)?`${last>=cmp?'▲':'▼'} ${Math.abs((last/cmp-1)*100).toFixed(0)}% vs ${S.cmpTxt}`:'';
 return `<div class="card" data-k="${m.k}">${head(S.label)}<div class="val ${cls}">${m.fmt(last)}</div><div class="sub">${tg?`target ${$f(0)(tg)} · ${xf(last/tg)} · `:''}${dlt}</div><div class="fig"></div></div>`;
}
function drawCards(root,b,admin){
 const nm=P=>admin?noteMarks(b,P):null,W=weeks(b),marks=W.map((w,i)=>w.top?{i}:null).filter(Boolean);
 root.querySelectorAll('.card[data-k]').forEach(el=>{const m=M.find(q=>q.k===el.dataset.k),S=series(b,m);S.pts.forEach(p=>p.tip=tipOf(p,m.fmt,admin));chart(el.querySelector('.fig'),{pts:S.pts,dots:!!m.daily,ref:m.tgt?m.tgt(b):null,refL:'target',ax:m.k==='mar'?pf(0):m.fmt===xf?(v=>v.toFixed(1)+'×'):m.fmt,kind:m.k==='mar'?'bar':'line',zero:m.k==='mar',notes:nm(S.pts)})});
 const top=w=>w.top?` · top-up ${$f(0)(w.top)}`:'';
 root.querySelectorAll('.card[data-chart=run]').forEach(el=>{const pts=W.map(w=>({x:'W'+w.w,y:w.bal,h:w.days<7,tip:wkHead(w,admin)+`<br>${w.days<7?'Balance so far':'Balance at week end'}: <b>${$f(0)(w.bal)}</b>${top(w)}`}));chart(el.querySelector('.fig'),{pts,notes:nm(pts),ref:0,refL:'zero',zero:true,ax:short,marks})});
 root.querySelectorAll('.card[data-chart=stmt]').forEach(el=>{const pts=W.map(w=>({x:'W'+w.w,y:w.spend,y2:w.fee,h:w.days<7,tip:wkHead(w,admin)+`<br>Ad spend <b>${$f(0)(w.spend)}</b> · fee <b>${$f(0)(w.fee)}</b>${top(w)}`}));chart(el.querySelector('.fig'),{kind:'bar',zero:true,pts,notes:nm(pts),ax:short,marks})});
}
function campSel(b){
 const use=useWeeks(b),cs=[...new Set(b.daily_performance.rows.filter(r=>use.has(mon0(r[0]))).map(r=>r[1]))].sort((p,q)=>p-q);
 return cs.length?`<div class="campbar"><span class="sl small">Campaign</span><div class="seg" role="group" aria-label="Campaign">${[-1,...cs].map(i=>`<button data-c="${i}" aria-pressed="${CAMP===i}">${esc(i<0?'All campaigns':b.daily_performance.campaigns[i])}</button>`).join('')}</div></div>`:'';
}
function cats(b,admin){
 return CATS.map(([c,why])=>{const ms=M.filter(m=>m.cat===c&&(admin?true:m.who!=='admin'));const html=ms.map(m=>card(b,m,admin)).join('');return html?`<h3>${c==='Money'&&admin?'Money and the agency':c}</h3><div class="sl small">${why}</div><div class="grid">${html}</div>`:''}).join('');
}
// admin status
function status(b){
 const keep=CAMP;CAMP=-1;
 const x=base(b),S=series(b,M.find(m=>m.k==='cpan')),cpa=S.last,ratio=cpa/b.target,roas=series(b,M.find(m=>m.k==='roas')).last,wl=x.full.at(-1),mar=wl.profit/wl.fee,lp=S.pts[S.li];
 CAMP=keep;
 const rl=x.cur.bal<=0||x.run<T.runR?'r':x.run<T.runA?'a':'g',cl=ratio>T.cpaR?'r':ratio>T.cpaA?'a':'g',ml=mar<0?'r':mar<T.mar?'a':'g';
 return {x,cpa,ratio,roas,wl,mar,rl,cl,ml,win:lp&&lp.src==='daily'?'7 days':'W'+(lp&&lp.w?lp.w.w:wl.w)};
}
const ord={r:0,a:1,g:2,b:3};
let V='admin',SEL=0;
function admin(){
 const st=B.map(status);
 const Q=[];
 B.forEach((b,i)=>{const s=st[i],n=`<b>${esc(b.name)}</b>`;
  if(s.rl!=='g')Q.push([s.rl,s.x.cur.bal<=0?`${n}: balance ${$f(0)(s.x.cur.bal)}, still spending ${$f(0)(s.x.burn)}/day.`:`${n}: ${s.x.run.toFixed(1)} days of budget left. Ask for a top-up.`]);
  if(s.cl!=='g')Q.push([s.cl,`${n}: CPA (new) ${$f(2)(s.cpa)} is ${xf(s.ratio)} the ${$f(0)(b.target)} target (${s.win}).`]);
  if(s.ml!=='g')Q.push([s.ml,`${n}: agency margin ${pf(0)(s.mar)} of fee in W${s.wl.w}.`]);
  const z=camp(b,7);camp(b,28).forEach(r=>{if(!r.has)return;const q=r.cpa/b.target,q7=z[r.i].cpa/b.target;if(q>T.cpaR)Q.push(['r',`${n} / ${esc(r.c)}: CPA (new) ${$f(2)(r.cpa)} over 28 days, ${xf(q)} target.`]);else if(q7>T.cpaR)Q.push(['a',`${n} / ${esc(r.c)}: last 7 days at ${xf(q7)} target (early warning).`])});
  if(s.ratio<=T.scale&&s.rl==='g')Q.push(['b',`${n}: CPA at ${xf(s.ratio)} target with ${s.x.run.toFixed(0)} days of runway. Room to propose a larger budget.`]);
 });
 Q.sort((a,b)=>ord[a[0]]-ord[b[0]]);
 const red=st.filter(s=>[s.rl,s.cl,s.ml].includes('r')).length;
 const b=B[SEL],cm=weeks(b).filter(w=>w.comment);
 $('#app').innerHTML=`<h2>Today, <span class="key">${red} of ${B.length}</span> brands need action</h2><div class="sl small">Thu 3 Dec 2026 · data through 2 Dec · red: runway under ${T.runR} days, CPA over ${T.cpaR}× target, or margin below 0</div>
 <div class="top" style="margin-top:16px"><div class="scroll"><table class="mx"><thead><tr><th>Brand</th>${[['Runway','run'],['CPA (new) vs target','cpa'],['ROAS','roas'],['Agency margin','mar']].map(([t,k])=>`<th><span class="ht" tabindex="0">${TIP(t,TH[k])}</span></th>`).join('')}</tr></thead><tbody>${st.map((s,i)=>`<tr tabindex="0" data-i="${i}" class="${i===SEL?'on':''}"><th>${esc(B[i].name)}<span class="sl small" style="display:block;font-weight:400">${esc(B[i].am)} · target ${$f(0)(B[i].target)}</span></th><td class="${s.rl}"><b>${s.x.cur.bal<=0?'Overdrawn':s.x.run.toFixed(1)+' d'}</b><span>${$f(0)(s.x.cur.bal)}</span></td><td class="${s.cl}"><b>${xf(s.ratio)}</b><span>${$f(2)(s.cpa)} · ${s.win}</span></td><td><b>${xf(s.roas)}</b><span>${s.win}</span></td><td class="${s.ml}"><b>${pf(0)(s.mar)}</b><span>W${s.wl.w}</span></td></tr>`).join('')}</tbody></table></div>
 <div><b>Needs attention</b><ol class="q">${Q.map(q=>`<li><i class="${q[0]}"></i><span>${q[1]}</span></li>`).join('')}</ol></div></div>
 <div class="brandbar"><b style="font-size:18px">${esc(b.name)}</b><div class="seg" id="bs" role="group" aria-label="Brand">${B.map((x,i)=>`<button data-i="${i}" aria-pressed="${i===SEL}">${esc(x.name)}</button>`).join('')}</div></div>
 <div class="notes small"><div><b>Internal note</b> <span class="chip adm">admin only</span><br>${esc(b.notes||'—')}</div><div><b>Internal comments</b> <span class="chip adm">admin only</span> <span class="sl">· dotted line on the charts</span>${cm.length?`<ul>${cm.map(w=>`<li><b>W${w.w}</b> ${esc(w.comment)}</li>`).join('')}</ul>`:'<br>—'}</div></div>
 ${entry(b)}${campSel(b)}${cats(b,true)}`;
 drawCards($('#app'),b,true);
 $('#app').querySelectorAll('form[data-t]').forEach(fill);
}
function brand(i){
 const b=B[i];weeks(b);
 $('#app').innerHTML=`<h2>${esc(b.name)}</h2><div class="sl small">Your Meta ads report · data through ${dl(b._end)} 2026 · target cost per new customer ${$f(0)(b.target)} · management fee ${(b.feeP*100).toFixed(0)}% of ad spend · account manager ${esc(b.am)}</div>${campSel(b)}${cats(b,false)}`;
 drawCards($('#app'),b);
}
const VIEWS=[['admin','Admin'],...B.map((b,i)=>['brand-'+i,'Brand: '+b.name.split(' ')[0]])];
function go(){
 CAMP=-1;const h=location.hash.slice(1);V=VIEWS.some(v=>v[0]===h)?h:'admin';
 $('#view').innerHTML=VIEWS.map(([k,l])=>`<button data-v="${k}" aria-pressed="${k===V}">${esc(l)}</button>`).join('');
 V==='admin'?admin():brand(+V.split('-')[1]);
}
$('#view').addEventListener('click',e=>{const v=e.target.dataset.v;if(v){location.hash=v;if(location.hash.slice(1)!==v)go()}});
$('#app').addEventListener('click',e=>{const c=e.target.closest('[data-c]');if(c){CAMP=+c.dataset.c;V==='admin'?admin():brand(+V.split('-')[1]);return}const t=e.target.closest('[data-i]');if(!t||V!=='admin')return;SEL=+t.dataset.i;CAMP=-1;MSG='';admin()});
$('#app').addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&e.target.matches('tr[data-i]')){e.preventDefault();SEL=+e.target.dataset.i;MSG='';admin()}});
$('#app').addEventListener('toggle',e=>{if(e.target.matches('details.entry'))OPEN=e.target.open},true);
$('#app').addEventListener('change',e=>{const f=e.target.form;if(f?.dataset.t&&['start','d','c'].includes(e.target.name))fill(f)});
$('#app').addEventListener('submit',async e=>{e.preventDefault();const f=e.target,t=f.dataset.t,E=f.elements,b=B[SEL],en={b:SEL,t,v:{}};
 FD[t].forEach(([k,,ty])=>en.v[k]=ty==='number'?+E[k].value:E[k].value.trim());
 if(t==='brand')en.v.feeP/=100;
 if(t==='daily'){en.d=E.d.value;en.c=E.c.value.trim();if(!en.c)return}else if(t!=='brand')en.start=E.start.value;
 apply(en);
 const r=await fetch(FILE,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(D,(k,v)=>k[0]==='_'?undefined:v)}).catch(()=>null);
 const ws=t==='daily'?mon0(en.d):en.start,w=ws&&weeks(b).find(x=>x.start===ws),wk=ws?'W'+isoW(ws):'';
 MSG=t==='brand'?'Brand setup saved':t==='daily'?`${en.c} on ${dl(en.d)} saved · ${wk} uses its ${LBL[w.src]}`:t==='in'?`${wk} inputs saved`:`${wk} weekly report saved${w.src==='daily'?' · not shown, the daily rows cover the week':''}`;
 if(!r||!r.ok)MSG='NOT SAVED: could not write '+FILE+'. Reload to see what the file holds';
 admin()});
addEventListener('hashchange',go);
go();
}
</script>
</body>
</html>
```

@me
add this respond and all the code to the here

and then delete all the unnecessary files in the repo

(with a screenshot of this note open in Obsidian)

@ai
I added the last exchange and all the code to the note, and cleaned up the repo. I couldn't see the note in Obsidian itself, so please glance at it once.

## The note

At the end of "Full conversations with ai tools" there's a new chat, **Dashboard in the repo · Claude Code**, with three messages:
- your request (build the dashboard in the repo, with the data in a separate file), and a line saying a screenshot was attached;
- my reply, word for word;
- a third message with the full code of `server.py`, `test_server.py` and `dashboard/index.html`. I left out `reports.json` because it's data, not code.

I made one change to the note's structure. Its chat block was opened and closed with three backticks, so the first code block in a reply would have ended the chat early. The block now uses four backticks, so code blocks can sit inside it.

**Not seen in Obsidian:** Obsidian is on another desktop and its window image was out of date. Your rules say not to move it, so I checked the block by reading it the same way the chat plugin does: 4 chats are found, and every code block is properly closed. A copy of the note from before the change is at `/private/tmp/claude-501/s/987766925052/scratchpad/note.backup.md`.

## Repo cleanup

| File | What I did | Why |
|---|---|---|
| `.env.example` | Deleted | The project has no settings or secrets |
| `CLAUDE.md` | Deleted | It was empty. I also removed the README links to it and to the old `SPEC.md` |
| `.claude/launch.json` | Deleted | It only let the browser pane open the page |
| `graphify-out/` | Kept, ignored by git | Your rules ask to keep this graph up to date. I updated it after the deletions |
| `~$weekly-and-daily-reports.xlsx` | Kept, ignored by git | Excel has the workbook open and uses this file while it's open. It goes away when you close the workbook |
| `AI-Builder-home-assignment.pdf`, `weekly-and-daily-reports.xlsx` | Kept | They're the brief and the source data |

`.env.example` and `CLAUDE.md` were committed before, so `git checkout` can bring them back. After the cleanup the test still passes and the dashboard still loads at http://localhost:8000.

Should I commit these changes?

@me
why do i need the server.py?
change the reports.json - to a csv or something that supports excel that the system can get back to the format the account directors are used to fills data

add this to the Full conversations with ai tools note

@ai
You need `server.py` because a web page can read files but can't write them to your disk, so something on the computer has to take each save and write it. The data is now in three CSV files that open in Excel and look like the workbook's tabs.

## Why `server.py` is needed

- **Saving:** browsers don't let a web page write files to your disk, for security. Without a server, edits could only stay inside one browser, which is what the sketch did.
- **Loading:** most browsers also won't let a page opened straight from disk (`file://`) read the files next to it.
- **Converting and checking:** it turns the CSV files into what the page draws, and refuses any row it can't read.
- **Hosting:** the submission needs a link the reviewers can open, so some server has to run anyway. This one is 133 lines of Python with nothing to install.

## The data is now in CSV files

`reports.json` is gone. The data is in three CSV files in `data/`. They use the workbook's own column names, with a `Brand` column instead of one tab per brand:

| File | Like the workbook's | One row per |
|---|---|---|
| `brands.csv` | `Brands` tab | brand |
| `weekly.csv` | `INT - ... weekly` tabs | brand and week |
| `daily.csv` | `Daily - ...` tabs | brand, date and campaign |

- **Only typed columns are stored**, as in your minimum-columns design. Week number, end date, fee, balance, profit and every metric are still calculated.
- **One new column, `Days`, in `weekly.csv`:** how many days a weekly report covers, which is 3 for the current week. The workbook didn't need it, because its last row was simply left half-filled.
- **Blank cells mean what they do in the workbook:** no top-up that week, or no weekly report for that week.
- **Saves:** each one rewrites the files. They're saved so that Excel reads them as UTF-8, and a comment with commas and quotes stays in one cell.
- **Editing in Excel works**, as long as dates stay `YYYY-MM-DD` and numbers stay plain. If a cell can't be read, the page names the file, line and column instead of guessing. The workbook's own Peak & Pine tab stores dates as text like `11/09/2026`, and that's the kind of cell this refuses.

## What I checked

- **Same data:** the CSV files hold exactly what `reports.json` held, and saving them again gives byte-identical files.
- **Dashboard unchanged:** the numbers are the same as before (Nordwell 24.3 days of runway, Lumera 3.2, Peak & Pine −$4,477).
- **Saves from the forms:**
  - A Peak & Pine top-up, with a comment containing commas and quotes, changed one row of `weekly.csv`.
  - A Nordwell daily row added one line to `daily.csv`.
- **Editing a CSV by hand:**
  - A typed row dated `12/07/2026` stopped the page with "weekly.csv line 41: Start Date is '12/07/2026', expected a date written YYYY-MM-DD".
  - With the date fixed, the new week showed up: Peak & Pine's balance went to $5,923, and the comment appeared in the list.

I then put the CSV files back to their original contents. The over-engineering review found nothing to cut. You had removed `test_server.py` and `graphify-out/`, so I didn't bring them back or run graphify. The README now explains the CSV files and why the server is needed.

The note "Full conversations with ai tools" now has this exchange and the previous one (the cleanup), which wasn't in it yet. The new code is there too: `server.py` in full, the changes to `dashboard/index.html`, and the first lines of each CSV file.

@ai
The code after this step. `server.py` was rewritten, so it is here in full. `dashboard/index.html` changed in only a few lines, so here is just the change. The data is now CSV, so the first lines of each file are shown too.

### server.py

```python
"""Serve the dashboard and keep its data in CSV files that open in Excel.
Run: python3 server.py, then open http://localhost:8000"""
import csv
import io
import json
import os
from datetime import date
from functools import partial
from http.server import HTTPServer, SimpleHTTPRequestHandler

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')

# CSV column -> dashboard field. Column names are the workbook's, so the files read like its tabs.
BRAND = [('Brand', 'name'), ('Vertical', 'vertical'), ('Market', 'market'), ('Live since', 'live'),
         ('Target CPA (new customer)', 'target'), ('Management fee', 'feeP'), ('Account manager', 'am'),
         ('Brand contact', 'contact'), ('Payment terms', 'terms'), ('Internal notes', 'notes')]
RESULTS = [('Total Spend', 'spend'), ('Impressions', 'impr'), ('Link Clicks', 'clicks'),
           ('Meta Purchases', 'metaP'), ('Orders', 'orders'), ('New Customers', 'newC'), ('Revenue', 'rev')]
DAILY = ['Brand', 'Date', 'Campaign', 'Spend'] + [c for c, _ in RESULTS[1:]]
WEEKLY = ['Brand', 'Start Date', 'Days', 'Top-up received'] + [c for c, _ in RESULTS] + ['Our costs', 'Internal comment']


def cell(where, row, col, kind='num'):
    # ponytail: plain numbers and YYYY-MM-DD dates only; a row Excel rewrote as 11/30/2026 or $1,234 is refused, not guessed
    v = (row.get(col) or '').strip()
    try:
        if kind == 'text':
            return v
        if kind == 'date':
            date.fromisoformat(v)
            return v
        if kind == 'num0' and not v:  # blank top-up or costs = none that week
            return 0
        return int(v) if v.lstrip('-').isdigit() else float(v)
    except ValueError:
        raise ValueError(f"{where}: {col} is '{v}', expected "
                         + ('a date written YYYY-MM-DD' if kind == 'date' else 'a plain number')) from None


def rows(name):
    with open(os.path.join(DATA, name), newline='', encoding='utf-8-sig') as f:
        for line, row in enumerate(csv.DictReader(f), 2):
            yield f'{name} line {line}', row


def load():
    """The CSV files -> the dashboard's data: per brand, its fields and three stored tables."""
    brands = {}
    for where, r in rows('brands.csv'):
        b = {f: cell(where, r, c, 'date' if f == 'live' else 'num' if f in ('target', 'feeP') else 'text') for c, f in BRAND}
        brands[b['name']] = {**b, 'daily_performance': {'campaigns': [], 'rows': []}, 'weekly_manual': {}, 'weekly_inputs': {}}

    def brand(where, r):
        if r.get('Brand') not in brands:
            raise ValueError(f"{where}: brand '{r.get('Brand')}' is not in brands.csv")
        return brands[r['Brand']]

    for where, r in rows('daily.csv'):
        d = brand(where, r)['daily_performance']
        c = cell(where, r, 'Campaign', 'text')
        if c not in d['campaigns']:
            d['campaigns'].append(c)
        d['rows'].append([cell(where, r, 'Date', 'date'), d['campaigns'].index(c)] + [cell(where, r, col) for col in DAILY[3:]])
    for where, r in rows('weekly.csv'):
        b, s = brand(where, r), cell(where, r, 'Start Date', 'date')
        b['weekly_inputs'][s] = {'top': cell(where, r, 'Top-up received', 'num0'), 'costs': cell(where, r, 'Our costs', 'num0'),
                                 'comment': cell(where, r, 'Internal comment', 'text')}
        if (r.get('Days') or '').strip():  # blank Days and results = no weekly report for that week
            b['weekly_manual'][s] = {'days': cell(where, r, 'Days'), **{f: cell(where, r, c) for c, f in RESULTS}}
    return {'brands': list(brands.values())}


def save(data):
    """The dashboard's data -> the CSV files. Every file is built before any is written."""
    out = {}

    def table(name, cols, rs):
        f = io.StringIO()
        w = csv.writer(f, lineterminator='\n')
        w.writerow(cols)
        w.writerows(rs)
        out[name] = f.getvalue()

    def week(b, s):
        m, i = b['weekly_manual'].get(s), b['weekly_inputs'].get(s, {})
        res = [m['days']] + [m[f] for _, f in RESULTS] if m else [''] * (len(RESULTS) + 1)
        return [b['name'], s, res[0], i.get('top') or ''] + res[1:] + [i.get('costs') or '', i.get('comment', '')]

    bs = data['brands']
    table('brands.csv', [c for c, _ in BRAND], [[b[f] for _, f in BRAND] for b in bs])
    table('daily.csv', DAILY, [[b['name'], r[0], b['daily_performance']['campaigns'][r[1]]] + r[2:]
                               for b in bs for r in b['daily_performance']['rows']])
    table('weekly.csv', WEEKLY, [week(b, s) for b in bs for s in sorted({*b['weekly_manual'], *b['weekly_inputs']})])
    for name, text in out.items():
        tmp = os.path.join(DATA, name + '.tmp')
        with open(tmp, 'w', encoding='utf-8-sig', newline='') as f:  # BOM: Excel then reads the file as UTF-8
            f.write(text)
        os.replace(tmp, os.path.join(DATA, name))  # a crash mid-write never leaves a half-written file


class Handler(SimpleHTTPRequestHandler):
    # Browsers can read files but never write them to disk, so saves come here. Everything else is dashboard/ as static files.
    def reply(self, code, body='', ctype='text/plain; charset=utf-8'):
        body = body.encode()
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path != '/api/reports':
            return super().do_GET()
        try:
            self.reply(200, json.dumps(load()), 'application/json')
        except (OSError, ValueError) as e:
            self.reply(500, str(e))

    def do_PUT(self):
        if self.path != '/api/reports':
            return self.reply(404, 'Not found')
        try:
            save(json.loads(self.rfile.read(int(self.headers['Content-Length']))))
        except (TypeError, ValueError, KeyError, IndexError, AttributeError) as e:
            return self.reply(400, f'the data was not in the expected shape ({e!r})')
        self.reply(204)


if __name__ == '__main__':
    # ponytail: single-threaded server and last save wins; add per-row writes if several people edit at once
    print('Dashboard on http://localhost:8000')
    HTTPServer(('127.0.0.1', 8000), partial(Handler, directory=os.path.join(HERE, 'dashboard'))).serve_forever()
```

### dashboard/index.html (changes)

```diff
--- dashboard/index.html (before)
+++ dashboard/index.html (now)
@@ -108,11 +108,11 @@
 <body>
 <header><div class="wrap"><h1>Meta Ads reporting</h1><div class="seg" id="view" role="group" aria-label="View"></div></div></header>
 <main class="wrap" id="app"></main>
-<footer class="wrap">Data from dashboard/data/reports.json, through Wed 2 Dec 2026. Each metric uses its own window: rolling 7 days for efficiency, rolling 4 weeks for slow-moving shares, full weeks for money. Hover a chart for each point: its day as a blue dot, or its week.</footer>
+<footer class="wrap">Data from the CSV files in data/, through Wed 2 Dec 2026. Each metric uses its own window: rolling 7 days for efficiency, rolling 4 weeks for slow-moving shares, full weeks for money. Hover a chart for each point: its day as a blue dot, or its week.</footer>
 <script type="module">
 {
-const FILE='data/reports.json';
-const D=await fetch(FILE,{cache:'no-store'}).then(r=>{if(!r.ok)throw r.status;return r.json()}).catch(e=>{document.getElementById('app').textContent='Could not load '+FILE+'. Start the server (python3 server.py) and open http://localhost:8000.';throw e});
+const API='api/reports';// server.py reads and writes the CSV files in data/
+const D=await fetch(API,{cache:'no-store'}).then(async r=>{if(!r.ok)throw await r.text();return r.json()}).catch(e=>{document.getElementById('app').textContent='Could not load the data: '+e+'. Check the CSV files in data/, start the server (python3 server.py) and open http://localhost:8000.';throw e});
 const B=D.brands,$=s=>document.querySelector(s);
 const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const ok=v=>v!=null&&isFinite(v);
@@ -128,9 +128,9 @@
 const DAY=864e5,tms=d=>Date.parse(d+'T00:00Z'),addD=(d,n)=>new Date(tms(d)+n*DAY).toISOString().slice(0,10);
 const mon0=d=>addD(d,-((new Date(tms(d)).getUTCDay()+6)%7));
 const isoW=d=>{const th=tms(mon0(d))+3*DAY;return 1+Math.floor((th-Date.UTC(new Date(th).getUTCFullYear(),0,1))/(7*DAY))};
-const ASOF=D.asOf,TODAY='2026-12-03';
+const ASOF='2026-12-02',TODAY='2026-12-03';
 const LBL={daily:'daily rows',weekly:'weekly report',partial:'daily rows, incomplete'};
-// stored tables per brand, as in the data file: daily_performance, weekly_manual, weekly_inputs. Everything else is derived.
+// stored tables per brand, as server.py builds them from the CSV files: daily_performance, weekly_manual, weekly_inputs. Everything else is derived.
 const reset=b=>['_W','_b','_ds'].forEach(k=>delete b[k]);
 // which numbers count for a week: 1 daily rows once every day is filled (current week: every day so far), 2 else the weekly report, 3 else the daily rows so far (incomplete)
 function weeks(b){
@@ -291,7 +291,7 @@
  return `<details class="entry"${OPEN?' open':''}><summary>Add data for ${esc(b.name)} <span class="chip adm">admin only</span></summary>
  <div class="rule"><b>Which numbers count for a week</b><ol><li><b>Daily rows</b>, once every day of the week is filled (in the current week, every day so far).</li><li><b>Otherwise the weekly report.</b> Daily rows typed for that week are kept and take over when its last day is in.</li><li><b>Otherwise the daily rows so far</b>, marked incomplete. Nothing is guessed or set to 0.</li></ol><div class="sl small">Top-up, our costs and the note are always typed per week. Fee, profit and balance are always calculated.</div><div class="small" style="margin-top:6px"><b>${esc(b.name)} now:</b> ${srcRuns(W)}</div></div>
  <div class="forms">${dailyF}${manF}${inF}${brF}</div>
- <p class="sl small">${MSG?esc(MSG)+' · ':''}Every save is written to <code>dashboard/${FILE}</code>.</p></details>`;
+ <p class="sl small">${MSG?esc(MSG)+' · ':''}Every save is written to the CSV files in <code>data/</code>.</p></details>`;
 }
 function cur(b,f){const t=f.dataset.t,E=f.elements;
  if(t==='brand')return {...b,feeP:b.feeP*100};
@@ -399,10 +399,10 @@
  if(t==='brand')en.v.feeP/=100;
  if(t==='daily'){en.d=E.d.value;en.c=E.c.value.trim();if(!en.c)return}else if(t!=='brand')en.start=E.start.value;
  apply(en);
- const r=await fetch(FILE,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(D,(k,v)=>k[0]==='_'?undefined:v)}).catch(()=>null);
+ const r=await fetch(API,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(D,(k,v)=>k[0]==='_'?undefined:v)}).catch(()=>null);
  const ws=t==='daily'?mon0(en.d):en.start,w=ws&&weeks(b).find(x=>x.start===ws),wk=ws?'W'+isoW(ws):'';
  MSG=t==='brand'?'Brand setup saved':t==='daily'?`${en.c} on ${dl(en.d)} saved · ${wk} uses its ${LBL[w.src]}`:t==='in'?`${wk} inputs saved`:`${wk} weekly report saved${w.src==='daily'?' · not shown, the daily rows cover the week':''}`;
- if(!r||!r.ok)MSG='NOT SAVED: could not write '+FILE+'. Reload to see what the file holds';
+ if(!r||!r.ok)MSG='NOT SAVED: '+(r?await r.text():'the server is not running')+'. Reload to see what the files hold';
  admin()});
 addEventListener('hashchange',go);
 go();
```

### data/

`data/brands.csv`, first lines:

```csv
Brand,Vertical,Market,Live since,Target CPA (new customer),Management fee,Account manager,Brand contact,Payment terms,Internal notes
Nordwell,Supplements,US,2026-09-07,45,0.15,Maya,marketing@nordwell.example,"Prepaid, top-up on request",Best account. Nobody has asked the brand about a bigger budget yet.
Lumera Skin,Skincare,US,2026-09-07,55,0.15,Tom,growth@lumeraskin.example,"Prepaid, top-up on request",Slow to pay. Thin margin for us because of the weekly creative refresh.
```

`data/weekly.csv`, first lines:

```csv
Brand,Start Date,Days,Top-up received,Total Spend,Impressions,Link Clicks,Meta Purchases,Orders,New Customers,Revenue,Our costs,Internal comment
Nordwell,2026-09-07,7,25000,1501.23,61010,1289,28,27,21,1720.3,391,
Nordwell,2026-09-14,7,,2981.9,121170,2607,92,82,65,5068.04,370,
```

`data/daily.csv`, first lines:

```csv
Brand,Date,Campaign,Spend,Impressions,Link Clicks,Meta Purchases,Orders,New Customers,Revenue
Nordwell,2026-10-26,Prospecting | UGC,481.32,16789,238,20,17,15,1174.52
Nordwell,2026-10-26,Prospecting | Video,246.46,11101,346,4,3,3,174.07
```

@me
I want the csv files to match exactly the original excel structure
for allowing to go back to how it was before

add this to the Full conversations with ai tools note

@ai
The CSV files in `data/` now match the workbook tab for tab. There are 9 files named like its 9 tabs, each with the same title line, the same columns in the same order, the newest week first and the same `TOTAL` row. Opening one in Excel gives back that tab with the numbers it held, except in a few cells where the workbook broke the dashboard's own data rules.

## One file per tab

| Workbook tab | File in `data/` |
|---|---|
| `Brands` | `Brands.csv` |
| `INT - Nordwell weekly`, `INT - Lumera weekly`, `INT - Peak weekly` | `INT - <brand> weekly.csv` |
| `BRAND - Nordwell weekly`, `BRAND - Lumera weekly`, `BRAND - Peak weekly` | `BRAND - <brand> weekly.csv` |
| `Daily - Nordwell`, `Daily - Lumera` | `Daily - <brand>.csv` |

- **Same layout as each tab:** line 1 is the tab's title, for example "Nordwell Spons Weekly Report (internal)". Line 2 has the column names, then come the rows. The weekly files end with the `TOTAL` row, where amounts are summed and the ratios (CPM, CTR, both CPAs, AOV) are the average of the weeks, as in the workbook.
- **Every column is back,** including the calculated ones the previous version left out: year, week number, end date, balance, CPM, CTR, both CPAs, AOV, fee and profit. The `BRAND` files stop at the management fee, as the brand's tab did.
- **The `Days` and `Brand` columns I had added are gone.** Each brand has its own files again.
- **The dashboard reads back only what people type:** the brand setup, the daily rows, and from the `INT` files the start date, top-up, the 7 results, our costs and the comment. The calculated columns and the `BRAND` files are rewritten on every save, so typing into them in Excel changes nothing.
- **A week typed in Excel works the old way.** Fill in the typed columns of a new row and leave the rest blank. The next save from the dashboard fills in the rest.

## How it compares to the workbook

I compared every cell of the new files with the workbook. They're identical except here, where the workbook broke the dashboard's rules:

- **Nordwell W47 (16 Nov):** the weekly report says $5,195.32 of spend, but all 7 days of daily rows are in and add up to $6,117.14. The dashboard uses the daily rows, so the file does too.
- **Nordwell W44:** the workbook had this week twice. It's now there once, from its daily rows.
- **Lumera W38 and W40:** the spend was text (`$4,667.65`, `$4,450.55`), so the ratios were blank. It's now a number, and the ratios are filled in.
- **Peak & Pine dates:** they were text like `11/09/2026`. They're now real dates.
- **`TOTAL` rows** change with the fixes above. Peak & Pine's total CPA for new customers is 52.1329 instead of 52.133, because the workbook rounded that one cell differently.

**What a CSV can't keep:** the workbook's cell formats (`$` amounts, CTR as a percentage, dates shown as DD/MM/YYYY) and its 9 tabs in one file. CSV holds values only, so Excel shows plain numbers, like CTR as 0.0207 instead of 2.07%. The workbook had no formulas, so no calculation is lost.

## What I checked

- **Dashboard unchanged:** Nordwell 24.3 days of runway and a $23,168 balance, Lumera 3.2 days, Peak & Pine overdrawn at −$4,477.
- **Round trip:** reading the files and saving them again gives byte-identical files.
- **Saves from the forms, in the browser:**
  - A Peak & Pine top-up of $10,000, with the comment `Paid, "finally", after two reminders.`, changed week 49 in both Peak & Pine files and their `TOTAL` rows.
  - A Nordwell daily row for 3 Dec was added to `Daily - Nordwell.csv` and updated week 49.
  - Typing a weekly report for Nordwell W47 still warns that its daily rows are complete and are used instead.
- **A week typed by hand:** a W50 row in `INT - Peak weekly.csv`, with only the typed columns filled in, loaded correctly (balance −$4,077). The next save filled in its calculated columns.

I then put the files back to their original contents. The over-engineering review found nothing to cut. You had removed `test_server.py` and `graphify-out/`, so I didn't bring them back or run graphify. The README's data section now describes the 9 files.

The note "Full conversations with ai tools" now has this exchange, with `server.py` in full, the changes to `dashboard/index.html` and the first lines of a few files.

Should I add a one-command export that puts the 9 files back into one Excel workbook, with the `$`, `%` and date formats?

@ai
The code after this step. `server.py` was rewritten, so it is here in full. `dashboard/index.html` changed in only a few lines, so here is just the change. The first lines of a few of the 9 files in `data/` are shown too.

### server.py

```python
"""Serve the dashboard and keep its data as CSV files laid out exactly like the workbook's sheets.
Run: python3 server.py, then open http://localhost:8000"""
import csv
import io
import json
import os
from datetime import date, timedelta
from functools import partial
from http.server import HTTPServer, SimpleHTTPRequestHandler

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
AS_OF = '2026-12-02'  # the data is up to date through this day

# One CSV file per sheet: line 1 the sheet's title, line 2 its column names, then its rows, newest first.
BRAND = [('Brand', 'name'), ('Vertical', 'vertical'), ('Market', 'market'), ('Live since', 'live'),
         ('Target CPA (new customer)', 'target'), ('Management fee', 'feeP'), ('Account manager', 'am'),
         ('Brand contact', 'contact'), ('Payment terms', 'terms'), ('Internal notes', 'notes')]
RESULTS = [('Total Spend', 'spend'), ('Impressions', 'impr'), ('Link Clicks', 'clicks'),
           ('Meta Purchases', 'metaP'), ('Orders', 'orders'), ('New Customers', 'newC'), ('Revenue', 'rev')]
KEYS = [f for _, f in RESULTS]
DAILY = ['Date', 'Campaign', 'Spend'] + [c for c, _ in RESULTS[1:]]
WEEK = ['Year', 'Week #', 'Start Date', 'End Date', 'Top-up received', 'Brand Balance', 'Total Spend', 'Impressions',
        'Link Clicks', 'CPM', 'CTR', 'Meta Purchases', 'Orders', 'New Customers', 'Revenue', 'CPA (all orders)',
        'CPA (new customers)', 'AOV', 'Management fee', 'Our costs', 'Our profit', 'Internal comment']
BRAND_WEEK = WEEK[:WEEK.index('Management fee') + 1]  # the brand's sheet stops before our costs
RATIOS = [('CPM', 'spend', 'impr', 1000), ('CTR', 'clicks', 'impr', 1), ('CPA (all orders)', 'spend', 'orders', 1),
          ('CPA (new customers)', 'spend', 'newC', 1), ('AOV', 'rev', 'orders', 1)]


def short(b):
    # ponytail: sheets are named by the brand's first word, as in the workbook; two brands sharing one would clash
    return b['name'].split()[0]


def cell(where, row, col, kind='num'):
    # ponytail: plain numbers and YYYY-MM-DD dates only; a cell Excel rewrote as 30/11/2026 or $1,234 is refused, not guessed
    v = (row.get(col) or '').strip()
    try:
        if kind == 'text':
            return v
        if kind == 'date':
            date.fromisoformat(v)
            return v
        if kind == 'num0' and not v:  # blank top-up or costs = none that week
            return 0
        return int(v) if v.lstrip('-').isdigit() else float(v)
    except ValueError:
        raise ValueError(f"{where}: {col} is '{v}', expected "
                         + ('a date written YYYY-MM-DD' if kind == 'date' else 'a plain number')) from None


def sheet(name):
    with open(os.path.join(DATA, name), newline='', encoding='utf-8-sig') as f:
        lines = csv.reader(f)
        next(lines, None)  # the title
        cols = next(lines, [])
        for n, row in enumerate(lines, 3):
            if row and row[0] == 'TOTAL':
                return
            if any(c.strip() for c in row):
                yield f'{name} line {n}', dict(zip(cols, row))


def load():
    """The sheets -> the dashboard's data. Only typed columns are read; the calculated ones are rewritten on every save."""
    brands = []
    for where, r in sheet('Brands.csv'):
        b = {f: cell(where, r, c, 'date' if f == 'live' else 'num' if f in ('target', 'feeP') else 'text') for c, f in BRAND}
        brands.append({**b, 'daily_performance': {'campaigns': [], 'rows': []}, 'weekly_manual': {}, 'weekly_inputs': {}})
    for b in brands:
        d = b['daily_performance']
        if os.path.exists(os.path.join(DATA, f'Daily - {short(b)}.csv')):
            for where, r in reversed(list(sheet(f'Daily - {short(b)}.csv'))):  # oldest first keeps the campaigns in order
                c = cell(where, r, 'Campaign', 'text')
                if c not in d['campaigns']:
                    d['campaigns'].append(c)
                d['rows'].append([cell(where, r, 'Date', 'date'), d['campaigns'].index(c)] + [cell(where, r, col) for col in DAILY[2:]])
        for where, r in sheet(f'INT - {short(b)} weekly.csv'):
            s = cell(where, r, 'Start Date', 'date')
            b['weekly_inputs'][s] = {'top': cell(where, r, 'Top-up received', 'num0'), 'costs': cell(where, r, 'Our costs', 'num0'),
                                     'comment': cell(where, r, 'Internal comment', 'text')}
            if (r.get('Total Spend') or '').strip():  # results filled = a weekly report (daily rows still win when complete)
                b['weekly_manual'][s] = {f: cell(where, r, c) for c, f in RESULTS}
    return {'asOf': AS_OF, 'brands': brands}


def weeks(b):
    """Each week's numbers by the dashboard's rule: the daily rows once every day is in, else the weekly report,
    else the daily rows so far. Same rule as weeks() in dashboard/index.html."""
    rows, man = b['daily_performance']['rows'], b['weekly_manual']
    end = date.fromisoformat(max([AS_OF] + [r[0] for r in rows]))
    daily = {}
    for r in rows:
        day = date.fromisoformat(r[0])
        d = daily.setdefault((day - timedelta(day.weekday())).isoformat(), {'n': set(), **dict.fromkeys(KEYS, 0)})
        d['n'].add(r[0])
        for k, v in zip(KEYS, r[2:]):
            d[k] += v
    out, bal = [], 0
    for s in sorted({*man, *daily}):
        exp = max(0, min(7, (end - date.fromisoformat(s)).days + 1))
        d = daily.get(s)
        src = 'daily' if d and len(d['n']) >= exp else 'weekly' if s in man else 'partial'
        i = b['weekly_inputs'].get(s, {})
        w = {'start': s, 'src': src, 'top': i.get('top', 0), 'costs': i.get('costs', 0), 'comment': i.get('comment', ''),
             **{k: (man[s] if src == 'weekly' else d)[k] for k in KEYS}}
        w['fee'] = w['spend'] * b['feeP']
        w['profit'] = w['fee'] - w['costs']
        bal += w['top'] - w['spend'] - w['fee']
        w['bal'] = bal
        out.append(w)
    return out


def rnd(x, d=2):
    x = round(x, d)
    return int(x) if x == int(x) else x  # -4477, not -4477.0, as the workbook shows it


def week_row(w):
    s = date.fromisoformat(w['start'])
    v = {'Year': s.isocalendar()[0], 'Week #': f'Week {s.isocalendar()[1]}', 'Start Date': w['start'],
         'End Date': (s + timedelta(6)).isoformat(), 'Top-up received': w['top'] or '', 'Brand Balance': rnd(w['bal']),
         'Our costs': w['costs'] or '', 'Internal comment': w['comment']}
    if w['src'] != 'partial':  # a week with only some of its daily rows keeps its results blank, so they are never read back as a weekly report
        v.update({c: rnd(w[f]) for c, f in RESULTS + [('Management fee', 'fee'), ('Our profit', 'profit')]})
        v.update({c: rnd(w[a] / w[d] * k, 4) for c, a, d, k in RATIOS if w[d]})  # dividing by 0 leaves the cell blank, as the workbook did
    return [v.get(c, '') for c in WEEK]


def total_row(W):
    """The workbook's TOTAL row: amounts are the sum of the rows as shown, ratios are the average of the weeks."""
    full = [w for w in W if w['src'] != 'partial']
    v = {'Year': 'TOTAL', 'Top-up received': sum(w['top'] for w in W), 'Our costs': sum(w['costs'] for w in W),
         **{c: rnd(sum(round(w[f], 2) for w in full)) for c, f in RESULTS + [('Management fee', 'fee'), ('Our profit', 'profit')]}}
    for c, a, d, k in RATIOS:
        xs = [w[a] / w[d] * k for w in full if w[d]]
        v[c] = rnd(sum(xs) / len(xs), 4) if xs else ''
    return [v.get(c, '') for c in WEEK]


def save(data):
    """The dashboard's data -> every sheet. Every file is built before any is written."""
    out = {}

    def table(name, title, cols, rs):
        f = io.StringIO()
        w = csv.writer(f, lineterminator='\n')
        w.writerows([[title] + [''] * (len(cols) - 1), cols] + rs)
        out[name] = f.getvalue()

    bs = data['brands']
    table('Brands.csv', 'Meta sponsored brands - account list (internal)', [c for c, _ in BRAND], [[b[f] for _, f in BRAND] for b in bs])
    for b in bs:
        W = weeks(b)
        rs = [week_row(w) for w in reversed(W)] + [total_row(W)]
        table(f'INT - {short(b)} weekly.csv', f"{b['name']} Spons Weekly Report (internal)", WEEK, rs)
        table(f'BRAND - {short(b)} weekly.csv', f"{b['name']} - Meta Ads Weekly Report", BRAND_WEEK, [r[:len(BRAND_WEEK)] for r in rs])
        d = b['daily_performance']
        if d['rows']:
            table(f'Daily - {short(b)}.csv', f"{b['name']} - daily by campaign", DAILY,
                  [[r[0], d['campaigns'][r[1]]] + r[2:] for r in sorted(d['rows'], key=lambda r: (r[0], r[1]), reverse=True)])
    for name, text in out.items():
        tmp = os.path.join(DATA, name + '.tmp')
        with open(tmp, 'w', encoding='utf-8-sig', newline='') as f:  # BOM: Excel then reads the file as UTF-8
            f.write(text)
        os.replace(tmp, os.path.join(DATA, name))  # a crash mid-write never leaves a half-written file


class Handler(SimpleHTTPRequestHandler):
    # Browsers can read files but never write them to disk, so saves come here. Everything else is dashboard/ as static files.
    def reply(self, code, body='', ctype='text/plain; charset=utf-8'):
        body = body.encode()
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path != '/api/reports':
            return super().do_GET()
        try:
            self.reply(200, json.dumps(load()), 'application/json')
        except (OSError, ValueError) as e:
            self.reply(500, str(e))

    def do_PUT(self):
        if self.path != '/api/reports':
            return self.reply(404, 'Not found')
        try:
            save(json.loads(self.rfile.read(int(self.headers['Content-Length']))))
        except (TypeError, ValueError, KeyError, IndexError, AttributeError) as e:
            return self.reply(400, f'the data was not in the expected shape ({e!r})')
        self.reply(204)


if __name__ == '__main__':
    # ponytail: single-threaded server and last save wins; add per-row writes if several people edit at once
    print('Dashboard on http://localhost:8000')
    HTTPServer(('127.0.0.1', 8000), partial(Handler, directory=os.path.join(HERE, 'dashboard'))).serve_forever()
```

### dashboard/index.html (changes)

```diff
--- dashboard/index.html (before)
+++ dashboard/index.html (now)
@@ -111,7 +111,7 @@
 <footer class="wrap">Data from the CSV files in data/, through Wed 2 Dec 2026. Each metric uses its own window: rolling 7 days for efficiency, rolling 4 weeks for slow-moving shares, full weeks for money. Hover a chart for each point: its day as a blue dot, or its week.</footer>
 <script type="module">
 {
-const API='api/reports';// server.py reads and writes the CSV files in data/
+const API='api/reports';// server.py reads and writes the CSV files in data/, one per sheet of the original workbook
 const D=await fetch(API,{cache:'no-store'}).then(async r=>{if(!r.ok)throw await r.text();return r.json()}).catch(e=>{document.getElementById('app').textContent='Could not load the data: '+e+'. Check the CSV files in data/, start the server (python3 server.py) and open http://localhost:8000.';throw e});
 const B=D.brands,$=s=>document.querySelector(s);
 const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
@@ -128,7 +128,7 @@
 const DAY=864e5,tms=d=>Date.parse(d+'T00:00Z'),addD=(d,n)=>new Date(tms(d)+n*DAY).toISOString().slice(0,10);
 const mon0=d=>addD(d,-((new Date(tms(d)).getUTCDay()+6)%7));
 const isoW=d=>{const th=tms(mon0(d))+3*DAY;return 1+Math.floor((th-Date.UTC(new Date(th).getUTCFullYear(),0,1))/(7*DAY))};
-const ASOF='2026-12-02',TODAY='2026-12-03';
+const ASOF=D.asOf,TODAY='2026-12-03';
 const LBL={daily:'daily rows',weekly:'weekly report',partial:'daily rows, incomplete'};
 // stored tables per brand, as server.py builds them from the CSV files: daily_performance, weekly_manual, weekly_inputs. Everything else is derived.
 const reset=b=>['_W','_b','_ds'].forEach(k=>delete b[k]);
@@ -141,7 +141,7 @@
  return b._W=[...new Set([...Object.keys(b.weekly_manual),...Object.keys(dm)])].sort().map(s=>{
   const exp=Math.max(0,Math.min(7,(tms(end)-tms(s))/DAY+1)),dd=dm[s],nd=dd?dd.n.size:0,ty=b.weekly_manual[s];
   const src=nd&&nd>=exp?'daily':ty?'weekly':'partial',v=src==='weekly'?ty:dd,inp=b.weekly_inputs[s]||{top:0,costs:0,comment:''};
-  const w={w:isoW(s),start:s,src,nd,exp,days:src==='weekly'?ty.days:nd,top:inp.top,costs:inp.costs,comment:inp.comment};
+  const w={w:isoW(s),start:s,src,nd,exp,days:src==='weekly'?exp||7:nd,top:inp.top,costs:inp.costs,comment:inp.comment};
   K.forEach(k=>w[k]=v[k]);w.fee=w.spend*b.feeP;w.profit=w.fee-w.costs;bal+=w.top-w.spend-w.fee;w.bal=bal;return w});
 }
 const useWeeks=b=>new Set(weeks(b).filter(w=>w.src!=='weekly').map(w=>w.start));
@@ -274,7 +274,7 @@
  const b=B[e.b];
  if(e.t==='brand')Object.assign(b,e.v);
  else if(e.t==='daily'){const C=b.daily_performance.campaigns;let ci=C.indexOf(e.c);if(ci<0)ci=C.push(e.c)-1;const R=b.daily_performance.rows,row=[e.d,ci,...K.map(k=>e.v[k])],i=R.findIndex(r=>r[0]===e.d&&r[1]===ci);if(i<0)R.push(row);else R[i]=row;R.sort((p,q)=>p[0]<q[0]?-1:p[0]>q[0]?1:p[1]-q[1])}
- else if(e.t==='man'){weeks(b);const ty=b.weekly_manual[e.start],n=(tms(b._end)-tms(e.start))/DAY+1;b.weekly_manual[e.start]={days:ty?ty.days:n>=1&&n<7?n:7,...e.v}}
+ else if(e.t==='man')b.weekly_manual[e.start]={...e.v};
  else if(e.t==='in'){const o=b.weekly_inputs[e.start]||(b.weekly_inputs[e.start]={top:0,costs:0,comment:''});o.top=e.v.top;o.costs=e.v.costs;if(e.v.note)o.comment=o.comment?o.comment+' · '+e.v.note:e.v.note}
  reset(b);
 }
@@ -304,7 +304,7 @@
  if(t==='daily'&&E.d.value){const d=E.d.value,s=mon0(d),w=find(s),end=d>b._end?d:b._end,exp=Math.min(7,(tms(end)-tms(s))/DAY+1),n=(w?w.nd:0)+(b.daily_performance.rows.some(r=>r[0]===d)?0:1),wk='W'+isoW(s);
   h=n>=exp?`After saving, ${wk} has daily rows for all ${exp} days${exp<7?' so far':''}: <b>the daily rows are used</b>.`:`After saving, ${wk} has daily rows for ${n} of ${exp} days. ${b.weekly_manual[s]?'<b>Its weekly report is still used</b> until all are in.':'<b>Shown as incomplete</b> until all are in.'}`}
  if(t==='man'){const w=find(E.start.value),wk=E.start.selectedOptions[0].text.split(' ·')[0];
-  if(w&&w.nd&&w.nd>=w.exp){warn=true;h=`<b>Daily rows already cover all ${w.exp} days of ${wk}${w.exp<7?' so far':''}.</b> They are used, so this weekly report would be stored but not shown.`}
+  if(w&&w.nd&&w.nd>=w.exp){warn=true;h=`<b>Daily rows already cover all ${w.exp} days of ${wk}${w.exp<7?' so far':''}.</b> They are used, so this weekly report would be ignored.`}
   else h=w&&w.nd?`${wk} has daily rows for ${w.nd} of ${w.exp} days. This weekly report is used until all are in.`:`No daily rows for ${wk}. This weekly report is used.`}
  if(t==='in'){const w=find(E.start.value);h=w&&w.comment?`Note on this week now: ${esc(w.comment)}`:'No note on this week yet.'}
  if(el){el.innerHTML=h;el.classList.toggle('warn',warn);f.querySelector('.btn').textContent=warn?'Save anyway':'Save'}
```

### data/

`data/Brands.csv`, first lines:

```csv
Meta sponsored brands - account list (internal),,,,,,,,,
Brand,Vertical,Market,Live since,Target CPA (new customer),Management fee,Account manager,Brand contact,Payment terms,Internal notes
Nordwell,Supplements,US,2026-09-07,45,0.15,Maya,marketing@nordwell.example,"Prepaid, top-up on request",Best account. Nobody has asked the brand about a bigger budget yet.
Lumera Skin,Skincare,US,2026-09-07,55,0.15,Tom,growth@lumeraskin.example,"Prepaid, top-up on request",Slow to pay. Thin margin for us because of the weekly creative refresh.
```

`data/INT - Nordwell weekly.csv`, first lines and the `TOTAL` row:

```csv
Nordwell Spons Weekly Report (internal),,,,,,,,,,,,,,,,,,,,,
Year,Week #,Start Date,End Date,Top-up received,Brand Balance,Total Spend,Impressions,Link Clicks,CPM,CTR,Meta Purchases,Orders,New Customers,Revenue,CPA (all orders),CPA (new customers),AOV,Management fee,Our costs,Our profit,Internal comment
2026,Week 49,2026-11-30,2026-12-06,,23168.28,2485.72,100296,2077,24.7838,0.0207,113,103,80,6601.39,24.1332,31.0715,64.0912,372.86,394,-21.14,
2026,Week 48,2026-11-23,2026-11-29,,26026.86,5842.76,243741,5286,23.9712,0.0217,239,216,170,13657.26,27.0498,34.3692,63.2281,876.41,337,539.41,
...
TOTAL,,,,100000,,66810.19,2756388,58356,24.2999,0.0212,2897,2586,2055,161704.48,28.3538,35.8378,62.6438,10021.52,4663,5358.52,
```

`data/BRAND - Nordwell weekly.csv`, first lines and the `TOTAL` row:

```csv
Nordwell - Meta Ads Weekly Report,,,,,,,,,,,,,,,,,,
Year,Week #,Start Date,End Date,Top-up received,Brand Balance,Total Spend,Impressions,Link Clicks,CPM,CTR,Meta Purchases,Orders,New Customers,Revenue,CPA (all orders),CPA (new customers),AOV,Management fee
2026,Week 49,2026-11-30,2026-12-06,,23168.28,2485.72,100296,2077,24.7838,0.0207,113,103,80,6601.39,24.1332,31.0715,64.0912,372.86
2026,Week 48,2026-11-23,2026-11-29,,26026.86,5842.76,243741,5286,23.9712,0.0217,239,216,170,13657.26,27.0498,34.3692,63.2281,876.41
...
TOTAL,,,,100000,,66810.19,2756388,58356,24.2999,0.0212,2897,2586,2055,161704.48,28.3538,35.8378,62.6438,10021.52
```

`data/Daily - Nordwell.csv`, first lines:

```csv
Nordwell - daily by campaign,,,,,,,,
Date,Campaign,Spend,Impressions,Link Clicks,Meta Purchases,Orders,New Customers,Revenue
2026-12-02,Retargeting | 30d,139.61,4161,87,12,11,6,822.14
2026-12-02,Prospecting | Video,255.9,12360,389,2,2,2,117.1
```

@me
did you make sure the dashboard follows the rules in the what you found in the data, what you did about it note ? if not fix it accordingly

put this and the fix in the note of the convesation eith ai tools history

@ai
No, I hadn't checked the dashboard against that note, and it broke 3 of its rules and skipped 6 of the things it says you did. It follows all of them now. The headline numbers didn't change: Nordwell has 24.3 days of runway, Lumera 3.2 days, and Peak & Pine is overdrawn at −$4,477.

## What didn't follow the note, and the fix

| The note says | What the dashboard did | Now |
|---|---|---|
| **Rule 1:** a week with daily rows uses them | A typed weekly report won until all 7 days of daily rows were in | The daily rows win as soon as a week has any, and the days without rows are flagged as missing |
| **Rule 3, finding 7:** every ratio is total ÷ total | The `TOTAL` rows averaged the weekly ratios. I had copied that from the workbook | Total ÷ total. Nordwell's CPA (all orders) is $25.84, not $28.35 |
| **Rule 5, finding 4:** missing stays missing | Lumera week 45 counted 0 orders, 0 new customers and $0 revenue. A blank cell was read as 0 or refused | Missing: blank in the files, left out of CPA, AOV, ROAS and the totals, and flagged in the admin view |
| **Finding 1:** week 44 marked as revised | No mark | `Week 44 (revised)` in both Nordwell weekly files, in the chart tooltips and at the top of the brand view |
| **Finding 3:** flag the understated brand report | No flag | Week 47 is marked revised, and its internal comment gives the $921.82 of spend and $138.27 of fee |
| **Finding 8:** "week to date, 3 of 7 days" | "3 of 7 days" | "week to date, 3 of 7 days", in the dashboard and in the `Week #` column |
| **Finding 9:** marked "typed weekly" | Labelled "weekly report" | "typed weekly" |
| **Finding 12:** alert "top-up requested 12 Nov, unanswered" | The alert gave only the balance | It adds the last top-up and the notes since: "Last top-up W45. W46: Asked brand for top-up 12 Nov. W48: Still no top-up." |
| **Finding 14:** top-ups as a dated list | Only markers on the chart | A "Top-ups received" list under the runway chart, for example "W37 (Sep 7) $25,000" |

Everything else already followed the note: rules 2, 4 and 6, and findings 2, 5, 6, 10, 11 and 13. The totals match it too, with Nordwell at $66,810.19 of spend and 2,586 orders, and Lumera at $54,025.66.

## How missing values work now

- **A blank cell is missing, never 0.** This covers results and `Our costs`. A blank top-up still means no payment that week (finding 14), and a blank `Total Spend` still means there's no weekly report.
- **Each number leaves out only what it can't use.** Lumera's CPA, AOV and ROAS leave out week 45, but CPM and CTR still count it, because its spend, impressions and clicks are known. A tooltip says when that happened, for example "7 days to this day, 4 missing left out".
- **It stays flagged until someone fills it in.** The admin list shows "Lumera Skin, W45: Orders, New Customers, Revenue missing".
- **The forms accept blanks.** Every result except spend can be left empty, and the field says "blank = missing".

## Data I changed, as the note decided

- **Lumera week 45:** in its 14 daily rows (2 campaigns × 7 days), the orders, new customers and revenue went from 0 to blank.
- **Nordwell weeks 44 and 47:** I added `(revised)` to `Week #` and put the reason in the internal comment. I wrote those two comments from your note, so reword them if you like.

## Two things to check in your note

- **The example in finding 7** says $25.95, not $28.43. With the corrected weeks, I get $25.84 total ÷ total ($25.91 without the unfinished week 49) against an average of $28.35.
- **A correction to my last answer:** the spends typed as text were Lumera weeks 39 and 41, as your note says, not 38 and 40. I left my earlier answer in the conversations note as it was, and this exchange records the correction.

## What I checked

- **The files:** compared with before, only the intended cells changed: the week-49 label, Nordwell weeks 44 and 47, Lumera week 45, and the `TOTAL` ratios. Reading and saving them again gives byte-identical files.
- **In the browser:**
  - Lumera's CPA on 5 Nov reads "7 days to this day, 4 missing left out: $56.44", and its AOV for week 48 reads "1 missing left out: $89.57".
  - The admin alerts, the revised line in the brand view and the list of top-ups all show as described above.
- **The forms:**
  - A daily row for Peak & Pine in week 49 warns that the typed weekly report will be ignored, and the button changes to "Save anyway".
  - I saved a Peak & Pine week 50 report with orders, new customers and revenue left blank. Those cells stayed blank in both Peak & Pine files and the files still loaded. The admin view flagged "Orders, New Customers, Revenue, Our costs missing", and the `TOTAL` CPA didn't change.

I then put the data back. The over-engineering review found nothing to cut. One choice to know about: the page works out which fields a number needs by reading its formula, rather than listing them a second time. The README now describes the rules, the marks in `Week #` and what a blank means.

This exchange is in the note "Full conversations with ai tools", in the "Dashboard in the repo" chat, with `server.py` in full, the changes to `dashboard/index.html` and the changed lines of the data files.

Should I update the example in finding 7 to $25.84 and $28.35?

@ai
The code after this step. `server.py` is here in full. `dashboard/index.html` changed in a few dozen lines, so here is just the change. Last come the changed lines of three data files (the other sheets changed in the same way: the week-49 label and the `TOTAL` ratios).

### server.py

```python
"""Serve the dashboard and keep its data as CSV files laid out exactly like the workbook's sheets.
Run: python3 server.py, then open http://localhost:8000"""
import csv
import io
import json
import os
from datetime import date, timedelta
from functools import partial
from http.server import HTTPServer, SimpleHTTPRequestHandler

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
AS_OF = '2026-12-02'  # the data is up to date through this day

# One CSV file per sheet: line 1 the sheet's title, line 2 its column names, then its rows, newest first.
BRAND = [('Brand', 'name'), ('Vertical', 'vertical'), ('Market', 'market'), ('Live since', 'live'),
         ('Target CPA (new customer)', 'target'), ('Management fee', 'feeP'), ('Account manager', 'am'),
         ('Brand contact', 'contact'), ('Payment terms', 'terms'), ('Internal notes', 'notes')]
RESULTS = [('Total Spend', 'spend'), ('Impressions', 'impr'), ('Link Clicks', 'clicks'),
           ('Meta Purchases', 'metaP'), ('Orders', 'orders'), ('New Customers', 'newC'), ('Revenue', 'rev')]
KEYS = [f for _, f in RESULTS]
DAILY = ['Date', 'Campaign', 'Spend'] + [c for c, _ in RESULTS[1:]]
WEEK = ['Year', 'Week #', 'Start Date', 'End Date', 'Top-up received', 'Brand Balance', 'Total Spend', 'Impressions',
        'Link Clicks', 'CPM', 'CTR', 'Meta Purchases', 'Orders', 'New Customers', 'Revenue', 'CPA (all orders)',
        'CPA (new customers)', 'AOV', 'Management fee', 'Our costs', 'Our profit', 'Internal comment']
BRAND_WEEK = WEEK[:WEEK.index('Management fee') + 1]  # the brand's sheet stops before our costs
RATIOS = [('CPM', 'spend', 'impr', 1000), ('CTR', 'clicks', 'impr', 1), ('CPA (all orders)', 'spend', 'orders', 1),
          ('CPA (new customers)', 'spend', 'newC', 1), ('AOV', 'rev', 'orders', 1)]


def short(b):
    # ponytail: sheets are named by the brand's first word, as in the workbook; two brands sharing one would clash
    return b['name'].split()[0]


def cell(where, row, col, kind='num'):
    # ponytail: plain numbers and YYYY-MM-DD dates only; a cell Excel rewrote as 30/11/2026 or $1,234 is refused, not guessed
    v = (row.get(col) or '').strip()
    try:
        if kind == 'text':
            return v
        if kind == 'date':
            date.fromisoformat(v)
            return v
        if not v and kind in ('num0', 'opt'):  # a blank top-up = no payment that week; any other blank stays missing, never 0 (Rule 5)
            return 0 if kind == 'num0' else None
        return int(v) if v.lstrip('-').isdigit() else float(v)
    except ValueError:
        raise ValueError(f"{where}: {col} is '{v}', expected "
                         + ('a date written YYYY-MM-DD' if kind == 'date' else 'a plain number')) from None


def sheet(name):
    with open(os.path.join(DATA, name), newline='', encoding='utf-8-sig') as f:
        lines = csv.reader(f)
        next(lines, None)  # the title
        cols = next(lines, [])
        for n, row in enumerate(lines, 3):
            if row and row[0] == 'TOTAL':
                return
            if any(c.strip() for c in row):
                yield f'{name} line {n}', dict(zip(cols, row))


def load():
    """The sheets -> the dashboard's data. Only typed columns are read; the calculated ones are rewritten on every save."""
    brands = []
    for where, r in sheet('Brands.csv'):
        b = {f: cell(where, r, c, 'date' if f == 'live' else 'num' if f in ('target', 'feeP') else 'text') for c, f in BRAND}
        brands.append({**b, 'daily_performance': {'campaigns': [], 'rows': []}, 'weekly_manual': {}, 'weekly_inputs': {}})
    for b in brands:
        d = b['daily_performance']
        if os.path.exists(os.path.join(DATA, f'Daily - {short(b)}.csv')):
            for where, r in reversed(list(sheet(f'Daily - {short(b)}.csv'))):  # oldest first keeps the campaigns in order
                c = cell(where, r, 'Campaign', 'text')
                if c not in d['campaigns']:
                    d['campaigns'].append(c)
                d['rows'].append([cell(where, r, 'Date', 'date'), d['campaigns'].index(c), cell(where, r, 'Spend')]
                                 + [cell(where, r, col, 'opt') for col in DAILY[3:]])
        for where, r in sheet(f'INT - {short(b)} weekly.csv'):
            s = cell(where, r, 'Start Date', 'date')
            b['weekly_inputs'][s] = {'top': cell(where, r, 'Top-up received', 'num0'), 'costs': cell(where, r, 'Our costs', 'opt'),
                                     'comment': cell(where, r, 'Internal comment', 'text'),
                                     # Week # is calculated, but "(revised)" in it marks a week corrected after the brand saw it
                                     'revised': 'revised' in cell(where, r, 'Week #', 'text')}
            if (r.get('Total Spend') or '').strip():  # results filled = a weekly report (ignored when the week has daily rows)
                b['weekly_manual'][s] = {f: cell(where, r, c, 'num' if f == 'spend' else 'opt') for c, f in RESULTS}
    return {'asOf': AS_OF, 'brands': brands}


def weeks(b):
    """Each week's numbers by the rules in "what you found in the data": its daily rows whenever it has any (Rule 1),
    else its typed weekly report (Rule 2). Same rule as weeks() in dashboard/index.html."""
    rows, man = b['daily_performance']['rows'], b['weekly_manual']
    end = date.fromisoformat(max([AS_OF] + [r[0] for r in rows]))
    daily = {}
    for r in rows:
        day = date.fromisoformat(r[0])
        d = daily.setdefault((day - timedelta(day.weekday())).isoformat(), {'n': set(), **dict.fromkeys(KEYS, 0)})
        d['n'].add(r[0])
        for k, v in zip(KEYS, r[2:]):
            d[k] = None if d[k] is None or v is None else d[k] + v  # one missing day leaves the week's total missing
    out, bal = [], 0
    for s in sorted({*man, *daily}):
        exp = max(0, min(7, (end - date.fromisoformat(s)).days + 1))
        d = daily.get(s)
        src = 'weekly' if not d else 'daily' if len(d['n']) >= exp else 'partial'
        i = b['weekly_inputs'].get(s, {})
        w = {'start': s, 'src': src, 'exp': exp, 'days': (exp or 7) if src == 'weekly' else len(d['n']), 'top': i.get('top', 0),
             'costs': i.get('costs'), 'comment': i.get('comment', ''), 'revised': i.get('revised', False),
             **{k: (man[s] if src == 'weekly' else d)[k] for k in KEYS}}
        w['fee'] = w['spend'] * b['feeP']
        w['profit'] = None if w['costs'] is None else w['fee'] - w['costs']
        bal += w['top'] - w['spend'] - w['fee']
        w['bal'] = bal
        out.append(w)
    return out


def rnd(x, d=2):
    x = round(x, d)
    return int(x) if x == int(x) else x  # -4477, not -4477.0, as the workbook shows it


AMOUNTS = RESULTS + [('Management fee', 'fee'), ('Our costs', 'costs'), ('Our profit', 'profit')]


def week_row(w):
    s = date.fromisoformat(w['start'])
    tags = ['revised'] if w['revised'] else []
    if w['days'] < 7:  # the current week, or a past week with days missing
        tags.append(('week to date, ' if w['exp'] < 7 else '') + f"{w['days']} of 7 days")
    v = {'Year': s.isocalendar()[0], 'Week #': f"Week {s.isocalendar()[1]}" + (f" ({', '.join(tags)})" if tags else ''),
         'Start Date': w['start'], 'End Date': (s + timedelta(6)).isoformat(), 'Top-up received': w['top'] or '',
         'Brand Balance': rnd(w['bal']), 'Internal comment': w['comment'],
         **{c: rnd(w[f]) for c, f in AMOUNTS if w[f] is not None},  # missing stays blank (Rule 5)
         **{c: rnd(w[a] / w[d] * k, 4) for c, a, d, k in RATIOS if w[a] is not None and w[d]}}  # so does dividing by 0
    return [v.get(c, '') for c in WEEK]


def total_row(W):
    """TOTAL: amounts are the sum of the rows as shown, ratios are total ÷ total (Rule 3), both leaving out missing weeks."""
    v = {'Year': 'TOTAL', 'Top-up received': sum(w['top'] for w in W),
         **{c: rnd(sum(round(w[f], 2) for w in W if w[f] is not None)) for c, f in AMOUNTS}}
    for c, a, d, k in RATIOS:
        ws = [w for w in W if w[a] is not None and w[d] is not None]
        den = sum(w[d] for w in ws)
        v[c] = rnd(sum(w[a] for w in ws) / den * k, 4) if den else ''
    return [v.get(c, '') for c in WEEK]


def save(data):
    """The dashboard's data -> every sheet. Every file is built before any is written."""
    out = {}

    def table(name, title, cols, rs):
        f = io.StringIO()
        w = csv.writer(f, lineterminator='\n')
        w.writerows([[title] + [''] * (len(cols) - 1), cols] + rs)
        out[name] = f.getvalue()

    bs = data['brands']
    table('Brands.csv', 'Meta sponsored brands - account list (internal)', [c for c, _ in BRAND], [[b[f] for _, f in BRAND] for b in bs])
    for b in bs:
        W = weeks(b)
        rs = [week_row(w) for w in reversed(W)] + [total_row(W)]
        table(f'INT - {short(b)} weekly.csv', f"{b['name']} Spons Weekly Report (internal)", WEEK, rs)
        table(f'BRAND - {short(b)} weekly.csv', f"{b['name']} - Meta Ads Weekly Report", BRAND_WEEK, [r[:len(BRAND_WEEK)] for r in rs])
        d = b['daily_performance']
        if d['rows']:
            table(f'Daily - {short(b)}.csv', f"{b['name']} - daily by campaign", DAILY,
                  [[r[0], d['campaigns'][r[1]]] + r[2:] for r in sorted(d['rows'], key=lambda r: (r[0], r[1]), reverse=True)])
    for name, text in out.items():
        tmp = os.path.join(DATA, name + '.tmp')
        with open(tmp, 'w', encoding='utf-8-sig', newline='') as f:  # BOM: Excel then reads the file as UTF-8
            f.write(text)
        os.replace(tmp, os.path.join(DATA, name))  # a crash mid-write never leaves a half-written file


class Handler(SimpleHTTPRequestHandler):
    # Browsers can read files but never write them to disk, so saves come here. Everything else is dashboard/ as static files.
    def reply(self, code, body='', ctype='text/plain; charset=utf-8'):
        body = body.encode()
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path != '/api/reports':
            return super().do_GET()
        try:
            self.reply(200, json.dumps(load()), 'application/json')
        except (OSError, ValueError) as e:
            self.reply(500, str(e))

    def do_PUT(self):
        if self.path != '/api/reports':
            return self.reply(404, 'Not found')
        try:
            save(json.loads(self.rfile.read(int(self.headers['Content-Length']))))
        except (TypeError, ValueError, KeyError, IndexError, AttributeError) as e:
            return self.reply(400, f'the data was not in the expected shape ({e!r})')
        self.reply(204)


if __name__ == '__main__':
    # ponytail: single-threaded server and last save wins; add per-row writes if several people edit at once
    print('Dashboard on http://localhost:8000')
    HTTPServer(('127.0.0.1', 8000), partial(Handler, directory=os.path.join(HERE, 'dashboard'))).serve_forever()
```

### dashboard/index.html (changes)

```diff
--- dashboard/index.html (before)
+++ dashboard/index.html (now)
@@ -124,32 +124,36 @@
 const T={cpaA:1,cpaR:1.2,runR:7,runA:14,mar:.25,scale:.8};
 const K=['spend','impr','clicks','metaP','orders','newC','rev'];
 const zero=()=>Object.fromEntries(K.map(k=>[k,0]));
-const add=rs=>{const s=zero();rs.forEach(r=>K.forEach(k=>s[k]+=r[k]));return s};
+const plus=(a,v)=>a==null||v==null?null:a+v;// one missing value leaves the total missing, never 0 (Rule 5)
+// the fields a metric's formula reads; a row missing any of them is left out of that metric (Rule 5)
+const need=m=>m.u||(m.u=(m.f+'').match(/\bs\.\w+/g).map(x=>x.slice(2)));
+const val=(m,s,b)=>s&&need(m).every(k=>ok(s[k]))?m.f(s,b):null;
+const add=(rs,m)=>{const u=need(m),s=Object.fromEntries(u.map(k=>[k,0]));rs=rs.filter(r=>u.every(k=>ok(r[k])));rs.forEach(r=>u.forEach(k=>s[k]+=r[k]));s._n=rs.length;return rs.length?s:null};
 const DAY=864e5,tms=d=>Date.parse(d+'T00:00Z'),addD=(d,n)=>new Date(tms(d)+n*DAY).toISOString().slice(0,10);
 const mon0=d=>addD(d,-((new Date(tms(d)).getUTCDay()+6)%7));
 const isoW=d=>{const th=tms(mon0(d))+3*DAY;return 1+Math.floor((th-Date.UTC(new Date(th).getUTCFullYear(),0,1))/(7*DAY))};
 const ASOF=D.asOf,TODAY='2026-12-03';
-const LBL={daily:'daily rows',weekly:'weekly report',partial:'daily rows, incomplete'};
+const LBL={daily:'daily rows',weekly:'typed weekly',partial:'daily rows, days missing'};
 // stored tables per brand, as server.py builds them from the CSV files: daily_performance, weekly_manual, weekly_inputs. Everything else is derived.
 const reset=b=>['_W','_b','_ds'].forEach(k=>delete b[k]);
-// which numbers count for a week: 1 daily rows once every day is filled (current week: every day so far), 2 else the weekly report, 3 else the daily rows so far (incomplete)
+// which numbers count for a week, by the rules in "what you found in the data": 1 its daily rows whenever it has any (days without rows are missing), 2 else its typed weekly report, never split into days
 function weeks(b){
  if(b._W)return b._W;
  const R=b.daily_performance.rows,end=b._end=R.reduce((a,r)=>r[0]>a?r[0]:a,ASOF),dm={};
- R.forEach(r=>{const s=mon0(r[0]),o=dm[s]||(dm[s]={n:new Set,...zero()});o.n.add(r[0]);K.forEach((k,i)=>o[k]+=r[i+2])});
+ R.forEach(r=>{const s=mon0(r[0]),o=dm[s]||(dm[s]={n:new Set,...zero()});o.n.add(r[0]);K.forEach((k,i)=>o[k]=plus(o[k],r[i+2]))});
  let bal=0;
  return b._W=[...new Set([...Object.keys(b.weekly_manual),...Object.keys(dm)])].sort().map(s=>{
   const exp=Math.max(0,Math.min(7,(tms(end)-tms(s))/DAY+1)),dd=dm[s],nd=dd?dd.n.size:0,ty=b.weekly_manual[s];
-  const src=nd&&nd>=exp?'daily':ty?'weekly':'partial',v=src==='weekly'?ty:dd,inp=b.weekly_inputs[s]||{top:0,costs:0,comment:''};
-  const w={w:isoW(s),start:s,src,nd,exp,days:src==='weekly'?exp||7:nd,top:inp.top,costs:inp.costs,comment:inp.comment};
-  K.forEach(k=>w[k]=v[k]);w.fee=w.spend*b.feeP;w.profit=w.fee-w.costs;bal+=w.top-w.spend-w.fee;w.bal=bal;return w});
+  const src=!nd?'weekly':nd>=exp?'daily':'partial',v=src==='weekly'?ty:dd,inp=b.weekly_inputs[s]||{top:0,costs:null,comment:''};
+  const w={w:isoW(s),start:s,src,nd,exp,days:src==='weekly'?exp||7:nd,top:inp.top,costs:inp.costs,comment:inp.comment,revised:inp.revised};
+  K.forEach(k=>w[k]=v[k]);w.fee=w.spend*b.feeP;w.profit=w.costs==null?null:w.fee-w.costs;bal+=w.top-w.spend-w.fee;w.bal=bal;return w});
 }
 const useWeeks=b=>new Set(weeks(b).filter(w=>w.src!=='weekly').map(w=>w.start));
 // daily values per day, only for weeks whose numbers come from the daily rows; c = campaign index or -1
 function dayVals(b,c){
  const C=b._ds||(b._ds={});if(C[c])return C[c];
  const use=useWeeks(b),m={};
- b.daily_performance.rows.forEach(r=>{if(!use.has(mon0(r[0])))return;const o=m[r[0]]||(m[r[0]]=zero());if(c<0||r[1]===c)K.forEach((k,i)=>o[k]+=r[i+2])});
+ b.daily_performance.rows.forEach(r=>{if(!use.has(mon0(r[0])))return;const o=m[r[0]]||(m[r[0]]=zero());if(c<0||r[1]===c)K.forEach((k,i)=>o[k]=plus(o[k],r[i+2]))});
  return C[c]=m;
 }
 function base(b){
@@ -168,9 +172,9 @@
  const P=[];
  for(let d=st;d<=en;d=addD(d,1)){
   const win=[];for(let j=0;j<n;j++){const v=ds[addD(d,-j)];if(!v)break;win.push(v)}
-  const dv=ds[d],w=wk[mon0(d)],p={d,x:dl(d),w,dy:dv?m.f(dv,b):null,lab};
-  if(win.length===n){p.y=m.f(add(win),b);p.src='daily'}
-  else if(CAMP<0&&n===7&&w&&w.src==='weekly'&&w.days===7&&d===addD(w.start,6)){p.y=m.f(w,b);p.src='weekly'}
+  const dv=ds[d],w=wk[mon0(d)],p={d,x:dl(d),w,dy:val(m,dv,b),lab};
+  if(win.length===n){const s=add(win,m);p.y=val(m,s,b);p.src='daily';if(s&&s._n<n)p.lab+=`, ${n-s._n} missing left out`}
+  else if(CAMP<0&&n===7&&w&&w.src==='weekly'&&w.days===7&&d===addD(w.start,6)){p.y=val(m,w,b);p.src='weekly'}
   else{p.y=null;p.skip=!!dv||!!w&&w.src==='weekly'}
   P.push(p)}
  while(P.length&&!ok(P.at(-1).y)&&!ok(P.at(-1).dy))P.pop();
@@ -181,8 +185,8 @@
  const x=base(b);let P,label;
  if(m.per==='r7'){P=winPts(b,m,7,'7 days to this day');label=P.some(p=>p.src==='daily')?'Rolling 7 days':'Weekly'}
  else if(m.per==='r4w'&&CAMP>=0){P=winPts(b,m,28,'28 days to this day');label='Rolling 28 days'}
- else if(m.per==='r4w'){const F=x.full;P=[];for(let i=3;i<F.length;i++)P.push({x:'W'+F[i].w,w:F[i],y:m.f(add(F.slice(i-3,i+1)),b),wy:m.f(F[i],b),lab:'4 weeks to this week'});label='Rolling 4 weeks'}
- else{P=x.full.map(w=>({x:'W'+w.w,w,y:m.f(w,b),lab:'This week'}));label='Weekly'}
+ else if(m.per==='r4w'){const F=x.full;P=[];for(let i=3;i<F.length;i++){const s=add(F.slice(i-3,i+1),m);P.push({x:'W'+F[i].w,w:F[i],y:val(m,s,b),wy:val(m,F[i],b),lab:'4 weeks to this week'+(s&&s._n<4?`, ${4-s._n} missing left out`:'')})}label='Rolling 4 weeks'}
+ else{P=x.full.map(w=>({x:'W'+w.w,w,y:val(m,w,b),lab:'This week'}));label='Weekly'}
  let li=P.length-1;while(li>=0&&!ok(P[li].y))li--;
  const lp=P[li],step=lp&&lp.d?7:1;
  return {pts:P,li,last:lp?.y,label,cmp:P[li-step]?.y,cmpTxt:step===7&&lp.src==='daily'?'7 days earlier':step===7||m.per==='w'?'previous week':'a week earlier'};
@@ -210,12 +214,12 @@
 // campaigns: last n days of daily rows that count
 function camp(b,n){
  const use=useWeeks(b),st=addD(b._end,-(n-1)),m={};
- b.daily_performance.rows.forEach(r=>{if(r[0]<st||!use.has(mon0(r[0])))return;const o=m[r[1]]||(m[r[1]]={sp:0,nc:0});o.sp+=r[2];o.nc+=r[7]});
+ b.daily_performance.rows.forEach(r=>{if(r[0]<st||!use.has(mon0(r[0]))||r[7]==null)return;const o=m[r[1]]||(m[r[1]]={sp:0,nc:0});o.sp+=r[2];o.nc+=r[7]});
  return b.daily_performance.campaigns.map((c,i)=>{const o=m[i];return {c,i,has:!!o,sp:o?o.sp:0,nc:o?o.nc:0,cpa:o&&o.nc?o.sp/o.nc:null}});
 }
 // hover text for a chart point: its day (the daily dot), or its week when the week comes from a weekly report
 const rng=s=>{const e=addD(s,6);return dl(s)+'–'+(e.slice(5,7)===s.slice(5,7)?+e.slice(8):dl(e))};
-const wkHead=(w,admin)=>`<b>W${w.w} · ${rng(w.start)}</b>${w.days<7?` · ${w.days} of 7 days`:''}${admin?`<br><span class="s2">Source: ${LBL[w.src]}${w.src==='weekly'&&w.nd?` (daily rows for ${w.nd} of ${w.exp} days)`:''}</span>`:''}`;
+const wkHead=(w,admin)=>`<b>W${w.w} · ${rng(w.start)}</b>${w.days<7?` · ${w.exp<7?'week to date, ':''}${w.days} of 7 days`:''}${w.revised?' · revised':''}${admin?`<br><span class="s2">Source: ${LBL[w.src]}</span>`:''}`;
 function tipOf(p,f,admin){
  if(!p.d)return wkHead(p.w,admin)+`<br>${p.lab}: <b>${f(p.y)}</b>`+(ok(p.wy)?`<br>This week alone: <b>${f(p.wy)}</b>`:'');
  if(p.src==='weekly')return wkHead(p.w,admin)+`<br>This week: <b>${f(p.y)}</b>`;
@@ -267,6 +271,7 @@
 const noteMarks=(b,P)=>weeks(b).filter(w=>w.comment).map(w=>{const e=wk7(w.start),i=P.findIndex(p=>p.x==='W'+w.w||p.d>=w.start&&p.d<e);return i<0?null:{i,t:`W${w.w} · ${w.comment}`}}).filter(Boolean);
 // manual entries (admin): every brand can type daily rows and weekly reports; kept in this browser
 const MF=[['spend','Total Spend','number',.01],['impr','Impressions','number',1],['clicks','Link Clicks','number',1],['metaP','Meta Purchases','number',1],['orders','Orders','number',1],['newC','New Customers','number',1],['rev','Revenue','number',.01]];
+const NAME=Object.fromEntries([...MF,['costs','Our costs']]);
 const FD={brand:[['vertical','Vertical','text'],['market','Market','text'],['live','Live since','date'],['target','Target CPA (new customer)','number',.01],['feeP','Management fee %','number',.1],['am','Account manager','text'],['contact','Brand contact','email'],['terms','Payment terms','text'],['notes','Internal notes','area']],
  daily:MF,man:MF,in:[['top','Top-up received','number',.01],['costs','Our costs','number',.01],['note','Note (internal comment, optional)','area']]};
 let OPEN=false,MSG='';
@@ -275,21 +280,21 @@
  if(e.t==='brand')Object.assign(b,e.v);
  else if(e.t==='daily'){const C=b.daily_performance.campaigns;let ci=C.indexOf(e.c);if(ci<0)ci=C.push(e.c)-1;const R=b.daily_performance.rows,row=[e.d,ci,...K.map(k=>e.v[k])],i=R.findIndex(r=>r[0]===e.d&&r[1]===ci);if(i<0)R.push(row);else R[i]=row;R.sort((p,q)=>p[0]<q[0]?-1:p[0]>q[0]?1:p[1]-q[1])}
  else if(e.t==='man')b.weekly_manual[e.start]={...e.v};
- else if(e.t==='in'){const o=b.weekly_inputs[e.start]||(b.weekly_inputs[e.start]={top:0,costs:0,comment:''});o.top=e.v.top;o.costs=e.v.costs;if(e.v.note)o.comment=o.comment?o.comment+' · '+e.v.note:e.v.note}
+ else if(e.t==='in'){const o=b.weekly_inputs[e.start]||(b.weekly_inputs[e.start]={top:0,costs:null,comment:''});o.top=e.v.top;o.costs=e.v.costs;if(e.v.note)o.comment=o.comment?o.comment+' · '+e.v.note:e.v.note}
  reset(b);
 }
 const srcRuns=W=>{const o=[];W.forEach(w=>{const l=o.at(-1);if(l&&l.s===w.src)l.b=w.w;else o.push({s:w.src,a:w.w,b:w.w})});return o.map(r=>`${r.a===r.b?'W'+r.a:`W${r.a}–W${r.b}`} ${LBL[r.s]}`).join(' · ')};
 function entry(b){
  const W=weeks(b),l=W.at(-1),nx=addD(l.start,7),wo=W.map(w=>[w.start,`W${w.w} · ${dl(w.start)}`]),man=wo.concat([[nx,`W${isoW(nx)} · ${dl(nx)} (new)`]]);
  const wsel=ws=>`<label class="full">Week<select name="start">${ws.map(([v,t])=>`<option value="${v}"${v===l.start?' selected':''}>${t}</option>`).join('')}</select></label>`;
- const inp=([k,t,ty,st])=>ty==='area'?`<label class="full">${t}<textarea name="${k}" rows="2" maxlength="300"></textarea></label>`:`<label>${t}<input name="${k}" type="${ty}"${ty==='number'?` min="0" step="${st}"`:''} required></label>`;
+ const inp=([k,t,ty,st])=>ty==='area'?`<label class="full">${t}<textarea name="${k}" rows="2" maxlength="300"></textarea></label>`:`<label>${t}<input name="${k}" type="${ty}"${ty==='number'?` min="0" step="${st}"`:''}${K.includes(k)&&k!=='spend'?' placeholder="blank = missing"':' required'}></label>`;
  const F=(t,title,desc,keys)=>`<form data-t="${t}"><div class="full"><b><code>${title}</code></b><div class="sl small">${desc}</div></div>${keys}${FD[t].map(inp).join('')}<div class="full st" data-st aria-live="polite"></div><button class="btn full">Save</button></form>`;
  const dailyF=F('daily','daily_performance','One row per campaign and day, for any day since the account started. Normally pulled from Meta Ads and the store. Type a new name to add a campaign.',`<label>Date<input name="d" type="date" min="${b.live}" max="${TODAY}" value="${b._end}" required></label><label>Campaign<input name="c" list="cl${SEL}" value="${esc(b.daily_performance.campaigns[0]||'')}" placeholder="e.g. Prospecting | Broad" maxlength="60" required></label><datalist id="cl${SEL}">${b.daily_performance.campaigns.map(c=>`<option value="${esc(c)}">`).join('')}</datalist>`);
  const manF=F('man','weekly_manual','The 7 results for a whole week. Never split into days.',wsel(man));
  const inF=F('in','weekly_inputs','Typed every week: no feed provides them. Fee, profit and balance are calculated. A note is added after any note already on that week.',wsel(wo));
  const brF=F('brand','brands','Typed once when the account starts. A new fee rate recalculates every week\'s fee and balance.',`<div class="full sl small">Brand: <b>${esc(b.name)}</b></div>`);
  return `<details class="entry"${OPEN?' open':''}><summary>Add data for ${esc(b.name)} <span class="chip adm">admin only</span></summary>
- <div class="rule"><b>Which numbers count for a week</b><ol><li><b>Daily rows</b>, once every day of the week is filled (in the current week, every day so far).</li><li><b>Otherwise the weekly report.</b> Daily rows typed for that week are kept and take over when its last day is in.</li><li><b>Otherwise the daily rows so far</b>, marked incomplete. Nothing is guessed or set to 0.</li></ol><div class="sl small">Top-up, our costs and the note are always typed per week. Fee, profit and balance are always calculated.</div><div class="small" style="margin-top:6px"><b>${esc(b.name)} now:</b> ${srcRuns(W)}</div></div>
+ <div class="rule"><b>Which numbers count for a week</b><ol><li><b>Its daily rows, whenever it has any.</b> A typed weekly report for that week is ignored, and days without rows are missing.</li><li><b>Otherwise its typed weekly report</b>, never split into days.</li></ol><div class="sl small">A blank result stays missing, never 0, and is flagged until someone fills it in. Top-up, our costs and the note are typed per week; a blank top-up means no payment that week. Fee, profit, balance and every ratio are always calculated.</div><div class="small" style="margin-top:6px"><b>${esc(b.name)} now:</b> ${srcRuns(W)}</div></div>
  <div class="forms">${dailyF}${manF}${inF}${brF}</div>
  <p class="sl small">${MSG?esc(MSG)+' · ':''}Every save is written to the CSV files in <code>data/</code>.</p></details>`;
 }
@@ -302,10 +307,11 @@
 function stat(f){
  const b=B[SEL],t=f.dataset.t,E=f.elements,el=f.querySelector('[data-st]'),W=weeks(b),find=s=>W.find(w=>w.start===s);let h='',warn=false;
  if(t==='daily'&&E.d.value){const d=E.d.value,s=mon0(d),w=find(s),end=d>b._end?d:b._end,exp=Math.min(7,(tms(end)-tms(s))/DAY+1),n=(w?w.nd:0)+(b.daily_performance.rows.some(r=>r[0]===d)?0:1),wk='W'+isoW(s);
-  h=n>=exp?`After saving, ${wk} has daily rows for all ${exp} days${exp<7?' so far':''}: <b>the daily rows are used</b>.`:`After saving, ${wk} has daily rows for ${n} of ${exp} days. ${b.weekly_manual[s]?'<b>Its weekly report is still used</b> until all are in.':'<b>Shown as incomplete</b> until all are in.'}`}
+  warn=!!b.weekly_manual[s]&&!(w&&w.nd);
+  h=`After saving, ${wk} has daily rows for ${n>=exp?'all '+exp:n+' of '+exp} days${exp<7?' so far':''}: <b>the daily rows are used</b>${n<exp?', and the other days are missing':''}.${warn?' Its typed weekly report will be ignored.':''}`}
  if(t==='man'){const w=find(E.start.value),wk=E.start.selectedOptions[0].text.split(' ·')[0];
-  if(w&&w.nd&&w.nd>=w.exp){warn=true;h=`<b>Daily rows already cover all ${w.exp} days of ${wk}${w.exp<7?' so far':''}.</b> They are used, so this weekly report would be ignored.`}
-  else h=w&&w.nd?`${wk} has daily rows for ${w.nd} of ${w.exp} days. This weekly report is used until all are in.`:`No daily rows for ${wk}. This weekly report is used.`}
+  if(w&&w.nd){warn=true;h=`<b>${wk} has daily rows (${w.nd} of ${w.exp} days${w.exp<7?' so far':''}).</b> They are used, so this weekly report would be ignored.`}
+  else h=`No daily rows for ${wk}. This weekly report is used.`}
  if(t==='in'){const w=find(E.start.value);h=w&&w.comment?`Note on this week now: ${esc(w.comment)}`:'No note on this week yet.'}
  if(el){el.innerHTML=h;el.classList.toggle('warn',warn);f.querySelector('.btn').textContent=warn?'Save anyway':'Save'}
 }
@@ -323,7 +329,7 @@
   return `<div class="card wide">${head(`Last 28 days (bar) · last 7 days · line = target ${$f(0)(b.target)}`)}<div class="bars">${a.map(r=>{const q=r.cpa/b.target,col=q>T.cpaR?'var(--red)':q>T.cpaA?'var(--amb)':'var(--grn)';return `<div class="row"><span>${esc(r.c)}</span><span class="track"><span class="fill" style="width:${((r.cpa||0)/mx*100).toFixed(1)}%;background:${col}"></span><span class="tick" style="left:${(b.target/mx*100).toFixed(1)}%"></span></span><span class="num"><b>${$f(2)(r.cpa)}</b><br><span class="sl small">28 days</span></span><span class="num">${$f(2)(z[r.i].cpa)}<br><span class="sl small">7 days</span></span></div>`}).join('')}</div></div>`}
  if(m.special==='run'){
   const x=base(b);
-  return `<div class="card" data-chart="run">${head('Today · balance by week')}<div class="val ${x.cur.bal<=0||x.run<T.runR?'bad':''}">${x.cur.bal<=0?'Overdrawn':x.run.toFixed(1)+' days'}</div><div class="sub">Balance ${$f(0)(x.cur.bal)} · spending ${$f(0)(x.burn)}/day incl. fee · ▲ top-up</div><div class="fig"></div></div>`}
+  return `<div class="card" data-chart="run">${head('Today · balance by week')}<div class="val ${x.cur.bal<=0||x.run<T.runR?'bad':''}">${x.cur.bal<=0?'Overdrawn':x.run.toFixed(1)+' days'}</div><div class="sub">Balance ${$f(0)(x.cur.bal)} · spending ${$f(0)(x.burn)}/day incl. fee · ▲ top-up</div><div class="fig"></div><div class="sub">Top-ups received: ${x.W.filter(w=>w.top).map(w=>`W${w.w} (${dl(w.start)}) ${$f(0)(w.top)}`).join(' · ')||'none'}</div></div>`}
  if(m.special==='stmt'){
   const W=weeks(b),paid=W.reduce((a,w)=>a+w.top,0),used=W.reduce((a,w)=>a+w.spend+w.fee,0);
   return `<div class="card" data-chart="stmt">${head('Weekly')}<div class="val">${$f(0)(used)}</div><div class="sub">spent of ${$f(0)(paid)} paid in · <span class="sw" style="background:var(--ink)"></span>ad spend <span class="sw" style="background:var(--sl);opacity:.5"></span>fee · ▼ top-up</div><div class="fig"></div></div>`}
@@ -349,9 +355,9 @@
 // admin status
 function status(b){
  const keep=CAMP;CAMP=-1;
- const x=base(b),S=series(b,M.find(m=>m.k==='cpan')),cpa=S.last,ratio=cpa/b.target,roas=series(b,M.find(m=>m.k==='roas')).last,wl=x.full.at(-1),mar=wl.profit/wl.fee,lp=S.pts[S.li];
+ const x=base(b),S=series(b,M.find(m=>m.k==='cpan')),cpa=S.last,ratio=cpa/b.target,roas=series(b,M.find(m=>m.k==='roas')).last,wl=x.full.at(-1),mar=ok(wl.profit)?wl.profit/wl.fee:null,lp=S.pts[S.li];
  CAMP=keep;
- const rl=x.cur.bal<=0||x.run<T.runR?'r':x.run<T.runA?'a':'g',cl=ratio>T.cpaR?'r':ratio>T.cpaA?'a':'g',ml=mar<0?'r':mar<T.mar?'a':'g';
+ const rl=x.cur.bal<=0||x.run<T.runR?'r':x.run<T.runA?'a':'g',cl=ratio>T.cpaR?'r':ratio>T.cpaA?'a':'g',ml=!ok(mar)?'a':mar<0?'r':mar<T.mar?'a':'g';
  return {x,cpa,ratio,roas,wl,mar,rl,cl,ml,win:lp&&lp.src==='daily'?'7 days':'W'+(lp&&lp.w?lp.w.w:wl.w)};
 }
 const ord={r:0,a:1,g:2,b:3};
@@ -360,9 +366,12 @@
  const st=B.map(status);
  const Q=[];
  B.forEach((b,i)=>{const s=st[i],n=`<b>${esc(b.name)}</b>`;
-  if(s.rl!=='g')Q.push([s.rl,s.x.cur.bal<=0?`${n}: balance ${$f(0)(s.x.cur.bal)}, still spending ${$f(0)(s.x.burn)}/day.`:`${n}: ${s.x.run.toFixed(1)} days of budget left. Ask for a top-up.`]);
+  const W=s.x.W,lt=W.findLast(w=>w.top),since=W.filter(w=>w.comment&&lt&&w.start>lt.start).map(w=>` W${w.w}: ${esc(w.comment)}`).join('');
+  if(s.rl!=='g')Q.push([s.rl,(s.x.cur.bal<=0?`${n}: balance ${$f(0)(s.x.cur.bal)}, still spending ${$f(0)(s.x.burn)}/day.`:`${n}: ${s.x.run.toFixed(1)} days of budget left. Ask for a top-up.`)+(lt?` Last top-up W${lt.w}.${since}`:'')]);
+  W.forEach(w=>{const ms=[...K,'costs'].filter(k=>w[k]==null).map(k=>NAME[k]),why=[ms.length&&ms.join(', ')+' missing',w.src==='partial'&&`daily rows for only ${w.nd} of ${w.exp} days`].filter(Boolean);
+   if(why.length)Q.push(['a',`${n}, W${w.w}: ${why.join('; ')}. Left out of the numbers that need them until filled in.`])});
   if(s.cl!=='g')Q.push([s.cl,`${n}: CPA (new) ${$f(2)(s.cpa)} is ${xf(s.ratio)} the ${$f(0)(b.target)} target (${s.win}).`]);
-  if(s.ml!=='g')Q.push([s.ml,`${n}: agency margin ${pf(0)(s.mar)} of fee in W${s.wl.w}.`]);
+  if(s.ml!=='g'&&ok(s.mar))Q.push([s.ml,`${n}: agency margin ${pf(0)(s.mar)} of fee in W${s.wl.w}.`]);
   const z=camp(b,7);camp(b,28).forEach(r=>{if(!r.has)return;const q=r.cpa/b.target,q7=z[r.i].cpa/b.target;if(q>T.cpaR)Q.push(['r',`${n} / ${esc(r.c)}: CPA (new) ${$f(2)(r.cpa)} over 28 days, ${xf(q)} target.`]);else if(q7>T.cpaR)Q.push(['a',`${n} / ${esc(r.c)}: last 7 days at ${xf(q7)} target (early warning).`])});
   if(s.ratio<=T.scale&&s.rl==='g')Q.push(['b',`${n}: CPA at ${xf(s.ratio)} target with ${s.x.run.toFixed(0)} days of runway. Room to propose a larger budget.`]);
  });
@@ -380,7 +389,7 @@
 }
 function brand(i){
  const b=B[i];weeks(b);
- $('#app').innerHTML=`<h2>${esc(b.name)}</h2><div class="sl small">Your Meta ads report · data through ${dl(b._end)} 2026 · target cost per new customer ${$f(0)(b.target)} · management fee ${(b.feeP*100).toFixed(0)}% of ad spend · account manager ${esc(b.am)}</div>${campSel(b)}${cats(b,false)}`;
+ $('#app').innerHTML=`<h2>${esc(b.name)}</h2><div class="sl small">Your Meta ads report · data through ${dl(b._end)} 2026 · target cost per new customer ${$f(0)(b.target)} · management fee ${(b.feeP*100).toFixed(0)}% of ad spend · account manager ${esc(b.am)}</div>${b._W.some(w=>w.revised)?`<div class="small" style="margin-top:4px"><b>Revised:</b> ${b._W.filter(w=>w.revised).map(w=>'W'+w.w).join(', ')} were corrected after they were first reported. The numbers here are the corrected ones.</div>`:''}${campSel(b)}${cats(b,false)}`;
  drawCards($('#app'),b);
 }
 const VIEWS=[['admin','Admin'],...B.map((b,i)=>['brand-'+i,'Brand: '+b.name.split(' ')[0]])];
@@ -395,13 +404,13 @@
 $('#app').addEventListener('toggle',e=>{if(e.target.matches('details.entry'))OPEN=e.target.open},true);
 $('#app').addEventListener('change',e=>{const f=e.target.form;if(f?.dataset.t&&['start','d','c'].includes(e.target.name))fill(f)});
 $('#app').addEventListener('submit',async e=>{e.preventDefault();const f=e.target,t=f.dataset.t,E=f.elements,b=B[SEL],en={b:SEL,t,v:{}};
- FD[t].forEach(([k,,ty])=>en.v[k]=ty==='number'?+E[k].value:E[k].value.trim());
+ FD[t].forEach(([k,,ty])=>en.v[k]=ty==='number'?(E[k].value===''?null:+E[k].value):E[k].value.trim());
  if(t==='brand')en.v.feeP/=100;
  if(t==='daily'){en.d=E.d.value;en.c=E.c.value.trim();if(!en.c)return}else if(t!=='brand')en.start=E.start.value;
  apply(en);
  const r=await fetch(API,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(D,(k,v)=>k[0]==='_'?undefined:v)}).catch(()=>null);
  const ws=t==='daily'?mon0(en.d):en.start,w=ws&&weeks(b).find(x=>x.start===ws),wk=ws?'W'+isoW(ws):'';
- MSG=t==='brand'?'Brand setup saved':t==='daily'?`${en.c} on ${dl(en.d)} saved · ${wk} uses its ${LBL[w.src]}`:t==='in'?`${wk} inputs saved`:`${wk} weekly report saved${w.src==='daily'?' · not shown, the daily rows cover the week':''}`;
+ MSG=t==='brand'?'Brand setup saved':t==='daily'?`${en.c} on ${dl(en.d)} saved · ${wk} uses its ${LBL[w.src]}`:t==='in'?`${wk} inputs saved`:`${wk} weekly report saved${w.src!=='weekly'?' · not used, the week has daily rows':''}`;
  if(!r||!r.ok)MSG='NOT SAVED: '+(r?await r.text():'the server is not running')+'. Reload to see what the files hold';
  admin()});
 addEventListener('hashchange',go);
```

### data/ (changed lines)

```diff
--- data/INT - Nordwell weekly.csv (before)
+++ data/INT - Nordwell weekly.csv (now)
@@ -3 +3 @@
-2026,Week 49,2026-11-30,2026-12-06,,23168.28,2485.72,100296,2077,24.7838,0.0207,113,103,80,6601.39,24.1332,31.0715,64.0912,372.86,394,-21.14,
+2026,"Week 49 (week to date, 3 of 7 days)",2026-11-30,2026-12-06,,23168.28,2485.72,100296,2077,24.7838,0.0207,113,103,80,6601.39,24.1332,31.0715,64.0912,372.86,394,-21.14,
@@ -5 +5 @@
-2026,Week 47,2026-11-16,2026-11-22,,32746.03,6117.14,248616,5314,24.6048,0.0214,278,247,197,15733.23,24.7657,31.0515,63.6973,917.57,386,531.57,
+2026,Week 47 (revised),2026-11-16,2026-11-22,,32746.03,6117.14,248616,5314,24.6048,0.0214,278,247,197,15733.23,24.7657,31.0515,63.6973,917.57,386,531.57,"Revised: the brand report left out Sun 22 Nov, so it understated spend by $921.82 and the fee by $138.27."
@@ -8 +8 @@
-2026,Week 44,2026-10-26,2026-11-01,,28653.5,5970.59,247329,5267,24.1403,0.0213,270,244,198,15003.25,24.4696,30.1545,61.4887,895.59,322,573.59,
+2026,Week 44 (revised),2026-10-26,2026-11-01,,28653.5,5970.59,247329,5267,24.1403,0.0213,270,244,198,15003.25,24.4696,30.1545,61.4887,895.59,322,573.59,"Revised: this week was typed twice, and the brand report had 11 fewer orders and $675.15 less revenue than the daily rows."
@@ -16 +16 @@
-TOTAL,,,,100000,,66810.19,2756388,58356,24.2999,0.0212,2897,2586,2055,161704.48,28.3538,35.8378,62.6438,10021.52,4663,5358.52,
+TOTAL,,,,100000,,66810.19,2756388,58356,24.2383,0.0212,2897,2586,2055,161704.48,25.8353,32.511,62.5307,10021.52,4663,5358.52,
--- data/INT - Lumera weekly.csv (before)
+++ data/INT - Lumera weekly.csv (now)
@@ -3 +3 @@
-2026,Week 49,2026-11-30,2026-12-06,,2370.49,1926.93,60086,799,32.0695,0.0133,53,47,37,4361.16,40.9985,52.0792,92.7906,289.04,516,-226.96,
+2026,"Week 49 (week to date, 3 of 7 days)",2026-11-30,2026-12-06,,2370.49,1926.93,60086,799,32.0695,0.0133,53,47,37,4361.16,40.9985,52.0792,92.7906,289.04,516,-226.96,
@@ -7 +7 @@
-2026,Week 45,2026-11-02,2026-11-08,,10498.99,4555.18,140813,1948,32.3491,0.0138,137,0,0,0,,,,683.28,465,218.28,Brand moved to a new checkout page this week.
+2026,Week 45,2026-11-02,2026-11-08,,10498.99,4555.18,140813,1948,32.3491,0.0138,137,,,,,,,683.28,465,218.28,Brand moved to a new checkout page this week.
@@ -16 +16 @@
-TOTAL,,,,64500,,54025.66,1662588,22762,32.5051,0.0137,1513,1224,932,109519.06,40.9346,53.5983,89.7402,8103.84,6801,1302.84,
+TOTAL,,,,64500,,54025.66,1662588,22762,32.4949,0.0137,1513,1224,932,109519.06,40.4171,53.0799,89.4764,8103.84,6801,1302.84,
--- data/Daily - Lumera.csv (before)
+++ data/Daily - Lumera.csv (now)
@@ -51,14 +51,14 @@
-2026-11-08,Retargeting | 30d,216.06,6291,131,9,0,0,0
-2026-11-08,Prospecting | Broad,495.13,15767,149,12,0,0,0
-2026-11-07,Retargeting | 30d,160.13,4271,82,5,0,0,0
-2026-11-07,Prospecting | Broad,461.91,16360,200,11,0,0,0
-2026-11-06,Retargeting | 30d,200.29,5121,100,8,0,0,0
-2026-11-06,Prospecting | Broad,431.18,13357,149,10,0,0,0
-2026-11-05,Retargeting | 30d,202.69,4862,90,13,0,0,0
-2026-11-05,Prospecting | Broad,434.21,13258,168,10,0,0,0
-2026-11-04,Retargeting | 30d,198.86,5103,96,9,0,0,0
-2026-11-04,Prospecting | Broad,429.11,15522,187,11,0,0,0
-2026-11-03,Retargeting | 30d,173.78,4394,87,6,0,0,0
-2026-11-03,Prospecting | Broad,461.89,15269,191,14,0,0,0
-2026-11-02,Retargeting | 30d,204.11,4895,104,8,0,0,0
-2026-11-02,Prospecting | Broad,485.83,16343,214,11,0,0,0
+2026-11-08,Retargeting | 30d,216.06,6291,131,9,,,
+2026-11-08,Prospecting | Broad,495.13,15767,149,12,,,
+2026-11-07,Retargeting | 30d,160.13,4271,82,5,,,
+2026-11-07,Prospecting | Broad,461.91,16360,200,11,,,
+2026-11-06,Retargeting | 30d,200.29,5121,100,8,,,
+2026-11-06,Prospecting | Broad,431.18,13357,149,10,,,
+2026-11-05,Retargeting | 30d,202.69,4862,90,13,,,
+2026-11-05,Prospecting | Broad,434.21,13258,168,10,,,
+2026-11-04,Retargeting | 30d,198.86,5103,96,9,,,
+2026-11-04,Prospecting | Broad,429.11,15522,187,11,,,
+2026-11-03,Retargeting | 30d,173.78,4394,87,6,,,
+2026-11-03,Prospecting | Broad,461.89,15269,191,14,,,
+2026-11-02,Retargeting | 30d,204.11,4895,104,8,,,
+2026-11-02,Prospecting | Broad,485.83,16343,214,11,,,
```

@me
fix those problems:

Codex
Not fully yet. I checked the version running on `localhost:8000` and ran saves on copies of the CSV files. Three things are fixed: daily data wins over the weekly report even when the week is partial, the `TOTAL` ratios are calculated by dividing sums, and in Lumera's Week 45 the orders, new customers and revenue are saved as blank and marked as missing. Save code (line 91)

* Week 49 still goes into the comparisons and alerts. It's marked as 3 of 7 days and left out of the agency margin calculation, but the CPA comparison between Nordwell and Lumera still uses data through 2 December. Nordwell's `TOTAL` includes it too: $25.84 with Week 49, $25.91 through the end of Week 48. The example in the Obsidian note itself uses $25.84, so it's worth keeping the running total apart from the performance comparisons. Dashboard calculations (line 167) · TOTAL calculation (line 141)
* A column that is entirely missing gets `0` in `TOTAL`. In a test where every `Orders` value was blank, the weekly rows stayed blank and the total row got `0`. Sum calculation (line 141)
* A week that has only a payment, costs or a comment disappears on save. I tested such a week with no performance data, and it wasn't written to the CSV. Choosing which weeks to save (line 104)

add my prompt and your response to the AI conversation note after

@ai
All three problems are fixed. One visible effect: the admin view now compares every brand on week 48. Nordwell's runway reads 24.1 days instead of 24.3, and Lumera gets a new alert, because its week-48 CPA (new) is $56.05, 1.02× its $55 target.

## 1. Week 49 is out of comparisons and alerts

- **Every headline number now stops at the last full week:** each card's value and its "vs 7 days earlier" comparison, the admin table, and every alert. The cards say so, for example "Rolling 7 days · through W48". For Nordwell and Lumera, the 7 days to 29 Nov are exactly week 48, so all three brands are compared on the same week.
- **The spending pace behind the runway uses week 48 as well,** and says so: "spending $960/day incl. fee in W48". The balance still counts week 49, because that money is spent.
- **The campaign CPAs cover 28 and 7 days through week 48.**
- **The charts still draw week 49's days,** after the dot that marks the headline value.
- **I left the `TOTAL` row as it was.** Like the balance, it's a running total of every row in the sheet, week 49 included, so Nordwell's CPA there stays $25.84, the number now in finding 7. Nothing in the dashboard compares against it. That's the separation the review suggested.

## 2. A column missing in every week stays blank in `TOTAL`

The `TOTAL` cell is now blank instead of 0. On a copy of the data with every Peak & Pine `Orders` cell blank, the `TOTAL` row's orders, CPA and AOV came out blank.

## 3. A week with only a payment, costs or a comment is kept

- **It's saved, and `Week #` marks it, for example `Week 50 (no results yet)`.** Its results stay blank (missing), and the balance counts its top-up. Once the week has started, the admin view flags it until someone adds results.
- **A row with any result typed now counts as a weekly report,** even with `Total Spend` blank. Before, its other results were dropped the same way.
- **The weekly-inputs form offers the next week, "W50 (new)",** so a top-up can be recorded before any results come in.

I tested this twice:
- **On a copy of the files:** a week 50 row typed with only a $5,000 top-up, $100 of costs and a comment survived two saves.
- **In the browser:** the same week saved from the form. Peak & Pine's balance went from −$4,477 to $523, runway showed 0.5 days, the alert read "Last top-up W50", and the row appeared in both Peak & Pine files.

## What I checked

- **The real data:** saving it again gives byte-identical files.
- **The week-48 figures:** Nordwell's CPA (new) is $5,842.76 ÷ 170 = $34.37, and Lumera's is $4,539.89 ÷ 81 = $56.05.
- **The test data:** I put the data back after the browser test.

The over-engineering review found nothing to cut. The README now covers the "(no results yet)" mark and what counts week 49. This exchange is in "Full conversations with ai tools", at the end of the "Dashboard in the repo" chat, with `server.py` in full and the changes to `dashboard/index.html`.

@ai
The code after this step. `server.py` is here in full. `dashboard/index.html` changed in a few lines, so here is just the change.

### server.py

```python
"""Serve the dashboard and keep its data as CSV files laid out exactly like the workbook's sheets.
Run: python3 server.py, then open http://localhost:8000"""
import csv
import io
import json
import os
from datetime import date, timedelta
from functools import partial
from http.server import HTTPServer, SimpleHTTPRequestHandler

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
AS_OF = '2026-12-02'  # the data is up to date through this day

# One CSV file per sheet: line 1 the sheet's title, line 2 its column names, then its rows, newest first.
BRAND = [('Brand', 'name'), ('Vertical', 'vertical'), ('Market', 'market'), ('Live since', 'live'),
         ('Target CPA (new customer)', 'target'), ('Management fee', 'feeP'), ('Account manager', 'am'),
         ('Brand contact', 'contact'), ('Payment terms', 'terms'), ('Internal notes', 'notes')]
RESULTS = [('Total Spend', 'spend'), ('Impressions', 'impr'), ('Link Clicks', 'clicks'),
           ('Meta Purchases', 'metaP'), ('Orders', 'orders'), ('New Customers', 'newC'), ('Revenue', 'rev')]
KEYS = [f for _, f in RESULTS]
DAILY = ['Date', 'Campaign', 'Spend'] + [c for c, _ in RESULTS[1:]]
WEEK = ['Year', 'Week #', 'Start Date', 'End Date', 'Top-up received', 'Brand Balance', 'Total Spend', 'Impressions',
        'Link Clicks', 'CPM', 'CTR', 'Meta Purchases', 'Orders', 'New Customers', 'Revenue', 'CPA (all orders)',
        'CPA (new customers)', 'AOV', 'Management fee', 'Our costs', 'Our profit', 'Internal comment']
BRAND_WEEK = WEEK[:WEEK.index('Management fee') + 1]  # the brand's sheet stops before our costs
RATIOS = [('CPM', 'spend', 'impr', 1000), ('CTR', 'clicks', 'impr', 1), ('CPA (all orders)', 'spend', 'orders', 1),
          ('CPA (new customers)', 'spend', 'newC', 1), ('AOV', 'rev', 'orders', 1)]


def short(b):
    # ponytail: sheets are named by the brand's first word, as in the workbook; two brands sharing one would clash
    return b['name'].split()[0]


def cell(where, row, col, kind='num'):
    # ponytail: plain numbers and YYYY-MM-DD dates only; a cell Excel rewrote as 30/11/2026 or $1,234 is refused, not guessed
    v = (row.get(col) or '').strip()
    try:
        if kind == 'text':
            return v
        if kind == 'date':
            date.fromisoformat(v)
            return v
        if not v and kind in ('num0', 'opt'):  # a blank top-up = no payment that week; any other blank stays missing, never 0 (Rule 5)
            return 0 if kind == 'num0' else None
        return int(v) if v.lstrip('-').isdigit() else float(v)
    except ValueError:
        raise ValueError(f"{where}: {col} is '{v}', expected "
                         + ('a date written YYYY-MM-DD' if kind == 'date' else 'a plain number')) from None


def sheet(name):
    with open(os.path.join(DATA, name), newline='', encoding='utf-8-sig') as f:
        lines = csv.reader(f)
        next(lines, None)  # the title
        cols = next(lines, [])
        for n, row in enumerate(lines, 3):
            if row and row[0] == 'TOTAL':
                return
            if any(c.strip() for c in row):
                yield f'{name} line {n}', dict(zip(cols, row))


def load():
    """The sheets -> the dashboard's data. Only typed columns are read; the calculated ones are rewritten on every save."""
    brands = []
    for where, r in sheet('Brands.csv'):
        b = {f: cell(where, r, c, 'date' if f == 'live' else 'num' if f in ('target', 'feeP') else 'text') for c, f in BRAND}
        brands.append({**b, 'daily_performance': {'campaigns': [], 'rows': []}, 'weekly_manual': {}, 'weekly_inputs': {}})
    for b in brands:
        d = b['daily_performance']
        if os.path.exists(os.path.join(DATA, f'Daily - {short(b)}.csv')):
            for where, r in reversed(list(sheet(f'Daily - {short(b)}.csv'))):  # oldest first keeps the campaigns in order
                c = cell(where, r, 'Campaign', 'text')
                if c not in d['campaigns']:
                    d['campaigns'].append(c)
                d['rows'].append([cell(where, r, 'Date', 'date'), d['campaigns'].index(c), cell(where, r, 'Spend')]
                                 + [cell(where, r, col, 'opt') for col in DAILY[3:]])
        for where, r in sheet(f'INT - {short(b)} weekly.csv'):
            s = cell(where, r, 'Start Date', 'date')
            b['weekly_inputs'][s] = {'top': cell(where, r, 'Top-up received', 'num0'), 'costs': cell(where, r, 'Our costs', 'opt'),
                                     'comment': cell(where, r, 'Internal comment', 'text'),
                                     # Week # is calculated, but "(revised)" in it marks a week corrected after the brand saw it
                                     'revised': 'revised' in cell(where, r, 'Week #', 'text')}
            if any((r.get(c) or '').strip() for c, _ in RESULTS):  # any result typed = a weekly report (ignored when the week has daily rows)
                b['weekly_manual'][s] = {f: cell(where, r, c, 'opt') for c, f in RESULTS}
    return {'asOf': AS_OF, 'brands': brands}


def weeks(b):
    """Each week's numbers by the rules in "what you found in the data": its daily rows whenever it has any (Rule 1),
    else its typed weekly report (Rule 2). Same rule as weeks() in dashboard/index.html."""
    rows, man = b['daily_performance']['rows'], b['weekly_manual']
    end = date.fromisoformat(max([AS_OF] + [r[0] for r in rows]))
    daily = {}
    for r in rows:
        day = date.fromisoformat(r[0])
        d = daily.setdefault((day - timedelta(day.weekday())).isoformat(), {'n': set(), **dict.fromkeys(KEYS, 0)})
        d['n'].add(r[0])
        for k, v in zip(KEYS, r[2:]):
            d[k] = None if d[k] is None or v is None else d[k] + v  # one missing day leaves the week's total missing
    out, bal = [], 0
    for s in sorted({*man, *daily, *b['weekly_inputs']}):  # a week with only a top-up, costs or comment is kept too
        exp = max(0, min(7, (end - date.fromisoformat(s)).days + 1))
        d = daily.get(s)
        src = ('daily' if len(d['n']) >= exp else 'partial') if d else 'weekly' if s in man else 'none'
        v = d or man.get(s, {})  # 'none': no results yet, so every result is missing (Rule 5)
        i = b['weekly_inputs'].get(s, {})
        w = {'start': s, 'src': src, 'exp': exp, 'days': (exp or 7) if src == 'weekly' else len(d['n']) if d else 0,
             'top': i.get('top', 0), 'costs': i.get('costs'), 'comment': i.get('comment', ''), 'revised': i.get('revised', False),
             **{k: v.get(k) for k in KEYS}}
        w['fee'] = None if w['spend'] is None else w['spend'] * b['feeP']
        w['profit'] = None if w['costs'] is None or w['fee'] is None else w['fee'] - w['costs']
        bal += w['top'] - (w['spend'] or 0) - (w['fee'] or 0)  # a week without results yet still counts its top-up
        w['bal'] = bal
        out.append(w)
    return out


def rnd(x, d=2):
    x = round(x, d)
    return int(x) if x == int(x) else x  # -4477, not -4477.0, as the workbook shows it


AMOUNTS = RESULTS + [('Management fee', 'fee'), ('Our costs', 'costs'), ('Our profit', 'profit')]


def week_row(w):
    s = date.fromisoformat(w['start'])
    tags = ['revised'] if w['revised'] else []
    if w['src'] == 'none':
        tags.append('no results yet')
    elif w['days'] < 7:  # the current week, or a past week with days missing
        tags.append(('week to date, ' if w['exp'] < 7 else '') + f"{w['days']} of 7 days")
    v = {'Year': s.isocalendar()[0], 'Week #': f"Week {s.isocalendar()[1]}" + (f" ({', '.join(tags)})" if tags else ''),
         'Start Date': w['start'], 'End Date': (s + timedelta(6)).isoformat(), 'Top-up received': w['top'] or '',
         'Brand Balance': rnd(w['bal']), 'Internal comment': w['comment'],
         **{c: rnd(w[f]) for c, f in AMOUNTS if w[f] is not None},  # missing stays blank (Rule 5)
         **{c: rnd(w[a] / w[d] * k, 4) for c, a, d, k in RATIOS if w[a] is not None and w[d]}}  # so does dividing by 0
    return [v.get(c, '') for c in WEEK]


def total_row(W):
    """TOTAL: amounts are the sum of the rows as shown, ratios are total ÷ total (Rule 3), both leaving out missing weeks."""
    v = {'Year': 'TOTAL', 'Top-up received': sum(w['top'] for w in W)}
    for c, f in AMOUNTS:
        xs = [round(w[f], 2) for w in W if w[f] is not None]
        v[c] = rnd(sum(xs)) if xs else ''  # a column missing in every week stays blank, not 0
    for c, a, d, k in RATIOS:
        ws = [w for w in W if w[a] is not None and w[d] is not None]
        den = sum(w[d] for w in ws)
        v[c] = rnd(sum(w[a] for w in ws) / den * k, 4) if den else ''
    return [v.get(c, '') for c in WEEK]


def save(data):
    """The dashboard's data -> every sheet. Every file is built before any is written."""
    out = {}

    def table(name, title, cols, rs):
        f = io.StringIO()
        w = csv.writer(f, lineterminator='\n')
        w.writerows([[title] + [''] * (len(cols) - 1), cols] + rs)
        out[name] = f.getvalue()

    bs = data['brands']
    table('Brands.csv', 'Meta sponsored brands - account list (internal)', [c for c, _ in BRAND], [[b[f] for _, f in BRAND] for b in bs])
    for b in bs:
        W = weeks(b)
        rs = [week_row(w) for w in reversed(W)] + [total_row(W)]
        table(f'INT - {short(b)} weekly.csv', f"{b['name']} Spons Weekly Report (internal)", WEEK, rs)
        table(f'BRAND - {short(b)} weekly.csv', f"{b['name']} - Meta Ads Weekly Report", BRAND_WEEK, [r[:len(BRAND_WEEK)] for r in rs])
        d = b['daily_performance']
        if d['rows']:
            table(f'Daily - {short(b)}.csv', f"{b['name']} - daily by campaign", DAILY,
                  [[r[0], d['campaigns'][r[1]]] + r[2:] for r in sorted(d['rows'], key=lambda r: (r[0], r[1]), reverse=True)])
    for name, text in out.items():
        tmp = os.path.join(DATA, name + '.tmp')
        with open(tmp, 'w', encoding='utf-8-sig', newline='') as f:  # BOM: Excel then reads the file as UTF-8
            f.write(text)
        os.replace(tmp, os.path.join(DATA, name))  # a crash mid-write never leaves a half-written file


class Handler(SimpleHTTPRequestHandler):
    # Browsers can read files but never write them to disk, so saves come here. Everything else is dashboard/ as static files.
    def reply(self, code, body='', ctype='text/plain; charset=utf-8'):
        body = body.encode()
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path != '/api/reports':
            return super().do_GET()
        try:
            self.reply(200, json.dumps(load()), 'application/json')
        except (OSError, ValueError) as e:
            self.reply(500, str(e))

    def do_PUT(self):
        if self.path != '/api/reports':
            return self.reply(404, 'Not found')
        try:
            save(json.loads(self.rfile.read(int(self.headers['Content-Length']))))
        except (TypeError, ValueError, KeyError, IndexError, AttributeError) as e:
            return self.reply(400, f'the data was not in the expected shape ({e!r})')
        self.reply(204)


if __name__ == '__main__':
    # ponytail: single-threaded server and last save wins; add per-row writes if several people edit at once
    print('Dashboard on http://localhost:8000')
    HTTPServer(('127.0.0.1', 8000), partial(Handler, directory=os.path.join(HERE, 'dashboard'))).serve_forever()
```

### dashboard/index.html (changes)

```diff
--- dashboard/index.html (before)
+++ dashboard/index.html (now)
@@ -133,7 +133,7 @@
 const mon0=d=>addD(d,-((new Date(tms(d)).getUTCDay()+6)%7));
 const isoW=d=>{const th=tms(mon0(d))+3*DAY;return 1+Math.floor((th-Date.UTC(new Date(th).getUTCFullYear(),0,1))/(7*DAY))};
 const ASOF=D.asOf,TODAY='2026-12-03';
-const LBL={daily:'daily rows',weekly:'typed weekly',partial:'daily rows, days missing'};
+const LBL={daily:'daily rows',weekly:'typed weekly',partial:'daily rows, days missing',none:'no results yet'};
 // stored tables per brand, as server.py builds them from the CSV files: daily_performance, weekly_manual, weekly_inputs. Everything else is derived.
 const reset=b=>['_W','_b','_ds'].forEach(k=>delete b[k]);
 // which numbers count for a week, by the rules in "what you found in the data": 1 its daily rows whenever it has any (days without rows are missing), 2 else its typed weekly report, never split into days
@@ -142,11 +142,12 @@
  const R=b.daily_performance.rows,end=b._end=R.reduce((a,r)=>r[0]>a?r[0]:a,ASOF),dm={};
  R.forEach(r=>{const s=mon0(r[0]),o=dm[s]||(dm[s]={n:new Set,...zero()});o.n.add(r[0]);K.forEach((k,i)=>o[k]=plus(o[k],r[i+2]))});
  let bal=0;
- return b._W=[...new Set([...Object.keys(b.weekly_manual),...Object.keys(dm)])].sort().map(s=>{
+ return b._W=[...new Set([...Object.keys(b.weekly_manual),...Object.keys(dm),...Object.keys(b.weekly_inputs)])].sort().map(s=>{
   const exp=Math.max(0,Math.min(7,(tms(end)-tms(s))/DAY+1)),dd=dm[s],nd=dd?dd.n.size:0,ty=b.weekly_manual[s];
-  const src=!nd?'weekly':nd>=exp?'daily':'partial',v=src==='weekly'?ty:dd,inp=b.weekly_inputs[s]||{top:0,costs:null,comment:''};
+  const src=nd?(nd>=exp?'daily':'partial'):ty?'weekly':'none',v=src==='weekly'?ty:dd||{},inp=b.weekly_inputs[s]||{top:0,costs:null,comment:''};
   const w={w:isoW(s),start:s,src,nd,exp,days:src==='weekly'?exp||7:nd,top:inp.top,costs:inp.costs,comment:inp.comment,revised:inp.revised};
-  K.forEach(k=>w[k]=v[k]);w.fee=w.spend*b.feeP;w.profit=w.costs==null?null:w.fee-w.costs;bal+=w.top-w.spend-w.fee;w.bal=bal;return w});
+  K.forEach(k=>w[k]=v[k]??null);w.fee=w.spend==null?null:w.spend*b.feeP;w.profit=w.costs==null||w.fee==null?null:w.fee-w.costs;
+  bal+=w.top-(w.spend??0)-(w.fee??0);w.bal=bal;return w});// a week without results yet still counts its top-up
 }
 const useWeeks=b=>new Set(weeks(b).filter(w=>w.src!=='weekly').map(w=>w.start));
 // daily values per day, only for weeks whose numbers come from the daily rows; c = campaign index or -1
@@ -158,8 +159,9 @@
 }
 function base(b){
  if(b._b)return b._b;
- const W=weeks(b),full=W.filter(w=>w.days===7),cur=W.at(-1),burn=cur.spend*(1+b.feeP)/cur.days;
- return b._b={W,full,cur,burn,run:cur.bal<=0?0:cur.bal/burn};
+ // the balance counts every week; the spending pace, comparisons and alerts stop at the last full week (finding 8)
+ const W=weeks(b),full=W.filter(w=>w.days===7),cur=W.at(-1),wl=full.findLast(w=>ok(w.spend)),burn=wl?wl.spend*(1+b.feeP)/7:0;
+ return b._b={W,full,cur,wl,end:wl?addD(wl.start,6):'',burn,run:cur.bal<=0?0:cur.bal/burn};
 }
 // period engines
 let CAMP=-1;
@@ -187,9 +189,9 @@
  else if(m.per==='r4w'&&CAMP>=0){P=winPts(b,m,28,'28 days to this day');label='Rolling 28 days'}
  else if(m.per==='r4w'){const F=x.full;P=[];for(let i=3;i<F.length;i++){const s=add(F.slice(i-3,i+1),m);P.push({x:'W'+F[i].w,w:F[i],y:val(m,s,b),wy:val(m,F[i],b),lab:'4 weeks to this week'+(s&&s._n<4?`, ${4-s._n} missing left out`:'')})}label='Rolling 4 weeks'}
  else{P=x.full.map(w=>({x:'W'+w.w,w,y:val(m,w,b),lab:'This week'}));label='Weekly'}
- let li=P.length-1;while(li>=0&&!ok(P[li].y))li--;
+ let li=P.length-1;while(li>=0&&(!ok(P[li].y)||P[li].d>x.end))li--;// the headline and its comparison end with the last full week
  const lp=P[li],step=lp&&lp.d?7:1;
- return {pts:P,li,last:lp?.y,label,cmp:P[li-step]?.y,cmpTxt:step===7&&lp.src==='daily'?'7 days earlier':step===7||m.per==='w'?'previous week':'a week earlier'};
+ return {pts:P,li,last:lp?.y,label,thru:x.wl&&'W'+x.wl.w,cmp:P[li-step]?.y,cmpTxt:step===7&&lp.src==='daily'?'7 days earlier':step===7||m.per==='w'?'previous week':'a week earlier'};
 }
 const CPAT=b=>b.target;
 const M=[
@@ -213,13 +215,13 @@
 const CATS=[['Delivery','What it costs to be seen and clicked.'],['Conversion','Whether clicks become buyers.'],['Efficiency','What a customer costs and what comes back.'],['Money','Money in, money out, and what is left.']];
 // campaigns: last n days of daily rows that count
 function camp(b,n){
- const use=useWeeks(b),st=addD(b._end,-(n-1)),m={};
- b.daily_performance.rows.forEach(r=>{if(r[0]<st||!use.has(mon0(r[0]))||r[7]==null)return;const o=m[r[1]]||(m[r[1]]={sp:0,nc:0});o.sp+=r[2];o.nc+=r[7]});
+ const use=useWeeks(b),e=base(b).end,st=addD(e||b._end,-(n-1)),m={};
+ b.daily_performance.rows.forEach(r=>{if(r[0]<st||r[0]>e||!use.has(mon0(r[0]))||r[7]==null)return;const o=m[r[1]]||(m[r[1]]={sp:0,nc:0});o.sp+=r[2];o.nc+=r[7]});
  return b.daily_performance.campaigns.map((c,i)=>{const o=m[i];return {c,i,has:!!o,sp:o?o.sp:0,nc:o?o.nc:0,cpa:o&&o.nc?o.sp/o.nc:null}});
 }
 // hover text for a chart point: its day (the daily dot), or its week when the week comes from a weekly report
 const rng=s=>{const e=addD(s,6);return dl(s)+'–'+(e.slice(5,7)===s.slice(5,7)?+e.slice(8):dl(e))};
-const wkHead=(w,admin)=>`<b>W${w.w} · ${rng(w.start)}</b>${w.days<7?` · ${w.exp<7?'week to date, ':''}${w.days} of 7 days`:''}${w.revised?' · revised':''}${admin?`<br><span class="s2">Source: ${LBL[w.src]}</span>`:''}`;
+const wkHead=(w,admin)=>`<b>W${w.w} · ${rng(w.start)}</b>${w.src==='none'?' · no results yet':w.days<7?` · ${w.exp<7?'week to date, ':''}${w.days} of 7 days`:''}${w.revised?' · revised':''}${admin?`<br><span class="s2">Source: ${LBL[w.src]}</span>`:''}`;
 function tipOf(p,f,admin){
  if(!p.d)return wkHead(p.w,admin)+`<br>${p.lab}: <b>${f(p.y)}</b>`+(ok(p.wy)?`<br>This week alone: <b>${f(p.wy)}</b>`:'');
  if(p.src==='weekly')return wkHead(p.w,admin)+`<br>This week: <b>${f(p.y)}</b>`;
@@ -248,7 +250,7 @@
    if(c.dots)P.forEach((p,i)=>{if(ok(p.dy))o+=`<circle cx="${x(i)}" cy="${y(p.dy)}" r="2.2" fill="var(--sl)" opacity=".55"/>`});
    let d='',pen=0;P.forEach((p,i)=>{if(!ok(p.y)){if(!p.skip)pen=0;return}d+=(pen?'L':'M')+x(i).toFixed(1)+' '+y(p.y).toFixed(1);pen=1});
    o+=`<path d="${d}" fill="none" stroke="var(--ink)" stroke-width="2" stroke-linejoin="round"/>`;
-   let li=n-1;while(li>=0&&!ok(P[li].y))li--;if(li>=0)o+=`<circle cx="${x(li)}" cy="${y(P[li].y)}" r="4" fill="${P[li].h?'var(--bg)':'var(--ink)'}" stroke="var(--ink)" stroke-width="2"/>`;
+   let li=c.li??n-1;while(li>=0&&!ok(P[li].y))li--;if(li>=0)o+=`<circle cx="${x(li)}" cy="${y(P[li].y)}" r="4" fill="${P[li].h?'var(--bg)':'var(--ink)'}" stroke="var(--ink)" stroke-width="2"/>`;
    (c.marks||[]).forEach(k=>{o+=`<path d="M${x(k.i)-4} ${Tp+ih} l4 -7 l4 7z" fill="var(--blu)"/>`})}
   s.innerHTML=o+'<g class="hv"></g>';
   fig.querySelectorAll('.cm').forEach(e=>e.remove());
@@ -291,7 +293,7 @@
  const F=(t,title,desc,keys)=>`<form data-t="${t}"><div class="full"><b><code>${title}</code></b><div class="sl small">${desc}</div></div>${keys}${FD[t].map(inp).join('')}<div class="full st" data-st aria-live="polite"></div><button class="btn full">Save</button></form>`;
  const dailyF=F('daily','daily_performance','One row per campaign and day, for any day since the account started. Normally pulled from Meta Ads and the store. Type a new name to add a campaign.',`<label>Date<input name="d" type="date" min="${b.live}" max="${TODAY}" value="${b._end}" required></label><label>Campaign<input name="c" list="cl${SEL}" value="${esc(b.daily_performance.campaigns[0]||'')}" placeholder="e.g. Prospecting | Broad" maxlength="60" required></label><datalist id="cl${SEL}">${b.daily_performance.campaigns.map(c=>`<option value="${esc(c)}">`).join('')}</datalist>`);
  const manF=F('man','weekly_manual','The 7 results for a whole week. Never split into days.',wsel(man));
- const inF=F('in','weekly_inputs','Typed every week: no feed provides them. Fee, profit and balance are calculated. A note is added after any note already on that week.',wsel(wo));
+ const inF=F('in','weekly_inputs','Typed every week: no feed provides them. Fee, profit and balance are calculated. A note is added after any note already on that week.',wsel(man));
  const brF=F('brand','brands','Typed once when the account starts. A new fee rate recalculates every week\'s fee and balance.',`<div class="full sl small">Brand: <b>${esc(b.name)}</b></div>`);
  return `<details class="entry"${OPEN?' open':''}><summary>Add data for ${esc(b.name)} <span class="chip adm">admin only</span></summary>
  <div class="rule"><b>Which numbers count for a week</b><ol><li><b>Its daily rows, whenever it has any.</b> A typed weekly report for that week is ignored, and days without rows are missing.</li><li><b>Otherwise its typed weekly report</b>, never split into days.</li></ol><div class="sl small">A blank result stays missing, never 0, and is flagged until someone fills it in. Top-up, our costs and the note are typed per week; a blank top-up means no payment that week. Fee, profit, balance and every ratio are always calculated.</div><div class="small" style="margin-top:6px"><b>${esc(b.name)} now:</b> ${srcRuns(W)}</div></div>
@@ -326,21 +328,21 @@
   if(CAMP>=0)return '';
   const a=camp(b,28).filter(r=>r.has);if(!a.length)return '';
   const z=camp(b,7),mx=Math.max(...a.map(r=>r.cpa||0),...a.map(r=>z[r.i].cpa||0),b.target)*1.08;
-  return `<div class="card wide">${head(`Last 28 days (bar) · last 7 days · line = target ${$f(0)(b.target)}`)}<div class="bars">${a.map(r=>{const q=r.cpa/b.target,col=q>T.cpaR?'var(--red)':q>T.cpaA?'var(--amb)':'var(--grn)';return `<div class="row"><span>${esc(r.c)}</span><span class="track"><span class="fill" style="width:${((r.cpa||0)/mx*100).toFixed(1)}%;background:${col}"></span><span class="tick" style="left:${(b.target/mx*100).toFixed(1)}%"></span></span><span class="num"><b>${$f(2)(r.cpa)}</b><br><span class="sl small">28 days</span></span><span class="num">${$f(2)(z[r.i].cpa)}<br><span class="sl small">7 days</span></span></div>`}).join('')}</div></div>`}
+  return `<div class="card wide">${head(`28 days (bar) and 7 days through W${base(b).wl.w} · line = target ${$f(0)(b.target)}`)}<div class="bars">${a.map(r=>{const q=r.cpa/b.target,col=q>T.cpaR?'var(--red)':q>T.cpaA?'var(--amb)':'var(--grn)';return `<div class="row"><span>${esc(r.c)}</span><span class="track"><span class="fill" style="width:${((r.cpa||0)/mx*100).toFixed(1)}%;background:${col}"></span><span class="tick" style="left:${(b.target/mx*100).toFixed(1)}%"></span></span><span class="num"><b>${$f(2)(r.cpa)}</b><br><span class="sl small">28 days</span></span><span class="num">${$f(2)(z[r.i].cpa)}<br><span class="sl small">7 days</span></span></div>`}).join('')}</div></div>`}
  if(m.special==='run'){
   const x=base(b);
-  return `<div class="card" data-chart="run">${head('Today · balance by week')}<div class="val ${x.cur.bal<=0||x.run<T.runR?'bad':''}">${x.cur.bal<=0?'Overdrawn':x.run.toFixed(1)+' days'}</div><div class="sub">Balance ${$f(0)(x.cur.bal)} · spending ${$f(0)(x.burn)}/day incl. fee · ▲ top-up</div><div class="fig"></div><div class="sub">Top-ups received: ${x.W.filter(w=>w.top).map(w=>`W${w.w} (${dl(w.start)}) ${$f(0)(w.top)}`).join(' · ')||'none'}</div></div>`}
+  return `<div class="card" data-chart="run">${head('Today · balance by week')}<div class="val ${x.cur.bal<=0||x.run<T.runR?'bad':''}">${x.cur.bal<=0?'Overdrawn':x.run.toFixed(1)+' days'}</div><div class="sub">Balance ${$f(0)(x.cur.bal)} · spending ${$f(0)(x.burn)}/day incl. fee${x.wl?` in W${x.wl.w}`:''} · ▲ top-up</div><div class="fig"></div><div class="sub">Top-ups received: ${x.W.filter(w=>w.top).map(w=>`W${w.w} (${dl(w.start)}) ${$f(0)(w.top)}`).join(' · ')||'none'}</div></div>`}
  if(m.special==='stmt'){
-  const W=weeks(b),paid=W.reduce((a,w)=>a+w.top,0),used=W.reduce((a,w)=>a+w.spend+w.fee,0);
+  const W=weeks(b),paid=W.reduce((a,w)=>a+w.top,0),used=W.reduce((a,w)=>a+(w.spend??0)+(w.fee??0),0);
   return `<div class="card" data-chart="stmt">${head('Weekly')}<div class="val">${$f(0)(used)}</div><div class="sub">spent of ${$f(0)(paid)} paid in · <span class="sw" style="background:var(--ink)"></span>ad spend <span class="sw" style="background:var(--sl);opacity:.5"></span>fee · ▼ top-up</div><div class="fig"></div></div>`}
  const S=series(b,m),last=S.last,cmp=S.cmp;
  const tg=m.tgt?m.tgt(b):null,cls=tg&&ok(last)?(last>tg?'bad':'ok'):'';
  const dlt=ok(last)&&ok(cmp)?`${last>=cmp?'▲':'▼'} ${Math.abs((last/cmp-1)*100).toFixed(0)}% vs ${S.cmpTxt}`:'';
- return `<div class="card" data-k="${m.k}">${head(S.label)}<div class="val ${cls}">${m.fmt(last)}</div><div class="sub">${tg?`target ${$f(0)(tg)} · ${xf(last/tg)} · `:''}${dlt}</div><div class="fig"></div></div>`;
+ return `<div class="card" data-k="${m.k}">${head(S.label+(S.thru?' · through '+S.thru:''))}<div class="val ${cls}">${m.fmt(last)}</div><div class="sub">${tg?`target ${$f(0)(tg)} · ${xf(last/tg)} · `:''}${dlt}</div><div class="fig"></div></div>`;
 }
 function drawCards(root,b,admin){
  const nm=P=>admin?noteMarks(b,P):null,W=weeks(b),marks=W.map((w,i)=>w.top?{i}:null).filter(Boolean);
- root.querySelectorAll('.card[data-k]').forEach(el=>{const m=M.find(q=>q.k===el.dataset.k),S=series(b,m);S.pts.forEach(p=>p.tip=tipOf(p,m.fmt,admin));chart(el.querySelector('.fig'),{pts:S.pts,dots:!!m.daily,ref:m.tgt?m.tgt(b):null,refL:'target',ax:m.k==='mar'?pf(0):m.fmt===xf?(v=>v.toFixed(1)+'×'):m.fmt,kind:m.k==='mar'?'bar':'line',zero:m.k==='mar',notes:nm(S.pts)})});
+ root.querySelectorAll('.card[data-k]').forEach(el=>{const m=M.find(q=>q.k===el.dataset.k),S=series(b,m);S.pts.forEach(p=>p.tip=tipOf(p,m.fmt,admin));chart(el.querySelector('.fig'),{pts:S.pts,li:S.li,dots:!!m.daily,ref:m.tgt?m.tgt(b):null,refL:'target',ax:m.k==='mar'?pf(0):m.fmt===xf?(v=>v.toFixed(1)+'×'):m.fmt,kind:m.k==='mar'?'bar':'line',zero:m.k==='mar',notes:nm(S.pts)})});
  const top=w=>w.top?` · top-up ${$f(0)(w.top)}`:'';
  root.querySelectorAll('.card[data-chart=run]').forEach(el=>{const pts=W.map(w=>({x:'W'+w.w,y:w.bal,h:w.days<7,tip:wkHead(w,admin)+`<br>${w.days<7?'Balance so far':'Balance at week end'}: <b>${$f(0)(w.bal)}</b>${top(w)}`}));chart(el.querySelector('.fig'),{pts,notes:nm(pts),ref:0,refL:'zero',zero:true,ax:short,marks})});
  root.querySelectorAll('.card[data-chart=stmt]').forEach(el=>{const pts=W.map(w=>({x:'W'+w.w,y:w.spend,y2:w.fee,h:w.days<7,tip:wkHead(w,admin)+`<br>Ad spend <b>${$f(0)(w.spend)}</b> · fee <b>${$f(0)(w.fee)}</b>${top(w)}`}));chart(el.querySelector('.fig'),{kind:'bar',zero:true,pts,notes:nm(pts),ax:short,marks})});
@@ -355,10 +357,10 @@
 // admin status
 function status(b){
  const keep=CAMP;CAMP=-1;
- const x=base(b),S=series(b,M.find(m=>m.k==='cpan')),cpa=S.last,ratio=cpa/b.target,roas=series(b,M.find(m=>m.k==='roas')).last,wl=x.full.at(-1),mar=ok(wl.profit)?wl.profit/wl.fee:null,lp=S.pts[S.li];
+ const x=base(b),S=series(b,M.find(m=>m.k==='cpan')),cpa=S.last,ratio=cpa/b.target,roas=series(b,M.find(m=>m.k==='roas')).last,wl=x.wl,mar=ok(wl.profit)?wl.profit/wl.fee:null;
  CAMP=keep;
  const rl=x.cur.bal<=0||x.run<T.runR?'r':x.run<T.runA?'a':'g',cl=ratio>T.cpaR?'r':ratio>T.cpaA?'a':'g',ml=!ok(mar)?'a':mar<0?'r':mar<T.mar?'a':'g';
- return {x,cpa,ratio,roas,wl,mar,rl,cl,ml,win:lp&&lp.src==='daily'?'7 days':'W'+(lp&&lp.w?lp.w.w:wl.w)};
+ return {x,cpa,ratio,roas,wl,mar,rl,cl,ml,win:'W'+wl.w};
 }
 const ord={r:0,a:1,g:2,b:3};
 let V='admin',SEL=0;
@@ -367,9 +369,9 @@
  const Q=[];
  B.forEach((b,i)=>{const s=st[i],n=`<b>${esc(b.name)}</b>`;
   const W=s.x.W,lt=W.findLast(w=>w.top),since=W.filter(w=>w.comment&&lt&&w.start>lt.start).map(w=>` W${w.w}: ${esc(w.comment)}`).join('');
-  if(s.rl!=='g')Q.push([s.rl,(s.x.cur.bal<=0?`${n}: balance ${$f(0)(s.x.cur.bal)}, still spending ${$f(0)(s.x.burn)}/day.`:`${n}: ${s.x.run.toFixed(1)} days of budget left. Ask for a top-up.`)+(lt?` Last top-up W${lt.w}.${since}`:'')]);
-  W.forEach(w=>{const ms=[...K,'costs'].filter(k=>w[k]==null).map(k=>NAME[k]),why=[ms.length&&ms.join(', ')+' missing',w.src==='partial'&&`daily rows for only ${w.nd} of ${w.exp} days`].filter(Boolean);
-   if(why.length)Q.push(['a',`${n}, W${w.w}: ${why.join('; ')}. Left out of the numbers that need them until filled in.`])});
+  if(s.rl!=='g')Q.push([s.rl,(s.x.cur.bal<=0?`${n}: balance ${$f(0)(s.x.cur.bal)}, still spending ${$f(0)(s.x.burn)}/day in W${s.x.wl.w}.`:`${n}: ${s.x.run.toFixed(1)} days of budget left. Ask for a top-up.`)+(lt?` Last top-up W${lt.w}.${since}`:'')]);
+  W.forEach(w=>{const ms=(w.src==='none'?['costs']:[...K,'costs']).filter(k=>w[k]==null).map(k=>NAME[k]),why=[w.src==='none'&&'no results yet',ms.length&&ms.join(', ')+' missing',w.src==='partial'&&`daily rows for only ${w.nd} of ${w.exp} days`].filter(Boolean);
+   if(why.length&&w.exp)Q.push(['a',`${n}, W${w.w}: ${why.join('; ')}. Left out of the numbers that need them until filled in.`])});
   if(s.cl!=='g')Q.push([s.cl,`${n}: CPA (new) ${$f(2)(s.cpa)} is ${xf(s.ratio)} the ${$f(0)(b.target)} target (${s.win}).`]);
   if(s.ml!=='g'&&ok(s.mar))Q.push([s.ml,`${n}: agency margin ${pf(0)(s.mar)} of fee in W${s.wl.w}.`]);
   const z=camp(b,7);camp(b,28).forEach(r=>{if(!r.has)return;const q=r.cpa/b.target,q7=z[r.i].cpa/b.target;if(q>T.cpaR)Q.push(['r',`${n} / ${esc(r.c)}: CPA (new) ${$f(2)(r.cpa)} over 28 days, ${xf(q)} target.`]);else if(q7>T.cpaR)Q.push(['a',`${n} / ${esc(r.c)}: last 7 days at ${xf(q7)} target (early warning).`])});
```

@chat What to build next | Claude Code

@me
what do you think i should built next in the dashboard.
I thought about automating the top up received from the banking app
Do you have any other ideas?

add my request and your response here

(with a screenshot of this note open in Obsidian)

@ai
Your top-up idea is worth building, but I'd do two things before it: lock the brand view before any brand gets a link, and pull the daily rows from Meta and the store, since they're most of the typing. Top-ups come third, together with an alert that asks the brand for one when runway runs low.

| Order | What | Why | Size (my estimate) |
|---|---|---|---|
| 1 | Lock the brand view | A brand could see internal notes and other brands' data | Small |
| 2 | Daily rows from Meta and the store | Most of the typing: 1,330 numbers since 26 Oct | Large |
| 3 | Top-ups from the bank (your idea) | Keeps balance and runway right | Medium |
| 4 | Ask for a top-up when runway is low | Pairs with 3 | Small |

## 1. Lock the brand view

Once the dashboard is online, anyone with the link can click "Admin". Even the brand view downloads all the data and only hides parts of it. A brand could read the internal notes, such as Peak & Pine's "Do not mention to the brand that we keep spending on credit", as well as our costs and the other brands' numbers.

- **The fix:** a private link per brand, and the server sends that brand only its own allowed fields. The admin view gets a password.
- **Why first:** brands are meant to open their view, and today that would show them everything.

## 2. Daily rows from Meta and the store

Nordwell and Lumera have 190 daily rows with 7 numbers each, about 5 new rows a day. That's far more typing than anything else.

- **From Meta's Marketing API:** spend, impressions, link clicks and Meta purchases, per campaign and day.
- **From the store** (for example Shopify): orders, new customers and revenue. Splitting these by campaign needs UTM tags on the ads.
- **Once a day**, written into the existing `Daily - <brand>.csv` files, so the dashboard and Excel keep working as now.
- **Needs** access to each brand's ad account and store, which takes the brand's approval.

## 3. Top-ups from the bank (your idea)

It's worth it for accuracy rather than time: there were only 12 top-ups in 13 weeks across all three brands. But a missed one makes the balance, runway and red or amber status wrong.

- **Start with the bank's export file**, not a live connection. Most banking apps can export transactions as CSV or Excel. You upload it in the admin view, the server matches each incoming transfer to a brand by the payer's name, and shows it as a suggested top-up for you to confirm.
- **A live bank connection later:** it needs an open-banking provider, and usually a business agreement with it.
- **Read-only:** the dashboard only reads transactions and never moves money.

## 4. Ask for a top-up when runway is low

When runway drops under 7 days, the dashboard drafts an email to the brand contact (already in `Brands.csv`) with the balance and a suggested amount, and the account manager sends it. With 3, the loop closes by itself: request, payment, balance updated, alert cleared. Peak & Pine shows why it matters: it was asked on 12 Nov, hasn't paid since, and is at −$4,477, falling by about $1,200 a day (ad spend plus fee).

## Smaller ideas

- **Send the brand report automatically:** the server already writes `BRAND - <brand> weekly.csv`, so it could email it to the brand contact every Monday.
- **Our costs from accounting:** only worth it if the agency already tracks its costs per brand somewhere.
- **Several people saving at once:** today the last save wins. This matters only once several account managers use it.

@chat Checking the save rules | Codex

@me
And now the code fully follows the rules, right?

@ai
Not fully yet. I checked the version running on `localhost:8000` and ran saves on copies of the CSV files. Three things are fixed: daily data wins over the weekly report even when the week is partial, the `TOTAL` ratios are calculated by dividing sums, and in Lumera's Week 45 the orders, new customers and revenue are saved as blank and marked as missing. [Save code (line 91)](file:///Users/nadavbublitsky/Desktop/ai-builder-home-assignment/server.py)

- Week 49 still goes into the comparisons and alerts. It's marked as 3 of 7 days and left out of the agency margin calculation, but the CPA comparison between Nordwell and Lumera still uses data through 2 December. Nordwell's `TOTAL` includes it too: $25.84 with Week 49, $25.91 through the end of Week 48. The example in the Obsidian note itself uses $25.84, so it's worth keeping the running total apart from the performance comparisons. [Dashboard calculations (line 167)](file:///Users/nadavbublitsky/Desktop/ai-builder-home-assignment/dashboard/index.html) · [TOTAL calculation (line 141)](file:///Users/nadavbublitsky/Desktop/ai-builder-home-assignment/server.py)
- A column that is entirely missing gets `0` in `TOTAL`. In a test where every `Orders` value was blank, the weekly rows stayed blank and the total row got `0`. [Sum calculation (line 141)](file:///Users/nadavbublitsky/Desktop/ai-builder-home-assignment/server.py)
- A week that has only a payment, costs or a comment disappears on save. I tested such a week with no performance data, and it wasn't written to the CSV. [Choosing which weeks to save (line 104)](file:///Users/nadavbublitsky/Desktop/ai-builder-home-assignment/server.py)

@me
Keep it short: is there a critical problem or not?

@ai
Yes. If you enter a payment for a week that doesn't have performance data yet, the payment isn't saved to the CSV. That's the critical gap.

@chat One-page findings note | Claude Code

@me
edit the content in this note: "what you found in the data, what you did about it" to be one page only. dont delete things just organize it better

@ai
I reorganized the note so it fits on one page without removing any content:

- **Rules section:** the rules moved out of the giant first table cell into a numbered list (1–6). Rule 6 is now formatted like the others.
- **One findings table:** columns are #, What I found, What I did about it. The 14 problems are grouped under brand rows (Nordwell, Lumera, Nordwell and Lumera, Peak & Pine, All brands) and renumbered 1–14 in that order, so the brand name isn't repeated in every row.
- **Fewer fields typed by hand:** the last table row became its own short section, with the finding, what I did, and the list of fields still typed by hand.
- **What I would build next:** unchanged.

I checked the old and new versions word by word: every figure and sentence is still there.

@chat Video script | Claude Code

@me
write for me a script for the video requested on the assignment based on this note in obsidian. add my rewuest and your response to the full converstaion with ai tools note

(with screenshots of the notes "document my decision through the whole process" and "Full conversations with ai tools")

@ai
Here is the script. It runs about 4:30 at a calm pace (~650 spoken words), within the brief's 3 to 5 minutes. Each part says what to show on screen, then what to say.

**Before recording:** start `python3 server.py` and open `localhost:8000` on the Admin tab, scrolled to the top.

## 1. What I built (0:00–0:25)

**Screen:** Admin tab, top of the page.

> Hi, I'm Nadav. The brief asked for an interface that replaces the reporting spreadsheets: one part for the agency team, one part for each brand. I built one web page with a small Python server. The data lives in CSV files, one per sheet of the original Excel, so it still opens in Excel. Nothing on screen is guessed.

## 2. The one-minute test (0:25–1:25)

**Screen:** point at the headline, then each row of the table, then the "Needs attention" list.

> I started from the two people who open it. The account manager asks: who needs me today? The brand asks: am I getting what I pay for?
>
> So the admin view opens on one line: today, 2 of 3 brands need action. Then one row per brand. The main number is cost per new customer, divided by the brand's own target: 1.0× means on target. I count new customers, not all orders, because the brand pays us to grow. Next to it is runway: days of budget left, because an empty balance stops the ads today.
>
> Red means act today: runway under 7 days, CPA over 1.2× target, or us losing money on the account. Blue means room to scale.
>
> On the right, "Needs attention" says what to do. Lumera has 3 days of budget left: ask for a top-up. Peak & Pine is overdrawn by $4,477. And Nordwell is on target overall, but its Video campaign costs almost twice the target. A brand average hides that, so I show campaigns too.

## 3. Why these metrics (1:25–2:05)

**Screen:** click the Nordwell row, scroll slowly through Delivery, Conversion, Efficiency, Money. Hover one chart point.

> Every other metric explains why CPA moved. They're in four groups that follow one ad dollar: what it costs to be seen and clicked, whether clicks become buyers, what a customer costs, and what money is left.
>
> Each number is shown over the time it takes to become true. Results are a rolling 7 days, because Meta credits a sale up to 7 days after the click. Money is shown as of today, and campaigns over 28 days.

## 4. The data (2:05–3:15)

**Screen:** the "Internal comments" box (W44 and W47 revised), then open "Add data for Nordwell" and show "Which numbers count for a week".

> The brief said to pay attention to the data, and I found 14 problems. For example: Nordwell's week 44 was typed twice, and the brand report copied the wrong row, 11 orders short. Week 47 left out a Sunday, $921 of spend. Lumera's week 45 shows zero orders while Meta counted 137 purchases: tracking broke, sales didn't stop.
>
> Instead of patching each case, I set five rules that decide every case. One: daily rows win, because they come straight from Meta and the store. Two: otherwise the typed weekly report wins, and it's never split into invented days. Peak & Pine has no daily report, and I don't assume one exists. Three: every calculated column and every total is recomputed. Four: top-ups, our costs and comments have no other source, so they're kept as typed. Five: missing stays missing, never zero. A week shown as zero looks like a disaster; a flagged gap is honest.
>
> The account manager only types what no feed can give. Fee, profit and balance are always calculated, so nothing typed can contradict them.

## 5. The brand view (3:15–3:55)

**Screen:** click "Brand: Peak", scroll down to "Budget runway: Overdrawn".

> Each brand sees its results against its own target and where its money went: the same groups in the same order, just fewer cards. No internal comments, no margin, no other brands. A brand without daily data just sees weekly charts.
>
> One decision to call out: Peak & Pine's internal note says not to mention that we keep spending on credit. I still show the negative balance. Hiding it would mislead the brand, and the original brand sheet already showed it. Showing a number isn't the same as telling them we spend on credit.

## 6. What's next (3:55–4:30)

**Screen:** back to the Admin tab.

> Next, I'd lock the brand view: today it's a tab, so each brand needs a private link that receives only its own data. Then a daily sync from Meta and the store, and a read-only bank import that suggests top-ups to confirm. One open question for the team: is the target CPA spend only, or spend plus fee? With the fee, Nordwell goes from 0.76 to 0.88 and loses "room to scale". Thanks for watching.

**One thing to settle before recording:** Rule 1 differs between your sources. The decisions note says daily rows win only once every day of the week is filled; the dashboard's "Add data" box and the findings note say daily rows win whenever a week has any. The script follows the dashboard, because that's what shows on screen.

@chat Deploying the home assignment | Codex

@me
what is the best way to deploy this repo? it is just an home asiignment needed to be chcked not production

add my  prompt and your response to  here in my obsidian

@ai
**Use a free Render Web Service for the reviewer link, and keep local Python as the fallback.** Your submission checklist asks for a deployed link, and the app already runs as a single Python service with no packages to install.

1. Commit `server.py`, `dashboard/`, and the demo CSVs. Connect the repo to Render, set the start command to `python3 server.py`, and update the server to listen on `0.0.0.0` using Render’s `PORT` environment variable. [Render Web Services](https://render.com/docs/web-services#port-binding)
2. Use sanitized demo data and protect the demo with a reviewer password. The current Admin and Brand tabs share the same API, which returns internal data.
3. Tell reviewers that hosted CSV edits reset when the free instance restarts or goes idle. To test saves that survive a restart, they can run `python3 server.py` locally and open [localhost:8000](http://localhost:8000/). [Render free-tier limits](https://render.com/docs/free#local-files-lost-on-redeploy)

@me
cant i just use github for that?

@ai
**Yes, if the reviewer can run it locally.** Share the GitHub repo and have them run `python3 server.py`, then open `http://localhost:8000`.

**If they need a live link with working saves, use GitHub for the code and Render to run it.** GitHub Pages serves static files only. This dashboard needs its Python server to load and save the CSVs. [GitHub Pages docs](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site#static-site-generators)

@me
deploy it like you suggested do every step needed and send me a link in the end

@ai
I prepared a password-protected demo on the private GitHub branch `review-demo`. The hosted copy uses sample CSVs with generic account manager names. I added a Render Blueprint for one free Python Web Service, configured the server to bind to Render’s `PORT`, and tested sign-in and a payment save and reload locally.

GitHub is asking me to authorize Render sign-in, which grants Render access to your GitHub identity and email addresses. Do you approve this authorization?

@me
Approve Render sign-in

@ai
Render says this GitHub account has no Render account yet. Creating a free account accepts Render’s Terms of Service and Privacy Policy. Do you approve creating it with the email shown on the signup page?

@me
Create the free account

@ai
After email verification, GitHub required approval to install the Render app. I selected only the private `ai-builder-home-assignment` repository. Render will be able to read its code and write checks, deployments, and other GitHub integration records. Do you approve installing it with that scope?

@me
Approve this repo only

@ai
The free Render service went live from `review-demo`. I verified the dashboard, all three brands, sign-in, and a CSV save and reload over HTTPS. I removed the test entry afterward. The first version used a generated password for the `reviewer` account. [Render free-tier limits](https://render.com/docs/free#local-files-lost-on-redeploy)

@me
can it be withou user and password?

@ai
Yes. A **private, one-click reviewer link** can open the full demo without asking for a username or password. A public link is also possible, but anyone who finds it could edit the shared demo data.

Which would you prefer?

@me
the no password option

@ai
I deployed a one-click reviewer link that opened the demo without requiring anyone to type credentials. The plain URL still had the original sign-in prompt.

@me
i still need a username and password

(The screenshot showed the browser’s sign-in dialog on the plain Render URL.)

@ai
I left the old sign-in prompt active on the main URL. I’ll remove it from the demo and verify that the main link opens directly.

@me
try in in ingocnito to verify

@ai
I removed the sign-in requirement from the live demo and redirected the old reviewer link to the main URL. I opened the plain URL in a fresh Chrome Incognito window and confirmed that the dashboard, sample reports, and all three brand tabs loaded without a sign-in prompt. The demo is now public, and anyone with the link can edit the shared sample data. [Open the live demo](https://ai-builder-assignment-demo.onrender.com/)
````
