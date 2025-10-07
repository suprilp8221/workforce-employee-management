import pandas as pd

def get_summary(df):
    total = df.shape[0]
    active = df[df['Status'] == 'Active'].shape[0]
    resigned = df[df['Status'] == 'Resigned'].shape[0]
    return total, active, resigned

def department_distribution(df):
    """Return department-wise employee count as a DataFrame."""
    distribution = df['Department'].value_counts().reset_index()
    distribution.columns = ['Department', 'Count']  # Rename columns for clarity
    return distribution

def gender_ratio(df):
    return df['Gender'].value_counts()

def average_salary_by_dept(df):
    return df.groupby('Department')['Salary'].mean()

def attrition_rate(df):
    """Calculate the attrition rate (percentage of resigned employees)."""
    total_employees = df.shape[0]
    resigned_employees = df[df['Status'] == 'Resigned'].shape[0]
    if total_employees == 0:
        return 0
    return (resigned_employees / total_employees) * 100

def salary_trends(df):
    """Calculate average salary by department."""
    return df.groupby('Department')['Salary'].mean()

def diversity_metrics(df):
    """Analyze workforce diversity by gender."""
    return df['Gender'].value_counts(normalize=True) * 100
