import streamlit as st

st.set_page_config(
    page_title="IPL Data Analysis",
    page_icon="🏏",
    layout="wide"
)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("🏏 IPL Data Analysis Dashboard")
    st.subheader("Login to Continue")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "1234":
            st.session_state.logged_in = True
            st.success("Login successful!")
            st.rerun()
        else:
            st.error("Invalid username or password.")

else:
    st.title("🏏 IPL Data Analysis and Visualization")
    st.write("Welcome to the IPL Data Analysis Dashboard!")

    st.success("You are successfully logged in.")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()