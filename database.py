import sqlite3

def connect_db():
    return sqlite3.connect('library.db')


def books_table():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    year INTEGER,
    available INTEGER
);''')
    connection.commit()
    connection.close()



