import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💜",
    layout="wide"
)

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

# Store expenses
if "expenses" not in st.session_state:
    st.session_state.expenses = []

expenses = st.session_state.expenses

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

    total = sum(item["Amount"] for item in expenses)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Expenses", f"₹{total:.2f}")
    col2.metric("Number of Expenses", len(expenses))

    current_month = date.today().strftime("%Y-%m")
    monthly_total = sum(
        item["Amount"] for item in expenses
        if item["Date"].strftime("%Y-%m") == current_month
    )
    col3.metric("Monthly Spending", f"₹{monthly_total:.2f}")

# Add expense
elif choice == "Add New Expense":
    st.subheader("💳 Add New Expense")

    with st.form("expense_form"):
        amount = st.number_input("Enter Amount (₹)", min_value=0.0)
        category = st.selectbox(
            "Select Category",
            ["Food", "Travel", "Shopping", "Education", "Other"]
        )
        expense_date = st.date_input("Expense Date")
        description = st.text_input("Description")

        submitted = st.form_submit_button("Add Expense")

        if submitted:
            if amount > 0:
                expenses.append({
                    "Amount": amount,
                    "Category": category,
                    "Date": expense_date,
                    "Description": description
                })
                st.success("Expense added successfully! 💜")
            else:
                st.warning("Please enter an amount greater than zero.")

# Expense history
elif choice == "Expense History":
    st.subheader("📋 Expense History")

    if expenses:
        st.dataframe(pd.DataFrame(expenses), use_container_width=True)
    else:
        st.info("No expenses added yet.")

# Category analysis
elif choice == "Category Analysis":
    st.subheader("📊 Category-wise Analysis")

    if expenses:
        df = pd.DataFrame(expenses)
        summary = df.groupby("Category")["Amount"].sum()
        st.bar_chart(summary)
        st.dataframe(summary)
    else:
        st.info("Add expenses to see the analysis.")

# Monthly report
elif choice == "Monthly Report":
    st.subheader("📅 Monthly Expense Report")

    if expenses:
        df = pd.DataFrame(expenses)
        df["Month"] = pd.to_datetime(df["Date"]).dt.strftime("%B %Y")
        report = df.groupby("Month")["Amount"].sum()
        st.bar_chart(report)
        st.dataframe(report)
    else:
        st.info("No monthly data available yet.")

# Delete expense
elif choice == "Delete Expense":
    st.subheader("🗑️ Delete Expense")

    if expenses:
        for i, item in enumerate(expenses):
            st.write(
                f"{i + 1}. ₹{item['Amount']} - "
                f"{item['Category']} - {item['Description']}"
            )

        number = st.number_input(
            "Enter expense number to delete",
            min_value=1,
            max_value=len(expenses),
            step=1
        )

        if st.button("Delete Selected Expense"):
            expenses.pop(number - 1)
            st.success("Expense deleted successfully!")
            st.rerun()
    else:
        st.info("No expenses available to delete.")