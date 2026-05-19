import streamlit as st
import requests

API_URL = "http://localhost:8000"

# ---- Session State Initialization ----
if "token" not in st.session_state:
    st.session_state.token = None
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_email" not in st.session_state:
    st.session_state.user_email = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ---- Page Functions ----

def register_page():
    st.title("📝 Register")
    st.subheader("Create a new account")

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    re_enter_password = st.text_input("Re-enter Password", type="password")

    if st.button("Register"):
        if not name or not email or not password or not re_enter_password:
            st.error("Please fill all fields!")
        else:
            response = requests.post(
                f"{API_URL}/auth/register",
                json={
                    "name": name,
                    "email": email,
                    "password": password,
                    "re_enter_password": re_enter_password
                }
            )
            if response.status_code == 201:
                st.success("Registration successful! Please login.")
            else:
                st.error(response.json().get("detail", "Registration failed"))


def login_page():
    st.title("🔐 Login")
    st.subheader("Login to your account")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if not email or not password:
            st.error("Please fill all fields!")
        else:
            response = requests.post(
                f"{API_URL}/auth/login",
                json={
                    "email": email,
                    "password": password
                }
            )
            if response.status_code == 200:
                data = response.json()
                st.session_state.token = data["access_token"]
                st.session_state.logged_in = True
                st.session_state.user_email = email
                st.session_state.chat_history = []    # ← clear chat on login
                st.success("Login successful!")
                st.rerun()
            else:
                st.error(response.json().get("detail", "Login failed"))


def chat_page():
    st.title("🤖 Chat with Llama 3.1")
    st.subheader(f"Logged in as: {st.session_state.user_email}")

    if st.button("Logout"):
        st.session_state.token = None
        st.session_state.logged_in = False
        st.session_state.user_email = None
        st.session_state.chat_history = []    # ← clear chat on logout
        st.rerun()

    st.divider()

    for chat in st.session_state.chat_history:
        with st.chat_message("user"):
            st.write(chat["query"])
        with st.chat_message("assistant"):
            st.write(chat["response"])

    query = st.chat_input("Ask anything...")

    if query:
        with st.spinner("Thinking..."):
            response = requests.post(
                f"{API_URL}/query/",
                json={"query": query},
                headers={"Authorization": f"Bearer {st.session_state.token}"}
            )
            if response.status_code == 200:
                answer = response.json().get("response")
                st.session_state.chat_history.append({
                    "query": query,
                    "response": answer
                })
                st.rerun()
            else:
                st.error("Something went wrong. Please try again.")


# ---- Main App Logic ----

def main():
    st.set_page_config(
        page_title="FastAPI Ollama Chat",
        page_icon="🤖",
        layout="centered"
    )

    if not st.session_state.logged_in:
        page = st.sidebar.selectbox(
            "Navigation",
            ["Login", "Register"]
        )
        if page == "Register":
            register_page()
        else:
            login_page()
    else:
        chat_page()


if __name__ == "__main__":
    main()