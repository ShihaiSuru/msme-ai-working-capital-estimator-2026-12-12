#!/usr/bin/env python3
"""
MSME AI Working Capital Estimator - Starter Demo
Date: 2026-12-12

Practical, dependency-free tool that estimates working capital needs
and forecasts cash-flow gaps for Indian MSMEs.

Uses realistic sample data and simple, transparent forecasting logic
(seasonal adjustments + aging-based collection assumptions).
"""

from datetime import datetime, timedelta
from collections import defaultdict
import statistics

# ---------------------------------------------------------------------------
# Sample data representing a typical small Indian trading/manufacturing MSME
# ---------------------------------------------------------------------------

# Current liquid cash (in INR)
CURRENT_CASH = 185_000

# Historical monthly sales (last 6 months) – used for baseline + seasonality
MONTHLY_SALES = {
    "2026-06": 920_000,
    "2026-07": 1_050_000,   # pre-monsoon stocking
    "2026-08": 780_000,    # monsoon slowdown
    "2026-09": 890_000,
    "2026-10": 1_420_000,  # festive (Dussehra/Diwali) peak
    "2026-11": 1_180_000,
}

# Open receivables (invoice amount, days outstanding, expected collection probability)
RECEIVABLES = [
    {"customer": "Retail Chain A", "amount": 245_000, "days_outstanding": 42, "collect_prob": 0.92},
    {"customer": "Distributor B",  "amount": 180_000, "days_outstanding": 67, "collect_prob": 0.75},
    {"customer": "Local Traders",  "amount": 95_000,  "days_outstanding": 28, "collect_prob": 0.98},
    {"customer": "Export Buyer",   "amount": 310_000, "days_outstanding": 55, "collect_prob": 0.85},
    {"customer": "Govt Tender",    "amount": 160_000, "days_outstanding": 91, "collect_prob": 0.60},
]

# Upcoming payables (amount, days until due)
PAYABLES = [
    {"supplier": "Raw Material Co", "amount": 220_000, "days_until_due": 18},
    {"supplier": "Packaging Vendor", "amount": 65_000,  "days_until_due": 12},
    {"supplier": "Logistics",        "amount": 48_000,  "days_until_due": 7},
    {"supplier": "GST / Tax",        "amount": 92_000,  "days_until_due": 25},
]

# Simple seasonal multipliers for next 3 months (relative to recent average)
# Reflects typical Indian MSME patterns (post-festive dip, winter recovery)
SEASONAL_FACTORS = {
    0: 0.85,   # next 30 days
    1: 0.92,   # 31-60 days
    2: 1.05,   # 61-90 days
}

COLLECTION_LAG_DAYS = 45   # average days to collect new sales


def average_monthly_sales():
    return statistics.mean(MONTHLY_SALES.values())


def project_collections(days_ahead: int) -> float:
    """Estimate cash expected from existing receivables within the window."""
    total = 0.0
    for inv in RECEIVABLES:
        # Rough collection window: remaining aging + average lag adjustment
        expected_days = max(7, inv["days_outstanding"] * 0.4 + 20)
        if expected_days <= days_ahead:
            total += inv["amount"] * inv["collect_prob"]
    return total


def project_new_sales_inflows(days_ahead: int) -> float:
    """Project cash from future sales that will be collected within the window."""
    avg = average_monthly_sales()
    inflows = 0.0
    # Simple monthly buckets
    for month_idx in range(3):
        period_start = month_idx * 30
        period_end = (month_idx + 1) * 30
        if period_start >= days_ahead:
            continue
        sales_in_period = avg * SEASONAL_FACTORS.get(month_idx, 1.0)
        # Collections arrive after lag
        collection_day = period_start + COLLECTION_LAG_DAYS
        if collection_day <= days_ahead:
            # Partial month if window ends mid-period
            overlap = min(period_end, days_ahead) - period_start
            fraction = overlap / 30
            inflows += sales_in_period * fraction * 0.95  # 95% collection rate assumption
    return inflows


def project_outflows(days_ahead: int) -> float:
    """Sum of payables due within the window."""
    return sum(p["amount"] for p in PAYABLES if p["days_until_due"] <= days_ahead)


def estimate_working_capital_gap():
    """Core estimation logic."""
    avg_sales = average_monthly_sales()
    # Rough operating cycle: receivables + inventory buffer - payables
    # Using simplified 45-day cycle common for MSMEs
    operating_cycle_days = 45
    required_wc = (avg_sales / 30) * operating_cycle_days * 0.65  # 65% of sales in WC

    # Current available: cash + near-term collections
    near_term_collections = project_collections(30)
    current_available = CURRENT_CASH + near_term_collections

    gap = max(0, required_wc - current_available)
    return {
        "average_monthly_sales": round(avg_sales),
        "estimated_required_wc": round(required_wc),
        "current_available": round(current_available),
        "working_capital_gap": round(gap),
    }


def forecast_cash_position():
    """30/60/90 day cash forecast."""
    forecasts = {}
    for days in (30, 60, 90):
        inflows = project_collections(days) + project_new_sales_inflows(days)
        outflows = project_outflows(days)
        ending_cash = CURRENT_CASH + inflows - outflows
        forecasts[days] = {
            "inflows": round(inflows),
            "outflows": round(outflows),
            "ending_cash": round(ending_cash),
            "shortfall_risk": ending_cash < 50_000,
        }
    return forecasts


def recommend_actions(gap_info, forecasts):
    """Practical recommendations for the MSME owner."""
    actions = []
    if gap_info["working_capital_gap"] > 100_000:
        actions.append(
            f"Working capital gap of ₹{gap_info['working_capital_gap']:,} detected. "
            "Consider invoice discounting on high-probability receivables or a short-term working-capital loan."
        )

    # Prioritize collection of slow payers
    slow = [r for r in RECEIVABLES if r["days_outstanding"] > 60]
    if slow:
        names = ", ".join(r["customer"] for r in slow)
        actions.append(f"Prioritize follow-up on aged receivables: {names}.")

    # Check near-term cash
    if forecasts[30]["ending_cash"] < 100_000:
        actions.append(
            "Cash position in next 30 days looks tight. Delay non-critical payables if possible "
            "and accelerate collections from Local Traders and Retail Chain A."
        )

    if not actions:
        actions.append("Cash position looks manageable. Continue monitoring seasonal sales trends.")

    return actions


def main():
    print("=" * 70)
    print("MSME AI Working Capital Estimator – Demo Run")
    print("=" * 70)
    print(f"Current cash: ₹{CURRENT_CASH:,}")
    print(f"Average monthly sales (last 6 months): ₹{round(average_monthly_sales()):,}\n")

    gap = estimate_working_capital_gap()
    print("Working Capital Estimate")
    print("-" * 40)
    for k, v in gap.items():
        print(f"  {k.replace('_', ' ').title()}: ₹{v:,}")
    print()

    forecasts = forecast_cash_position()
    print("Cash-Flow Forecast")
    print("-" * 40)
    for days, data in forecasts.items():
        risk = " ⚠ SHORTFALL RISK" if data["shortfall_risk"] else ""
        print(f"  {days}-day: In ₹{data['inflows']:,} | Out ₹{data['outflows']:,} | Ending ₹{data['ending_cash']:,}{risk}")
    print()

    actions = recommend_actions(gap, forecasts)
    print("Recommended Actions")
    print("-" * 40)
    for i, action in enumerate(actions, 1):
        print(f"  {i}. {action}")
    print()
    print("Note: This is a transparent starter model. Replace sample data with your own")
    print("books (CSV export from Tally/Zoho) for real use. Extend with ML later.")
    print("=" * 70)


if __name__ == "__main__":
    main()
