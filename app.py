import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from utils.model import train_and_predict
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
import io

def load_css():
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()


# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Smart Energy System",
    page_icon="⚡",
    layout="wide"
)

# ---------------- SESSION ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.role = None
    st.session_state.username = None
    st.session_state.cost_per_unit = 8


# ---------------- LOGIN SYSTEM ----------------
ADMIN_PASSWORD = "admin123"
USER_PASSWORD = "user123"

if not st.session_state.logged_in:

    st.title("⚡ Smart Energy System Login")

    role_choice = st.radio("Login As", ["User", "Admin"])
    password = st.text_input("Enter Password", type="password")
    login_clicked = st.button("Login")

    if login_clicked:

        if role_choice == "Admin" and password == ADMIN_PASSWORD:
            st.success("✅ Admin Login Successful!")
            st.balloons()
            st.balloons()
            st.session_state.logged_in = True
            st.session_state.role = "admin"
            st.session_state.username = "Admin"
            st.rerun()

        elif role_choice == "User" and password == USER_PASSWORD:
            st.success("✅ User Login Successful!")
            st.balloons()
            st.balloons()
            st.session_state.logged_in = True
            st.session_state.role = "user"
            st.session_state.username = "User"
            st.rerun()

        else:
            st.error("❌ Incorrect Password! Please try again.")

    st.stop()


# ---------------- DASHBOARD ----------------
st.title(f"Welcome {st.session_state.username} 👋")
st.subheader("Smart Energy Optimization Dashboard")

data = pd.read_csv("data/energy_data.csv")

# Sidebar
st.sidebar.header("Filter Options")
selected_room = st.sidebar.selectbox(
    "Select Room",
    data["room"].unique()
)

filtered_data = data[data["room"] == selected_room]

# Total Units
total_units = filtered_data["units_consumed"].sum()
st.metric(
    label=f"Total Units Consumed in {selected_room}",
    value=f"{total_units} Units"
)

# Raw Data
st.subheader("Energy Data")
st.dataframe(filtered_data, height=250)


# ---------------- PIE CHART ----------------
room_total = data.groupby("room")["units_consumed"].sum()

st.subheader("Room-wise Energy Usage")

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    fig, ax = plt.subplots(figsize=(4, 4))
    ax.pie(room_total, labels=room_total.index, autopct="%1.1f%%")
    ax.set_title("Energy Consumption Distribution")
    st.pyplot(fig)


# ---------------- BAR CHART ----------------
st.subheader("Room Consumption Comparison")

room_usage = data.groupby("room")["units_consumed"].sum().sort_values(ascending=False)

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    fig2, ax2 = plt.subplots(figsize=(5, 3))
    ax2.bar(room_usage.index, room_usage.values)
    ax2.set_ylabel("Units Consumed")
    ax2.set_xlabel("Room")
    ax2.set_title("Room Comparison")
    plt.xticks(rotation=45)
    st.pyplot(fig2)

st.write(f"Highest Consumption Room: {room_usage.idxmax()}")
st.write(f"Lowest Consumption Room: {room_usage.idxmin()}")


# ---------------- DAILY ANALYSIS ----------------
daily_total = filtered_data.groupby("date")["units_consumed"].sum()
average_consumption = daily_total.mean()

st.subheader("Daily Total Energy Consumption")
st.line_chart(daily_total)
st.write(f"Average Daily Consumption: {round(average_consumption, 2)} Units")


# Smart Alert
st.subheader("Smart Usage Alert System")
threshold = average_consumption * 1.2
high_usage_days = daily_total[daily_total > threshold]

if not high_usage_days.empty:
    st.error("High Energy Usage Detected!")
    st.write(high_usage_days)
else:
    st.success("Energy usage is within safe limits.")


# ---------------- PREDICTION ----------------
st.subheader("Next Day Energy Prediction")

prediction = train_and_predict(filtered_data.copy())
st.info(f"Predicted Energy Consumption: {prediction} Units")

last_7_days = daily_total.tail(7)
prediction_series = last_7_days.copy()
prediction_series.loc["Next Day"] = prediction

st.line_chart(prediction_series)


# ---------------- BILL ESTIMATION ----------------
st.subheader("Electricity Bill Estimation")

if st.session_state.role == "admin":
    st.session_state.cost_per_unit = st.number_input(
        "Set Cost Per Unit (₹)",
        value=st.session_state.cost_per_unit
    )
else:
    st.write(f"Cost Per Unit: ₹ {st.session_state.cost_per_unit}")

total_cost = total_units * st.session_state.cost_per_unit

st.metric(
    label=f"Estimated Bill for {selected_room}",
    value=f"₹ {round(total_cost, 2)}"
)


# ---------------- MONTHLY SUMMARY ----------------
st.subheader("Monthly Summary")

data["date"] = pd.to_datetime(data["date"])
data["month"] = data["date"].dt.to_period("M")

monthly_data = data.groupby("month")["units_consumed"].sum()

selected_month = st.selectbox(
    "Select Month",
    monthly_data.index.astype(str)
)

month_units = monthly_data[selected_month]
month_bill = month_units * st.session_state.cost_per_unit

st.metric("Total Units This Month", month_units)
st.metric("Estimated Monthly Bill (₹)", round(month_bill, 2))


# CSV Download
bill_df = pd.DataFrame({
    "Month": [selected_month],
    "Total Units": [month_units],
    "Cost Per Unit": [st.session_state.cost_per_unit],
    "Total Bill": [month_bill]
})

st.download_button(
    label="Download Monthly Bill (CSV)",
    data=bill_df.to_csv(index=False),
    file_name="monthly_bill.csv",
    mime="text/csv"
)


# ---------------- PDF REPORT ----------------
st.subheader("Download Complete Energy Report (PDF)")


def generate_full_pdf():
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    elements = []
    styles = getSampleStyleSheet()

    elements.append(Paragraph("Smart Energy Optimization Report", styles["Title"]))
    elements.append(Spacer(1, 20))

    full_room_summary = data.groupby("room")["units_consumed"].sum()
    table_data = [["Room", "Total Units", "Cost Per Unit (₹)", "Total Bill (₹)"]]

    for room, units in full_room_summary.items():
        total_bill = units * st.session_state.cost_per_unit
        table_data.append([
            room,
            str(units),
            str(st.session_state.cost_per_unit),
            str(round(total_bill, 2))
        ])

    table = Table(table_data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('ALIGN', (1, 1), (-1, -1), 'CENTER')
    ]))

    elements.append(table)
    doc.build(elements)
    buffer.seek(0)
    return buffer


pdf_file = generate_full_pdf()

st.download_button(
    label="Download Complete Energy Report",
    data=pdf_file,
    file_name="full_energy_report.pdf",
    mime="application/pdf"
)


# ---------------- LOGOUT ----------------
if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.session_state.role = None
    st.session_state.username = None
    st.rerun()