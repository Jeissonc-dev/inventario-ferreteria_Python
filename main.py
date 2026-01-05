import sys
from PyQt5.QtWidgets import QApplication, QMessageBox
from views.login_window import LoginWindow
from views.main_window import MainWindow

def main():
    # Hook para capturar errores no manejados
    sys.excepthook = handle_exception
    
    app = QApplication(sys.argv)
    
    try:
        login = LoginWindow()
        if login.exec_() == LoginWindow.Accepted:
            user = login.usuario_autenticado
            main_window = MainWindow(user)
            main_window.show()
            sys.exit(app.exec_())
        else:
            sys.exit()
    except Exception as e:
        error_msg = traceback.format_exc()
        QMessageBox.critical(None, "Error Crítico", f"Ocurrió un error inesperado:\n{str(e)}")
        sys.exit(1)

def handle_exception(exc_type, exc_value, exc_traceback):
    if issubclass(exc_type, KeyboardInterrupt):
        sys.__excepthook__(exc_type, exc_value, exc_traceback)
        return
    
    error_msg = "".join(traceback.format_exception(exc_type, exc_value, exc_traceback))
    try:
        QMessageBox.critical(None, "Error Fatal", f"Se ha producido un error crítico:\n{error_msg}")
    except:
        pass
    sys.exit(1)

if __name__ == "__main__":
    import traceback 
    main()
