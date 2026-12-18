import streamlit as st
import pandas as pd
import sqlite3
from datetime import date

st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💜",
    layout="wide"
)

# Database connection
conn = sqlite3.connect("expenses.db", check_same_thread=False)

conn.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    expense_date TEXT,
    description TEXT
)
""")
conn.commit()

# Lavender theme
st.markdown("""
<style>
.stApp {
    background-color: #F5F0E8;
}
h1, h2, h3 {
    color: #9B829F;
}
.stButton button {
    background-color: #9B829F;
    color: white;
    border-radius: 10px;
}
[data-testid="stMetric"] {
    background-color: #E5D9EB;
    padding: 18px;
    border-radius: 15px;
}
</style>
""", unsafe_allow_html=True)

st.title("💜 Personal Expense Tracker")
st.write("Track • Manage • Plan Your Expenses")
st.divider()

# Load expenses from database
def load_expenses():
    return pd.read_sql_query(
        "SELECT * FROM expenses ORDER BY id DESC",
        conn
    )

expenses = load_expenses()

# Sidebar menu
st.sidebar.title("💜 Menu")

choice = st.sidebar.radio(
    "Choose an option",
    [
        "Dashboard",
        "Add New Expense",
        "Expense History",
        "Category Analysis",
        "Monthly Report",
        "Delete Expense"
    ]
)

# Dashboard
if choice == "Dashboard":
    st.subheader("Welcome to your Expense Tracker!")

    total = expenses["amount"].sum() if not expenses.empty else 0

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Expenses", f"₹{total:.2f}")
    col2.metric("Number of Expenses", len(expenses))

    current_month = date.today().strftime("%Y-%m")

    if not expenses.empty:
        monthly_total = expenses[
            expenses["expense_date"].str.startswith(current_month)
        ]["amount"].sum()
    else:
        monthly_total = 0

    col3.metric("Monthly Spending", f"₹{monthly_total:.2f}")

# Add Expense
elif choice == "Add New Expense":
    st.subheader("💳 Add New Expense")

    with st.form("expense_form"):
        amount = st.number_input(
            "Enter Amount (₹)",
            min_value=0.0
        )

        category = st.selectbox(
            "Select Category",
            ["Food", "Travel", "Shopping", "Education", "Other"]
        )

        expense_date = st.date_input("Expense Date")
        description = st.text_input("Description")

        submitted = st.form_submit_button("Add Expense")

        if submitted:
            if amount > 0:
                conn.execute(
                    """
                    INSERT INTO expenses
                    (amount, category, expense_date, description)
                    VALUES (?, ?, ?, ?)
                    """,
                    (amount, category, str(expense_date), description)
                )
                conn.commit()

                st.success("Expense added successfully! 💜")
                st.rerun()
            else:
                st.warning("Please enter an amount greater than zero.")

# Expense History
elif choice == "Expense History":
    st.subheader("📋 Expense History")

    if not expenses.empty:
        st.dataframe(
            expenses.drop(columns=["id"]),
            use_container_width=True
        )
    else:
        st.info("No expenses added yet.")

# Category Analysis
elif choice == "Category Analysis":
    st.subheader("📊 Category-wise Analysis")

    if not expenses.empty:
        summary = expenses.groupby("category")["amount"].sum()
        st.bar_chart(summary)
        st.dataframe(summary)
    else:
        st.info("Add expenses to see the analysis.")

# Monthly Report
elif choice == "Monthly Report":
    st.subheader("📅 Monthly Expense Report")

    if not expenses.empty:
        df = expenses.copy()
        df["Month"] = pd.to_datetime(
            df["expense_date"]
        ).dt.strftime("%B %Y")

        report = df.groupby("Month")["amount"].sum()

        st.bar_chart(report)
        st.dataframe(report)
    else:
        st.info("No monthly data available yet.")

# Delete Expense
elif choice == "Delete Expense":
    st.subheader("🗑️ Delete Expense")

    if not expenses.empty:
        expense_options = {
            f"{row['id']}. ₹{row['amount']} - {row['category']} - {row['description']}": row["id"]
            for _, row in expenses.iterrows()
        }

        selected = st.selectbox(
            "Select expense to delete",
            list(expense_options.keys())
        )

        if st.button("Delete Selected Expense"):
            expense_id = expense_options[selected]

            conn.execute(
                "DELETE FROM expenses WHERE id = ?",
                (expense_id,)
            )
            conn.commit()

            st.success("Expense deleted successfully!")
            st.rerun()
    else:
        st.info("No expenses available to delete.")

conn.close()
