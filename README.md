
# Nassau Candy Distributor: Profitability & Margin Analysis

An end-to-end exploratory data analysis (EDA) and interactive *Streamlit* dashboard evaluating product profitability, Pareto (80/20) profit concentration, division performance, and geographic sales trends for *Nassau Candy Distributor*.

---

## Project Overview

This project analyzes *5,574 cleaned sales records* across 15 candy products and 3 divisions (*Chocolate, **Sugar, and **Other*) to identify key profit drivers, low-margin bottlenecks, and top-performing regional markets.

### Key Business Insights
- *Overall Financial Performance:* Generated *\$80,611.07* in total sales and *\$53,148.04* in gross profit across *21,958 units sold, maintaining a strong **65.93%* overall gross margin with low monthly volatility (*1.28%*).
- *Division Dominance:* The *Chocolate* division drives *95.18%* of total gross profit at a *67.45%* profit margin, significantly outperforming *Other* (4.57% profit share) and *Sugar* (0.25% profit share).
- *Pareto Concentration (80/20 Rule):* Profitability is heavily concentrated—just *4 core Wonka Bar products* generate over *80%* of total company profit, while low-margin products like Kazookles (7.69% margin) reduce overall unit efficiency.
- *Top Geographic Markets:* *California* (19.72%), *New York* (10.83%), and *Texas* (9.75%) lead national gross profit contributions.

---

## Repository Structure

text
Nassau-Candy-Profitability-Analysis/
├── Nassau_Candy_Profitability_Analysis.ipynb   # Data cleaning, EDA, Pareto & regional analysis
├── app.py                                      # Interactive Streamlit dashboard application
├── Nassau Candy Distributor.csv                # Source dataset
├── requirements.txt                            # Python dependencies for deployment
└── README.md                                   # Project documentation


---

## Dashboard Features (app.py)
- *Dynamic Filters:* Filter metrics in real time by *Date Range, **Division* (Chocolate, Other, Sugar), *Target Gross Margin (%), and **Product Name*.
- *Executive KPI Cards:* Track Total Sales, Total Gross Profit, Gross Margin %, Profit per Unit, and Margin Volatility.
- *Interactive Visualizations:* Explore product-level margin comparisons, Pareto profit curves, and state-by-state profitability built with *Plotly*.

---

## How to Run Locally

1. *Clone the repository:*
   bash
   git clone https://github.com
   cd Nassau-Candy-Profitability-Analysis
   

2. *Install dependencies:*
   bash
   pip install -r requirements.txt
   

3. *Launch the Streamlit dashboard:*
   bash
   streamlit run app.py
   

---

## Tech Stack
- *Language:* Python
- *Data Analysis:* Pandas, NumPy
- *Visualization & Dashboard:* Streamlit, Plotly
