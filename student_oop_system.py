from abc import ABC, abstractmethod
import csv
import os
from datetime import datetime
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STUDENTS_CSV = os.path.join(BASE_DIR, "students.csv")
MARKS_CSV = os.path.join(BASE_DIR, "marks.csv")
ATTENDANCE_CSV = os.path.join(BASE_DIR, "attendance.csv")
class AcademicEntity(ABC):
    @abstractmethod
    def display_report(self):
        pass
class Person(AcademicEntity):
    def __init__(self, name, department):
        self._name = name.strip()
        self._department = department.strip()
    @property
    def name(self):
        return self._name
    @property
    def department(self):
        return self._department
    def display_report(self):
        return f"Name: {self._name} | Department: {self._department}"
class Subject:
    def __init__(self, code, title, credits=4):
        self.code = code.strip()
        self.title = title.strip()
        self.credits = int(credits)
    def __str__(self):
        return f"{self.code} - {self.title} ({self.credits} cr)"
class AttendanceRecord:
    def __init__(self):
        self._records = {}
    def mark_attendance(self, subject_code, percentage):
        val = float(percentage)
        if val < 0 or val > 100:
            raise ValueError(f"Invalid attendance {val}%. Must be between 0 and 100.")
        self._records[subject_code] = round(val, 2)
    def get_attendance(self, subject_code):
        return self._records.get(subject_code, 0.0)
    def average_attendance(self):
        if not self._records:
            return 0.0
        return round(sum(self._records.values()) / len(self._records), 2)
    def all_records(self):
        return dict(self._records)
class Examination:
    def __init__(self):
        self._marks = {}
    def set_mark(self, subject_code, score):
        val = float(score)
        if val < 0 or val > 100:
            raise ValueError(f"Invalid mark {val}. Must be between 0 and 100.")
        self._marks[subject_code] = round(val, 2)
    def get_mark(self, subject_code):
        return self._marks.get(subject_code, 0.0)
    def calculate_average(self):
        if not self._marks:
            return 0.0
        return round(sum(self._marks.values()) / len(self._marks), 2)
    def calculate_grade(self):
        avg = self.calculate_average()
        if avg >= 90:
            return "A+"
        elif avg >= 80:
            return "A"
        elif avg >= 70:
            return "B"
        elif avg >= 60:
            return "C"
        elif avg >= 50:
            return "D"
        return "F"
    def all_marks(self):
        return dict(self._marks)
class Student(Person):
    def __init__(self, roll_number, name, department):
        super().__init__(name, department)
        roll = roll_number.strip()
        if not roll:
            raise ValueError("Roll number cannot be empty.")
        self.__roll_number = roll
        self.subjects = {}
        self.examination = Examination()
        self.attendance = AttendanceRecord()
    @property
    def roll_number(self):
        return self.__roll_number
    def enroll_subject(self, subject):
        self.subjects[subject.code] = subject
    def enter_mark(self, subject_code, score):
        if subject_code not in self.subjects:
            raise KeyError(f"Subject '{subject_code}' not enrolled for roll '{self.__roll_number}'.")
        self.examination.set_mark(subject_code, score)
    def record_attendance(self, subject_code, percentage):
        if subject_code not in self.subjects:
            raise KeyError(f"Subject '{subject_code}' not enrolled for roll '{self.__roll_number}'.")
        self.attendance.mark_attendance(subject_code, percentage)
    def calculate_average(self):
        return self.examination.calculate_average()
    def display_report(self):
        avg = self.examination.calculate_average()
        grade = self.examination.calculate_grade()
        att_avg = self.attendance.average_attendance()
        lines = [
            f"Roll No: {self.__roll_number} | Name: {self._name} | Dept: {self._department}",
            f"Average Marks: {avg} | Grade: {grade} | Average Attendance: {att_avg}%"
        ]
        for code, subj in self.subjects.items():
            mk = self.examination.get_mark(code)
            att = self.attendance.get_attendance(code)
            lines.append(f"  - {subj}: Marks={mk}/100, Attendance={att}%")
        return "\n".join(lines)
class AcademicSystem:
    def __init__(self):
        self._students = {}
    def add_student(self, roll_number, name, department):
        roll = roll_number.strip()
        if roll in self._students:
            raise ValueError(f"Student with roll number '{roll}' already exists.")
        student = Student(roll, name, department)
        self._students[roll] = student
        print(f"Added student '{student.name}' (Roll: {roll}).")
    def search_student(self, roll_number):
        roll = roll_number.strip()
        if roll not in self._students:
            raise KeyError(f"No student found with roll number '{roll}'.")
        return self._students[roll]
    def update_student(self, roll_number, name=None, department=None):
        student = self.search_student(roll_number)
        if name and name.strip():
            student._name = name.strip()
        if department and department.strip():
            student._department = department.strip()
        print(f"Updated details for roll number '{student.roll_number}'.")
    def delete_student(self, roll_number):
        roll = roll_number.strip()
        if roll not in self._students:
            raise KeyError(f"Cannot delete. Roll number '{roll}' not found.")
        del self._students[roll]
        print(f"Deleted student with roll number '{roll}'.")
    def add_marks_for_student(self, roll_number, subject_code, title, marks, attendance_pct):
        student = self.search_student(roll_number)
        code = subject_code.strip().upper()
        if not code:
            raise ValueError("Subject code cannot be empty.")
        if code not in student.subjects:
            student.enroll_subject(Subject(code, title.strip() or code))
        student.enter_mark(code, marks)
        student.record_attendance(code, attendance_pct)
        print(f"Recorded marks ({marks}) and attendance ({attendance_pct}%) for {code}.")
    def generate_report_file(self, roll_number):
        student = self.search_student(roll_number)
        report_file = os.path.join(BASE_DIR, f"report_{student.roll_number}.txt")
        header = [
            "SANJIVANI UNIVERSITY - OOP ACADEMIC REPORT",
            f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            student.display_report()
        ]
        with open(report_file, "w", encoding="utf-8") as f:
            f.write("\n".join(header) + "\n")
        print(f"Saved report to {report_file}")
    def save_to_files(self):
        with open(STUDENTS_CSV, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["roll_number", "name", "department"])
            for s in self._students.values():
                writer.writerow([s.roll_number, s.name, s.department])
        with open(MARKS_CSV, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["roll_number", "subject_code", "subject_title", "marks"])
            for s in self._students.values():
                for code, subj in s.subjects.items():
                    writer.writerow([s.roll_number, code, subj.title, s.examination.get_mark(code)])
        with open(ATTENDANCE_CSV, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["roll_number", "subject_code", "attendance"])
            for s in self._students.values():
                for code in s.subjects:
                    writer.writerow([s.roll_number, code, s.attendance.get_attendance(code)])
        print("Saved students.csv, marks.csv, and attendance.csv.")
    def load_from_files(self):
        if not os.path.exists(STUDENTS_CSV):
            raise FileNotFoundError(f"'{STUDENTS_CSV}' not found.")
        loaded_students = {}
        with open(STUDENTS_CSV, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                st = Student(row["roll_number"], row["name"], row["department"])
                loaded_students[st.roll_number] = st
        if os.path.exists(MARKS_CSV):
            with open(MARKS_CSV, "r", newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    roll = row["roll_number"]
                    if roll in loaded_students:
                        code = row["subject_code"]
                        loaded_students[roll].enroll_subject(Subject(code, row["subject_title"]))
                        loaded_students[roll].enter_mark(code, float(row["marks"]))
        if os.path.exists(ATTENDANCE_CSV):
            with open(ATTENDANCE_CSV, "r", newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    roll = row["roll_number"]
                    if roll in loaded_students:
                        code = row["subject_code"]
                        if code not in loaded_students[roll].subjects:
                            loaded_students[roll].enroll_subject(Subject(code, code))
                        loaded_students[roll].record_attendance(code, float(row["attendance"]))
        self._students = loaded_students
        print(f"Loaded {len(self._students)} student record(s) from CSV files.")
def print_polymorphic_summary(entity):
    print(entity.display_report())
def main():
    system = AcademicSystem()
    try:
        system.load_from_files()
    except FileNotFoundError:
        print("No CSV files found yet. Starting fresh.")
    except Exception as e:
        print(f"Load warning: {e}")
    while True:
        print("\nStudent Academic Management System (OOP)")
        print("1. Add Student")
        print("2. Search Student & View Report")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Enter Marks & Attendance")
        print("6. Generate Report File (.txt)")
        print("7. Save All to CSV")
        print("8. Load All from CSV")
        print("9. Exit")
        choice = input("Enter choice (1-9): ").strip()
        try:
            if choice == "1":
                system.add_student(
                    input("Roll Number: "),
                    input("Name: "),
                    input("Department: ")
                )
            elif choice == "2":
                st = system.search_student(input("Roll Number to search: "))
                print_polymorphic_summary(st)
            elif choice == "3":
                roll = input("Roll Number to update: ")
                name = input("New Name (leave blank to keep): ")
                dept = input("New Department (leave blank to keep): ")
                system.update_student(roll, name or None, dept or None)
            elif choice == "4":
                system.delete_student(input("Roll Number to delete: "))
            elif choice == "5":
                roll = input("Roll Number: ")
                code = input("Subject Code (e.g. CS101): ")
                title = input("Subject Title: ")
                marks = input("Marks (0-100): ")
                att = input("Attendance % (0-100): ")
                system.add_marks_for_student(roll, code, title, marks, att)
            elif choice == "6":
                system.generate_report_file(input("Roll Number for report: "))
            elif choice == "7":
                system.save_to_files()
            elif choice == "8":
                system.load_from_files()
            elif choice == "9":
                system.save_to_files()
                print("Exiting.")
                break
            else:
                print("Enter a choice from 1 to 9.")
        except (ValueError, KeyError, FileNotFoundError, OSError) as err:
            print(f"Error: {err}")
        except Exception as unexpected:
            print(f"Unexpected error: {unexpected}")
if __name__ == "__main__":
    main()