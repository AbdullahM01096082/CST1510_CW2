import bcrypt
import pandas as pd
import streamlit as st
import time

if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt())


def login(username, password, users):
    hashed = users.get(username)
    if hashed is None:
        return False
    return bcrypt.checkpw(password.encode(), hashed)


if not st.session_state.logged_in:
    st.title("User Registration")
    with st.form("register_user"):
        reg_user = st.text_input("Username")
        reg_pass = st.text_input("Password", type="password")
        reg_submitted = st.form_submit_button("Register")

    if reg_submitted:
        if reg_user and reg_pass:
            st.session_state.users[reg_user] = hash_password(reg_pass)
            st.success(f"Registered {reg_user}")
        else:
            st.error("Enter a username and password")

    st.title("User Login")
    with st.form("login_user"):
        login_user = st.text_input("Username")
        login_pass = st.text_input("Password", type="password")
        login_submitted = st.form_submit_button("Login")

    if login_submitted:
        if login(login_user, login_pass, st.session_state.users):
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid username or password")

    st.warning("Please log in to see this page.")
    st.stop()


st.title("Protected Dashboard")
st.success("Protected message: You are logged in!")

if st.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

st.title("Ops Console")
st.write("This app monitors real repository data.")

name = st.text_input("your name: ")
if st.button("Scan Now"):
    st.write("scanning...")

st.slider("Slider", 10, 65, 25, 20)

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1

st.write("Total: ", st.session_state.count)

df = pd.DataFrame({
    "day": pd.date_range("2026-01-01", periods=10),
    "city": ["Leeds", "York"] * 5,
    "sales": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17],
})

cities = sorted(df["city"].unique())
chosen = st.multiselect("Cities", cities, default=cities)
minimum = st.number_input("Minimum sales", min_value=0, value=0, step=1)

filtered = df[df["city"].isin(chosen) & (df["sales"] >= minimum)]
st.metric("Rows shown", len(filtered))

if filtered.empty:
    st.warning("No rows match these filters.")
else:
    st.line_chart(filtered.set_index("day")["sales"])

st.dataframe(df)
st.table(df.head(2))
st.metric("Devices online", 11, delta=-1)

st.success("All systems normal")
st.warning("1 device needs attention")
st.error("Firewall unreachable")

options = ["all"] + sorted(df["city"].unique())
chosen_type = st.selectbox("Type", options)

filtered_type = df if chosen_type == "all" else df[df["city"] == chosen_type]
st.dataframe(filtered_type)

show_only_flagged = st.checkbox("Show only flagged")
st.dataframe(df[df["sales"] < 10] if show_only_flagged else df)

if "score" not in st.session_state:
    st.session_state.score = 0

if st.button("Add 5 points"):
    st.session_state.score += 5

if st.button("Reset"):
    st.session_state.score = 0

st.write("Score: ", st.session_state.score)

agree = st.checkbox("Agree to T&C")
if agree:
    st.write("You have accepted the terms")
else:
    st.write("You have to accept the terms")

left, right = st.columns(2)
left.metric("Online", 11)
right.metric("Offline", 1)

st.sidebar.selectbox("Region", ["UK", "EU", "US"])

tab1, tab2 = st.tabs(["Overview", "Details"])
tab1.write("Summary")

with st.expander("Advanced"):
    st.write("Extra options")

st.set_page_config(page_title="My Dashboard")

chart_data = pd.DataFrame(
    {"open_issues": [4, 1, 9]}, index=["repo-a", "repo-b", "repo-c"]
)
st.bar_chart(chart_data)

st.button("Click me", key="click_left")
st.button("Click me", key="click_right")

@st.cache_data
def slow_load(n):
    time.sleep(1)   # pretend this is a real, slow load
    return pd.DataFrame({"x": range(n)})

df = slow_load(5)   # slow once, instant after, for this same n