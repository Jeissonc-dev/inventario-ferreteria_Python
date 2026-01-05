import sys
from PyQt5.QtWidgets import (QDialog, QLabel, QLineEdit, QPushButton, 
                             QVBoxLayout, QHBoxLayout, QMessageBox, QApplication)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

from models.usuario import Usuario

class LoginWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Inicio de Sesión - Ferretería")
        self.setFixedSize(400, 250)
        self.usuario_autenticado = None
        
        self.init_ui()

    def init_ui(self):
        # Estilos generales
        self.setStyleSheet("""
            QDialog {
                background-color: #f0f0f0;
            }
            QLabel {
                font-size: 14px;
                color: #333;
            }
            QLineEdit {
                padding: 8px;
                font-size: 14px;
                border: 1px solid #ccc;
                border-radius: 4px;
            }
            QPushButton {
                background-color: #007bff;
                color: white;
                padding: 10px;
                font-size: 14px;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
        """)

        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(40, 30, 40, 30)

        # Título
        lbl_titulo = QLabel("Bienvenido al Sistema")
        lbl_titulo.setAlignment(Qt.AlignCenter)
        lbl_titulo.setFont(QFont("Arial", 18, QFont.Bold))
        layout.addWidget(lbl_titulo)
        
        layout.addSpacing(10)

        # Campo Usuario
        self.txt_usuario = QLineEdit()
        self.txt_usuario.setPlaceholderText("Usuario")
        layout.addWidget(self.txt_usuario)

        # Campo Contraseña
        self.txt_password = QLineEdit()
        self.txt_password.setPlaceholderText("Contraseña")
        self.txt_password.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.txt_password)

        layout.addSpacing(10)

        # Botón Login
        btn_login = QPushButton("Iniciar Sesión")
        btn_login.clicked.connect(self.validar_login)
        layout.addWidget(btn_login)

        self.setLayout(layout)

    def validar_login(self):
        user = self.txt_usuario.text().strip()
        pwd = self.txt_password.text().strip()

        if not user or not pwd:
            QMessageBox.warning(self, "Error", "Por favor ingrese usuario y contraseña.")
            return

        try:
            usuario_valido = Usuario.autenticar(user, pwd)
            
            if usuario_valido:
                self.usuario_autenticado = usuario_valido
                self.accept()
            else:
                QMessageBox.critical(self, "Error", "Credenciales incorrectas.")
        except Exception as e:
             QMessageBox.critical(self, "Error de Conexión", f"No se pudo conectar a la base de datos.\nDetalles: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    login = LoginWindow()
    if login.exec_() == QDialog.Accepted:
        print(f"Logueado como: {login.usuario_autenticado.username}")
    else:
        print("Login cancelado")
    sys.exit()
