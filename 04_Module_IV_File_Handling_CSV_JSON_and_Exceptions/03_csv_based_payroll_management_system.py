import csv

PAYROLL_FILE = "employees_payroll.csv"
FIELDNAMES = [
    "emp_id",
    "name",
    "designation",
    "basic_salary",
    "hra",
    "da",
    "gross_salary",
    "pf_deduction",
    "tax_deduction",
    "net_salary",
]


def compute_salary_components(basic_salary):
    if basic_salary <= 0:
        raise ValueError("Basic salary must be greater than zero.")
    hra = round(0.20 * basic_salary, 2)
    da = round(0.15 * basic_salary, 2)
    gross_salary = round(basic_salary + hra + da, 2)
    pf_deduction = round(0.12 * basic_salary, 2)
    tax_rate = 0.10 if gross_salary > 50000 else 0.05
    tax_deduction = round(tax_rate * gross_salary, 2)
    net_salary = round(gross_salary - pf_deduction - tax_deduction, 2)
    return {
        "hra": hra,
        "da": da,
        "gross_salary": gross_salary,
        "pf_deduction": pf_deduction,
        "tax_deduction": tax_deduction,
        "net_salary": net_salary,
    }


def read_all_employees(filename):
    try:
        with open(filename, "r", newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            return list(reader)
    except FileNotFoundError:
        return []


def write_all_employees(filename, rows):
    with open(filename, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)


def add_employee_payroll(filename):
    existing_rows = read_all_employees(filename)
    existing_ids = {row["emp_id"] for row in existing_rows}

    try:
        emp_id = input("Enter Employee ID: ").strip().upper()
        if not emp_id:
            raise ValueError("Employee ID cannot be blank.")
        if emp_id in existing_ids:
            raise ValueError(f"Employee ID '{emp_id}' already exists.")

        name = input("Enter Employee Name: ").strip().title()
        designation = input("Enter Designation: ").strip().title()
        basic_salary = float(input("Enter Basic Salary: "))
        components = compute_salary_components(basic_salary)
    except ValueError as err:
        print(f"Payroll Input Error: {err}")
    else:
        record = {
            "emp_id": emp_id,
            "name": name,
            "designation": designation,
            "basic_salary": f"{basic_salary:.2f}",
            "hra": f"{components['hra']:.2f}",
            "da": f"{components['da']:.2f}",
            "gross_salary": f"{components['gross_salary']:.2f}",
            "pf_deduction": f"{components['pf_deduction']:.2f}",
            "tax_deduction": f"{components['tax_deduction']:.2f}",
            "net_salary": f"{components['net_salary']:.2f}",
        }
        existing_rows.append(record)
        write_all_employees(filename, existing_rows)
        print(f"Payroll saved for {name} ({emp_id}) | Net Salary: {components['net_salary']:.2f}")
    finally:
        print("Add payroll operation complete.")


def display_payroll_sheet(filename):
    rows = read_all_employees(filename)
    if not rows:
        print("No payroll records found. Add employees first.")
        return

    print("\n--- Company Payroll Register ---")
    for row in rows:
        print(
            f"ID: {row['emp_id']} | Name: {row['name']} | Role: {row['designation']} | "
            f"Basic: {row['basic_salary']} | Gross: {row['gross_salary']} | Net: {row['net_salary']}"
        )


def search_payslip(filename):
    rows = read_all_employees(filename)
    target_id = input("Enter Employee ID for payslip: ").strip().upper()
    for row in rows:
        if row["emp_id"] == target_id:
            print("\n--- Employee Payslip ---")
            print(f"Employee ID   : {row['emp_id']}")
            print(f"Name          : {row['name']}")
            print(f"Designation   : {row['designation']}")
            print(f"Basic Salary  : {row['basic_salary']}")
            print(f"HRA (20%)     : {row['hra']}")
            print(f"DA (15%)      : {row['da']}")
            print(f"Gross Salary  : {row['gross_salary']}")
            print(f"PF Deduction  : {row['pf_deduction']}")
            print(f"Tax Deduction : {row['tax_deduction']}")
            print(f"Net Salary    : {row['net_salary']}")
            return
    print(f"Employee ID '{target_id}' not found.")


def payroll_summary(filename):
    rows = read_all_employees(filename)
    if not rows:
        print("No payroll data available for summary.")
        return

    total_gross = sum(float(r["gross_salary"]) for r in rows)
    total_net = sum(float(r["net_salary"]) for r in rows)
    total_tax = sum(float(r["tax_deduction"]) for r in rows)
    average_net = total_net / len(rows)

    print("\n--- Payroll Summary ---")
    print(f"Total Employees   : {len(rows)}")
    print(f"Total Gross Pay   : {total_gross:.2f}")
    print(f"Total Tax Deducted: {total_tax:.2f}")
    print(f"Total Net Payout  : {total_net:.2f}")
    print(f"Average Net Pay   : {average_net:.2f}")


while True:
    print("\n--- CSV Payroll Management System ---")
    print("1. Add Employee Payroll")
    print("2. Display All Payroll Records")
    print("3. Generate Employee Payslip")
    print("4. View Total Payroll Summary")
    print("5. Exit")

    choice = input("Select an option (1-5): ").strip()

    if choice == "1":
        add_employee_payroll(PAYROLL_FILE)
    elif choice == "2":
        display_payroll_sheet(PAYROLL_FILE)
    elif choice == "3":
        search_payslip(PAYROLL_FILE)
    elif choice == "4":
        payroll_summary(PAYROLL_FILE)
    elif choice == "5":
        print("Exiting Payroll Management System.")
        break
    else:
        print("Invalid option. Choose 1 to 5.")
