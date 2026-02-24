import sqlite3
import os

DB_NAME = "barcodes.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Crear tabla de productos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE NOT NULL,
            name TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print(f"Base de datos '{DB_NAME}' inicializada correctamente.")

def save_barcode(code):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    try:
        # Solo inserta si el código no existe
        cursor.execute('INSERT OR IGNORE INTO products (code, name) VALUES (?, ?)', (code, "Nuevo Producto"))
        conn.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"Error al guardar en la DB: {e}")
        return False
    finally:
        conn.close()

if __name__ == "__main__":
    init_db()
