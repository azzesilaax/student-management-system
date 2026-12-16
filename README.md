# Student Management System

A small Python object-oriented programming project based on a self-designed UML class diagram.

## Features
- Create students, instructors, and courses.
- Assign courses to instructors.
- Enroll students in courses.
- Prevent duplicate enrollment.
- Enforce course capacity.
- Cancel an enrollment.
- Check available seats.

## UML Class Diagram

```mermaid
classDiagram
    class Student {
        +int student_id
        +str name
        +str email
        +list enrollments
        +enroll(course)
        +get_courses()
    }

    class Instructor {
        +int instructor_id
        +str name
        +str email
        +list courses
        +assign_course(course)
    }

    class Course {
        +str course_id
        +str title
        +int capacity
        +Instructor instructor
        +list enrollments
        +add_enrollment(enrollment)
        +get_students()
        +available_seats()
    }

    class Enrollment {
        +Student student
        +Course course
        +str status
        +cancel()
    }

    Student "1" --> "0..*" Enrollment : has
    Course "1" --> "0..*" Enrollment : contains
    Instructor "1" --> "0..*" Course : teaches
```

## Project structure

```text
student_management_system/
├── student_management/
│   ├── __init__.py
│   └── models.py
├── tests/
│   └── test_models.py
├── main.py
├── README.md
└── requirements.txt
```

## Requirements
- Python 3.10 or newer
- Flask (for the API; install using requirements.txt)

## Run the project

From the project folder:

```bash
python main.py
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Student implementation class — testing assignment

See [TEST_CASES.md](TEST_CASES.md) for five documented test cases and [TEST_RESULTS.txt](TEST_RESULTS.txt) for execution results. The new tests are in `tests/test_student.py`.

Run the student-specific tests:

```bash
python -m unittest discover -s tests -p test_student.py -v
```

## Student HTTP API assignment

The API uses the existing Student dataclass from `student_management/models.py`.
Records are stored in memory and reset when the server restarts. No database or authentication is included; this is a local educational API.

```powershell
py -3.13 -m pip install -r requirements.txt
py -3.13 api.py
```

Base URL: `http://127.0.0.1:5000`

| Method | Endpoint | Success status |
|---|---|---|
| GET | /students | 200 |
| GET | /students/101 | 200 |
| POST | /students | 201 |
| PUT | /students/101 | 200 |
| DELETE | /students/101 | 204 |

POST example: `{"student_id":101,"name":"Ali","email":"ali@example.com"}`.
PUT example: `{"name":"Ayse","email":"ayse@example.com"}`.
Invalid input returns 400, missing students 404, and duplicate IDs 409.

In a second PowerShell terminal, run these requests in order:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:5000/students -ContentType 'application/json' -Body '{"student_id":101,"name":"Ali","email":"ali@example.com"}'
Invoke-RestMethod -Method Get -Uri http://127.0.0.1:5000/students
Invoke-RestMethod -Method Put -Uri http://127.0.0.1:5000/students/101 -ContentType 'application/json' -Body '{"name":"Ayse","email":"ayse@example.com"}'
Invoke-RestMethod -Method Delete -Uri http://127.0.0.1:5000/students/101
```

Run API tests: `py -3.13 -m unittest discover -s tests -p test_api.py -v`.
The seven API tests cover CRUD, duplicate IDs, invalid input and missing records.
