# Business Insight 360

Business intelligence dashboard project using **MySQL, Power BI and Python**.

## Project Goal
Analyze sales, finance, marketing and supply-chain performance from a large relational dataset and turn operational data into executive KPIs.

## Dashboard Areas
- Executive Overview
- Finance
- Sales
- Marketing
- Supply Chain

## Core KPIs
- Net Sales
- Gross Margin
- Net Profit
- Forecast Accuracy
- Order Volume
- Inventory
- Customer/Region performance

## Data Architecture
The project is designed around interconnected fact and dimension tables. The included SQL creates a compact demonstration schema; `src/generate_data.py` can generate larger data for performance testing.

## Run
```bash
pip install -r requirements.txt
python src/generate_data.py
```

Then load the generated CSV files into MySQL and connect Power BI to the MySQL database.

## Important
The resume claim of **1.8M+ rows**, **5% performance optimization**, **10% projected revenue growth**, and **20% cost savings** should only be used if you actually measured those results in your final implementation. This repository gives you the reproducible foundation to measure them.
