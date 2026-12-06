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
