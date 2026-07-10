import sqlite3

def connect_db():
    return sqlite3.connect('library.db')


def books_table():
    execute_query(
    '''CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    year INTEGER,
    available INTEGER
);
''')



def add_book():
    title = input('Enter book title: ')
    author = input('Enter book author: ')
    try:
        year = int(input('Enter book year: '))
    except ValueError:
        print('Invalid input')
        return
    try:
        available = int(input('Available copies:'))
        if available < 0 :
            print('Invalid input')
            return

    except ValueError:
        print('Invalid input')
        return

    execute_query(
    '''INSERT INTO books (title, author, year, available)
      values (?, ?, ?,?);''', (title, author, year , available))

    print("Book added successfully.")

def execute_query(query,parameters=()):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute(query, parameters)
    connection.commit()
    connection.close()