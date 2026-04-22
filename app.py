from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('inventario.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            categoria TEXT NOT NULL,
            precio REAL NOT NULL,
            stock INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def get_db():
    conn = sqlite3.connect('inventario.db')
    conn.row_factory = sqlite3.Row
    return conn

init_db()

@app.route('/')
def index():
    db = get_db()
    productos = db.execute('SELECT * FROM productos').fetchall()
    db.close()
    return render_template('index.html', productos=productos)

@app.route('/nuevo')
def nuevo_form():
    return render_template('nuevo.html')

@app.route('/guardar', methods=['POST'])
def guardar():
    nombre = request.form['nombre']
    categoria = request.form['categoria']
    precio = float(request.form['precio'])
    stock = int(request.form['stock'])
    
    db = get_db()
    db.execute('INSERT INTO productos (nombre, categoria, precio, stock) VALUES (?, ?, ?, ?)',
               (nombre, categoria, precio, stock))
    db.commit()
    db.close()
    return redirect(url_for('index'))

@app.route('/editar/<int:id>')
def editar_form(id):
    db = get_db()
    producto = db.execute('SELECT * FROM productos WHERE id = ?', (id,)).fetchone()
    db.close()
    return render_template('editar.html', producto=producto)

@app.route('/actualizar/<int:id>', methods=['POST'])
def actualizar(id):
    nombre = request.form['nombre']
    categoria = request.form['categoria']
    precio = float(request.form['precio'])
    stock = int(request.form['stock'])
    
    db = get_db()
    db.execute('UPDATE productos SET nombre=?, categoria=?, precio=?, stock=? WHERE id=?',
               (nombre, categoria, precio, stock, id))
    db.commit()
    db.close()
    return redirect(url_for('index'))

@app.route('/eliminar/<int:id>')
def eliminar(id):
    db = get_db()
    db.execute('DELETE FROM productos WHERE id=?', (id,))
    db.commit()
    db.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)