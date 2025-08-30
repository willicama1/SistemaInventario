# database.py
import sqlite3
from producto import Producto

DB_NAME = "inventario.db"

def crear_tabla():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id TEXT PRIMARY KEY,
            nombre TEXT,
            cantidad INTEGER,
            precio REAL
        )
    """)
    conn.commit()
    conn.close()

def guardar_producto(producto):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT OR REPLACE INTO productos VALUES (?, ?, ?, ?)",
                   (producto.id, producto.nombre, producto.cantidad, producto.precio))
    conn.commit()
    conn.close()

def cargar_productos():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()
    conn.close()
    return [Producto(id, nombre, cantidad, precio) for id, nombre, cantidad, precio in productos]
