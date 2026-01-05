import sys
from PyQt5.QtWidgets import QApplication
from views.main_window import MainWindow
from models.usuario import Usuario

try:
    print("Iniciando prueba de MainWindow con Usuario de DB (admin)...")
    app = QApplication(sys.argv)
    
    print("Intentando autenticar 'admin'...")
    try:
        user = Usuario.autenticar("admin", "admin123")
    except Exception as e:
        print(f"Error conectando a DB: {e}")
        user = None

    if user:
        print(f"Usuario encontrado: {user.username}. Rol: {user.rol}")
        print("Instanciando MainWindow...")
        window = MainWindow(user)
        
        print("Mostrando ventana...")
        window.show()
        
        print("Prueba exitosa con DB REAL.")
        from PyQt5.QtCore import QTimer
        QTimer.singleShot(3000, app.quit)
        
        sys.exit(app.exec_())
    else:
        print("ERROR: No se pudo obtener el usuario 'admin'. Verifica la base de datos.")
        sys.exit(1)

except Exception as e:
    import traceback
    print("\n!!! ERROR CAPTURADO !!!")
    traceback.print_exc()
    sys.exit(1)
