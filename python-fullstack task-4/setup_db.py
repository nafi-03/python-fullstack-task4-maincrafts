import sqlite3

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        course TEXT NOT NULL
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL
    )
''')

cursor.execute("INSERT INTO students (name, email, course) VALUES (?, ?, ?)", 
               ('hi', 'hi@example.com', 'Python Full Stack Development'))

cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", 
               ('admin', 'admin123', 'admin'))

conn.commit()
conn.close()
print("Success! Both tables created and data added.")