import sys
from PyQt5.QtWidgets import QApplication
from views.main_window import MainWindow

# Mock de usuario
class MockUser:
    def __init__(self):
        self.username = "TestUser"
        self.rol = "admin"

try:
    print("Iniciando prueba de MainWindow...")
    app = QApplication(sys.argv)
    
    print("Instanciando MockUser...")
    user = MockUser()
    
    print("Instanciando MainWindow...")
    window = MainWindow(user)
    
    print("Mostrando ventana...")
    window.show()
    
    print("Prueba exitosa - MainWindow cargó correctamente (se cerrará en 3s).")
    # Cerrar automáticamente para no bloquear
    from PyQt5.QtCore import QTimer
    QTimer.singleShot(3000, app.quit)
    
    sys.exit(app.exec_())
except Exception as e:
    import traceback
    print("\n!!! ERROR CAPTURADO !!!")
    traceback.print_exc()
    sys.exit(1)
