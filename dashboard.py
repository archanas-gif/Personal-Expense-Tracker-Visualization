import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------
# PAGE SETTINGS
# ---------------------------------------------------

st.set_page_config(
    page_title="Personal Expense Tracker",
    layout="wide"
)

st.title("💰 Personal Expense Tracker Dashboard")
st.markdown("Analyze your expenses with visual insights.")

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

df = pd.read_csv("data/expenses.csv")

# Convert Date Column
df['Date'] = pd.to_datetime(df['Date'])

# Create Month Column
df['Month'] = df['Date'].dt.strftime('%Y-%m')

# ---------------------------------------------------
# SIDEBAR FILTERS
# ---------------------------------------------------

st.sidebar.header("📂 Filters")

category_filter = st.sidebar.multiselect(
    "Select Category",
    options=df['Category'].unique(),
    default=df['Category'].unique()
)

payment_filter = st.sidebar.multiselect(
    "Select Payment Method",
    options=df['Payment_Method'].unique(),
    default=df['Payment_Method'].unique()
)

filtered_df = df[
    (df['Category'].isin(category_filter)) &
    (df['Payment_Method'].isin(payment_filter))
]

# ---------------------------------------------------
# METRICS
# ---------------------------------------------------

total_spending = filtered_df['Amount'].sum()

average_spending = filtered_df['Amount'].mean()

highest_category = filtered_df.groupby(
    'Category'
)['Amount'].sum().idxmax()

highest_transaction = filtered_df.loc[
    filtered_df['Amount'].idxmax()
]

# Metric Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "💸 Total Spending",
    f"₹{total_spending}"
)

col2.metric(
    "📊 Average Spending",
    f"₹{average_spending:.2f}"
)

col3.metric(
    "🔥 Top Category",
    highest_category
)

col4.metric(
    "💳 Highest Expense",
    f"₹{highest_transaction['Amount']}"
)

st.divider()

# ---------------------------------------------------
# TOTAL RECORDS
# ---------------------------------------------------

st.subheader("📌 Expense Summary")

st.write(f"Total Expense Records: {len(filtered_df)}")

st.write(
    f"Highest expense transaction was "
    f"₹{highest_transaction['Amount']} "
    f"for {highest_transaction['Category']}."
)

st.divider()

# ---------------------------------------------------
# ANALYSIS
# ---------------------------------------------------

category_expense = filtered_df.groupby(
    'Category'
)['Amount'].sum()

monthly_expense = filtered_df.groupby(
    'Month'
)['Amount'].sum()

payment_analysis = filtered_df.groupby(
    'Payment_Method'
)['Amount'].sum()

daily_spending = filtered_df.groupby(
    'Date'
)['Amount'].sum()

# ---------------------------------------------------
# ROW 1 CHARTS
# ---------------------------------------------------

col5, col6 = st.columns(2)

with col5:

    st.subheader("📊 Category-wise Spending")

    fig1, ax1 = plt.subplots(figsize=(4,3))

    category_expense.plot(
        kind='bar',
        ax=ax1
    )

    plt.xticks(rotation=45)

    st.pyplot(fig1)

with col6:

    st.subheader("📈 Monthly Spending Trend")

    fig2, ax2 = plt.subplots(figsize=(4,3))

    monthly_expense.plot(
        marker='o',
        ax=ax2
    )

    st.pyplot(fig2)

# ---------------------------------------------------
# ROW 2 CHARTS
# ---------------------------------------------------

col7, col8 = st.columns(2)

with col7:

    st.subheader("💳 Payment Method Usage")

    fig3, ax3 = plt.subplots(figsize=(4,3))

    payment_analysis.plot(
        kind='pie',
        autopct='%1.1f%%',
        ax=ax3
    )

    plt.ylabel("")

    st.pyplot(fig3)

with col8:

    st.subheader("📅 Daily Spending Trend")

    fig4, ax4 = plt.subplots(figsize=(4,3))

    daily_spending.plot(ax=ax4)

    st.pyplot(fig4)

st.divider()

# ---------------------------------------------------
# FINANCIAL INSIGHTS
# ---------------------------------------------------

st.subheader("📌 Financial Insights")

st.write(f"✅ Total spending recorded: ₹{total_spending}")

st.write(
    f"✅ Highest spending category: "
    f"{highest_category}"
)

st.write(
    f"✅ Average spending per transaction: "
    f"₹{average_spending:.2f}"
)

# ---------------------------------------------------
# MONTHLY SUMMARY
# ---------------------------------------------------

st.subheader("📆 Monthly Summary")

monthly_summary = filtered_df.groupby('Month').agg({
    'Amount': ['sum', 'mean', 'max']
})

monthly_summary.columns = [
    'Total Spending',
    'Average Spending',
    'Maximum Spending'
]

st.dataframe(monthly_summary)

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.success("Dashboard Generated Successfully!")