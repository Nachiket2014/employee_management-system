import sys
from pathlib import Path

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.models.employee import Employee
from app.services.employee_service import EmployeeService
from app.Visualizations.department_charts import plot_employee_count_by_department
from app.Visualizations.analytics_charts import (
    plot_salary_distribution,
    plot_experience_distribution,
)

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Employee Management System",
    page_icon="👨‍💼",
    layout="wide",
)


# ============================================================
# CUSTOM STYLING
# ============================================================

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        /* Sidebar branding */
        section[data-testid="stSidebar"] {
            border-right: 1px solid rgba(127, 127, 127, 0.16);
        }

        section[data-testid="stSidebar"] .stRadio > label {
            font-weight: 700 !important;
        }

        /* Clean section headings */
        h1 {
            letter-spacing: -0.02em;
        }

        h2, h3 {
            letter-spacing: -0.01em;
        }

        /* Form containers */
        div[data-testid="stForm"] {
            border: 1px solid rgba(127, 127, 127, 0.16);
            border-radius: 14px;
            padding: 1.15rem 1.2rem 0.9rem 1.2rem;
        }

        .metric-card {
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid rgba(255, 255, 255, 0.10);
            border-radius: 12px;
            padding: 15px 16px;
            min-height: 104px;
        }

        .metric-label {
            font-size: 0.88rem;
            opacity: 0.82;
            margin-bottom: 8px;
        }

        .metric-value {
            font-size: 1.55rem;
            font-weight: 650;
            line-height: 1.15;
            white-space: nowrap;
        }

        .table-heading {
            margin-top: 0.4rem;
            margin-bottom: 0.25rem;
        }

        .chart-heading {
            margin-top: 1.25rem;
            margin-bottom: 0.2rem;
        }

        div[data-testid="stTable"] {
            border: 1px solid rgba(255, 255, 255, 0.10);
            border-radius: 10px;
            overflow: hidden;
        }

        div[data-testid="stTable"] table {
            width: 100%;
        }

        div[data-testid="stTable"] th,
        div[data-testid="stTable"] td {
            text-align: left !important;
            white-space: normal !important;
            padding: 0.65rem 0.8rem !important;
        }

        div[data-testid="stTable"] thead th {
            background: rgba(127, 127, 127, 0.14) !important;
            font-weight: 700 !important;
            border-bottom: 2px solid rgba(127, 127, 127, 0.28) !important;
        }

        div[data-testid="stAlert"] {
            border-radius: 10px !important;
            margin: 0.5rem 0 1rem 0 !important;
        }

        div[data-testid="stAlert"] {
            border-radius: 12px !important;
            padding: 0.85rem 1rem !important;
            margin: 0.75rem 0 1rem 0 !important;
            box-shadow: 0 4px 14px rgba(0, 0, 0, 0.10) !important;
        }

        div[data-testid="stAlert"] p {
            font-weight: 650 !important;
            font-size: 0.98rem !important;
        }

        /* Final polished action buttons */
        div[data-testid="stButton"] button,
        div[data-testid="stFormSubmitButton"] button {
            border-radius: 10px !important;
            font-weight: 700 !important;
            min-height: 38px !important;
            border-width: 1px !important;
            transition: transform 0.12s ease, box-shadow 0.12s ease !important;
        }

        div[data-testid="stButton"] button:hover,
        div[data-testid="stFormSubmitButton"] button:hover {
            transform: translateY(-1px) !important;
            box-shadow: 0 5px 14px rgba(0, 0, 0, 0.14) !important;
        }

        /* Green action buttons */
        div[data-testid="stButton"]:has(button p:first-child) button {
            background: #27ae60 !important;
            color: white !important;
            border-color: #27ae60 !important;
        }

        div[data-testid="stFormSubmitButton"] button {
            background: #27ae60 !important;
            color: white !important;
            border-color: #27ae60 !important;
        }

        /* Delete / cancel are intentionally red */
        div[data-testid="stButton"]:has(button p:first-child) button[kind="primary"] {
            background: #e74c3c !important;
            color: white !important;
            border-color: #e74c3c !important;
        }


        /* Polished form spacing */
        div[data-testid="stForm"] {
            border-radius: 12px !important;
            border: 1px solid rgba(127, 127, 127, 0.16) !important;
            padding: 1rem 1.1rem 1.1rem 1.1rem !important;
        }


        /* FINAL BUTTON COLORS */
        div[data-testid="stButton"] button {
            min-height: 38px !important;
            padding: 0.42rem 0.85rem !important;
            border-radius: 9px !important;
            font-weight: 700 !important;
        }

        /* Green actions: Add, Search, Update, Confirm */
        div[data-testid="stButton"] button:not([kind="primary"]),
        div[data-testid="stFormSubmitButton"] button {
            background: #16a34a !important;
            color: #ffffff !important;
            border: 1px solid #16a34a !important;
        }

        div[data-testid="stButton"] button:not([kind="primary"]):hover,
        div[data-testid="stFormSubmitButton"] button:hover {
            background: #15803d !important;
            color: #ffffff !important;
            border-color: #15803d !important;
        }

        /* Red actions: Delete and Cancel */
        div[data-testid="stButton"] button[kind="primary"] {
            background: #dc2626 !important;
            color: #ffffff !important;
            border: 1px solid #dc2626 !important;
        }

        div[data-testid="stButton"] button[kind="primary"]:hover {
            background: #b91c1c !important;
            color: #ffffff !important;
            border-color: #b91c1c !important;
        }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# HELPERS
# ============================================================

def display_text(value):
    """Return clean, professional title-case text for display."""
    text = " ".join(str(value).strip().split())
    if not text:
        return ""

    acronyms = {
        "it": "IT",
        "hr": "HR",
        "ai": "AI",
        "ml": "ML",
        "sql": "SQL",
        "ui": "UI",
        "ux": "UX",
    }

    return " ".join(acronyms.get(word.lower(), word.capitalize()) for word in text.split())


def money(value):
    """Return a consistently formatted Indian-currency value."""
    return f"₹{float(value):,.2f}"


def render_metric(label, value):
    """Render a compact metric card without Streamlit value truncation."""
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def employee_rows(employees):
    """Build display rows with consistent left-aligned text values."""
    return [
        {
            "Sr. No.": index + 1,
            "Employee ID": str(employee.employee_id),
            "Name": display_text(employee.name),
            "Department": display_text(employee.department),
            "Role": display_text(employee.role),
            "Salary": money(employee.salary),
            "Experience": employee.experience_text,
        }
        for index, employee in enumerate(employees)
    ]


def department_rows(departments):
    """Build clean department-summary rows."""
    return [
        {
            "Sr. No.": index + 1,
            "Department": display_text(item["department"]),
            "Employees": str(item["employee_count"]),
            "Average Salary": money(item["average_salary"]),
        }
        for index, item in enumerate(departments)
    ]


def show_notification(message, kind="success"):
    """Show a compact, consistent notification for user actions."""
    if kind == "error":
        st.error(f"❌ {message}")
    elif kind == "warning":
        st.warning(f"⚠️ {message}")
    else:
        st.success(f"✅ {message}")


def render_pending_notification():
    """Show a pending success notification in the page content area."""
    message = st.session_state.pop("notification", None)
    if message:
        st.success(message)


def chart_data(departments):
    """Prepare polished chart data without changing stored department names."""
    return [
        {
            "Department": display_text(item["department"]),
            "Employees": int(item["employee_count"]),
            "Average Salary": float(item["average_salary"]),
        }
        for item in departments
    ]


# ============================================================
# SERVICE
# ============================================================

service = EmployeeService()


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

st.sidebar.title("👨‍💼 Employee Management")
st.sidebar.caption("Employee records and analytics")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "👥 Employees",
        "➕ Add Employee",
        "🔍 Search Employee",
        "✏️ Update Employee",
        "🗑️ Delete Employee",
        "📊 Analytics",
        "📥 Export CSV",
    ],
)


# ============================================================
# DASHBOARD
# ============================================================

if page == "🏠 Dashboard":

    st.title("👨‍💼 Employee Management System")
    st.caption("Manage employee records, search data, and view workforce insights in one place.")
    render_pending_notification()

    analytics = service.get_analytics()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        render_metric("Total Employees", analytics["total_employees"])

    with col2:
        render_metric("Average Salary", money(analytics["average_salary"]))

    with col3:
        render_metric("Highest Salary", money(analytics["highest_salary"]))

    with col4:
        render_metric("Lowest Salary", money(analytics["lowest_salary"]))

    st.divider()

    st.subheader("🏢 Department Overview")

    departments = service.get_department_analytics()

    if departments:
        st.table(department_rows(departments))
    else:
        st.info("No department data available.")


# ============================================================
# EMPLOYEES
# ============================================================

elif page == "👥 Employees":

    st.title("👥 Employees")
    st.caption("View all employee records in a clean, easy-to-read table.")
    render_pending_notification()

    employees = service.get_all_employees()

    if employees:
        st.table(employee_rows(employees))
    else:
        st.info("No employees found.")


# ============================================================
# ADD EMPLOYEE
# ============================================================

elif page == "➕ Add Employee":

    st.title("➕ Add Employee")
    st.caption("Create a new employee record.")
    render_pending_notification()

    with st.form("add_employee_form"):
        employee_id = st.number_input(
            "Employee ID",
            min_value=1,
            step=1,
        )

        name = st.text_input("Name")
        department = st.text_input("Department")
        role = st.text_input("Role")

        salary = st.number_input(
            "Salary",
            min_value=0.01,
            step=1000.0,
        )

        experience_years = st.number_input(
            "Experience (years)",
            min_value=0,
            step=1,
        )

        experience_months = st.number_input(
            "Experience (additional months)",
            min_value=0,
            max_value=11,
            step=1,
        )

        submitted = st.form_submit_button("➕ Add Employee", type="secondary")
        st.caption("Press Enter to submit when the form is complete.")

        if submitted:
            try:
                employee = Employee(
                    int(employee_id),
                    name,
                    department,
                    role,
                    float(salary),
                    Employee.experience_to_months(
                        int(experience_years),
                        int(experience_months),
                    ),
                )

                service.add_employee(employee)
                st.session_state["notification"] = f"Employee ID {int(employee_id)} added successfully!"
                st.rerun()

            except ValueError as error:
                show_notification(f"Failed to add employee: {error}", "error")


# ============================================================
# SEARCH EMPLOYEE
# ============================================================

elif page == "🔍 Search Employee":

    st.title("🔍 Search Employee")
    st.caption("Find an employee using their employee ID.")
    render_pending_notification()

    with st.form("search_employee_form"):
        search_id = st.number_input(
            "Employee ID",
            min_value=1,
            step=1,
        )

        submitted = st.form_submit_button("🔍 Search Employee", type="secondary")
        st.caption("Press Enter to search.")

    if submitted:
        try:
            employee = service.search_employee(int(search_id))

            show_notification(
                f"Employee ID {int(search_id)} found successfully!"
            )

            col1, col2 = st.columns(2)

            with col1:
                st.write(f"**Employee ID:** {employee.employee_id}")
                st.write(f"**Name:** {display_text(employee.name)}")
                st.write(f"**Department:** {display_text(employee.department)}")

            with col2:
                st.write(f"**Role:** {display_text(employee.role)}")
                st.write(f"**Salary:** {money(employee.salary)}")
                st.write(f"**Experience:** {employee.experience_text}")

        except ValueError as error:
            show_notification(f"Search failed: {error}", "error")


# ============================================================
# UPDATE EMPLOYEE
# ============================================================

elif page == "✏️ Update Employee":

    st.title("✏️ Update Employee")
    st.caption("Modify an existing employee record.")
    render_pending_notification()

    with st.form("update_employee_form"):
        update_id = st.number_input(
            "Employee ID",
            min_value=1,
            step=1,
        )

        new_name = st.text_input("New Name")
        new_department = st.text_input("New Department")
        new_role = st.text_input("New Role")

        new_salary = st.number_input(
            "New Salary",
            min_value=0.01,
            step=1000.0,
        )

        new_experience_years = st.number_input(
            "New Experience (years)",
            min_value=0,
            step=1,
        )

        new_experience_months = st.number_input(
            "New Experience (additional months)",
            min_value=0,
            max_value=11,
            step=1,
        )

        submitted = st.form_submit_button("✏️ Update Employee", type="secondary")
        st.caption("Press Enter to submit when the form is complete.")

        if submitted:
            try:
                service.update_employee(
                    int(update_id),
                    new_name,
                    new_department,
                    new_role,
                    float(new_salary),
                    Employee.experience_to_months(
                        int(new_experience_years),
                        int(new_experience_months),
                    ),
                )

                st.session_state["notification"] = f"Employee ID {int(update_id)} updated successfully!"
                st.rerun()

            except ValueError as error:
                show_notification(f"Update failed: {error}", "error")


# ============================================================
# DELETE EMPLOYEE
# ============================================================

elif page == "🗑️ Delete Employee":

    st.title("🗑️ Delete Employee")
    st.caption("Remove an employee record from the system.")
    render_pending_notification()

    delete_id = st.number_input(
        "Employee ID",
        min_value=1,
        step=1,
    )

    if st.button("🗑️ Delete Employee", type="primary"):
        try:
            employee = service.search_employee(int(delete_id))
            st.session_state["delete_confirmation"] = {
                "employee_id": int(delete_id),
                "name": employee.name,
            }
            st.rerun()

        except ValueError as error:
            show_notification(
                f"Delete failed: {error}",
                "error",
            )

    if "delete_confirmation" in st.session_state:
        confirmation = st.session_state["delete_confirmation"]
        confirm_id = confirmation["employee_id"]
        confirm_name = display_text(confirmation["name"])

        st.warning(
            f"Are you sure you want to delete Employee {confirm_id} "
            f"({confirm_name})? This action cannot be undone."
        )

        confirm_col, cancel_col = st.columns(2)

        with confirm_col:
            if st.button("✅ Confirm Delete", key="confirm_delete", type="secondary"):
                try:
                    service.delete_employee(confirm_id)
                    st.session_state.pop("delete_confirmation", None)
                    st.session_state["notification"] = (
                        f"Employee ID {confirm_id} deleted successfully!"
                    )
                    st.rerun()

                except ValueError as error:
                    st.session_state.pop("delete_confirmation", None)
                    show_notification(
                        f"Delete failed: {error}",
                        "error",
                    )

        with cancel_col:
            if st.button("❌ Cancel", key="cancel_delete", type="primary"):
                st.session_state.pop("delete_confirmation", None)
                st.info("Delete cancelled.")
                st.rerun()


# ============================================================
# ANALYTICS
# ============================================================

elif page == "📊 Analytics":

    st.title("📊 Employee Analytics")
    st.caption("Review employee and department-level workforce insights.")
    render_pending_notification()

    analytics = service.get_analytics()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        render_metric("Total Employees", analytics["total_employees"])

    with col2:
        render_metric("Average Salary", money(analytics["average_salary"]))

    with col3:
        render_metric("Highest Salary", money(analytics["highest_salary"]))

    with col4:
        render_metric("Lowest Salary", money(analytics["lowest_salary"]))

    st.divider()

    st.subheader("🏢 Department Analytics")
    st.caption("Compare employee counts and average salaries by department.")

    departments = service.get_department_analytics()

    if departments:

        st.markdown("### 📋 Department Summary")

        st.table(department_rows(departments))

        chart_rows = chart_data(departments)
        salary_data = service.get_salary_distribution()
        experience_data = service.get_experience_distribution()

        st.markdown("### 👥 Employees by Department")
        st.caption("Employee distribution across departments.")

        employee_fig = plot_employee_count_by_department(departments)
        st.pyplot(employee_fig, use_container_width="stretch")

        st.markdown("### 💰 Average Salary by Department")
        st.caption("Average salary comparison across departments.")

        salary_chart = {
            "width": "container",
            "height": 175,
            "mark": {
                "type": "bar",
                "cornerRadiusEnd": 8,
                "tooltip": True,
            },
            "encoding": {
                "y": {
                    "field": "Department",
                    "type": "nominal",
                    "sort": "-x",
                    "axis": {
                        "title": None,
                        "labelAngle": 0,
                        "labelLimit": 220,
                    },
                },
                "x": {
                    "field": "Average Salary",
                    "type": "quantitative",
                    "axis": {
                        "title": "Average Salary (₹)",
                        "format": ",.0f",
                    },
                },
            },
        }

        st.vega_lite_chart(
            chart_rows,
            salary_chart,
            width="stretch",
            height=175,
        )
        st.markdown("### 💰 Salary Distribution")

        salary_fig = plot_salary_distribution(salary_data)

        if salary_fig is not None:
            st.plotly_chart(salary_fig, use_container_width=True)

        st.markdown("### 📈 Experience Distribution")

        experience_fig = plot_experience_distribution(experience_data)

        if experience_fig is not None:
            st.plotly_chart(experience_fig, use_container_width=True)

    else:
        st.info("No department data available.")


# ============================================================
# EXPORT CSV
# ============================================================


elif page == "📥 Export CSV":

    st.title("📥 Export Employees")
    st.caption("Export employee records and analytics to CSV or Excel.")
    render_pending_notification()

    try:
        # CSV Export
        csv_path = service.export_employees_to_csv()

        with open(csv_path, "rb") as file:
            csv_data = file.read()

        # Excel Export
        excel_path = service.export_employees_to_excel()

        with open(excel_path, "rb") as file:
            excel_data = file.read()

        show_notification("Employee reports are ready successfully!")

        col1, col2 = st.columns(2)

        with col1:
            st.download_button(
                label="📥 Download Employees CSV",
                data=csv_data,
                file_name="employees.csv",
                mime="text/csv",
                use_container_width=True,
            )

        with col2:
            st.download_button(
                label="📊 Download Excel Report",
                data=excel_data,
                file_name="employee_analytics.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True,
            )

    except OSError as error:
        show_notification(f"Export failed: {error}", "error")
