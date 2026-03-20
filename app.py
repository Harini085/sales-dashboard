import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# ---- PAGE CONFIG ----
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="🛒",
    layout="wide"
)

# ---- LOAD DATA ----
df = pd.read_csv("Sample - Superstore.csv", encoding="latin-1")
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Year"] = df["Order Date"].dt.year

# ---- SIDEBAR FILTERS ----
st.sidebar.title("🔍 Filters")

regions = ["All"] + sorted(df["Region"].unique().tolist())
selected_region = st.sidebar.selectbox("Select Region", regions)

years = ["All"] + sorted(df["Year"].unique().tolist())
selected_year = st.sidebar.selectbox("Select Year", years)

# Apply filters
filtered_df = df.copy()
if selected_region != "All":
    filtered_df = filtered_df[filtered_df["Region"] == selected_region]
if selected_year != "All":
    filtered_df = filtered_df[filtered_df["Year"] == selected_year]

# ---- HEADER ----
st.title("🛒 Customer Sales Analysis Dashboard")
st.markdown(f"Showing data for **{selected_region} Region** | **Year: {selected_year}**")
st.markdown("---")

# ---- KPI CARDS ----
col1, col2, col3, col4 = st.columns(4)
col1.metric("💰 Total Sales", f"${filtered_df['Sales'].sum():,.0f}")
col2.metric("📦 Total Orders", f"{filtered_df['Order ID'].nunique():,}")
col3.metric("🏆 Total Profit", f"${filtered_df['Profit'].sum():,.0f}")
col4.metric("👥 Customers", f"{filtered_df['Customer ID'].nunique():,}")

st.markdown("---")

# ---- ROW 1: Two charts side by side ----
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("📦 Sales by Category")
    cat_sales = filtered_df.groupby("Category")["Sales"].sum().reset_index()
    fig1, ax1 = plt.subplots()
    sns.barplot(data=cat_sales, x="Category", y="Sales", ax=ax1, palette="Blues_d")
    ax1.set_title("Total Sales by Category")
    st.pyplot(fig1)

with col_b:
    st.subheader("💰 Profit by Sub-Category")
    sub_profit = filtered_df.groupby("Sub-Category")["Profit"].sum().reset_index().sort_values("Profit")
    fig2, ax2 = plt.subplots(figsize=(8, 6))
    colors = ["red" if x < 0 else "green" for x in sub_profit["Profit"]]
    ax2.barh(sub_profit["Sub-Category"], sub_profit["Profit"], color=colors)
    ax2.set_title("Profit by Sub-Category (Red = Loss)")
    st.pyplot(fig2)

# ---- ROW 2: Full width charts ----
st.subheader("📈 Monthly Sales Trend")
filtered_df["Month"] = filtered_df["Order Date"].dt.to_period("M").astype(str)
monthly_sales = filtered_df.groupby("Month")["Sales"].sum().reset_index()
fig3, ax3 = plt.subplots(figsize=(14, 4))
ax3.plot(monthly_sales["Month"], monthly_sales["Sales"], marker="o", color="steelblue", linewidth=2)
ax3.set_title("Monthly Sales Over Time")
ax3.fill_between(monthly_sales["Month"], monthly_sales["Sales"], alpha=0.1, color="steelblue")
plt.xticks(rotation=90)
st.pyplot(fig3)

st.subheader("🗺️ Top 10 States by Sales")
state_sales = filtered_df.groupby("State")["Sales"].sum().nlargest(10).reset_index()
fig4, ax4 = plt.subplots(figsize=(12, 5))
sns.barplot(data=state_sales, x="Sales", y="State", ax=ax4, palette="Greens_d")
ax4.set_title("Top 10 States by Revenue")
st.pyplot(fig4)

# ---- FOOTER ----
st.markdown("---")
st.caption("Built with ❤️ using Python & Streamlit | Data: Sample Superstore")