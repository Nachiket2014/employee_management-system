import matplotlib.pyplot as plt
import seaborn as sns


def plot_employee_count_by_department(department_data):
    if not department_data:
        return None

    departments = [
        item["department"] for item in department_data
    ]

    employee_counts = [
        item["employee_count"] for item in department_data
    ]

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.barplot(
        x=departments,
        y=employee_counts,
        ax=ax
    )

    ax.set_title("Employee Count by Department")
    ax.set_xlabel("Department")
    ax.set_ylabel("Employee Count")

    fig.tight_layout()

    return fig