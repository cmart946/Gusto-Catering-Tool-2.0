# 🍗 Gusto Chicken Catering Tool
A Python + Streamlit internal tool built to automate catering inventory calculations for restaurant kitchen operations.

---

## Overview

Managing catering orders manually meant guessing how much raw chicken to prep and order — leading to either overproduction or running short. This tool eliminates that guesswork entirely.

You enter your catering orders for the week, pick the type of catering order, and the tool calculates exactly how much raw chicken you need and how many cases to order — broken down by order type, with a clear summary report.

---
---

## Features

- **Pan orders** — enter cooked pounds needed and get raw lbs + cases automatically
- **Bowl orders** — enter headcount and get cooked lbs, raw lbs, and cases automatically
- **Per-order breakdown** — see a line-by-line report for every order
- **Inventory check** — enter cases currently in the walk-in and see exactly how many more to order
- **Delivery schedule awareness** — flags whether inventory arrives today based on day of week
- **Input validation** — catches zero-value entries before calculating
- **+1 case buffer** — built into the final order recommendation to avoid running short

---

## How It Works

All math lives in `logic.py`, completely separate from the UI. This keeps the logic clean, testable, and reusable.

| Constant | Value | Description |
|----------|-------|-------------|
| `YIELD_PERCENT` | 0.75 | 25% weight lost during cooking |
| `POUNDS_PER_CASE` | 40 | Raw pounds per case of chicken |
| `OUNCES_PER_BOWL` | 6 | Cooked oz per catering bowl (includes buffer over 5.5oz standard) |

### Conversion Flow
```
Bowl count → cooked lbs → raw lbs → cases
Pan order (cooked lbs) → raw lbs → cases
```

---

## Project Structure
```
gusto-catering-tool/
├── main.py       # Streamlit UI — all user inputs and report display
├── logic.py      # All calculation functions — no UI code here
└── README.md
```

---

## Getting Started

### Requirements

- Python 3.8+
- Streamlit

### Install
```bash
pip install streamlit
```

### Run
```bash
streamlit run main.py
```

---

## Version History

### Version 2.0 *(current)*
- Added **bowl order support** — converts headcount directly to chicken quantities
- Added **per-order breakdown** in the report
- Added **input validation** with clear error messages
- Separated all math into `logic.py` for cleaner architecture
- Added delivery schedule awareness
- Improved report layout with Streamlit metrics

### Version 1.0
- Pan orders only (cooked lbs input)
- Basic raw lbs and cases calculation
- Single summary output

---

## Why I Built This

I work as a grill cook and prep noticed that catering prep planning was done manually — eyeballing quantities or doing rough mental math. This created inconsistency: sometimes over-prepping and wasting product, sometimes under-prepping and scrambling.

I built this tool to bring accuracy to that process. It's used directly in our kitchen workflow to plan chicken prep and inventory orders for catering orders each week.

---

## Author

Built by the cook and prep guy at Gusto Avalon who saw a problem and built his first project fixing the problem

-Christopher Martinez-Yanez
