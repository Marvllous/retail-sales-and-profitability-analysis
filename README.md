# Retail Sales and Profitability Analysis

A Tableau analysis of 2,000 retail orders placed between 2023 and 2025 at a midsize omnichannel retailer. The business was growing. The project asks whether that growth was worth having.

![Dashboard](Dashboard_1.png)

## Business Problem

The retailer sells four product categories through three channels across four US regions. Sales had risen every year for three years. Management could see the top line moving and nothing underneath it.

What they could not see:

- Which categories earned money and which only moved stock
- What discounting actually cost them
- Whether online, in-store or the mobile app was the better place to sell
- Whether regions were hitting target
- Where returns were coming from

The question behind all of it: is sales growth turning into profit growth, or just into bigger numbers?

## Dataset

| Item | Detail |
|---|---|
| Orders | 2,000 |
| Order lines | 4,965 |
| Period | January 2023 to December 2025 |
| Revenue | $988,237.75 |
| Categories | 4, split across 15 sub-categories |
| Channels | 3 (Online, In-Store, Mobile App) |
| Regions | 4, covering 30 states |

A second table holds sales and profit targets set per year, region and category.

Key fields: Order ID, Order Date, Region, State, Sales Channel, Category, Sub-Category, Product Name, Unit Price, Unit Cost, Quantity, Discount, Returned.

One order can contain several products, so one order can occupy several rows. This matters for counting, and it is covered under Calculated Fields below.

This is a supplied dataset. Customer names and addresses in it are fictional.

## Tools

Tableau Public. Excel as the data source, two tables related on category. Calculated fields for revenue, cost, profit, margin, orders and returns.

## The Dashboard

One page, five charts, six KPI tiles and two filters. The filters are Category and Year, so any chart can be cut by product line or by year.

### The headline numbers

| Measure | Value |
|---|---|
| Revenue | $988,237.75 |
| Total Cost | $682,358.40 |
| Profit | $223,208.65 |
| Profit Margin | 22.59% |
| Orders | 2,000 |
| Units sold | 17,177 |

Average order value is $494.

### Revenue and Profit by Month

The filled area is revenue. The dotted line is profit.

For most of the year the two move together. From October the area climbs steeply and the dotted line does not follow it.

November is the largest month in the dataset at $126,531, which is 12.8% of three years of revenue. It is also the least profitable month to trade, at a 16.57% margin against a 22.59% average.

Put two months side by side:

| Month | Revenue | Profit | Margin | Average discount |
|---|---|---|---|---|
| September | $89,408 | $21,739 | 24.31% | 6.18% |
| November | $126,531 | $20,969 | 16.57% | 13.65% |

November sells 42% more than September and brings home less money.

The gap between the area and the line in the last two months of the chart is the first thing on this dashboard worth stopping on.

### Category and Subcategory by Profit

Each product has two bars. The tall dark bar is revenue. The short light bar in front of it is profit. The label is profit margin. The four category bands run across the top.

The gap between the two bars is what to look at. Laptops and Tablets has the tallest revenue bar in the chart and almost no profit bar under it, at 7.57%. Accessories has the tallest profit bar of all 15 sub-categories, at 47.50%, on less than half the revenue.

The weakest margins sit in Technology and Furniture: Laptops and Tablets at 7.57%, Chairs at 8.77%, Desks and Tables at 9.08%, Phones at 11.89%, Storage and Shelving at 12.58%. Those five are not small products. They are the biggest sellers in the file.

| Sub-category | Revenue | Profit | Margin |
|---|---|---|---|
| Laptops & Tablets | $171,900 | $13,011 | 7.57% |
| Phones | $147,778 | $17,569 | 11.89% |
| Accessories | $81,200 | $38,574 | 47.50% |

Laptops and Phones together bring in $319,678, nearly a third of all revenue, and return $30,580. Accessories bring in a quarter of that and return $38,574.

Accessories earn more profit than Laptops and Phones combined, on 25% of their revenue.

Group the bars by category and the same pattern holds at the level above:

| Category | Share of revenue | Share of profit | Margin |
|---|---|---|---|
| Technology | 49.4% | 42.8% | 19.55% |
| Furniture | 20.2% | 11.8% | 13.17% |
| Office Supplies | 16.5% | 23.6% | 32.40% |
| Home & Kitchen | 13.9% | 21.8% | 35.42% |

The two largest categories produce 69.6% of revenue and 54.6% of profit. The two smallest produce 30.4% of revenue and 45.4% of profit.

The order of this chart by revenue is almost the reverse of its order by margin.

### Discount by Profit Margin

Seven bubbles, one for each discount rate used. Position shows the margin earned at that rate. Bubble size shows the profit made there.

| Discount | Margin |
|---|---|
| 0% | 31.58% |
| 5% | 26.94% |
| 10% | 20.07% |
| 15% | 15.77% |
| 20% | 10.53% |
| 25% | 3.46% |
| 30% | -0.40% |

The line runs straight down. Every 5 points of discount costs roughly 5 points of margin, so the discount comes almost entirely out of profit and not out of volume.

Watch the bubbles shrink as they fall. By 25% the bubble is small. By 30% it has gone, because there is nothing left to size it on. At a 30% discount this retailer sells at a loss.

Across the three years, discounting gave away $82,670.70. Profit was $223,208.65. The discount is worth 37% of everything the business earned.

### Sales Channel by Profit Margin

| Channel | Revenue | Share | Margin | Average discount |
|---|---|---|---|---|
| Online | $479,684 | 48.5% | 22.91% | 8.31% |
| In-Store | $295,975 | 29.9% | 23.29% | 8.20% |
| Mobile App | $212,578 | 21.5% | 20.87% | 8.72% |

The three sit within two and a half points of each other, so channel is not where this business wins or loses.

The mobile app is the weakest on margin and carries the heaviest discounting. It is also the smallest channel. Worth watching if it grows.

### Category by Number of Returns

Technology 96, Furniture 49, Home & Kitchen 32, Office Supplies 26.

Read as counts, Technology looks like the returns problem. It is not, and the reason is that Technology has far more order lines than anything else.

| Category | Returns | Order lines | Return rate |
|---|---|---|---|
| Furniture | 49 | 683 | 7.17% |
| Technology | 96 | 1,700 | 5.65% |
| Home & Kitchen | 32 | 1,055 | 3.03% |
| Office Supplies | 26 | 1,527 | 1.70% |

Furniture is returned more often per item sold than anything else, one line in fourteen. Technology has more returns in total only because it sells two and a half times as much.

Furniture also has the worst margin of any category at 13.17% and the heaviest discounting at 8.53% of its revenue. The same category sits at the bottom of three separate measures.

### Filtered by year

The Year filter splits the dashboard into 2023, 2024 and 2025.

| Year | Revenue | Growth | Profit | Margin | Orders | Average order |
|---|---|---|---|---|---|---|
| 2023 | $282,945 | n/a | $63,812 | 22.55% | 569 | $497 |
| 2024 | $327,138 | +15.6% | $73,284 | 22.40% | 672 | $487 |
| 2025 | $378,155 | +15.6% | $86,114 | 22.77% | 759 | $498 |

![2023](Dashboard_2023.png)
![2024](Dashboard_2024.png)
![2025](Dashboard_2025.png)

Revenue grew 33.6% across the three years. Margin moved by 0.22 of a percentage point. Average order value is flat.

The business got bigger. It did not get better at converting sales into profit.

## Calculated Fields

```
REVENUE        = SUM([Unit Price] * [Quantity])
TOTAL COST     = SUM([Unit Cost] * [Quantity])
PROFIT         = [REVENUE] - [TOTAL COST] - SUM([Quantity] * [Discount] * [Unit Price])
PROFIT MARGIN  = [PROFIT] / [REVENUE]
QUANTITY       = SUM([Quantity])
TOTAL ORDERS   = COUNTD([Order ID])
RETURNED GOODS = COUNT(IF [Returned] = "Yes" THEN [Returned] END)

TARGET BAND    = IF [REVENUE] > SUM([Sales Target])
                 AND [PROFIT] > SUM([Profit Target])
                 THEN "MEETING TARGET" ELSE "NOT MEETING TARGET" END
```

Two of these are worth explaining, because I got both wrong first time and the errors are easy to make.

**Revenue has to multiply before it adds.** My first version was `SUM([Unit Price]) * SUM([Quantity])`. That totals every price, totals every quantity, then multiplies the two totals. It looks almost identical and it is not the same calculation.

On two rows of this dataset, 3 units at $9.99 and 4 units at $29.99:

```
Correct:  (9.99 x 3) + (29.99 x 4)  = $149.93
Wrong:    (9.99 + 29.99) x (3 + 4)  = $279.86
```

Adding the quantities first loses the pairing between each price and the quantity sold at that price. Across 4,965 rows the error compounded and reported revenue as $9.13B instead of $988,237.75.

What exposed it was a simple test. A total has to be additive. Revenue for three years must equal 2023 plus 2024 plus 2025. The years summed to $3.08B against a reported $9.13B, while Orders and Quantity reconciled perfectly. The two measures built on multiplication were the two that failed, which pointed straight at the formula.

**Orders needs a distinct count.** `COUNT([Order ID])` returns 4,965 because it counts rows. This dataset holds one row per product, so an order containing three products takes three rows. Only 609 of the 2,000 orders are a single product. `COUNTD` counts each order once and returns 2,000.

The difference changes the customer picture. Average order value is $494, not $199.

## Key Findings

### 1. Growth is not improving the quality of the business

Revenue rose 33.6% over three years, by 15.6% in each of them. Margin went 22.55%, 22.40%, 22.77%.

**What it means.** The retailer is selling more of the same mix at the same economics. Nothing in three years of growth has made a sale worth more.

**Why it matters.** This is the question management asked, and the answer is no. Growth is coming from volume. If volume stalls, profit stalls with it, because there is no margin improvement underneath to carry it.

### 2. The products that drive revenue are not the products that make money

Laptops and Tablets is the largest sub-category in the file at $171,900 and returns 7.57%. Phones is second at $147,778 and returns 11.89%. Accessories is fourth on revenue at $81,200 and first on profit, returning 47.50%.

Accessories alone produce more profit than Laptops and Phones together.

**What it means.** The revenue ranking and the profit ranking are close to opposite. Attention follows revenue, so the business is built around the products it earns least on.

**Why it matters.** A sales plan built on revenue share would push laptops and phones harder. Each extra laptop sale adds about 7.5 cents of profit per dollar. The same dollar through Accessories adds 47.5 cents.

### 3. November is the busiest month and one of the least profitable

November is the largest month at $126,531, 12.8% of all revenue. Its margin is 16.57%, the lowest of any month, and its average discount is 13.65% against a 6% to 7% norm.

September does $89,408 at a 24.31% margin and returns $21,739. November does 42% more revenue and returns $20,969.

**What it means.** The holiday period is bought, not earned. Volume arrives on the back of discounting deep enough to cancel out the extra sales.

**Why it matters.** The notes behind this project asked whether holiday promotions were cutting too deep. On this data they are. Two months of the year are run at a margin the business would not accept in any other month.

### 4. Discounting costs more than it returns

Margin falls in a straight line as discount rises, from 31.58% at no discount to -0.40% at 30%. Every 5 points of discount costs roughly 5 points of margin.

Total discount given away across three years: $82,670.70, which is 8.37% of revenue and 37% of total profit.

**What it means.** The discount is not buying enough extra volume to pay for itself. If it were, margin would hold as the discount rose. It falls point for point.

**Why it matters.** A 30% discount on this cost base is a sale made at a loss. There is no price break where deep discounting works, so the ceiling is a question of policy and nothing else.

### 5. Furniture is the weakest part of the business on every measure

| Measure | Furniture | Best category |
|---|---|---|
| Profit margin | 13.17% | 35.42% (Home & Kitchen) |
| Return rate | 7.17% | 1.70% (Office Supplies) |
| Discount as share of revenue | 8.53% | 8.13% (Home & Kitchen) |
| Share of revenue vs share of profit | 20.2% vs 11.8% | 13.9% vs 21.8% |

**What it means.** Furniture takes a fifth of the revenue and returns a ninth of the profit. It is discounted hardest, returned most often and earns least.

**Why it matters.** This is the clearest candidate for a pricing or range review on the dashboard. Chairs, Desks and Tables and Storage all sit under 13% margin.

### 6. Counts and rates tell different stories about returns

The returns chart shows Technology on 96 and Office Supplies on 26, so Technology looks like the problem.

By rate, Furniture is returned on 7.17% of its lines against Technology on 5.65%. Technology tops the chart because it has 1,700 order lines against Furniture's 683.

**What it means.** The chart ranks volume, not failure. The category being returned most often is not the one with the tallest bar.

**Why it matters.** A returns investigation launched off that chart starts in the wrong category.

### 7. Every region met every target, which says more about the targets

| Region | Revenue | Sales target | Profit | Profit target |
|---|---|---|---|---|
| Central | $233,822 | $219,300 | $53,467 | $46,200 |
| East | $234,685 | $217,600 | $51,003 | $46,000 |
| South | $271,290 | $257,800 | $62,128 | $55,900 |
| West | $248,441 | $236,200 | $56,611 | $50,300 |

All four regions cleared both targets in all three years, by between 5% and 16%.

One combination missed at category level. East Technology took $122,950 against a $110,900 sales target and still finished at $21,986 profit against a $22,200 target. It beat the sales target by $12,050 and missed the profit target by $214.

**What it means.** The targets sit below what the business was already achieving, so passing them proves nothing. The single miss is the Technology pattern again: it sells what it is asked to sell and does not bring home the money.

**Why it matters.** A target nobody ever misses is a reporting line, not a control. And measuring regions on sales alone would have shown East Technology as a success.

## Recommendations

**1. Put a floor on discounting at 20%.** Based on finding 4. Margin at 20% is 10.53% and at 25% it is 3.46%. Below that the business is working for nothing. Any discount past 20% should need sign-off and a reason.

**2. Rebuild the November plan around margin, not volume.** Based on finding 3. November is already the biggest month before any discount is applied. Cutting the average November discount from 13.65% to the 8.37% annual average would have brought roughly 5 points of margin back on the single largest month in the year.

**3. Push Accessories, Home Decor and Writing Instruments.** Based on finding 2. All three run above 43% margin and none of them is in the top three by revenue. They are the cheapest profit available and the business is not selling them hard.

**4. Review Furniture pricing and the Furniture range.** Based on finding 5. Start with Chairs, Desks and Tables, and Storage and Shelving, all under 13% margin. Establish whether the margin problem is price, cost or the 7.17% return rate, because the fix differs in each case.

**5. Report return rate, not return count.** Based on finding 6. The current chart points at Technology. The rate points at Furniture. One number changes where the work goes.

**6. Reset targets from actual performance.** Based on finding 7. Nobody missed in three years. Set next year's targets from this year's actuals and add a profit target that cannot be passed on revenue alone.

**7. Report margin alongside revenue in the monthly pack.** Based on finding 1. Three years of revenue growth at a flat margin would show up immediately if both lines sat side by side. Revenue reported on its own hides it.

## Limitations

**Discount is a rate, not a reason.** The dataset records the discount applied to each line. It does not record whether that discount was a promotion, a negotiation or a clearance. The analysis can show what discounting cost. It cannot say which kind of discounting to stop.

**No customer history.** Orders are not linked across time in a way that shows repeat purchase, so nothing here speaks to whether discounting buys loyalty or only buys a transaction.

**Returns carry no reason code.** Furniture's 7.17% return rate is visible, but the cause is not in the data. Damage in transit, assembly difficulty and expectation gaps all look identical here.

**Targets are supplied, not derived.** The target table is given in the dataset. Nothing explains how those figures were set, which is why finding 7 describes the gap and stops short of saying the targets were wrong.

**Three years is three years.** The November pattern repeats in all three, which makes it a pattern and not a one-off, but a longer run would carry more weight.

**This is a supplied dataset.** The figures behave sensibly and the relationships hold, but it was built for analysis and not drawn from a live commercial book.

## Files in this repository

| File | Description |
|---|---|
| `Analysis.twb` | The Tableau workbook, including all calculated fields |
| `retail_sales_dataset.xlsx` | Source data, 4,965 order lines and the target table |
| `Dashboard_1.png` | Full dashboard, all years and all categories |
| `Dashboard_2023.png` | Filtered to 2023 |
| `Dashboard_2024.png` | Filtered to 2024 |
| `Dashboard_2025.png` | Filtered to 2025 |

## What I took from this project

The thing I will carry forward is not a finding. It is the check that caught the formula.

My revenue tile read $9.13B and I accepted it, because the dashboard looked finished and every chart beneath it was telling a sensible story. The error only surfaced when I added the three year filters together and they came to $3.08B against the $9.13B on the unfiltered view.

Orders and Quantity reconciled. Revenue, Cost, Profit and Margin did not. The four that failed were the four built on multiplication, and that narrowed it to one line of code.

A total that does not equal the sum of its parts is not a total. It takes ten seconds to test and it would have caught this before I built a single chart on top of it.

The second lesson came from the returns chart, and it is the same shape. The tallest bar belonged to Technology, so Technology looked like the problem. It had the tallest bar because it had the most order lines. Checking the rate instead of the count moved the answer to a different category.

Both mistakes came from trusting what the chart showed without asking what it was counting.


## Python reproduction and regression

The same analysis rebuilt in pandas, with every published figure checked against the recomputed value. All 14 reproduce.

It also answers a question the dashboard could not. Regressing margin on discount rate across the seven discount bands gives margin = 31.75 - 1.089 x discount, with an R squared of 0.9965 and break even at a 29.2% discount. Margin is given away slightly faster than one for one, which turns a discount ceiling from a judgement call into arithmetic.

See [python/](python/) for the notebook, the script and the charts.
