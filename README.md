# Student Management API

A practice Flask-based REST API for managing student records including marks and automatic grade calculation.

## Overview

This is a **practice project** designed to demonstrate fundamental CRUD operations and REST API concepts using Flask. The Student Management API allows you to manage student data with marks and automatically calculated grades.

## Features

- ✅ **Add Students** - Add single or multiple student records
- ✅ **Get All Students** - Retrieve all student records
- ✅ **Get Individual Student** - Fetch specific student data
- ✅ **Update Marks** - Update student marks and recalculate grades
- ✅ **Delete Student** - Remove student records
- ✅ **Automatic Grading** - Grades are automatically calculated based on marks

## Grading System

| Marks Range | Grade |
|------------|-------|
| > 90      | A     |
| > 80      | B     |
| > 70      | C     |
| > 60      | D     |
| > 34      | E     |
| ≤ 34      | FAIL  |

## API Endpoints

### 1. Add Student(s)
- **Method:** `POST`
- **Route:** `/students`
- **Request Body:**
  ```json
  {
    "name": "John",
    "marks": 85
  }
  ```
- **Response:**
  ```json
  {
    "status": "sucessus",
    "added": 1
  }
  ```

### 2. Get All Students
- **Method:** `GET`
- **Route:** `/students`
- **Response:**
  ```json
  {
    "Total": 2,
    "data": {
      "John": {"marks": 85, "grade": "B"},
      "Jane": {"marks": 92, "grade": "A"}
    }
  }
  ```

### 3. Get Single Student
- **Method:** `GET`
- **Route:** `/students/<name>`
- **Response:**
  ```json
  {
    "John": {"marks": 85, "grade": "B"}
  }
  ```

### 4. Update Student Marks
- **Method:** `PUT`
- **Route:** `/students/<name>/<newmarks>`
- **Response:**
  ```json
  {
    "status": "updated"
  }
  ```

### 5. Delete Student
- **Method:** `DELETE`
- **Route:** `/students/<name>`
- **Response:**
  ```json
  {
    "status": "deleted"
  }
  ```

## Installation

1. Clone the repository
2. Install Flask:
   ```bash
   pip install flask
   ```

## Usage

Run the application:
```bash
python student_managmentAPI.py
```

The API will be available at `http://localhost:5000`

## Testing with cURL

```bash
# Add a student
curl -X POST http://localhost:5000/students \
  -H "Content-Type: application/json" \
  -d '{"name": "John", "marks": 85}'

# Get all students
curl http://localhost:5000/students

# Get specific student
curl http://localhost:5000/students/John

# Update marks
curl -X PUT http://localhost:5000/students/John/92

# Delete student
curl -X DELETE http://localhost:5000/students/John
```

## Notes

- This is a **practice project** for learning REST API concepts
- Student data is stored in memory and will be lost when the server restarts
- For production use, integrate with a database (e.g., SQLite, PostgreSQL)
- The current implementation stores student data in a simple dictionary

## Learning Concepts

- RESTful API design
- Flask routing and HTTP methods (GET, POST, PUT, DELETE)
- JSON request/response handling
- Dynamic URL parameters
- Basic data validation

## Future Enhancements

- Database integration (SQLite/PostgreSQL)
- User authentication
- Input validation and error handling
- Logging
- Unit tests
- Pagination for large datasets

## License

This is a practice project for educational purposes.

---

**Note:** This project is meant for learning and practice. It demonstrates basic API concepts and should not be used in production without proper enhancements like database integration, authentication, and error handling.
