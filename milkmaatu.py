import streamlit as st

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.set_page_config(
    page_title="Milk Maatu",
    layout="wide"
)

# ---------------------------------------------------
# SESSION STATE
# ---------------------------------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# ---------------------------------------------------
# LOGIN PAGE
# ---------------------------------------------------
def login_page():

    st.markdown(
        """
        <h1 style='text-align:center;'>
            🥛 Milk Maatu (ಮಿಲ್ಕ್ ಮಾತು)
        </h1>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    col1, col2, col3 = st.columns([1,2,1])

    with col2:

        phone = st.text_input("Phone Number")
        password = st.text_input("Password", type="password")

        if st.button("Login", use_container_width=True):

            if phone == "1234" and password == "admin":
                st.session_state.logged_in = True
                st.rerun()

            else:
                st.error("Wrong Number or Password")


# ---------------------------------------------------
# HOME PAGE
# ---------------------------------------------------
def home_page():

    st.markdown(
        """
        <style>

        .top-box {
            background-color: red;
            height: 45vh;
            border-radius: 15px;
            padding: 20px;
            display:flex;
            justify-content:center;
            align-items:center;
        }

        .bottom-box {
            background-color: green;
            height: 45vh;
            border-radius: 15px;
            padding: 20px;
            display:flex;
            justify-content:center;
            align-items:center;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <h1 style='text-align:center; color:white;'>
            🥛 Milk Maatu
        </h1>
        """,
        unsafe_allow_html=True
    )

    # UPPER HALF
    st.markdown('<div class="top-box">', unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Upload Milk Slip",
        type=["jpg", "jpeg", "png", "pdf"]
    )

    st.markdown('</div>', unsafe_allow_html=True)

    st.write("")

    # LOWER HALF
    st.markdown('<div class="bottom-box">', unsafe_allow_html=True)

    st.button(
        "🥛 Milk Maatu (ಮಿಲ್ಕ್ ಮಾತು)",
        use_container_width=True
    )

    st.markdown('</div>', unsafe_allow_html=True)


# ---------------------------------------------------
# ROUTING
# ---------------------------------------------------
if st.session_state.logged_in:
    home_page()
else:
    login_page()