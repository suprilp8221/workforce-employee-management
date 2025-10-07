import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import streamlit_authenticator as stauth
import base64
from utils.pdf_export import generate_summary_pdf
from utils.analytics import *
from bcrypt import hashpw, gensalt

# --- LOGIN SETUP ---
# Generate a hashed password for "Supril@1616"
hashed_password = hashpw("Supril@1616".encode('utf-8'), gensalt()).decode('utf-8')

credentials = {
    "usernames": {
        "supril": {
            "name": "Supril",
            "password": hashed_password,  # hashed password
            "role": "admin"
        }
    }
}

authenticator = stauth.Authenticate(
    credentials=credentials,
    cookie_name='workforce_dashboard',
    key='abcdef',
    cookie_expiry_days=1
)

# ✅ Login box
name, authentication_status, username = authenticator.login(form_name='Login', location='main')

# ✅ Show login messages
if authentication_status:
    st.success(f"Welcome {name}")
elif authentication_status is False:
    st.error("Incorrect username or password")
elif authentication_status is None:
    st.warning("Enter your credentials")

# ✅ Logged-in user content
if authentication_status:
    authenticator.logout("Logout", location="sidebar", key="logout-btn")
    st.sidebar.success(f"Welcome {name} 👋")

    st.title("👩‍💼 Workforce Analytics System")

    # --- Load data ---
    df = pd.read_csv("data/workforce_data.csv")

    # --- Sidebar filters ---
    st.sidebar.header("🔍 Filter Employee Data")
    dept_options = df['Department'].unique().tolist()
    selected_dept = st.sidebar.selectbox("Department", ["All"] + dept_options)

    status_options = df['Status'].unique().tolist()
    selected_status = st.sidebar.selectbox("Status", ["All"] + status_options)

    gender_options = sorted(df['Gender'].dropna().unique().tolist())
    selected_gender = st.sidebar.selectbox("Gender", ["All"] + gender_options)

    # --- Apply filters ---
    filtered_df = df.copy()
    if selected_dept != "All":
        filtered_df = filtered_df[filtered_df['Department'] == selected_dept]
    if selected_status != "All":
        filtered_df = filtered_df[filtered_df['Status'] == selected_status]
    if selected_gender != "All":
        filtered_df = filtered_df[filtered_df['Gender'] == selected_gender]

    # --- Dashboard Sections ---
    st.header("1️⃣ Raw Employee Data")
    st.dataframe(filtered_df)

    st.header("2️⃣ Summary")
    total, active, resigned = get_summary(filtered_df)
    st.write(f"Total Employees: {total}")
    st.write(f"Active Employees: {active}")
    st.write(f"Resigned Employees: {resigned}")

    st.header("3️⃣ Department-wise Employee Count")
    dept_distribution = department_distribution(filtered_df)

    # Set the 'Department' column as the index for compatibility with st.bar_chart()
    dept_distribution.set_index('Department', inplace=True)

    # Pass only the 'Count' column to st.bar_chart()
    st.bar_chart(dept_distribution['Count'])

    st.header("4️⃣ Gender Ratio")
    gender = gender_ratio(filtered_df)
    fig, ax = plt.subplots()
    ax.pie(gender, labels=gender.index, autopct='%1.1f%%')
    st.pyplot(fig)

    st.header("5️⃣ Average Salary by Department")
    st.bar_chart(average_salary_by_dept(filtered_df))

    # --- Advanced Analytics Section ---
    st.header("6️⃣ Advanced Analytics")

    # Attrition Analysis
    st.subheader("📉 Attrition Analysis")
    attrition = attrition_rate(filtered_df)
    st.write(f"Attrition Rate: {attrition:.2f}%")

    # Salary Trends
    st.subheader("💰 Salary Trends")
    salary_trend = salary_trends(filtered_df)
    st.bar_chart(salary_trend)

    # Diversity Metrics
    st.subheader("🌍 Diversity Metrics")
    diversity = diversity_metrics(filtered_df)
    fig, ax = plt.subplots()
    ax.pie(diversity, labels=diversity.index, autopct='%1.1f%%', startangle=90)
    ax.axis('equal')  # Equal aspect ratio ensures the pie chart is circular.
    st.pyplot(fig)

    # --- Add New Employee Form ---
    st.sidebar.header("➕ Add New Employee")
    with st.sidebar.form("add_employee_form"):
        emp_name = st.text_input("Name")
        department = st.text_input("Department")
        status = st.selectbox("Status", ["Active", "Resigned"])
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        salary = st.number_input("Salary", min_value=0.0, step=1000.0)
        submit = st.form_submit_button("Add Employee")

        if submit:
            new_row = {
                "Name": emp_name,
                "Department": department,
                "Status": status,
                "Gender": gender,
                "Salary": salary
            }
            df = df.append(new_row, ignore_index=True)
            df.to_csv("data/workforce_data.csv", index=False)
            st.success(f"Employee {emp_name} added successfully!")
            st.experimental_rerun()

    # --- Export PDF ---
    st.subheader("📄 Export Summary Report")
    if st.button("Download Summary PDF"):
        pdf_path = "summary_report.pdf"
        generate_summary_pdf(pdf_path, total, active, resigned)
        with open(pdf_path, "rb") as f:
            base64_pdf = base64.b64encode(f.read()).decode("utf-8")
            href = f'<a href="data:application/pdf;base64,{base64_pdf}" download="summary_report.pdf">📥 Click here to download PDF</a>'
            st.markdown(href, unsafe_allow_html=True)
