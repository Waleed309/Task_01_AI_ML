import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Customer Churn Dashboard", page_icon="📊", layout="wide")
plt.style.use("dark_background")

# 1. Load Cleaned Data
@st.cache_data
def load_data():
    return pd.read_csv("dataset/cleaned_dataset.csv")

df = load_data()

# Header
st.title("📊 E-Commerce Customer Churn Analytics")
st.caption("Devixo Solutions — AI/ML Internship | Interactive Customer Retention Dashboard")
st.divider()

# 2. Sidebar Filters
st.sidebar.header("🎛️ Dashboard Filters")
cat = st.sidebar.selectbox("Preferred Order Category", ["All"] + sorted(df["PreferredOrderCat"].unique()))
status = st.sidebar.selectbox("Marital Status", ["All"] + sorted(df["MaritalStatus"].unique()))

filtered_df = df.copy()
if cat != "All":
    filtered_df = filtered_df[filtered_df["PreferredOrderCat"] == cat]
if status != "All":
    filtered_df = filtered_df[filtered_df["MaritalStatus"] == status]

# 3. KPI Cards (With Borders)
k1, k2, k3, k4 = st.columns(4)
k1.container(border=True).metric("Total Customers", f"{filtered_df.shape[0]:,}", f"{filtered_df.shape[1]} Features")
k2.container(border=True).metric("Churn Rate", f"{filtered_df['Churn'].mean() * 100:.1f}%", "Target: <10%", delta_color="inverse")
k3.container(border=True).metric("Complaint Rate", f"{filtered_df['Complain'].mean() * 100:.1f}%", "Key Churn Driver", delta_color="inverse")
k4.container(border=True).metric("Avg Cashback", f"${filtered_df['CashbackAmount'].mean():.2f}", "Loyalty Metric")

st.divider()

# 4. Interactive Charts (Dark-Themed & Bordered)
c1, c2 = st.columns(2)

with c1:
    with st.container(border=True):
        st.subheader("Churn Rate (%) by Order Category")
        fig1, ax1 = plt.subplots(figsize=(6, 3.8))
        fig1.patch.set_alpha(0.0)
        ax1.set_facecolor("none")
        cat_churn = (filtered_df.groupby("PreferredOrderCat")["Churn"].mean() * 100).sort_values(ascending=False)
        sns.barplot(x=cat_churn.index, y=cat_churn.values, hue=cat_churn.index, palette="cool", legend=False, ax=ax1)
        ax1.set_xlabel("")
        ax1.set_ylabel("Churn Rate (%)")
        ax1.spines[["top", "right"]].set_visible(False)
        plt.xticks(rotation=15)
        plt.tight_layout()
        st.pyplot(fig1)

with c2:
    with st.container(border=True):
        st.subheader("Churn Rate (%) Trend by Tenure")
        fig2, ax2 = plt.subplots(figsize=(6, 3.8))
        fig2.patch.set_alpha(0.0)
        ax2.set_facecolor("none")
        tenure_churn = filtered_df.groupby("Tenure")["Churn"].mean() * 100
        ax2.plot(tenure_churn.index, tenure_churn.values, marker="o", markersize=4, linewidth=2, color="#FF4B4B")
        ax2.fill_between(tenure_churn.index, tenure_churn.values, color="#FF4B4B", alpha=0.15)
        ax2.set_xlabel("Tenure (Months)")
        ax2.set_ylabel("Churn Rate (%)")
        ax2.grid(True, linestyle="--", alpha=0.2)
        ax2.spines[["top", "right"]].set_visible(False)
        plt.tight_layout()
        st.pyplot(fig2)

# 5. Summary Statistics & Correlation Heatmap
c3, c4 = st.columns(2)

with c3:
    with st.container(border=True):
        st.subheader("Summary Statistics")
        st.dataframe(filtered_df.describe().round(2), height=330, use_container_width=True)

with c4:
    with st.container(border=True):
        st.subheader("Correlation Heatmap")
        fig3, ax3 = plt.subplots(figsize=(6, 4.2))
        fig3.patch.set_alpha(0.0)
        num_cols = filtered_df.select_dtypes(include="number").columns
        sns.heatmap(filtered_df[num_cols].corr(), annot=True, fmt=".2f", cmap="coolwarm", cbar=False, ax=ax3)
        plt.tight_layout()
        st.pyplot(fig3)

# 6. Key Insights
with st.container(border=True):
    st.subheader("💡 Key Analytical Insights")
    st.markdown("""
    - **New User Risk (`r = -0.34`):** Churn peaks above **40%** in the first 0–2 months and drops to **0%** after 21 months.
    - **Complaints Trigger Churn (`r = +0.26`):** The **28% of customers** who file complaints leave at a significantly higher rate.
    - **Cashback Retention (`r = +0.46`):** Long-term customers earn higher cashback and stay loyal.
    - **High-Risk Categories:** **Mobile Phone** and **Fashion** orders have higher churn compared to **Grocery**.
    """)