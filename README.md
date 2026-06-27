
# AutoLens India · Vehicle Buyer Intelligence

> End-to-end data analytics project uncovering India's automobile market trends for FY2024 — from raw CSVs to an interactive Power BI dashboard.

## Problem Statement

India's automobile market generates massive sales data across brands, segments, and regions — but raw data alone tells no story. This project bridges that gap by building a structured analytics pipeline that transforms messy CSV files into clear, actionable business intelligence.

---

## What I Built

| Component | Description |
|-----------|-------------|
| 🔧 Data Pipeline | Multi-step Python pipeline — clean → merge → engineer |
| 📊 Power BI Dashboard | Dark-mode interactive dashboard with live segment filters |
| 🧠 Feature Engineering | Auto-mapped income segments to buyer age groups |
| 📈 KPI Tracking | Units sold, avg price, YoY growth, total models |
| 🔍 Segment Analysis | Budget → Premium breakdown with body type & brand insights |

---

## Key Findings

- **Maruti Swift** is India's #1 selling car — Budget Hatchback segment, ₹6.49L
- **19.5L units** sold across all brands in FY2024
- **SUVs dominate** with 38% body type market share
- **Young buyers (22–30 yrs)** make up 42% of all purchases
- Market grew **+8.3% YoY** compared to FY2023
- **Maruti Suzuki** leads brands with 8.9L units sold

---

## Tech Stack

```
Python 3.x        →  Data pipeline & feature engineering
Pandas            →  Cleaning, merging, transformation
Power BI Desktop  →  Dashboard, KPIs, segment filters
CSV               →  Data storage & pipeline I/O
```

---

## Project Structure

```
AutoLens-India/
│
├── data/
│   ├── cleaned_cars.csv        # Cleaned car specs dataset
│   ├── cleaned_sales.csv       # Cleaned sales dataset
│   └── autolens_final.csv      # Final merged dataset
│
├── src/
│   ├── generate_data.py        # Raw data generation
│   ├── clean.py                # Data cleaning & preprocessing
│   ├── merge.py                # Dataset merging & feature engineering
│   └── explore.py              # Exploratory data analysis
│
├── dashboard/
│   └── dashboard.pbix          # Power BI dashboard file
│
├── dashboard_screenshot.png    # Dashboard preview
└── README.md
```

---

## Getting Started

**1. Clone the repo**
```bash
git clone https://github.com/Vedikaa17/autolens-india.git
cd autolens-india
```

**2. Install dependencies**
```bash
pip install pandas
```

**3. Run the pipeline**
```bash
python src/generate_data.py    # Step 1 — Generate raw data
python src/clean.py            # Step 2 — Clean datasets
python src/merge.py            # Step 3 — Merge & engineer features
```

**4. Open dashboard**
```
Launch Power BI Desktop → Open dashboard/dashboard.pbix
```

---

## Skills Demonstrated

- Data wrangling across multiple raw datasets
- Feature engineering — income to age group mapping
- End-to-end pipeline design & execution
- Business dashboard development in Power BI
- Data storytelling through visual design
- KPI definition & metric tracking

---

## Author

**Vedika Ramesh Welukar**

*Built for portfolio & learning purposes · FY2024 automobile market data*

