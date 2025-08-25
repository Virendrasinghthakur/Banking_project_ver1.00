import json
import os
from database import Load, Save


class Employee:
    def __init__(self, db='employee.json'):
        self.db = db
        self.loader = Load()
        self.saver = Save()
        self.employees = self.load_data()

    def load_data(self):
        if os.path.exists(self.db):
            with open(self.db, "r") as f:
                try:
                    return json.load(f)
                except json.JSONDecodeError:
                    return []
        return []

    def save_data(self):
        with open(self.db, 'w') as file:
            json.dump(self.employees, file, indent=4)

    def generate_id(self):
        if not self.employees:
            return 1
        last_id = self.employees[-1]['Employee_id']
        return last_id + 1

    def create_profile(self, name, adhar, pan, phone_no, email, address, designation, branch, date_of_join):
        emp_id = self.generate_id()
        profile = {
            'Employee_id': emp_id,
            'name': name,
            'adhar': adhar,
            'pan': pan,
            'phone_no': phone_no,
            'email': email,
            'address': address,
            'designation': designation,
            'Branch': branch,
            'date_of_joining': date_of_join,
            'status': 'active'
        }

        self.employees.append(profile)
        self.save_data()
        return f'Employee profile created successfully with ID: {emp_id}'

    def update_profile(self, emp_id, field, value):
        for employee in self.employees:
            if employee['Employee_id'] == emp_id:
                if field in employee:
                    employee[field] = value
                    self.save_data()
                    return 'Profile updated successfully'
                else:
                    return "Invalid field"
        return 'No employee found with this ID'

    def view_profile(self, emp_id):
        for employee in self.employees:
            if employee['Employee_id'] == emp_id:
                return employee
        return 'No employee found with this ID'

    def delete_profile(self, emp_id):
        for employee in self.employees:
            if employee['Employee_id'] == emp_id:
                self.employees.remove(employee)  # Fixed: was self.employee
                self.save_data()
                return 'Employee deleted successfully'
        return 'No employee found with provided ID'

