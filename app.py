import streamlit as st
from datetime import date

# -------------------------------
# Initialize Session State
# -------------------------------
if "transactions" not in st.session_state:
    st.session_state.transactions = []

# -------------------------------
# Sidebar Navigation
# -------------------------------
st.sidebar.title("Expense Tracker")

menu = st.sidebar.radio(
    "Navigation",
    ["Home", "Add Transaction", "View Transactions", "Summary"]
)

# -------------------------------
# Home Page
# -------------------------------
if menu == "Home":

    st.title("Harshith Personal Expense Tracker")

    st.write("""
    This application helps users manage their income and expenses.

    Features:
    - Add Income
    - Add Expenses
    - View Transactions
    - Calculate Balance
    - Category-wise Expense Summary
    """)

# -------------------------------
# Add Transaction Page
# -------------------------------
elif menu == "Add Transaction":

    st.title("Add Transaction")

    transaction_type = st.selectbox(
        "Transaction Type",
        ["Income", "Expense"]
    )

    if transaction_type == "Income":
        category = st.text_input("Income Source")
    else:
        category = st.selectbox(
            "Expense Category",
            ["Food", "Travel", "Shopping", "Bills",
             "Education", "Medical", "Others"]
        )

    amount = st.number_input(
        "Amount",
        min_value=0.0,
        format="%.2f"
    )

    transaction_date = st.date_input(
        "Date",
        value=date.today()
    )

    description = st.text_area("Description")

    if st.button("Add Transaction"):

        transaction = {
            "type": transaction_type,
            "category": category,
            "amount": amount,
            "date": str(transaction_date),
            "description": description
        }

        st.session_state.transactions.append(transaction)

        st.success("Transaction Added Successfully!")

# -------------------------------
# View Transactions Page
# -------------------------------
elif menu == "View Transactions":

    st.title("Transaction History")

    transactions = st.session_state.transactions

    if len(transactions) == 0:
        st.warning("No transactions available.")
    else:

        # Table Header
        col1, col2, col3, col4, col5 = st.columns(5)

        col1.write("Type")
        col2.write("Category")
        col3.write("Amount")
        col4.write("Date")
        col5.write("Description")

        st.write("---")

        # Display Transactions
        for transaction in transactions:

            c1, c2, c3, c4, c5 = st.columns(5)

            c1.write(transaction["type"])
            c2.write(transaction["category"])
            c3.write(transaction["amount"])
            c4.write(transaction["date"])
            c5.write(transaction["description"])

# -------------------------------
# Summary Page
# -------------------------------
elif menu == "Summary":

    st.title("Financial Summary")

    transactions = st.session_state.transactions

    total_income = 0
    total_expense = 0

    category_summary = {}

    # Calculate totals
    for transaction in transactions:

        if transaction["type"] == "Income":
            total_income += transaction["amount"]

        else:
            total_expense += transaction["amount"]

            category = transaction["category"]

            if category not in category_summary:
                category_summary[category] = 0

            category_summary[category] += transaction["amount"]

    balance = total_income - total_expense

    # Display Summary
    st.subheader("Overall Summary")

    st.write(f"Total Income: ₹ {total_income}")
    st.write(f"Total Expenses: ₹ {total_expense}")
    st.write(f"Remaining Balance: ₹ {balance}")

    st.write("---")

    # Category-wise Summary
    st.subheader("Category-wise Expense Summary")

    if len(category_summary) == 0:
        st.info("No expense data available.")

    else:
        for category, amount in category_summary.items():
            st.write(f"{category}: ₹ {amount}")