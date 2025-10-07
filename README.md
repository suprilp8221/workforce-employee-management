# Workforce Employee Data Management System

## 📌 Project Overview

The **Workforce Employee Data Management System** is a powerful and interactive tool designed to manage employee records, provide real-time workforce analytics, and improve organizational decision-making. This system is built using **Streamlit**, making it lightweight and easy to use.

---

## ✨ Key Features

1. **🔑 Role-Based Login**:
   - Secure login system with role-based access (Admin, HR, Employee).

2. **📂 Employee Management**:
   - Add, edit, and delete employee records.

3. **📊 Interactive Dashboards**:
   - Real-time analytics for workforce data:
     - Department-wise employee count.
     - Gender ratio.
     - Average salary by department.
     - Attrition analysis.
     - Salary trends.

4. **📄 PDF Export**:
   - Generate professional summary reports in PDF format.

5. **🔍 Advanced Analytics**:
   - Attrition rate calculation.
   - Salary trends across departments.
   - Diversity metrics for workforce analysis.

---

## ⚙️ Setup & Installation

1. **Clone the Repository**:
   ```bash
   git clone <your-repo-link>
   cd workforce-EmployeeData-Management
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**:
   ```bash
   streamlit run app.py
   ```

4. **Run Test Cases**:
   ```bash
   pytest tests/
   ```


Tests cover login validation, dashboard functionality, and analytics accuracy.

---

## 📝 Assumptions & Design Choices

- Predefined User Roles: Admin, HR, Employee
- Interactive UI: Built with Streamlit for ease of use
- Data Storage: CSV/Excel (can be upgraded to database)
- Design Focus: Simplicity, scalability, and real-time analytics

---

## 💡 Why This Project is Unique

- Combines employee management with live analytics dashboards
- Supports role-based access for secure data handling
- PDF export functionality for professional reporting
- Lightweight, scalable, and easy to extend for future needs

---

## 📁 Folder Structure
```
workforce-project/
│
├─ app.py                # Main Streamlit application
├─ requirements.txt      # Python dependencies
├─ utils/                # Helper functions (PDF export, analytics)
├─ tests/                # Unit & integration test cases
├─ data/                 # Employee CSV/Excel files
└─ README.md             # Project documentation
```
