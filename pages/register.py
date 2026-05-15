import streamlit as st

st.title("📝 Register Page")

phone = st.text_input("Phone Number")
password = st.text_input("Create Password", type="password")

if st.button("Register"):
    st.success("Registration Successful") 