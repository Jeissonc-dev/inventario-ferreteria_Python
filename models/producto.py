from database.connection import DatabaseConnection

class Producto:
    def __init__(self, id=None, codigo="", nombre="", id_categoria=None, cantidad=0, precio_compra=0, precio_venta=0, stock_minimo=5, id_proveedor=None, categoria_nombre=""):
        self.id = id
        self.codigo = codigo
        self.nombre = nombre
        self.id_categoria = id_categoria
        self.cantidad = cantidad  
        self.precio_compra = precio_compra
        self.precio_venta = precio_venta
        self.stock_minimo = stock_minimo
        self.id_proveedor = id_proveedor
        self.categoria_nombre = categoria_nombre

    @staticmethod
    def get_all():
        db = DatabaseConnection()
        query = """
            SELECT p.*, c.nombre as categoria_nombre 
            FROM productos p 
            LEFT JOIN categorias c ON p.id_categoria = c.id
        """
        results = db.fetch_all(query)
        # PyMySQL DictCursor devuelve claves que coinciden con los nombres de las columnas
        # Se usa **res para desempaquetar directamente en el __init__
        return [Producto(**res) for res in results]

    @staticmethod
    def save(codigo, nombre, id_categoria, precio_compra, precio_venta, cantidad):
        db = DatabaseConnection()
        query = """
            INSERT INTO productos (codigo, nombre, id_categoria, precio_compra, precio_venta, cantidad) 
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        db.execute_query(query, (codigo, nombre, id_categoria, precio_compra, precio_venta, cantidad))

    @staticmethod
    def update(id, codigo, nombre, id_categoria, precio_compra, precio_venta, cantidad):
        db = DatabaseConnection()
        query = """
            UPDATE productos 
            SET codigo=%s, nombre=%s, id_categoria=%s, precio_compra=%s, precio_venta=%s, cantidad=%s 
            WHERE id=%s
        """
        db.execute_query(query, (codigo, nombre, id_categoria, precio_compra, precio_venta, cantidad, id))

    @staticmethod
    def delete(id):
        db = DatabaseConnection()
        query = "DELETE FROM productos WHERE id = %s"
        db.execute_query(query, (id,))
