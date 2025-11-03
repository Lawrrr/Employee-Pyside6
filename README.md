# 🧩 Employee Data Generator (PySide6 + Faker)

A simple Python desktop app built with **PySide6**, **Faker**, and **pandas** that generates random employee data and exports it to an Excel file.  
Perfect for testing, demos, or learning how to build GUI apps with PySide6.

---

## ✨ Features

- ✅ Enter the number of employees to generate
- ✅ Randomly generates:
  - Full name (via Faker)
  - Department (`IT`, `HR`, `Operations`, `Administration`, `Finance`)
  - Salary (25,000 – 120,000)
  - Hire Date (between **2020-01-01** and **Today**)
- ✅ Export the generated data to **Excel (.xlsx)**
- ✅ Clean and responsive PySide6 interface
- ✅ Displays message status (“File Generated”)

---

## 🖥️ User Interface Overview

**Main window includes:**

- A text field to enter number of employees
- A button to select the output folder
- A button to generate fake data
- A button to export to Excel
- A label area that displays status messages

---

## 🧱 Project Structure

```
employee-data-generator/
│
├── main.py          # Main GUI application (PySide6)
├── helper.py        # Data generation logic (Faker + pandas)
├── requirements.txt # List of required Python packages
└── README.md        # Documentation file
```

---

## ⚙️ Installation & Setup

### 1. Clone this repository

```bash
git clone https://github.com/yourusername/employee-data-generator.git
cd employee-data-generator
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
# Activate it:
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run the App

```bash
python main.py
```

### Steps:

1. Enter the **number of employees** you want to generate.
2. Click **“Select Folder”** to choose where the Excel file will be saved.
3. Click **“Generate Data”** to create fake employee data.
4. Click **“Export to Excel”** to save it as `Employees.xlsx`.
5. The message label will show **“File Generated”** when done.

---

## 🧩 Example Output

| emp_id | full_name      | department | salary | hire_date  |
| ------ | -------------- | ---------- | ------ | ---------- |
| 1001   | Maria Mendoza  | HR         | 75900  | 2021-06-14 |
| 1002   | James Torres   | IT         | 102300 | 2023-03-11 |
| 1003   | Patricia Gomez | Finance    | 65000  | 2020-11-27 |

Generated Excel file example:  
`C:\Users\<YourName>\Documents\Employees.xlsx`

---

## 🧠 How It Works

- **PySide6**: Handles the graphical user interface (buttons, input fields, labels).
- **Faker**: Generates realistic fake names and hire dates.
- **random**: Randomly selects departments and salaries.
- **pandas**: Creates the employee data table and handles Excel export.
- **openpyxl**: Required by pandas to write `.xlsx` files.

---

## 📦 Requirements

- Python **3.8+**
- [PySide6](https://pypi.org/project/PySide6/)
- [Faker](https://pypi.org/project/Faker/)
- [pandas](https://pypi.org/project/pandas/)
- [openpyxl](https://pypi.org/project/openpyxl/)

---
