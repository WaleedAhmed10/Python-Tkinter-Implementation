import tkinter as tk
from tkinter import messagebox, ttk
import re

root = tk.Tk()
root.title("Employee Registration & Salary Utility System")
root.geometry("600x700")
root.configure(bg="#e8f0fe")
root.resizable(False, False)

def validate_name(name):
    """Check if name contains only alphabets and spaces"""
    return bool(name and re.match(r'^[A-Za-z\s]+$', name))

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(email and re.match(pattern, email))

def validate_numeric(value, field_name):
    """Validate numeric input"""
    if not value:
        return False, f"{field_name} cannot be empty"
    try:
        num = float(value)
        if num <= 0:
            return False, f"{field_name} must be greater than 0"
        return True, num
    except ValueError:
        return False, f"{field_name} must be a valid number"

def clear_form():
    """Clear registration form fields"""
    first_name_entry.delete(0, tk.END)
    last_name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    department_combo.current(0)
    status_label.config(text="Registration form cleared", fg="blue")

def reset_all():
    """Reset all fields including salary calculator"""
    clear_form()
    daily_wage_entry.delete(0, tk.END)
    working_days_entry.delete(0, tk.END)
    salary_result_label.config(text="Total Salary: -- PKR", fg="#27ae60")
    status_label.config(text="All fields reset", fg="blue")

def exit_system():
    """Exit the application"""
    if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
        root.destroy()

def calculate_salary():
    """Calculate total salary"""
    daily_wage = daily_wage_entry.get().strip()
    working_days = working_days_entry.get().strip()
    
    is_valid_wage, wage_result = validate_numeric(daily_wage, "Daily Wage")
    if not is_valid_wage:
        messagebox.showerror("Salary Error", wage_result)
        salary_result_label.config(text="Total Salary: -- PKR", fg="#27ae60")
        return
    
    is_valid_days, days_result = validate_numeric(working_days, "Working Days")
    if not is_valid_days:
        messagebox.showerror("Salary Error", days_result)
        salary_result_label.config(text="Total Salary: -- PKR", fg="#27ae60")
        return
    
    daily_wage_value = wage_result
    days_value = int(days_result)
    total_salary = daily_wage_value * days_value
    
    salary_result_label.config(
        text=f"💰 Total Salary: {total_salary:,.2f} PKR",
        fg="#27ae60"
    )
    status_label.config(text=f"✓ Salary calculated: {total_salary:,.2f} PKR", fg="green")

def submit_registration():
    """Handle form submission with validation"""
    first_name = first_name_entry.get().strip()
    last_name = last_name_entry.get().strip()
    email = email_entry.get().strip()
    department = department_combo.get()
    errors = []
    
    if not first_name:
        errors.append("First Name is required")
    elif not validate_name(first_name):
        errors.append("First Name should only contain letters")
    
    if not last_name:
        errors.append("Last Name is required")
    elif not validate_name(last_name):
        errors.append("Last Name should only contain letters")
    
    if not email:
        errors.append("Email Address is required")
    elif not validate_email(email):
        errors.append("Enter a valid email (e.g., name@domain.com)")
    
    if not department or department == "-- Select Department --":
        errors.append("Please select a department")
    
    if errors:
        messagebox.showerror("Validation Error", "\n".join(errors))
        status_label.config(text="❌ Registration failed - Fix errors", fg="red")
        return
    
    success_msg = f"""✅ Employee Registered Successfully!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 Registration Details:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Name: {first_name} {last_name}
Email: {email}
Department: {department}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
    
    messagebox.showinfo("Registration Successful", success_msg)
    status_label.config(text=f"✓ Employee {first_name} {last_name} registered!", fg="green")

title_label = tk.Label(
    root, 
    text="🏢 Welcome to Employee Registration and Salary Utility System 🏢",
    bg="#2c3e50", 
    fg="white", 
    font=("Arial", 11, "bold"),
    padx=20, 
    pady=15
)
title_label.pack(fill="x", pady=(0, 15))

form_frame = tk.LabelFrame(
    root, 
    text="📝 Employee Registration Form", 
    font=("Arial", 11, "bold"),
    bg="#ffffff",
    fg="#2c3e50", 
    padx=15, 
    pady=15
)
form_frame.pack(fill="x", padx=20, pady=10)

tk.Label(form_frame, text="First Name:", font=("Arial", 10), bg="#ffffff").grid(row=0, column=0, sticky="w", pady=8)
first_name_entry = tk.Entry(form_frame, font=("Arial", 10), width=35)
first_name_entry.grid(row=0, column=1, sticky="w", pady=8, padx=(10, 0))

tk.Label(form_frame, text="Last Name:", font=("Arial", 10), bg="#ffffff").grid(row=1, column=0, sticky="w", pady=8)
last_name_entry = tk.Entry(form_frame, font=("Arial", 10), width=35)
last_name_entry.grid(row=1, column=1, sticky="w", pady=8, padx=(10, 0))

tk.Label(form_frame, text="Email Address:", font=("Arial", 10), bg="#ffffff").grid(row=2, column=0, sticky="w", pady=8)
email_entry = tk.Entry(form_frame, font=("Arial", 10), width=35)
email_entry.grid(row=2, column=1, sticky="w", pady=8, padx=(10, 0))

tk.Label(form_frame, text="Department:", font=("Arial", 10), bg="#ffffff").grid(row=3, column=0, sticky="w", pady=8)
department_combo = ttk.Combobox(
    form_frame, 
    values=["-- Select Department --", "Human Resources", "Information Technology", "Finance", "Marketing", "Development", "Testing"],
    font=("Arial", 10), 
    width=32
)
department_combo.grid(row=3, column=1, sticky="w", pady=8, padx=(10, 0))
department_combo.current(0)

salary_frame = tk.LabelFrame(
    root, 
    text="💰 Salary Utility Calculator", 
    font=("Arial", 11, "bold"),
    bg="#ffffff",
    fg="#2c3e50", 
    padx=15, 
    pady=15
)
salary_frame.pack(fill="x", padx=20, pady=10)

tk.Label(salary_frame, text="Daily Wage (PKR):", font=("Arial", 10), bg="#ffffff").grid(row=0, column=0, sticky="w", pady=8)
daily_wage_entry = tk.Entry(salary_frame, font=("Arial", 10), width=35)
daily_wage_entry.grid(row=0, column=1, sticky="w", pady=8, padx=(10, 0))

tk.Label(salary_frame, text="Working Days:", font=("Arial", 10), bg="#ffffff").grid(row=1, column=0, sticky="w", pady=8)
working_days_entry = tk.Entry(salary_frame, font=("Arial", 10), width=35)
working_days_entry.grid(row=1, column=1, sticky="w", pady=8, padx=(10, 0))

calc_button = tk.Button(
    salary_frame, 
    text="Calculate Salary", 
    command=calculate_salary,
    bg="#3498db", 
    fg="white", 
    font=("Arial", 10, "bold"),
    padx=15, 
    pady=5
)
calc_button.grid(row=2, column=0, columnspan=2, pady=15)

salary_result_label = tk.Label(
    salary_frame, 
    text="Total Salary: -- PKR", 
    font=("Arial", 12, "bold"),
    bg="#ffffff",
    fg="#27ae60"
)
salary_result_label.grid(row=3, column=0, columnspan=2, pady=5)

button_frame = tk.Frame(root, bg="#e8f0fe")
button_frame.pack(pady=20)

submit_btn = tk.Button(
    button_frame, 
    text="✓ Submit Registration", 
    command=submit_registration,
    bg="#2ecc71", 
    fg="white", 
    font=("Arial", 10, "bold"),
    padx=15, 
    pady=8
)
submit_btn.grid(row=0, column=0, padx=8)

clear_btn = tk.Button(
    button_frame, 
    text="🗑 Clear Form", 
    command=clear_form,
    bg="#e67e22", 
    fg="white", 
    font=("Arial", 10, "bold"),
    padx=15, 
    pady=8
)
clear_btn.grid(row=0, column=1, padx=8)

reset_btn = tk.Button(
    button_frame, 
    text="⟳ Reset All", 
    command=reset_all,
    bg="#3498db", 
    fg="white", 
    font=("Arial", 10, "bold"),
    padx=15, 
    pady=8
)
reset_btn.grid(row=0, column=2, padx=8)

exit_btn = tk.Button(
    button_frame, 
    text="✗ Exit", 
    command=exit_system,
    bg="#e74c3c", 
    fg="white", 
    font=("Arial", 10, "bold"),
    padx=15, 
    pady=8
)
exit_btn.grid(row=0, column=3, padx=8)

status_label = tk.Label(
    root, 
    text="Ready", 
    bg="#e8f0fe", 
    fg="green", 
    font=("Arial", 9, "italic")
)
status_label.pack(pady=10)
root.mainloop()