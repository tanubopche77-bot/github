import streamlit as st
from bank import Bank

st.set_page_config(page_title="🏦 Simple Bank System", layout="wide")
st.title("🏦 Simple Bank System")

menu = st.sidebar.selectbox("Menu", [
    "Create Account",
    "Deposit",
    "Withdraw",
    "Check Balance"
])

if menu == "Create Account":
    st.subheader("Create New Account")
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1)
    email = st.text_input("Email")
    pin = st.text_input("4-digit PIN", type="password")

    if st.button("Create"):
        result = Bank.create_account(name, age, email, pin)
        if isinstance(result, dict):
            st.success("✅ Account Created Successfully!")
            st.write("💳 Account Number:", result["account_no"])
        else:
            st.error(result)

elif menu == "Deposit":
    st.subheader("Deposit Money")
    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):
        result = Bank.deposit(acc, pin, amount)
        if "successfully" in result.lower():
            st.success(f"✅ {result}")
        else:
            st.error(result)

elif menu == "Withdraw":
    st.subheader("Withdraw Money")
    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):
        result = Bank.withdraw(acc, pin, amount)
        if "successful" in result.lower():
            st.success(f"✅ {result}")
        else:
            st.error(result)

elif menu == "Check Balance":
    st.subheader("Check Balance")
    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Check"):
        user = Bank.find_user(acc, pin)
        if user:
            st.success(f"💰 Your Balance: {user['balance']}")
        else:
            st.error("Invalid credentials")