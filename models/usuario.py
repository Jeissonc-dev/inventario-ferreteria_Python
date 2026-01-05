from database.connection import DatabaseConnection

class Usuario:
    def __init__(self, id=None, username=None, password_hash=None, rol=None):
        self.id = id
        self.username = username
        self.password_hash = password_hash
        self.rol = rol

    @staticmethod
    def autenticar(username, password):
        """
        Verifica las credenciales del usuario.
        """
        try:
            db = DatabaseConnection()
            query = "SELECT * FROM usuarios WHERE username = %s AND password_hash = %s"
            result = db.fetch_one(query, (username, password))
            
            if result:
                return Usuario(
                    id=result['id'],
                    username=result['username'],
                    password_hash=result['password_hash'],
                    rol=result['rol']
                )
            return None
        except Exception:
            raise Exception("No se pudo completar la autenticación en la base de datos.")
