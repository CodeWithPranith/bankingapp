import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Smart Banking App", layout="centered")
st.title("🏦 Smart Banking Application (Simulation)")

# ---------------- SESSION STORAGE ---------------- #
if "users" not in st.session_state:
    st.session_state.users = {}
if "current_user" not in st.session_state:
    st.session_state.current_user = None

# ---------------- FUNCTIONS ---------------- #
def log_transaction(user, text):
    st.session_state.users[user]["history"].append(
        f"{datetime.now().strftime('%d-%m-%Y %H:%M:%S')} - {text}"
    )

# ---------------- AUTH ---------------- #
menu = st.sidebar.selectbox("Menu", ["Login", "Create Account", "Admin View"])

# ================= CREATE ACCOUNT ================= #
if menu == "Create Account":
    st.subheader("🆕 Create Bank Account")

    username = st.text_input("Username")
    pin = st.text_input("Set 4-digit PIN", type="password")

    if st.button("Create Account"):
        if username in st.session_state.users:
            st.error("User already exists")
        elif not username or not pin:
            st.error("All fields required")
        else:
            st.session_state.users[username] = {
                "pin": pin,
                "balance": 0,
                "history": []
            }
            st.success("Account created successfully")

# ================= LOGIN ================= #
elif menu == "Login":
    st.subheader("🔐 Login")

    username = st.text_input("Username")
    pin = st.text_input("PIN", type="password")

    if st.button("Login"):
        user = st.session_state.users.get(username)
        if user and user["pin"] == pin:
            st.session_state.current_user = username
            st.success(f"Welcome {username}")
        else:
            st.error("Invalid credentials")

# ================= USER DASHBOARD ================= #
if st.session_state.current_user:
    user = st.session_state.current_user
    data = st.session_state.users[user]

    st.divider()
    st.subheader(f"👤 Account Holder: {user}")
    st.metric("💰 Balance", f"₹{data['balance']}")

    action = st.selectbox("Choose Action", ["Deposit", "Withdraw", "Transfer", "History", "Logout"])

    # -------- Deposit -------- #
    if action == "Deposit":
        amt = st.number_input("Amount", min_value=1)
        if st.button("Deposit"):
            data["balance"] += amt
            log_transaction(user, f"Deposited ₹{amt}")
            st.success("Deposit successful")

    # -------- Withdraw -------- #
    elif action == "Withdraw":
        amt = st.number_input("Amount", min_value=1)
        if st.button("Withdraw"):
            if amt > data["balance"]:
                st.error("Insufficient balance")
            else:
                data["balance"] -= amt
                log_transaction(user, f"Withdrawn ₹{amt}")
                st.success("Withdrawal successful")

    # -------- Transfer -------- #
    elif action == "Transfer":
        to_user = st.selectbox("Transfer To", [u for u in st.session_state.users if u != user])
        amt = st.number_input("Amount", min_value=1)
        if st.button("Transfer"):
            if amt > data["balance"]:
                st.error("Insufficient balance")
            else:
                data["balance"] -= amt
                st.session_state.users[to_user]["balance"] += amt
                log_transaction(user, f"Transferred ₹{amt} to {to_user}")
                log_transaction(to_user, f"Received ₹{amt} from {user}")
                st.success("Transfer successful")

    # -------- History -------- #
    elif action == "History":
        st.subheader("📜 Transaction History")
        if data["history"]:
            for h in reversed(data["history"]):
                st.write(h)
        else:
            st.info("No transactions yet")

    # -------- Logout -------- #
    elif action == "Logout":
        st.session_state.current_user = None
        st.success("Logged out")

# ================= ADMIN VIEW ================= #
elif menu == "Admin View":
    st.subheader("🛠 Admin Dashboard (Simulation)")

    st.write(f"Total Users: {len(st.session_state.users)}")
    total_money = sum(u["balance"] for u in st.session_state.users.values())
    st.write(f"Total Bank Holdings: ₹{total_money}")

    for u, d in st.session_state.users.items():
        st.write(f"👤 {u} | Balance: ₹{d['balance']}")

st.caption("⚠ This is a demo banking app. No real money involved.")
