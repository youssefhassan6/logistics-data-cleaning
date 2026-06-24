import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -------- Load Data --------
df = pd.read_csv("data/cleaned/clean_logistics.csv")

st.title("🚚 Logistics Data Dashboard")


st.sidebar.title("Filters")

city_filter = st.sidebar.multiselect(
    "Select City",
    options=df["city"].unique(),
    default=df["city"].unique()
)

# -------- KPIs --------
st.subheader("📊 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Orders", len(df))
col2.metric("Total Revenue", f"{df['price'].sum():,.0f}")
col3.metric("Avg Delivery", round(df["delivery_time_days"].mean(), 2))

# -------- City Analysis --------
st.subheader("🏙️ Orders per City")

city_counts = df["city"].value_counts().sort_values()

fig, ax = plt.subplots()
city_counts.plot(kind="barh", ax=ax)

st.pyplot(fig)
# -------- Status --------
st.subheader("📦 Order Status")

status_counts = df["status"].value_counts()

fig2, ax2 = plt.subplots()
ax2.pie(status_counts, labels=status_counts.index, autopct="%1.1f%%")

st.pyplot(fig2)

# -------- Top Customers --------
st.subheader("⭐ Top Customers")

top_customers = df["customer_name"].value_counts().head(10)

fig3, ax3 = plt.subplots()
top_customers.plot(kind="bar", ax=ax3)

st.pyplot(fig3)