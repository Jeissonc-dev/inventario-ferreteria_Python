from database.connection import DatabaseConnection

try:
    db = DatabaseConnection()
    print("Conectando a la base de datos...")
    usuarios = db.fetch_all("SELECT id, username, rol FROM usuarios")
    print(f"Usuarios encontrados: {len(usuarios)}")
    for u in usuarios:
        print(f" - ID: {u['id']}, User: {u['username']}, Rol: {u['rol']}")
    
    productos = db.fetch_all("SELECT count(*) as total FROM productos")
    print(f"Total productos: {productos[0]['total'] if productos else 0}")

except Exception as e:
    print(f"ERROR AL VERIFICAR DB: {e}")
