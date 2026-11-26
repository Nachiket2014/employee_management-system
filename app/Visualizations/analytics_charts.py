
import plotly.express as px


def plot_salary_distribution(salary_data):
    if not salary_data:
        return None

    fig = px.bar(
        salary_data,
        x="department",
        y="employee_count",
        color="salary_category",
        barmode="stack",
        title="Salary Distribution by Department",
        labels={
            "department": "Department",
            "employee_count": "Employee Count",
            "salary_category": "Salary Category",
        },
    )

    return fig


def plot_experience_distribution(experience_data):
    if not experience_data:
        return None

    fig = px.bar(
        experience_data,
        x="department",
        y="employee_count",
        color="experience_category",
        barmode="stack",
        title="Experience Distribution by Department",
        labels={
            "department": "Department",
            "employee_count": "Employee Count",
            "experience_category": "Experience Category",
        },
    )

    return fig
