from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB_NAME = "barcodes.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    products = conn.execute('SELECT * FROM products ORDER BY timestamp DESC').fetchall()
    conn.close()
    return render_template('manage.html', products=products)

@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    name = request.form['name']
    conn = get_db_connection()
    conn.execute('UPDATE products SET name = ? WHERE id = ?', (name, id))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM products WHERE id = ?', (id))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Asegurarse de que la DB existe
    from database import init_db
    init_db()
    app.run(debug=True, port=5000)
