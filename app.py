from flask import Flask
import sqlite3


def connect_db():
    db = sqlite3.connect('my_db.db')
    return db

db = connect_db()
db.execute('''
CREATE TABLE IF NOT EXISTS products(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT NOT NULL,
price INTEGER NOT NULL,
desc TEXT NOT NULL,
image TEXT NOT NULL)
''')



app = Flask(__name__)




if __name__=='__main__':
    app.run(debug=True)