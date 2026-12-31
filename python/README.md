# Python reproduction and regression analysis

This folder rebuilds the Tableau analysis in this repository using pandas, checks every
published figure against the recomputed value, and extends the work with a regression the
dashboard could not produce.

The point is not a second analysis. It is a check. If two tools disagree on the same data,
one of them is wrong, and that is better found here than in front of a stakeholder.

## Result

**14 of 14 published figures reproduce exactly.**

| Figure | Published | Recomputed |
|---|---|---|
| Orders | 2,000 | 2,000 |
| Line items | 4,965 | 4,965 |
| Total revenue (gross) | $988,237.75 | $988,237.75 |
| Total discount given | $82,670.70 | $82,670.70 |
| Discount as % of profit | 37% | 37.04% |
| Revenue growth 2023 to 2025 | 33.6% | 33.65% |
| Margin change over the period | 0.22 pp | 0.22 pp |
| Laptops & Tablets margin | 7.57% | 7.57% |
| Phones margin | 11.89% | 11.89% |
| Accessories margin | 47.50% | 47.50% |
| Margin at 0% discount | 31.58% | 31.58% |
| Margin at 30% discount | -0.40% | -0.40% |
| November margin | 16.57% | 16.57% |
| September margin | 24.31% | 24.31% |

## One thing worth stating plainly

The source file carries a `Sales` column already net of discount. Revenue is reported
**gross**, before discount, because the question was how much margin discounting gives away,
and reporting revenue net of discount hides exactly the thing under investigation.

| | |
|---|---|
| Gross revenue | $988,237.75 |
| Discount given | $82,670.70 |
| Net revenue | $905,564.26 |
| Profit | $223,205.86 |
| Margin on gross | 22.59% |
| Margin on net | 24.65% |

Both are correct. They answer different questions, so the code names both rather than
leaving one ambiguous column.

## What the regression adds

The dashboard showed margin falling as discount rises. It could not say how fast.

![Discount against margin](charts/discount_vs_margin.png)

Regressing margin on discount rate across the seven bands:

```
margin = 31.75 - 1.089 x discount

  slope      1.089 points of margin lost per point of discount
  r squared  0.9965
  p value    0.00000024
  break even 29.2% discount
```

An R squared of 0.9965 across seven bands means the relationship is almost perfectly linear.
A slope of 1.089 means margin is given away slightly faster than one for one.

This turns a discount ceiling from a judgement call into arithmetic. Anything above roughly
29% destroys value, and every point below it has a known price.

## The trading year

![Monthly revenue and margin](charts/monthly_revenue_margin.png)

November is the largest trading month across the three years and carries the lowest margin of
any month, 16.57% against 24.31% in September, on an average discount that roughly doubles.
The peak is being bought rather than earned.

## What the data does not say

- **Why November discounts double.** The data records the discount, not the decision behind
  it. A planned campaign and a reaction to a competitor look identical here.
- **Whether discounting drove the volume.** Margin falls with discount by arithmetic. Whether
  the discount caused the extra units is a different question, and answering it needs a
  holdout rather than a regression.
- **Whether the mix is deliberate.** Laptops and phones may be loss leaders pulling in
  accessory sales at 47.50%. Order level data is here, so basket analysis is a next step.

## Files

| File | What it is |
|---|---|
| `crestline_analysis.ipynb` | The analysis with narrative and outputs, readable on GitHub |
| `analysis.py` | The same work as a script, runnable without Jupyter |
| `make_charts.py` | Regenerates the two charts |
| `requirements.txt` | pandas, numpy, scipy, matplotlib, openpyxl |

## Running it

```bash
pip install -r requirements.txt
python analysis.py
```

The script finds `retail_sales_dataset.xlsx` whether it sits in this folder, in `./data`, or
in the repository root.
