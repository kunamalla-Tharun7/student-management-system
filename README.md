
# Student Management System

A Student Management System developed using Python, FastAPI, Streamlit, and MySQL. This application allows users to manage student records through a simple web interface.

## Features

- View all students
- Get student details by ID
- Add new students
- Update student information
- Delete student records
- REST API integration
- Input validation using Pydantic
- MySQL database connectivity
- Streamlit sidebar navigation

## Technologies Used

- Python
- FastAPI
- Streamlit
- MySQL
- MySQL Connector/Python
- Pydantic
- Requests
- Uvicorn
- Git and GitHub

## Project Structure

```text
student_management_system/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── schemas.py
│   └── crud.py
│
├── frontend/
│   └── app.py
│
├── .env
├── .gitignore
└── requirements.txt
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/student-management-system.git
```

### 2. Navigate to the project folder

```bash
cd student-management-system
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```bash
venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL

Create a database and students table:

```sql
CREATE DATABASE student_db;

USE student_db;

CREATE TABLE students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    branch VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 7. Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=YOUR_MYSQL_PASSWORD
DB_NAME=student_db
```

Replace `YOUR_MYSQL_PASSWORD` with your local MySQL password.

**Important:** Never upload your `.env` file to GitHub.

## Running the Application

### Start the FastAPI backend

Open a terminal:

```bash
cd backend
uvicorn main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

### Start the Streamlit frontend

Open another terminal from the project root:

```bash
streamlit run frontend/app.py
```

The application will open in your browser.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check backend |
| GET | `/students` | Get all students |
| GET | `/students/{id}` | Get student by ID |
| POST | `/students` | Add a student |
| PUT | `/students/{id}` | Update student |
| DELETE | `/students/{id}` | Delete student |

## Learning Outcomes

- Developed REST APIs using FastAPI.
- Connected Python applications with MySQL.
- Implemented CRUD operations.
- Used Pydantic for request validation.
- Integrated Streamlit with FastAPI using Requests.
- Managed project versions using Git and GitHub.

## Author

Python Developer | Aspiring Software Developer

