import streamlit as st

st.title("🔐 Login Page")

phone = st.text_input("Phone Number")
password = st.text_input("Password", type="password")

if st.button("Login"):
    st.success("Login Successful") 