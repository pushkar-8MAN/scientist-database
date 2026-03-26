from flask import Flask, render_template, request, redirect
from db import get_db_connection

app = Flask(__name__)

# Home Page
@app.route('/')
def index():
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM scientist")
    data = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template('index.html', scientists=data)


# Add Scientist
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        try:
            # Handle empty dates properly
            dob = request.form['dob'] or None
            dod = request.form['dod'] or None

            # Basic validation
            if not request.form['s_no'] or not request.form['name']:
                return "ID and Name are required!"

            data = (
                request.form['s_no'],
                request.form['name'],
                dob,
                dod,
                request.form['desc'],
                request.form['awards'],
                request.form['book']
            )

            db = get_db_connection()
            cursor = db.cursor()

            cursor.execute("""
                INSERT INTO scientist 
                VALUES (%s,%s,%s,%s,%s,%s,%s)
            """, data)

            db.commit()
            cursor.close()
            db.close()

            return redirect('/')

        except Exception as e:
            return f"Error: {e}"

    return render_template('add.html')


# Delete Scientist
@app.route('/delete/<int:s_no>')
def delete(s_no):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("DELETE FROM scientist WHERE S_no=%s", (s_no,))
    db.commit()
    cursor.close()
    db.close()

    return redirect('/')


# Search Scientist
@app.route('/search', methods=['GET', 'POST'])
def search():
    result = []
    if request.method == 'POST':
        name = request.form['name']

        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute(
            "SELECT * FROM scientist WHERE Name LIKE %s",
            ("%" + name + "%",)
        )
        result = cursor.fetchall()
        cursor.close()
        db.close()

    return render_template('search.html', results=result)


if __name__ == '__main__':
    app.run(debug=True)