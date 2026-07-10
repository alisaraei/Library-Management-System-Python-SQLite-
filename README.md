# Library Management System

A command-line Library Management System built with **Python** and **SQLite**.

This project is part of my journey toward becoming a **Data Engineer**. It focuses on working with relational databases, SQL, CRUD operations, and clean Python code.

---

## Features

- Add a new book
- Show all books
- Search books
- Update book information
- Delete a book
- Borrow a book
- Return a book

---

## Technologies

- Python 3
- SQLite3
- SQL
- Git & GitHub

---

## Project Structure

```
Library-Management-System/
│
├── main.py
├── database.py
├── library.db
├── README.md
└── .gitignore
```

---

## Database Schema

### Books

| Column | Type |
|---------|------|
| id | INTEGER PRIMARY KEY |
| title | TEXT |
| author | TEXT |
| year | INTEGER |
|available | INTEGER | Number of available copies

---

## Learning Goals

- Practice SQL CRUD operations
- Learn SQLite integration with Python
- Improve Python programming skills
- Build a clean command-line application
- Prepare for Data Engineering projects

---

##  Future Improvements

- Multiple users
- Borrow history
- Categories
- Due dates
- Fine calculation
- Export data to CSV
- REST API version

---

## ▶️ Run

```bash
git clone <repository-url>
cd Library-Management-System
python main.py
```



##  Author

Ali Saraei

GitHub:
https://github.com/alisaraei