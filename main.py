import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton,
    QLabel
)
from PySide6.QtCore import Qt
import pandas as pd
from helper import generate_data, export_excel, select_folder

class EmployeeDataApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Employee Data Generator")
        self.setGeometry(200, 200, 400, 250)

        self.layout = QVBoxLayout()

        # Input field for number of employees
        self.employee_input = QLineEdit()
        self.employee_input.setPlaceholderText("Enter number of employees")
        self.layout.addWidget(self.employee_input)

        # Button to select folder
        self.folder_button = QPushButton("Select Folder")
        self.folder_button.clicked.connect(lambda: select_folder(self))
        self.layout.addWidget(self.folder_button)

        # Button to generate data
        self.generate_button = QPushButton("Generate Data")
        self.generate_button.clicked.connect(lambda: generate_data(self))
        self.layout.addWidget(self.generate_button)

        # Button to export Excel
        self.export_button = QPushButton("Export to Excel")
        self.export_button.clicked.connect(lambda: export_excel(self))
        self.export_button.setEnabled(False)
        self.layout.addWidget(self.export_button)

        # Label for messages
        self.message_label = QLabel("")
        self.message_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.layout.addWidget(self.message_label)

        self.setLayout(self.layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = EmployeeDataApp()
    window.show()
    sys.exit(app.exec())
