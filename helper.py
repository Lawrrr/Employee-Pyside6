import os
import random
from faker import Faker
import pandas as pd
from PySide6.QtWidgets import QMessageBox, QFileDialog
from datetime import date

def select_folder(self):
    self.folder_path = ""
    folder = QFileDialog.getExistingDirectory(self, "Select Folder")
    if folder:
        self.folder_path = folder
        self.message_label.setText(f"Selected Folder: {folder}")

def generate_data(self):
    try:
        self.data = None
        num_of_employees = int(self.employee_input.text())
        if num_of_employees <= 0:
            raise ValueError("Number must be positive.")
    except ValueError:
        QMessageBox.warning(self, "Invalid Input", "Please enter a valid number of employees.")
        return

    fake = Faker()
    departments = ["IT", "HR", "Operations", "Administration", "Finance"]
    employees = []
    for i in range(0, num_of_employees):
        employees.append({
            "emp_id": 1000 + i + 1,
            "full_name": fake.name(),
            "department": random.choice(departments),
            "salary": random.randint(25000, 120000),
            "hire_date": fake.date_between(start_date=date(2020, 1, 1), end_date="today")
        })

    self.data = pd.DataFrame(employees)
    
    self.message_label.setText(f"Generated data for {num_of_employees} employees.")
    self.export_button.setEnabled(True)

def export_excel(self):
    if self.data is None:
        QMessageBox.warning(self, "No Data", "Please generate data first.")
        return
    if not self.folder_path:
        QMessageBox.warning(self, "No Folder", "Please select a folder first.")
        return

    file_path = os.path.join(self.folder_path, "Employees.xlsx")
    df = pd.DataFrame(self.data)
    df.to_excel(file_path, sheet_name="Employees", index=False)

    self.message_label.setText("File Generated")
    QMessageBox.information(self, "Success", f"File saved at:\n{file_path}")