import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Nassau Candy Profitability", layout="wide")

df = pd.read_csv("Nassau Candy Distributor.csv")
df.columns = df.columns.str.strip()
df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
for col in ['Sales', 'Units', 'Gross Profit', 'Cost']:
    df[col] = pd.to_numeric(df[col], errors='coerce')

df = df[(df['Sales'] > 0) & (df['Units'] > 0)].dropna(subset=['Sales', 'Cost', 'Gross Profit']).copy()
df['Division'] = df['Division'].astype(str).str.strip().str.title()
df['Product Name'] = df['Product Name'].astype(str).str.strip()
df['Year_Month'] = df['Order Date'].dt.to_period('M').astype(str)

st.sidebar.header("Filters")
min_date = df['Order Date'].min().date()
max_date = df['Order Date'].max().date()
date_range = st.sidebar.date_input("Date Range", [min_date, max_date])

all_divisions = sorted(df['Division'].unique())
selected_div = st.sidebar.multiselect("Division", all_divisions, default=all_divisions)

margin_limit = st.sidebar.slider("Target Gross Margin (%)", 0, 90, 50)
search_text = st.sidebar.text_input("Search Product")

if len(date_range) == 2:
    df = df[(df['Order Date'].dt.date >= date_range[0]) & (df['Order Date'].dt.date <= date_range[1])]
if selected_div:
    df = df[df['Division'].isin(selected_div)]
if search_text:
    df = df[df['Product Name'].str.contains(search_text, case=False, na=False)]

total_sales = df['Sales'].sum()
total_profit = df['Gross Profit'].sum()
total_units = df['Units'].sum()
overall_margin = (total_profit / total_sales) * 100
profit_per_unit = total_profit / total_units

monthly = df.groupby('Year_Month')[['Sales', 'Gross Profit']].sum()
monthly['Margin'] = (monthly['Gross Profit'] / monthly['Sales']) * 100
margin_volatility = monthly['Margin'].std()

st.title("Nassau Candy Distributor: Product Profitability & Margin Analysis")

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Sales", f"${total_sales:,.2f}")
c2.metric("Total Gross Profit", f"${total_profit:,.2f}")
c3.metric("Gross Margin %", f"{overall_margin:.2f}%")
c4.metric("Profit per Unit", f"${profit_per_unit:.2f}")
c5.metric("Margin Volatility %", f"{margin_volatility:.2f}%")

st.divider()

products = df.groupby(['Product Name', 'Division'], as_index=False)[['Sales', 'Cost', 'Gross Profit', 'Units']].sum()
products['Gross Margin %'] = (products['Gross Profit'] / products['Sales']) * 100
products['Profit per Unit'] = products['Gross Profit'] / products['Units']
products['Revenue Share %'] = (products['Sales'] / total_sales) * 100
products['Profit Share %'] = (products['Gross Profit'] / total_profit) * 100
products = products.sort_values(by='Gross Profit', ascending=False).reset_index(drop=True)
products['Cumulative Profit %'] = products['Profit Share %'].cumsum()
# 1. Division & Monthly Trend Charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("Sales & Profit by Division")
    div_summary = df.groupby("Division", as_index=False)[["Sales", "Gross Profit"]].sum()
    div_summary["Gross Margin %"] = (div_summary["Gross Profit"] / div_summary["Sales"]) * 100
    fig_div = px.bar(
        div_summary,
        x="Division",
        y=["Sales", "Gross Profit"],
        barmode="group",
        text_auto=".2s",
        title="Division Sales vs. Gross Profit ($)"
    )
    st.plotly_chart(fig_div, use_container_width=True)

with col2:
    st.subheader("Monthly Gross Margin Trend")
    monthly_df = monthly.reset_index()
    fig_trend = px.line(
        monthly_df,
        x="Year_Month",
        y="Margin",
        markers=True,
        title="Monthly Gross Margin (%)"
    )
    fig_trend.add_hline(y=margin_limit, line_dash="dash", line_color="red", annotation_text=f"Target ({margin_limit}%)")
    st.plotly_chart(fig_trend, use_container_width=True)

# 2. Top 10 Products & Margin Scatter Plot
col3, col4 = st.columns(2)

with col3:
    st.subheader("Top 10 Products by Gross Profit")
    top_10 = products.head(10).sort_values(by="Gross Profit", ascending=True)
    fig_top = px.bar(
        top_10,
        x="Gross Profit",
        y="Product Name",
        color="Division",
        orientation="h",
        title="Top 10 Most Profitable Products ($)"
    )
    st.plotly_chart(fig_top, use_container_width=True)

with col4:
    st.subheader("Sales vs. Gross Margin % by Product")
    fig_scatter = px.scatter(
        products,
        x="Sales",
        y="Gross Margin %",
        size="Units",
        color="Division",
        hover_name="Product Name",
        title="Product Profitability Matrix"
    )
    fig_scatter.add_hline(y=margin_limit, line_dash="dash", line_color="red")
    st.plotly_chart(fig_scatter, use_container_width=True)

# 3. Filtered Product Profitability Table
st.subheader(f"Products Meeting Target Gross Margin (≥ {margin_limit}%)")
target_products = products[products["Gross Margin %"] >= margin_limit]
st.dataframe(target_products, use_container_width=True)
