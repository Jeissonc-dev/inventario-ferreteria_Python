import pymysql
from pymysql.constants import CLIENT
import sys

class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseConnection, cls).__new__(cls)
            cls._instance.connection = None
            cls._instance.config = {
                'host': '127.0.0.1', # Usar IP directa para evitar problemas de DNS/Host
                'user': 'root',
                'password': '',
                'database': 'ferreteria_db',
                'connect_timeout': 5 # Evitar cuelgues infinitos
            }
        return cls._instance

    def connect(self):
        try:
            if self.connection is None:
                self.connection = pymysql.connect(
                    **self.config,
                    cursorclass=pymysql.cursors.DictCursor
                )
            else:
                self.connection.ping(reconnect=True)
        except Exception as e:
            raise e
        return self.connection

    def get_connection(self):
        return self.connect()

    def close(self):
        if self.connection:
            self.connection.close()
            self.connection = None

    def execute_query(self, query, params=None):
        conn = self.connect()
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, params or ())
                conn.commit()
                return cursor
        except Exception as e:
            print(f"Error ejecutando query: {e}")
            conn.rollback()
            raise e
            # No cerramos la conexión aquí para reutilizarla, 
            # pero en aplicaciones grandes se podría manejar pool de conexiones.

    def fetch_all(self, query, params=None):
        conn = self.connect()
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, params or ())
                return cursor.fetchall()
        except Exception as e:
            print(f"Error fetching data: {e}")
            return []

    def fetch_one(self, query, params=None):
        try:
            conn = self.connect()
            with conn.cursor() as cursor:
                cursor.execute(query, params or ())
                result = cursor.fetchone()
                return result
        except Exception:
            return None
