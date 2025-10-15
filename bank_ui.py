import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"  # FastAPI backend


# ---------------- API CONNECTION CHECK ----------------
def check_api_connection():
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            st.success("✅ API Connected!")
            return True
        else:
            st.error("⚠ API is running but returned an error.")
            return False
    except requests.exceptions.RequestException:
        st.error("❌ Cannot connect to API. Make sure FastAPI is running.")
        return False


# ---------------- PAGE NAVIGATION ----------------
def go_to(target):
    st.session_state.page = target


# ---------------- HOME PAGE ----------------
def home():
    st.title("🏦 Welcome to My Bank")
    st.write("This is a simple banking app built with **Streamlit + FastAPI**")
    st.markdown("""
        ### Features:
        - Create Account / User
        - Login and Manage Account
        - Deposit / Withdraw
        - Transfer Money
        - Check Balance & History
    """)

    st.button("Create Account", on_click=go_to, args=("Create account",), key="btn_create_account")
    st.button("Create User", on_click=go_to, args=("Create user",), key="btn_create_user")
    st.button("Login User", on_click=go_to, args=("Login user",), key="btn_login_user")
    st.button("Delete User", on_click=go_to, args=("Delete user",), key="btn_delete_user")
    st.button("Deposit Amount", on_click=go_to, args=("Deposit",), key="btn_deposit")
    st.button("Withdraw Amount", on_click=go_to, args=("Withdraw",), key="btn_withdraw")
    st.button("Check Balance", on_click=go_to, args=("Check balance",), key="btn_balance")
    st.button("Show History", on_click=go_to, args=("Show history",), key="btn_history")
    st.button("Transfer Amount", on_click=go_to, args=("Transfer",), key="btn_transfer")


# ---------------- ACCOUNT PAGES ----------------
def create_account():
    st.title("Create New Account !")

    holder_name = st.text_input("Enter Holder Name", key="acc_holder")
    adhar = st.number_input("Enter Adhar Number", step=1, key="acc_adhar")
    DOB = st.date_input("Enter Date of Birth", key="acc_dob")
    pan_no = st.text_input("Enter PAN Number", key="acc_pan")
    gender = st.selectbox("Select your gender", ["Male", "Female", "Others"], key="acc_gender")
    phone_number = st.number_input("Enter your Phone Number", step=1, key="acc_phone")
    email = st.text_input("Enter your Email Address", key="acc_email")
    account_type = st.selectbox("Select Your Account Type", ["current", "saving"], key="acc_type")  # fixed literal
    initial_balance = st.number_input("Enter Initial Balance", step=100, key="acc_balance")
    marital_status = st.selectbox("Select your marital status", ["single", "married"], key="acc_marital")

    if st.button("Submit", key="acc_submit"):
        data = {
            "holder_name": holder_name,
            "adhar": adhar,
            "birthdate": str(DOB),  # match Pydantic field
            "pan_no": pan_no,
            "gender": gender.lower(),
            "phone": phone_number,
            "email": email,
            "account_type": account_type.lower(),
            "balance": initial_balance,
            "marital_status": marital_status.lower(),
            "status": "active"
        }

        # DEBUG: print payload before sending
        st.write("Sending payload to API:", data)

        try:
            response = requests.post(f"{BASE_URL}/create_account", json=data)
            st.write("API Response:", response.json())
        except requests.exceptions.RequestException as e:
            st.error(f"Error connecting to API: {e}")

    if st.button("⬅ Back to Home", key="acc_back"):
        go_to("home")


def create_user():
    st.title("Create New User")

    adhar = st.number_input("Enter your Adhar Number", step=1, key="user_adhar")
    acc_no = st.number_input("Enter your Account Number", step=1, key="user_acc_no")
    user_name = st.text_input("Enter your User_name", key="user_name")
    password = st.text_input("Enter your password", type="password", key="user_pass")

    if st.button("Create", key="user_create"):
        data = {
            "adhar": adhar,
            "account_no": acc_no,
            "user_name": user_name,
            "password": password
        }
        response = requests.post(f"{BASE_URL}/authentication/create_user", params=data)
        st.write(response.text)

    if st.button("⬅ Back to Home", key="user_back"):
        go_to("home")


def login_user():
    st.title("Login User")

    user_name = st.text_input("Enter your User_name", key="login_name")
    password = st.text_input("Enter your password", type="password", key="login_pass")

    if st.button("Login User", key="login_btn"):
        data = {
            "user_name": user_name,
            "password": password
        }
        response = requests.post(f"{BASE_URL}/authentication/login_user", params=data)
        st.write(response.text)

    if st.button("⬅ Back to Home", key="login_back"):
        go_to("home")


def delete_user():
    st.title("Delete User")

    user_name = st.text_input("Enter your User_name", key="del_name")
    password = st.text_input("Enter your password", type="password", key="del_pass")

    if st.button("Delete User", key="del_btn"):
        data = {"user_name": user_name, "password": password}
        response = requests.delete(f"{BASE_URL}/authentication/delete_user", params=data)
        st.write(response.text)

    if st.button("⬅ Back to Home", key="del_back"):
        go_to("home")


# ---------------- TRANSACTION PAGES ----------------
def deposit():
    st.title("Deposit Amount")

    user_name = st.text_input("Enter your User_name", key="dep_name")
    password = st.text_input("Enter your password", type="password", key="dep_pass")
    amount = st.number_input("Enter your amount", step=100, key="dep_amt")

    if st.button("Deposit", key="dep_btn"):
        data = {"user_name": user_name, "password": password, "amount": amount}
        response = requests.post(f"{BASE_URL}/transaction/deposit", params=data)
        st.write(response.text)

    if st.button("⬅ Back to Home", key="dep_back"):
        go_to("home")


def withdraw():
    st.title("Withdraw Amount")

    user_name = st.text_input("Enter your User_name", key="with_name")
    password = st.text_input("Enter your password", type="password", key="with_pass")
    amount = st.number_input("Enter your amount", step=100, key="with_amt")

    if st.button("Withdraw", key="with_btn"):
        data = {"user_name": user_name, "password": password, "amount": amount}
        response = requests.post(f"{BASE_URL}/transaction/withdraw", params=data)
        st.write(response.text)

    if st.button("⬅ Back to Home", key="with_back"):
        go_to("home")


def check_balance():
    st.title("Check Balance")

    user_name = st.text_input("Enter your User_name", key="bal_name")
    password = st.text_input("Enter your password", type="password", key="bal_pass")

    if st.button("Check", key="bal_btn"):
        data = {"user_name": user_name, "password": password}
        response = requests.get(f"{BASE_URL}/transaction/check_balance", params={'user_name':user_name,'password':password})
        st.write(response.json())

    if st.button("⬅ Back to Home", key="bal_back"):
        go_to("home")


def history():
    st.title("Check Transaction History")

    user_name = st.text_input("Enter your User_name", key="hist_name")
    password = st.text_input("Enter your password", type="password", key="hist_pass")

    if st.button("Show", key="hist_btn"):
        data = {"user_name": user_name, "password": password}
        response = requests.get(f"{BASE_URL}/transaction/show_history", params=data)
        st.write(response.json())

    if st.button("⬅ Back to Home", key="hist_back"):
        go_to("home")


def transfer():
    st.title("Transfer Amount")

    user_name1 = st.text_input("Enter Sender User_name", key="tr_from")
    password1 = st.text_input("Enter Sender password", type="password", key="tr_from_pass")
    user_name2 = st.text_input("Enter Receiver User_name", key="tr_to")
    password2 = st.text_input("Enter Receiver password", type="password", key="tr_to_pass")
    amount = st.number_input("Enter your amount", step=100, key="tr_amt")

    if st.button("Transfer", key="tr_btn"):
        data = {
            "user_name1": user_name1,
            "password1": password1,
            "user_name2": user_name2,
            "password2": password2,
            "amount": amount
        }
        response = requests.post(f"{BASE_URL}/transaction/transfer", params=data)
        st.write(response.text)

    if st.button("⬅ Back to Home", key="tr_back"):
        go_to("home")


# ---------------- MAIN ----------------
if 'page' not in st.session_state:
    st.session_state.page = "home"

if check_api_connection():  # Only show UI if API is connected
    page = st.session_state.page

    if page == "home":
        home()
    elif page == "Create account":
        create_account()
    elif page == "Create user":
        create_user()
    elif page == "Login user":
        login_user()
    elif page == "Delete user":
        delete_user()
    elif page == "Deposit":
        deposit()
    elif page == "Withdraw":
        withdraw()
    elif page == "Check balance":
        check_balance()
    elif page == "Show history":
        history()
    elif page == "Transfer":
        transfer()
    else:
        home()
else:
    st.warning("⚠ Please start FastAPI backend ")
