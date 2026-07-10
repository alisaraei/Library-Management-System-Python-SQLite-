import sqlite3

def connect_db():
    return sqlite3.connect('library.db')

def books_table():
    execute_query(
    '''CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year INTEGER NOT NULL,
    available INTEGER NOT NULL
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

def show_books():
    rows = fetch_books()
    print('-' * 40)
    for row in rows:
        if row[4] != 0 :
            status = "available"
        else:
            status = "out of Stock"
        print(f" ID       : {row[0]}")
        print(f"Title     : {row[1]}")
        print(f"Author    : {row[2]}")
        print(f"year      : {row[3]}")
        print(f"Available : {row[4]}")
        print(f"Status    : {status}")
        print('-'*40)

def search_book():
    title = input('Enter book title: ')
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM books WHERE title = ?', (title,))
    rows = cursor.fetchall()
    if rows == []:
        print('Book not found')
        return
    cursor.close()
    connection.close()
    print('-' * 40)
    for row in rows:
        if row[4] != 0 :
            status = "available"
        else:
            status = "out of Stock"
        print(f" ID       : {row[0]}")
        print(f"Title     : {row[1]}")
        print(f"Author    : {row[2]}")
        print(f"year      : {row[3]}")
        print(f"Available : {row[4]}")
        print(f"Status    : {status}")
        print('-'*40)


def update_book():
    show_books()
    book_id = input('Enter book id you want to update: ')
    title = input('Enter now title: ')
    author = input('Enter now author: ')
    try:
        year = int(input('Enter now year: '))
    except ValueError:
        print('Invalid input')
        return
    try:
        available = int(input('now Available copies:'))
        if available < 0 :
            print('Invalid input')
            return
    except ValueError:
        print('Invalid input')
        return
    execute_query(
        '''UPDATE books SET title = ?, author = ?, year = ? , available = ? WHERE id = ?;''' ,
        (title, author, year , available, book_id))
    print("Book updated successfully.")

def fetch_books():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM books')
    rows = cursor.fetchall()
    cursor.close()
    connection.close()
    return rows

def delete_book():
    show_books()
    book_id = input('Enter book id you want to delete: ')
    execute_query('DELETE FROM books WHERE id = ?', (book_id,))
    print('Book deleted successfully.')

def borrow_book():
    show_books()
    book_id = input('Enter book id you want to borrow: ')
    execute_query(
        '''UPDATE books SET  available = available-1 WHERE id = ? AND available>0 ;''' ,
        (book_id ,))
    print('Book borrowed successfully.')

def return_book():
    show_books()
    book_id = input('Enter book id you want to borrow: ')
    execute_query(
        '''UPDATE books SET  available = available+1 WHERE id = ? ;''' ,
        (book_id ,))
    print("Book returned successfully.")


def execute_query(query,parameters=()):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute(query, parameters)
    connection.commit()
    connection.close()