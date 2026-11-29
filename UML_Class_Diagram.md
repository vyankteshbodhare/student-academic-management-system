# UML Class Diagram

```mermaid
classDiagram
    class AcademicEntity {
        <<abstract>>
        +display_report()*
    }
    class Person {
        -_name: str
        -_department: str
        +name: str
        +department: str
        +display_report()
    }
    class Student {
        -__roll_number: str
        +subjects: dict
        +examination: Examination
        +attendance: AttendanceRecord
        +roll_number: str
        +enroll_subject(subject)
        +enter_mark(code, score)
        +record_attendance(code, pct)
        +calculate_average()
        +display_report()
    }
    class Subject {
        +code: str
        +title: str
        +credits: int
    }
    class AttendanceRecord {
        -_records: dict
        +mark_attendance(code, pct)
        +average_attendance()
    }
    class Examination {
        -_marks: dict
        +set_mark(code, score)
        +calculate_average()
        +calculate_grade()
    }
    class AcademicSystem {
        -_students: dict
        +add_student(roll, name, dept)
        +search_student(roll)
        +update_student(roll, name, dept)
        +delete_student(roll)
        +generate_report_file(roll)
        +save_to_files()
        +load_from_files()
    }

    AcademicEntity <|-- Person
    Person <|-- Student
    Student "1" --> "*" Subject
    Student "1" --> "1" Examination
    Student "1" --> "1" AttendanceRecord
    AcademicSystem "1" --> "*" Student
```