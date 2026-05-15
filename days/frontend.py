import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Login App", page_icon="🔐")

# ---------------- SESSION STATE ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- LOGIN PAGE --------------
if not st.session_state.logged_in:

    st.title("ಹಲೋ ಹಾಲು Login Page")

    phone = st.text_input("Enter Phone Number")
    password = st.text_input("Enter Password", type="password")

    if st.button("Submit"):

        # Dummy validation
        if phone and password:
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Please enter phone number and password")

# ---------------- HOME PAGE ----------------
else:

    st.title("🎉 You Are At Right Place")

    st.success("Login Successful")

   

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()