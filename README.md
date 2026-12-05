
# Student Management REST API

## Project Description
This project is a Python REST API developed using Flask and SQLite. It helps manage student records through CRUD operations.

## Technologies Used
- Python
- Flask
- SQLite
- SQL
- REST API

## Features
1. Add Student
2. View All Students
3. View Student by ID
4. Update Student Details
5. Delete Student
6. API Key Authentication
7. Input Validation

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Home |
| POST | /students | Add Student |
| GET | /students | View All Students |
| GET | /students/<id> | View Student |
| PUT | /students/<id> | Update Student |
| DELETE | /students/<id> | Delete Student |

## Authentication
API Key Header: X-API-Key

Demo Key: student123

## Database
SQLite database named students.db.

## Installation
pip install -r requirements.txt

## Run Application
python app.py

## Developer
Python Application Development - Module 05
