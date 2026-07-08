from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='idea_db'
    )

@app.route('/', methods=['GET'])
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM ideas ORDER BY timestamp DESC')
    ideas = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('index.html', ideas=ideas)

@app.route('/submit', methods=['POST'])
def submit():
    title = request.form.get('title')
    description = request.form.get('description')
    
    if title and description:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO ideas (title, description) VALUES (%s, %s)', (title, description))
        conn.commit()
        cursor.close()
        conn.close()
        
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)