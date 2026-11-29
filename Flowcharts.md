# Flowcharts - OOP Student Academic Management System

## 1. Add Student
```mermaid
graph TD
    A([Start]) --> B[/Input Roll No, Name, Dept/]
    B --> C{Roll No already exists?}
    C -- Yes --> D[/Raise ValueError/]
    C -- No --> E[Create Student Object & Store]
    E --> F([Stop])
    D --> F
```

## 2. Search Student
```mermaid
graph TD
    A([Start]) --> B[/Input Roll No/]
    B --> C{Roll No found?}
    C -- No --> D[/Raise KeyError/]
    C -- Yes --> E[Compute Average, Grade & Attendance]
    E --> F[/Display Student Report/]
    F --> G([Stop])
    D --> G
```

## 3. Calculate Grades
```mermaid
graph TD
    A([Start]) --> B[Compute Average Marks]
    B --> C{Avg >= 90?}
    C -- Yes --> D[Grade A+]
    C -- No --> E{Avg >= 80?}
    E -- Yes --> F[Grade A]
    E -- No --> G{Avg >= 70?}
    G -- Yes --> H[Grade B]
    G -- No --> I{Avg >= 60?}
    I -- Yes --> J[Grade C]
    I -- No --> K{Avg >= 50?}
    K -- Yes --> L[Grade D]
    K -- No --> M[Grade F]
    D --> N([Stop])
    F --> N
    H --> N
    J --> N
    L --> N
    M --> N
```

## 4. Attendance Tracking
```mermaid
graph TD
    A([Start]) --> B[/Input Roll No, Subject, Attendance %/]
    B --> C{Student & Subject valid?}
    C -- No --> D[/Raise KeyError/]
    C -- Yes --> E{0 <= Attendance <= 100?}
    E -- No --> F[/Raise ValueError/]
    E -- Yes --> G[Store Attendance & Recalculate Avg]
    G --> H([Stop])
    D --> H
    F --> H
```