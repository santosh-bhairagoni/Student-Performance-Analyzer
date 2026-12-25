# Student Performance Analyzer

## About the Project

Student Performance Analyzer is a beginner-friendly Python console application that helps manage student records and analyze their academic performance.

It allows users to add, view, update, and delete student details. It also evaluates academic performance using CGPA, attendance percentage, and daily study hours.

Student records are stored in a text file so that data remains available even after closing the program.

## Features

- Add new student records.
- View all student records.
- Calculate student performance.
- Generate improvement suggestions.
- Update existing student details.
- Delete student records with confirmation.
- View overall performance summary.
- Validate user inputs.
- Store and retrieve records using file handling.
- Prevent duplicate student IDs.

## Technologies Used

- Python
- File Handling
- Lists and Dictionaries
- Functions
- Exception Handling
- Conditional Statements and Loops

## Student Details Stored

The application stores the following information:

- Name
- Student ID
- Age
- Attendance Percentage
- Study Hours per Day
- Previous Semester CGPA

## How to Run

1. Install Python on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Run the Python program:

```bash
python main.py
```

Replace `main.py` with your actual Python filename if it is different.

## Data Storage

The application uses a text file named `1.txt` to store student records.

- New records are appended to the file.
- Updated records are saved.
- Deleted records are removed from the stored data.
- Existing records are loaded when the program starts.

## Project Structure

```text
Student-Performance-Analyzer/
│
├── main.py
├── 1.txt
└── README.md
```

`1.txt` is created automatically when student records are saved. It may not exist in a fresh copy of the project.

## Learning Outcomes

Through this project, I practised:

- Writing Python functions.
- Working with lists and dictionaries.
- Applying input validation.
- Handling exceptions.
- Reading and writing files.
- Implementing CRUD operations (Create, Read, Update, Delete).
- Performing basic calculations and data analysis.

## Future Improvements

- Add a graphical user interface.
- Use a database instead of a text file.
- Generate detailed student performance reports.

## Author

Bhairagoni Santosh

B.Tech – Artificial Intelligence and Machine Learning