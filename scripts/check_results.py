"""
Consistency checks and headline numbers from the committed result tables.

Needs only results/ and data/, not the raw Rule 605 file:

    python scripts/check_results.py

The checks confirm that the tables agree with each other (volumes in tables
2, 7 and 8; table 5 against table 2; table 4 arithmetic). The script then
prints the numbers quoted in the README. It exits with status 1 if a check
fails.
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'results'
DATA = ROOT / 'data'

G1X = 'G1X Securities Susquehanna'
SHORT = {
    'Citadel': 'Citadel',
    'G1X Securities Susquehanna': 'G1X',
    'Jane Street': 'Jane Street',
    'Two Sigma Securities': 'Two Sigma',
    'Virtu Financial': 'Virtu',
}

failures = []


def check(label, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {label}")
    if not ok:
        failures.append(label)


def load(name):
    return pd.read_csv(RESULTS / name)


t1 = load('table_1_high_level.csv').set_index('marketCenterName')
t2 = load('table_2_volatility.csv')
t3 = load('table_3_order_size.csv').set_index('marketCenterName')
t4 = load('table_4_price_impact.csv').set_index('marketCenterName')
t5 = load('table_5_consistency.csv').set_index('marketCenterName')
t6 = load('table_6_fairness_speed.csv').set_index('marketCenterName')
t7 = load('table_7_validity_report.csv').set_index('marketCenterName')
t8 = load('table_8_non_index_results.csv').set_index('marketCenterName')
vix = pd.read_csv(DATA / 'vix_monthly.csv').set_index('Month')['VIX_Avg']

monthly = t2.pivot(index='Month', columns='marketCenterName', values='Mean EFQ')
volume = t2.groupby('marketCenterName')['Total Shares'].sum()

# -----------------------------------------------------------------------------
print("Consistency checks")
check("table 2 has 24 months x 5 wholesalers",
      monthly.shape == (24, 5) and monthly.notna().all().all())

implied_total = t8['Total Executed Shares'] / (t7['Survivorship Retained (%)'] / 100)
check("executed shares in table 2 = table 8 non-index shares / table 7 non-index share",
      np.allclose(volume.sort_index(), implied_total.sort_index(), rtol=1e-9))

cv = monthly.std() / monthly.mean()
check("table 5 CV = std / mean of monthly EFQ in table 2",
      np.allclose(cv.sort_index(), t5['CV (EFQ)'].sort_index(), rtol=1e-9))

check("table 4 price impact = effective spread - realised spread",
      np.allclose(t4['Price Impact'], t4['Mean Eff Spread'] - t4['Mean Realized Spread']))

efq_values = pd.concat([t1.stack(), monthly.stack(), t3.stack(), t8['Mean EFQ']])
check("all EFQ values lie between 0 and 1", bool(efq_values.between(0, 1).all()))

check("VIX file covers the same 24 months as table 2",
      list(vix.index) == list(monthly.index))

# -----------------------------------------------------------------------------
print("\nSample (market and marketable-limit orders, 2022-01 to 2023-12)")
total = volume.sum()
print(f"  executed shares, five wholesalers: {total / 1e9:,.1f} bn")
for name, v in volume.sort_values(ascending=False).items():
    print(f"    {SHORT[name]:<12} {v / 1e9:7.1f} bn  {v / total:6.1%}")

print("\nEFQ by year and index (table 1)")
others = t1.drop(index=G1X)
for col in t1.columns:
    leader = t1[col].idxmax()
    lead_cv = t1.loc[G1X, col] - t1.loc[['Citadel', 'Virtu Financial'], col].max()
    lead_all = t1.loc[G1X, col] - others[col].max()
    print(f"  {col:<32} leader: {SHORT[leader]:<8} G1X {t1.loc[G1X, col]:.3f}; "
          f"lead over Citadel/Virtu {lead_cv * 100:4.1f} pp, over next best {lead_all * 100:4.1f} pp")

print("\nMonthly EFQ (table 2)")
top = (monthly.idxmax(axis=1) == G1X).sum()
above = (monthly[G1X] > monthly['Citadel']).sum()
gap = (monthly[G1X] - monthly['Citadel']) * 100
print(f"  G1X highest of the five in {top} of {len(monthly)} months")
print(f"  G1X above Citadel in {above} of {len(monthly)} months "
      f"(gap {gap.min():.1f} to {gap.max():.1f} pp)")
print("  coefficient of variation: " +
      ", ".join(f"{SHORT[k]} {v:.3f}" for k, v in cv.sort_values().items()))

print("\nEFQ by order size, G1X vs Citadel (table 3)")
ranks = t3.rank(ascending=False)
for bucket in t3.columns:
    g, c = t3.loc[G1X, bucket], t3.loc['Citadel', bucket]
    print(f"  {bucket:>9} shares: G1X {g:6.1%}  Citadel {c:6.1%}  "
          f"difference {(g - c) * 100:+5.1f} pp  (G1X rank {int(ranks.loc[G1X, bucket])} of 5)")

print("\nCancellation, price impact and realised spread (tables 4 and 6)")
for name in t6['Cancellation Rate (%)'].sort_values().index:
    print(f"  {SHORT[name]:<12} cancelled {t6.loc[name, 'Cancellation Rate (%)']:5.1f}%   "
          f"price impact ${t4.loc[name, 'Price Impact']:.4f}   "
          f"realised spread ${t4.loc[name, 'Mean Realized Spread']:.4f}")

print("\nCorrelation of monthly EFQ with monthly average VIX, recomputed from "
      "data/vix_monthly.csv\n  (the values in thesis Figure 5 come from scripts/analysis_vix_market.py)")
for name in monthly.columns:
    r = np.corrcoef(monthly[name], vix.loc[monthly.index])[0, 1]
    print(f"  {SHORT[name]:<12} {r:+.2f}")

# -----------------------------------------------------------------------------
if failures:
    print(f"\n{len(failures)} check(s) failed.")
    sys.exit(1)
print("\nAll checks passed.")
