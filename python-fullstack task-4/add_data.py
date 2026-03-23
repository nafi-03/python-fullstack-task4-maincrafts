import sqlite3

def manage_database():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()


    cursor.execute("DELETE FROM students") 

    
    name = "hi"
    email = "hi@example.com"
    course = "Python Full Stack Development"

    cursor.execute("INSERT INTO students (name, email, course) VALUES (?, ?, ?)", 
                   (name, email, course))
    
    conn.commit()
    conn.close()
    print(f"Success! Added {name} to the database.")

if __name__ == "__main__":
    manage_database()