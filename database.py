import sqlite3

conexion = sqlite3.connect("usuarios.db")
cursor = conexion.cursor()

# tabla de usuarios
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios(
id INTEGER PRIMARY KEY AUTOINCREMENT,
nombre TEXT,
correo TEXT,
usuario TEXT,
password TEXT
)
""")

# tabla de juegos
cursor.execute("""
CREATE TABLE IF NOT EXISTS juegos(
id INTEGER PRIMARY KEY AUTOINCREMENT,
nombre TEXT,
genero TEXT,
plataforma TEXT,
descripcion TEXT
)
""")

conexion.commit()
conexion.close()

print("Base de datos creada correctamente")
