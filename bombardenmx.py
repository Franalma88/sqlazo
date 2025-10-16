import sqlite3

def init_db():
    conn = sqlite3.connect("smartcoffee.db")
    conn.execute("PRAGMA foreign_keys = ON")

    conn.executescript("""
    -- Tabla: Cliente
    CREATE TABLE IF NOT EXISTS Cliente (
        idCliente INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        puntos_fidelidad TEXT
    );

    -- Tabla: Empleado
    CREATE TABLE IF NOT EXISTS Empleado (
        idEmpleado INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        rol TEXT,
        turno TEXT
    );

    -- Tabla: Producto
    CREATE TABLE IF NOT EXISTS Producto (
        idProducto INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        tipo TEXT,
        precio REAL
    );

    -- Tabla: Pedido
    CREATE TABLE IF NOT EXISTS Pedido (
        idPedido INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha DATETIME NOT NULL,
        idCliente INTEGER,
        idEmpleado INTEGER,
        FOREIGN KEY (idCliente) REFERENCES Cliente(idCliente) ON DELETE SET NULL ON UPDATE CASCADE,
        FOREIGN KEY (idEmpleado) REFERENCES Empleado(idEmpleado) ON DELETE SET NULL ON UPDATE CASCADE
    );

    -- Tabla: Detalle_pedido (relación muchos a muchos entre Pedido y Producto)
    CREATE TABLE IF NOT EXISTS Detalle_pedido (
        idPedido INTEGER,
        idProducto INTEGER,
        cantidad INTEGER NOT NULL,
        PRIMARY KEY (idPedido, idProducto),
        FOREIGN KEY (idPedido) REFERENCES Pedido(idPedido) ON DELETE CASCADE ON UPDATE CASCADE,
        FOREIGN KEY (idProducto) REFERENCES Producto(idProducto) ON DELETE CASCADE ON UPDATE CASCADE
    );
    """)

    # Datos de ejemplo
    conn.executemany(
        "INSERT INTO Cliente (nombre, email, puntos_fidelidad) VALUES (?, ?, ?)",
        [
            ("Fulano García", "fulano@correo.com", "10"),
            ("María López", "maria@correo.com", "25")
        ]
    )

    conn.executemany(
        "INSERT INTO Empleado (nombre, rol, turno) VALUES (?, ?, ?)",
        [
            ("Carlos Pérez", "Barista", "Mañana"),
            ("Laura Díaz", "Cajera", "Tarde")
        ]
    )

    conn.executemany(
        "INSERT INTO Producto (nombre, tipo, precio) VALUES (?, ?, ?)",
        [
            ("Espresso", "bebida", 1.8),
            ("Capuccino", "bebida", 2.5),
            ("Croissant", "comida", 1.6)
        ]
    )

    conn.commit()
    conn.close()
    print("Base de datos 'smartcoffee.db' inicializada correctamente ✅")

if __name__ == "__main__":
    init_db()
