import sqlite3

def connect_db():
    return sqlite3.connect('library1.db')