from flask import Flask, request, jsonify, session, redirect, render_template
from functools import wraps
import sqlite3

app = Flask(__name__)
app.secret_key = "task4_secure_key" 
def get_db():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn
def admin_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        
        if 'user' not in session or session.get('role') != 'admin':
            return redirect('/dashboard')
        return f(*args, **kwargs)
    return wrapper

@app.route('/')
def home():
    return "<h1>Task 4 Server</h1><p><a href='/admin'>Admin Panel</a> | <a href='/api/students'>Student API</a></p>"

@app.route('/login-admin')
def login_admin():
    session['user'] = 'admin'
    session['role'] = 'admin'
    return "Logged in as Admin. Go to <a href='/admin'>Admin Dashboard</a>"

@app.route('/admin')
@admin_required
def admin_dashboard():
    db = get_db()
    users = db.execute("SELECT id, username, role FROM users").fetchall() 
    return render_template('admin.html', users=users)

@app.route('/api/students', methods=['GET'])
def api_get_students():
    db = get_db()
    students = db.execute("SELECT * FROM students").fetchall() 
    return jsonify([dict(row) for row in students]) 

@app.route('/api/students', methods=['POST'])
def api_add_student():
    data = request.get_json() 
    db = get_db()
    db.execute("INSERT INTO students (name, email, course) VALUES (?, ?, ?)",
               (data['name'], data['email'], data['course']))
    db.commit()
    return jsonify({"message": "Student added successfully"}), 201

@app.route('/api/students/<int:id>', methods=['DELETE'])
def api_delete_student(id):
    db = get_db()
    db.execute("DELETE FROM students WHERE id=?", (id,))
    db.commit()
    return jsonify({"message": "Student deleted"})

if __name__ == '__main__':
    app.run(debug=True)