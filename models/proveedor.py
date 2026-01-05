from database.connection import DatabaseConnection

class Proveedor:
    def __init__(self, id=None, contacto="", empresa="", telefono="", email="", direccion=""):
        self.id = id
        self.contacto = contacto
        self.empresa = empresa
        self.telefono = telefono
        self.email = email
        self.direccion = direccion

    @staticmethod
    def get_all():
        db = DatabaseConnection()
        query = "SELECT * FROM proveedores"
        results = db.fetch_all(query)
        return [Proveedor(**res) for res in results]

    @staticmethod
    def save(contacto, empresa, telefono, email, direccion):
        db = DatabaseConnection()
        query = "INSERT INTO proveedores (contacto, empresa, telefono, email, direccion) VALUES (%s, %s, %s, %s, %s)"
        db.execute_query(query, (contacto, empresa, telefono, email, direccion))
