import sqlite3
from datetime import datetime

class DB:
    def __init__(self, db_name="inventario.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.crear_tabla()
        self.crear_tabla_ventas()

    def crear_tabla(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                codigo TEXT UNIQUE NOT NULL,
                nombre TEXT NOT NULL,
                categoria TEXT NOT NULL,
                cantidad INTEGER NOT NULL,
                precio_compra REAL NOT NULL,
                precio REAL NOT NULL
            )
        """)
        self.conn.commit()

    def crear_tabla_ventas(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS ventas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                codigo TEXT NOT NULL,
                fecha_venta TEXT NOT NULL
            )
        """)
        self.conn.commit()

    def generar_codigo_categoria(self, categoria):
        prefijo = categoria[:4].upper()
        self.cursor.execute("SELECT codigo FROM productos WHERE categoria=? ORDER BY codigo DESC LIMIT 1", (categoria,))
        ultimo = self.cursor.fetchone()
        num = int(ultimo[0].split("-")[-1]) + 1 if ultimo else 1
        return f"{prefijo}-{num:03d}"

    def insertar_producto(self, codigo, nombre, categoria, cantidad, precio_compra, precio):
        self.cursor.execute("""
            INSERT INTO productos (codigo, nombre, categoria, cantidad, precio_compra, precio) 
            VALUES (?, ?, ?, ?, ?, ?)
        """, (codigo, nombre, categoria, cantidad, precio_compra, precio))
        self.conn.commit()

    def registrar_venta(self, codigo):
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.cursor.execute("INSERT INTO ventas (codigo, fecha_venta) VALUES (?, ?)", (codigo, fecha))
        self.conn.commit()

    def obtener_productos_ordenados(self):
        self.cursor.execute("""
            SELECT codigo, nombre, categoria, cantidad, precio_compra, precio,
                   (precio - precio_compra) * cantidad AS ganancia
            FROM productos
            ORDER BY categoria ASC, codigo ASC
        """)
        return self.cursor.fetchall()

    def buscar_productos(self, termino):
        like_term = f"%{termino}%"
        self.cursor.execute("""
            SELECT codigo, nombre, categoria, cantidad, precio_compra, precio,
                   (precio - precio_compra) * cantidad AS ganancia
            FROM productos
            WHERE codigo LIKE ? OR nombre LIKE ? OR categoria LIKE ?
            ORDER BY categoria ASC, codigo ASC
        """, (like_term, like_term, like_term))
        return self.cursor.fetchall()

    def actualizar_producto(self, codigo, nombre, categoria, cantidad, precio_compra, precio):
        self.cursor.execute("""
            UPDATE productos 
            SET nombre=?, categoria=?, cantidad=?, precio_compra=?, precio=? 
            WHERE codigo=?
        """, (nombre, categoria, cantidad, precio_compra, precio, codigo))
        self.conn.commit()

    def eliminar_producto(self, codigo):
        self.cursor.execute("DELETE FROM productos WHERE codigo=?", (codigo,))
        self.conn.commit()

    def obtener_totales(self):
        self.cursor.execute("""
            SELECT 
                SUM(precio_compra * cantidad) AS total_invertido,
                SUM((precio - precio_compra) * cantidad) AS total_ganancia
            FROM productos
        """)
        return self.cursor.fetchone()

    # --- Nuevo método para ventas rápidas ---
    def obtener_ventas_rapidas(self):
        """
    Retorna los productos que se venden más rápido.
    Devuelve una lista de tuplas: (codigo, nombre, categoria, dias_promedio_entre_ventas)
    """
        self.cursor.execute("""
            SELECT p.codigo, p.nombre, p.categoria, v.fecha_venta
            FROM ventas v
            JOIN productos p ON v.codigo = p.codigo
            ORDER BY p.codigo, v.fecha_venta
        """)
        ventas = self.cursor.fetchall()

        from collections import defaultdict
        import datetime

        ventas_dict = defaultdict(list)
        for codigo, nombre, categoria, fecha in ventas:
            fecha_dt = datetime.datetime.strptime(fecha, "%Y-%m-%d %H:%M:%S")
            ventas_dict[codigo].append(fecha_dt)

        resultado = []
        for codigo, fechas in ventas_dict.items():
            if len(fechas) < 2:
                continue
            fechas.sort()
            diffs = [(fechas[i+1] - fechas[i]).days for i in range(len(fechas)-1)]
            promedio_dias = sum(diffs) / len(diffs)
            # Tomar el nombre y categoría del primer registro
            nombre = next(n for c, n, cat, f in ventas if c == codigo)
            categoria = next(cat for c, n, cat, f in ventas if c == codigo)
            resultado.append((codigo, nombre, categoria, round(promedio_dias, 1)))

        resultado.sort(key=lambda x: x[3])  # Ordenar por días promedio ascendente
        return resultado


    def __del__(self):
        self.conn.close()
