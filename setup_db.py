import mysql.connector
from mysql.connector import Error

def setup_database():
    config = {
        'host': 'localhost',
        'user': 'root',
        'password': ''
    }
    
    try:
        # 1. Conectar al servidor MySQL para crear la BD si no existe
        conn = mysql.connector.connect(**config)
        cursor = conn.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS ferreteria_db")
        print("Base de datos 'ferreteria_db' verificada/creada.")
        cursor.close()
        conn.close()

        # 2. Conectar a la BD específica y crear tablas
        config['database'] = 'ferreteria_db'
        conn = mysql.connector.connect(**config)
        cursor = conn.cursor()
        
        # Leer el archivo schema.sql
        with open('database/schema.sql', 'r') as f:
            sql_script = f.read()
        
        # Ejecutar sentencias SQL (separadas por ;)
        for statement in sql_script.split(';'):
            if statement.strip():
                cursor.execute(statement)
        
        conn.commit()
        print("Tablas creadas e inicializadas correctamente.")
        
    except Error as e:
        print(f"Error durante la configuración de la BD: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

if __name__ == "__main__":
    setup_database()
