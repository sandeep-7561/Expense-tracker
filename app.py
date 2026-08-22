import streamlit as st
from datetime import datetime



st.set_page_config(page_title='Expense tracker',layout='wide')
st.title("Expense Tracker")

# Initialize session state
if "transaction" not in st.session_state:
    st.session_state.transaction = []

if "balance" not in st.session_state:
    st.session_state.balance = 0.0

if "last_action" not in st.session_state:
    st.session_state.last_action = "None"



col1, col2, col3, col4 = st.columns(4)

with col1:
    t_type = st.selectbox("Type", ["Income", "Expense"])

with col2:
    category = st.selectbox("Category", ["Salary", "Food", "Shopping", "Other"])

with col3:
    amount = st.number_input("Amount", format="%.2f")

with col4:
    description = st.text_input("Description")

if st.button("Add Transaction"):
    if amount > 0 and description.strip() != "":
        transaction = {
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": t_type,
            "category": category,
            "amount": amount,
            "description": description
        }

        st.session_state.transaction.append(transaction)

        if t_type == "Income":
            st.session_state.balance += amount
        else:
            st.session_state.balance -= amount

        st.session_state.last_action = f"{t_type} Added"
        st.success("Transaction Added")
        st.rerun()
    else:
        st.error("Enter valid details")



st.subheader("Current Balance")

if st.session_state.balance >= 0:
    st.success(st.session_state.balance)
else:
    st.error(st.session_state.balance)




st.subheader("Filter Transactions")

filter_type = st.selectbox("Filter By Transaction", ["All", "Income", "Expense"])
filtered_transaction = []

for t in st.session_state.transaction:
    if filter_type == "All":
        filtered_transaction.append(t)
    elif t["type"] == filter_type:
        filtered_transaction.append(t)




st.subheader("Transaction History")

if filtered_transaction:
    for i, t in enumerate(filtered_transaction):
        st.write(
            f"{i+1}. {t['time']} | {t['type']} | {t['category']} | {t['amount']} | {t['description']}"
        )
else:
    st.info("No Transaction Yet")




col5, col6 = st.columns(2)

with col5:
    if st.button("Delete Last Transaction"):
        if st.session_state.transaction:
            last = st.session_state.transaction.pop()

            if last["type"] == "Income":
                st.session_state.balance -= last["amount"]
            else:
                st.session_state.balance += last["amount"]

            st.session_state.last_action = "Last Transaction Deleted"
            st.success("Transaction Deleted")
            st.rerun()

with col6:
    if st.button("Reset All"):
        st.session_state.transaction = []
        st.session_state.balance = 0.0
        st.session_state.last_action = "All data reset"
        st.success("All data Cleared")
        st.rerun()




st.subheader("Last Action")
st.write(st.session_state.last_action)


with st.expander("View full session State"):
    st.write(st.session_state)