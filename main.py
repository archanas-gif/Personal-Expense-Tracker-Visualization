import pandas as pd
import matplotlib.pyplot as plt
import os

# ---------------------------------------------------
# CREATE OUTPUT FOLDERS
# ---------------------------------------------------

os.makedirs("outputs", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# ---------------------------------------------------
# LOAD DATASET
# ---------------------------------------------------

df = pd.read_csv("data/expenses.csv")

# ---------------------------------------------------
# DATA CLEANING
# ---------------------------------------------------

# Remove missing values
df.dropna(inplace=True)

# Convert date column
df['Date'] = pd.to_datetime(df['Date'])

# Create month column
df['Month'] = df['Date'].dt.strftime('%Y-%m')

# ---------------------------------------------------
# EXPENSE ANALYSIS
# ---------------------------------------------------

# Category-wise analysis
category_expense = df.groupby(
    'Category'
)['Amount'].sum()

# Monthly analysis
monthly_expense = df.groupby(
    'Month'
)['Amount'].sum()

# Payment method analysis
payment_analysis = df.groupby(
    'Payment_Method'
)['Amount'].sum()

# Daily spending trend
daily_spending = df.groupby(
    'Date'
)['Amount'].sum()

# Highest spending category
highest_category = category_expense.idxmax()

# Highest expense transaction
highest_expense = df.loc[df['Amount'].idxmax()]

# Average spending
average_spending = df['Amount'].mean()

# Total spending
total_spending = df['Amount'].sum()

# ---------------------------------------------------
# TERMINAL OUTPUT
# ---------------------------------------------------

print("\n========== EXPENSE TRACKER SUMMARY ==========\n")

print(f"Total Spending: ₹{total_spending}")

print(f"\nAverage Spending: ₹{average_spending:.2f}")

print(f"\nHighest Spending Category: {highest_category}")

print(
    f"\nHighest Transaction: ₹{highest_expense['Amount']} "
    f"for {highest_expense['Category']}"
)

print("\nCategory-wise Spending:\n")
print(category_expense)

print("\nMonthly Spending:\n")
print(monthly_expense)

print("\nPayment Method Usage:\n")
print(payment_analysis)

# ---------------------------------------------------
# VISUALIZATIONS
# ---------------------------------------------------

# Category-wise Bar Chart
plt.figure(figsize=(6,4))

category_expense.plot(kind='bar')

plt.title("Category-wise Spending")
plt.ylabel("Amount")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("outputs/category_bar_chart.png")

plt.close()

# Monthly Spending Trend
plt.figure(figsize=(6,4))

monthly_expense.plot(marker='o')

plt.title("Monthly Spending Trend")
plt.ylabel("Amount")

plt.tight_layout()

plt.savefig("outputs/monthly_trend_chart.png")

plt.close()

# Payment Method Pie Chart
plt.figure(figsize=(5,5))

payment_analysis.plot(
    kind='pie',
    autopct='%1.1f%%'
)

plt.ylabel("")

plt.title("Payment Method Usage")

plt.tight_layout()

plt.savefig("outputs/payment_method_chart.png")

plt.close()

# Daily Spending Trend
plt.figure(figsize=(7,4))

daily_spending.plot()

plt.title("Daily Spending Trend")
plt.ylabel("Amount")

plt.tight_layout()

plt.savefig("outputs/daily_spending_chart.png")

plt.close()

# ---------------------------------------------------
# REPORT GENERATION
# ---------------------------------------------------

summary_report = pd.DataFrame({
    'Metric': [
        'Total Spending',
        'Average Spending',
        'Highest Spending Category',
        'Highest Expense Amount'
    ],
    'Value': [
        total_spending,
        round(average_spending, 2),
        highest_category,
        highest_expense['Amount']
    ]
})

summary_report.to_csv(
    "reports/expense_summary_report.csv",
    index=False
)

# Save category analysis
category_expense.to_csv(
    "reports/category_expense_report.csv"
)

# Save monthly analysis
monthly_expense.to_csv(
    "reports/monthly_expense_report.csv"
)

print("\nReports Generated Successfully!")

print("\nCharts Saved in outputs/ folder")

print("\nProject Executed Successfully!")