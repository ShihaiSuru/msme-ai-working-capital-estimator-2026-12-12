# MSME AI Working Capital Estimator (2026-12-12)

Practical AI-assisted tool for Indian Micro, Small and Medium Enterprises (MSMEs) to estimate working capital needs and forecast cash-flow gaps.

## The Problem

Indian MSMEs face chronic working-capital stress:
- Delayed payments from customers (often 60–90+ days)
- Seasonal demand swings (Diwali, weddings, monsoons, harvests)
- Limited access to formal credit and high cost of informal borrowing
- Manual tracking of receivables, payables, GST input credits, and UPI collections

Most founders lack simple, data-driven views of when cash will run short and how much buffer or financing is required.

## The Solution

This repository provides a lightweight, transparent Python starter that:
1. Ingests historical sales, receivables aging, and payables data
2. Applies seasonal adjustments common to Indian markets
3. Projects 30/60/90-day cash position
4. Estimates required working capital and flags shortfall risk
5. Suggests practical actions (invoice follow-up priority, discounting candidates, input-credit timing)

The logic is intentionally simple and explainable so MSME owners and their accountants can trust and extend it. It is designed as a demo / foundation that can later be enhanced with real ML models, bank statement parsing, GST portal data, or UPI settlement feeds.

## Quick Start

```bash
# Clone and run the demo
git clone https://github.com/ShihaiSuru/msme-ai-working-capital-estimator-2026-12-12.git
cd msme-ai-working-capital-estimator-2026-12-12
python3 cashflow_estimator.py
```

No external dependencies required for the starter script (uses only the Python standard library).

## What the Demo Shows

The included `cashflow_estimator.py` generates a realistic sample MSME dataset (small trading / light manufacturing firm) and produces:
- Current cash position
- Projected inflows and outflows over the next 90 days
- Estimated working capital gap
- Risk level and recommended next actions

## Roadmap Ideas

- CSV / Excel upload for real books
- GST 2B / 3B reconciliation helpers
- UPI + bank statement matching
- Simple invoice aging prioritization
- Integration with popular Indian accounting tools (Tally, Zoho Books, etc.)
- Lightweight ML layer for better seasonal forecasting

## License

MIT — free for commercial and non-commercial use. Built to help Indian MSMEs.

---

Created as a profile project demonstrating practical fintech tooling for Indian MSMEs focused on AI-assisted cash-flow systems.
