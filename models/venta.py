from database.connection import DatabaseConnection

class Venta:
    @staticmethod
    def registrar(id_cliente, id_usuario, total, detalles):
        """
        Registra una venta y sus detalles en una sola transacción.
        detalles: lista de diccionarios {id_producto, cantidad, precio_unitario, subtotal}
        """
        db = DatabaseConnection()
        conn = db.connect()
        try:
            with conn.cursor() as cursor:
                # 1. Insertar Venta
                query_venta = "INSERT INTO ventas (id_cliente, id_usuario, total) VALUES (%s, %s, %s)"
                cursor.execute(query_venta, (id_cliente, id_usuario, total))
                id_venta = cursor.lastrowid
                
                # 2. Insertar Detalle y Actualizar Stock
                query_detalle = """
                    INSERT INTO detalle_ventas (id_venta, id_producto, cantidad, precio_unitario, subtotal) 
                    VALUES (%s, %s, %s, %s, %s)
                """
                query_stock = "UPDATE productos SET cantidad = cantidad - %s WHERE id = %s"
                
                for d in detalles:
                    cursor.execute(query_detalle, (
                        id_venta, d['id_producto'], d['cantidad'], 
                        d['precio_unitario'], d['subtotal']
                    ))
                    cursor.execute(query_stock, (d['cantidad'], d['id_producto']))
                
                conn.commit()
                return id_venta
        except Exception as e:
            conn.rollback()
            raise e
