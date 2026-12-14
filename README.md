<!-- header:start: banner and badges are generated; edit the generator, not this block -->
<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.svg">
  <img alt="Retail order execution quality at the top five U.S. wholesalers. SEC Rule 605 data, 2022–23: G1X ranks first by EFQ in all 24 months. Bump chart of the monthly rank of the five wholesalers by effective spread quotient, January 2022 to December 2023: G1X Susquehanna ranks first in all 24 months, Jane Street second in 23, Two Sigma fifth in all 24, and Citadel and Virtu change order 10 times, with Citadel ahead in 10 months." src=".github/assets/banner-light.svg" width="100%">
</picture>
</p>
<!-- header:end -->

Code, results and figures from my bachelor thesis at LMU Munich (Institute for Financial Innovation & Technology, winter semester 2025/26):
**"Execution Quality in the U.S. Equity Market: A Comparative Analysis of the Top Five Wholesalers"**, graded 1.0 (the top grade in the German system).

**[Read the full thesis (PDF)](thesis.pdf)** · [Result tables](results/) · [Reproduce](#reproduce) · [Cite](#citation)

## Question

Retail orders in the U.S. are mostly filled by a handful of wholesalers (Citadel Securities, Virtu, G1X Susquehanna, Jane Street, Two Sigma). Do the biggest firms, with their economies of scale, also give retail investors the best prices?

## Findings

The analysis uses monthly SEC Rule 605 reports for January 2022 to December 2023 (market and marketable-limit orders, about 1.09 trillion shares executed by the five firms). Execution quality is measured by the effective spread quotient (EFQ): the share of the half quoted spread returned to the investor as price improvement ([Method](#method)).

- **Size does not buy quality.** Execution quality follows an *inverted U*: G1X Susquehanna, a mid-sized challenger, delivers higher effective-spread savings than market leaders Citadel and Virtu in every year and index segment.
- **Different liquidity models.** G1X has near-zero cancellation rates and absorbs higher price impact to win market share (*cross-subsidisation*). The incumbents cancel more and earn higher realised spreads, which is consistent with *cream-skimming*: selectively rejecting toxic flow.
- **Stable over time.** G1X has the highest monthly EFQ of the five firms in all 24 months, and is 8.1 to 11.8 percentage points above Citadel in every month.
- **Not uniform across order sizes.** G1X leads Citadel by 18.0 and 14.5 percentage points on orders of 100–499 and 500–1,999 shares. The gap narrows to 3.8 points at 2,000–4,999 shares and reverses at 5,000–9,999 shares, where Citadel (20.6%) is ahead of G1X (14.5%).
- **Volatility.** Monthly EFQ is positively correlated with the VIX for four of the five firms (r between about +0.2 and +0.6) and negatively for Two Sigma (r about −0.5). The thesis attributes most of the positive relationship to wider spreads in volatile months, which leave more room for price improvement.

![Monthly EFQ, G1X and Citadel](figures/fig5_1_volatility.png)

*Monthly EFQ for G1X and Citadel, January 2022 to December 2023 ([table 2](results/table_2_volatility.csv)). The shaded band marks June 2022.*

## Key results

| Wholesaler | Share of executed shares | EFQ, S&P 500<br>2022 / 2023 | EFQ, Russell 2000<br>2022 / 2023 | Cancellation rate | Price impact<br>($/share) | Realised spread<br>($/share) |
|---|--:|--:|--:|--:|--:|--:|
| Citadel Securities | 34.3% | 0.609 / 0.566 | 0.474 / 0.481 | 35.7% | 0.0083 | 0.0038 |
| Virtu Financial | 24.2% | 0.546 / 0.567 | 0.478 / 0.476 | 45.4% | 0.0091 | 0.0040 |
| G1X (Susquehanna) | 23.1% | 0.691 / 0.677 | 0.596 / 0.606 | 0.3% | 0.0101 | 0.0015 |
| Jane Street | 12.3% | 0.662 / 0.627 | 0.527 / 0.513 | 22.5% | 0.0078 | 0.0036 |
| Two Sigma Securities | 6.1% | 0.447 / 0.425 | 0.381 / 0.387 | 45.6% | 0.0095 | 0.0076 |

Share of the 1,092.6 bn shares executed by the five firms ([table 2](results/table_2_volatility.csv)); EFQ by year and index ([table 1](results/table_1_high_level.csv)); cancelled shares as a percentage of covered shares ([table 6](results/table_6_fairness_speed.csv)); volume-weighted price impact and realised spread ([table 4](results/table_4_price_impact.csv)). Price impact is the effective spread minus the realised spread.

<table>
<tr>
<td width="50%"><img src="figures/fig2_selectivity.png" alt="Cancellation rate by wholesaler"></td>
<td width="50%"><img src="figures/fig1_risk_reward.png" alt="Realised spread against price impact by wholesaler"></td>
</tr>
<tr>
<td><em>Cancellation rate by wholesaler, 2022–2023.</em></td>
<td><em>Realised spread against price impact ($ per share). G1X has the highest price impact and the lowest realised spread.</em></td>
</tr>
<tr>
<td width="50%"><img src="figures/fig5_2_order_size.png" alt="EFQ by order-size bucket for the five wholesalers"></td>
<td width="50%"><img src="figures/fig4_2_scale_inversion_reg.png" alt="EFQ against executed volume in non-index stocks"></td>
</tr>
<tr>
<td><em>EFQ by order size. G1X ranks 1st, 1st, 3rd and 5th of five across the four buckets.</em></td>
<td><em>EFQ against executed volume in non-index stocks (<a href="results/table_8_non_index_results.csv">table 8</a>). Five points, so the shape is descriptive.</em></td>
</tr>
</table>

## Method

- **Metric: effective spread quotient (EFQ).** The share of the half quoted spread that is returned to the investor as price improvement, volume-weighted:
  EFQ = Σ price improvement ($) / Σ half quoted spread ($), where half quoted spread ($) = 0.5 × effective spread × executed shares + price improvement ($) (thesis equations 1–3). An EFQ of 0.60 means 60% of the half spread was passed on as price improvement. Scaling by the spread makes stocks with very different prices comparable.
- **Sample.** Rule 605 reports of the five wholesalers, January 2022 to December 2023; market and marketable-limit orders in the four size buckets from 100 to 9,999 shares; only rows with a reported realised spread below $5 per share in absolute value are kept; larger values are treated as data errors. Stocks are split into three segments: S&P 500, Russell 2000, and non-index stocks as a control group. Table 1 is split by index and table 8 covers non-index stocks only; tables 2–7 use all stocks, of which non-index stocks make up 75–79% of each firm's executed shares ([table 7](results/table_7_validity_report.csv)).
- **Tests.**
  - A one-sided Mann-Whitney U test of G1X against Citadel on row-level EFQ (4.3 million report rows: 2,504,001 for G1X, 1,808,464 for Citadel; mean row-level EFQ 0.406 and 0.313). Ranks are used because row-level EFQ is heavily skewed. The test rejects equality in favour of G1X (p < 0.001); the effect size is small (rank-biserial r = 0.14).
  - OLS of EFQ on executed volume across the five firms (non-index stocks). With five data points this is descriptive (Pearson r = 0.39, p = 0.51).
  - Pearson correlations of monthly EFQ with the monthly average VIX and with absolute S&P 500 returns (24 months).
  - Coefficient of variation of monthly EFQ as a measure of consistency (G1X 0.027, the lowest of the five).

## Pipeline

```mermaid
flowchart LR
    A["Rule 605 monthly reports<br/>605_data.parquet"] --> B["Filter<br/>2022-01 to 2023-12<br/>five wholesalers<br/>market and<br/>marketable-limit orders<br/>realised spread<br/>between -$5 and $5"]
    B --> C["Volume-weighted metrics<br/>price improvement<br/>half spread<br/>realised spread<br/>time to execution"]
    I["Index lists<br/>data/"] --> D
    C --> D["Segments<br/>S&P 500<br/>Russell 2000<br/>non-index"]
    D --> T["Tables 1-8<br/>results/"]
    C --> M["Mann-Whitney U test<br/>G1X vs Citadel<br/>row-level EFQ"]
    T --> R["OLS of EFQ on volume<br/>table 8"]
    T --> F["Figures<br/>scripts/make_figures.py"]
    T --> Q["Consistency checks<br/>scripts/check_results.py"]
```

Everything except the figures and the consistency checks runs in `src/thesis_data_analysis.py`. The same script also computes the VIX and market-return correlations, which download index data with yfinance.

## Reproduce

Steps 1 and 2 need only the files in this repository; they were run with Python 3.12 and the package versions noted in [requirements.txt](requirements.txt).

```bash
pip install -r requirements.txt

# 1. Cross-check the committed tables and print the numbers quoted above (no raw data needed)
python scripts/check_results.py

# 2. Redraw the figures from results/ (add --out DIR to write somewhere other than figures/)
python scripts/make_figures.py

# 3. Rebuild tables 1-8 and rerun the tests from the raw Rule 605 data
mkdir run
cp data/sp500_holdings.csv data/russell2000_holdings.csv run/
cp /path/to/605_data.parquet run/
cd run && python ../src/thesis_data_analysis.py
```

Step 3 needs `605_data.parquet` (monthly market-centre reports, January 2022 to December 2023, about 1 GB), which is not included because of its size. Rule 605 reports are published monthly by each market centre. The pipeline reads its inputs from, and writes `table_1` to `table_8` into, the working directory, so the new tables can be compared with `results/`.

## Repository layout

| Path | Contents |
|---|---|
| `thesis.pdf` | The thesis |
| `src/thesis_data_analysis.py` | Main pipeline: loading and filtering the Rule 605 data, tables 1–8, statistical tests |
| `results/` | Result tables 1–8 as CSV (listed below) |
| `figures/` | Figures; `fig4_temporal_stability.png` is Figure 1 as printed in the thesis |
| `data/` | Index constituent lists and monthly VIX (see [Data](#data)) |
| `scripts/make_figures.py` | Draws the figures in `figures/` from `results/`, except `fig4_temporal_stability.png` and `table_4_4_mann_whitney.png` |
| `scripts/check_results.py` | Cross-checks the result tables and prints the headline numbers |
| `scripts/generate_final_tables.py` | The table step of the main pipeline as a standalone script |
| `scripts/statistical_analysis.py` | Mann-Whitney U test, G1X against Citadel |
| `scripts/check_regression.py` | EFQ against executed volume (table 8) |
| `scripts/analysis_vix_market.py`, `scripts/calc_correlations.py` | Correlations of monthly EFQ with the VIX and market returns |
| `scripts/calc_spread_widening.py` | Effective spreads in May and June 2022 |
| `scripts/calc_manual_correlation.py` | Cancellation rate against the coefficient of variation |
| `scripts/test_dyhrberg_model.py` | Exploratory replication of the Dyhrberg, Shkilko and Werner (2023) realised-spread regression; not reported in the thesis |
| `scripts/archive/` | Superseded plotting scripts, kept for the record; they write to `figures/drafts/` |

| Result table | Contents |
|---|---|
| `table_1_high_level.csv` | EFQ by wholesaler, year and index (S&P 500, Russell 2000) |
| `table_2_volatility.csv` | Monthly EFQ and executed shares by wholesaler |
| `table_3_order_size.csv` | EFQ by order-size bucket |
| `table_4_price_impact.csv` | Effective spread, realised spread and price impact ($ per share) |
| `table_5_consistency.csv` | Coefficient of variation of monthly EFQ |
| `table_6_fairness_speed.csv` | Cancellation rate (%) and average time to execution (seconds) |
| `table_7_validity_report.csv` | Share of executed shares with timing data, share in rows with price improvement, and share in non-index stocks |
| `table_8_non_index_results.csv` | EFQ, cancellation rate and executed shares in non-index stocks |

## Data

| File | Contents | Notes |
|---|---|---|
| `605_data.parquet` (not included) | Monthly Rule 605 execution-quality reports by market centre | About 1 GB |
| `data/sp500_holdings.csv` | S&P 500 constituents (503 tickers) | Not point-in-time: taken on or after 23 July 2025 (the latest "Date added"); 24 members joined after December 2023 |
| `data/russell2000_holdings.csv` | Russell 2000 constituents (1,909 tickers) | Undated |
| `data/vix_monthly.csv` | Monthly average VIX, 2022-01 to 2023-12 | Used by `scripts/calc_correlations.py` and `scripts/check_results.py` |

24 tickers appear in both constituent lists; in table 1 they count towards both index segments.

## Limitations

- **Monthly aggregates.** Rule 605 reports average over a month, so intraday stress episodes cannot be observed (thesis section 5.2).
- **Cancellations.** Rule 605 counts any covered order removed before execution as cancelled, including immediate-or-cancel time-outs, and does not record why an order was cancelled (thesis section 3.3.2). Reading high cancellation rates as selective rejection of flow is an interpretation.
- **Index membership.** The constituent lists are not point-in-time (see [Data](#data)), so the split into S&P 500, Russell 2000 and non-index stocks is approximate for 2022–2023.
- **Inference.** The Mann-Whitney test treats report rows as independent, although the same stock appears across months, order sizes and order types, so its p-value is likely to overstate precision. The effect size is small (r = 0.14). The scale regression has five data points.
- **Interpretation.** Cross-subsidisation and cream-skimming are readings consistent with the data, not identified from wholesaler cost or routing data (thesis section 5.2).

## Citation

If you refer to this work, please cite the thesis. GitHub's "Cite this repository" button uses [CITATION.cff](CITATION.cff).

```bibtex
@thesis{schiffner2026execution,
  author      = {Schiffner, Yannik Ole},
  title       = {Execution Quality in the {U.S.} Equity Market: A Comparative Analysis of the Top Five Wholesalers},
  type        = {Bachelor's thesis},
  institution = {Ludwig-Maximilians-Universit{\"a}t M{\"u}nchen, Munich School of Management},
  year        = {2026},
  month       = feb
}
```
