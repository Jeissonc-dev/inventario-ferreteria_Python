from database.connection import DatabaseConnection

class Cliente:
    def __init__(self, id=None, nombre="", documento="", telefono="", email="", direccion=""):
        self.id = id
        self.nombre = nombre
        self.documento = documento
        self.telefono = telefono
        self.email = email
        self.direccion = direccion

    @staticmethod
    def get_all():
        db = DatabaseConnection()
        query = "SELECT * FROM clientes"
        results = db.fetch_all(query)
        return [Cliente(**res) for res in results]

    @staticmethod
    def save(nombre, documento, telefono, email, direccion):
        db = DatabaseConnection()
        query = "INSERT INTO clientes (nombre, documento, telefono, email, direccion) VALUES (%s, %s, %s, %s, %s)"
        db.execute_query(query, (nombre, documento, telefono, email, direccion))
