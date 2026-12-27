# Student Management System

## Project Overview

A Python-based Student Management System developed using Object-Oriented Programming (OOP), Unit Testing, and REST API principles.

## Assignment 1 – Mapping Design to Code

The student class diagram was implemented in Python using the following classes:

- Student
- Instructor
- Course
- Enrollment

The system supports student management, course enrollment, and course capacity management.

## Assignment 2 – Test Case Development

Unit tests were developed using Python's unittest framework to verify the functionality of the Student class.

The test cases include:

- Student creation
- Course enrollment
- Retrieving enrolled courses
- Duplicate enrollment prevention
- Course capacity validation

Test case documentation and previous test results are available in TEST_CASES.md and TEST_RESULTS.txt.

## Assignment 3 – REST API Development

A simple REST API was developed using Flask to manage student information through HTTP methods.

### API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | /students | Retrieve all students |
| GET | /students/101 | Retrieve a specific student |
| POST | /students | Create a new student |
| PUT | /students/101 | Update student information |
| DELETE | /students/101 | Delete a student |

The API uses JSON for data exchange. Student records are stored in memory during server execution.

## Technologies Used

- Python 3.13
- Object-Oriented Programming
- Flask
- REST API
- HTTP Methods
- JSON
- unittest
- GitHub

## Installation

Install the required dependencies:

    py -3.13 -m pip install -r requirements.txt

## Running the API

Start the Flask server:

    py -3.13 api.py

Access the API at:

http://127.0.0.1:5000/students

## Running Tests

Run all unit and API tests:

    py -3.13 -m unittest discover -s tests -v

The project includes 16 planned automated tests covering model functionality, student operations, and API endpoints.

## Project Structure

    student-management-system/
    ├── student_management/
    │   ├── __init__.py
    │   └── models.py
    ├── tests/
    │   ├── test_models.py
    │   ├── test_student.py
    │   └── test_api.py
    ├── api.py
    ├── main.py
    ├── requirements.txt
    ├── TEST_CASES.md
    ├── TEST_RESULTS.txt
    ├── .gitignore
    └── README.md

## Conclusion

This project demonstrates the development of a software system from class diagram implementation to unit testing and REST API integration.

## Assignment 4 – GUI Development

A graphical user interface (GUI) was developed using Python Tkinter for the Student class.

### GUI Features

- Add Student: Add a new student.
- Update Student: Update existing student information.
- Delete Student: Remove a student.
- Clear Fields: Clear all input fields.
- Student List: Display registered students.

### Running the GUI

Run the following command:

```bash
py -3.13 gui.py
```

The GUI allows users to manage student information through a simple graphical interface.

**Note:** Student records are stored in memory and are not permanently saved after the application is closed.
