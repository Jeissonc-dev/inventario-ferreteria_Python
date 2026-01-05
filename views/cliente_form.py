from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QFormLayout, QLineEdit, 
                             QPushButton, QHBoxLayout, QTextEdit)

class ClienteForm(QDialog):
    def __init__(self, parent=None, cliente=None):
        super().__init__(parent)
        self.cliente = cliente
        self.setWindowTitle("Nuevo Cliente" if not cliente else "Editar Cliente")
        self.setFixedWidth(400)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.txt_nombre = QLineEdit()
        self.txt_documento = QLineEdit()
        self.txt_telefono = QLineEdit()
        self.txt_email = QLineEdit()
        self.txt_direccion = QTextEdit()
        self.txt_direccion.setFixedHeight(60)

        form.addRow("Nombre Completo:", self.txt_nombre)
        form.addRow("Documento (DNI/RUC):", self.txt_documento)
        form.addRow("Teléfono:", self.txt_telefono)
        form.addRow("Email:", self.txt_email)
        form.addRow("Dirección:", self.txt_direccion)

        layout.addLayout(form)

        # Botones
        btns = QHBoxLayout()
        btn_guardar = QPushButton("Guardar")
        btn_guardar.setStyleSheet("background-color: #27ae60; color: white; padding: 10px;")
        btn_guardar.clicked.connect(self.accept)
        
        btn_cancelar = QPushButton("Cancelar")
        btn_cancelar.setStyleSheet("background-color: #e74c3c; color: white; padding: 10px;")
        btn_cancelar.clicked.connect(self.reject)
        
        btns.addWidget(btn_guardar)
        btns.addWidget(btn_cancelar)
        layout.addLayout(btns)

        if self.cliente:
            self.txt_nombre.setText(self.cliente.nombre)
            self.txt_documento.setText(self.cliente.documento)
            self.txt_telefono.setText(self.cliente.telefono)
            self.txt_email.setText(self.cliente.email)
            self.txt_direccion.setPlainText(self.cliente.direccion)

    def get_data(self):
        return {
            "nombre": self.txt_nombre.text(),
            "documento": self.txt_documento.text(),
            "telefono": self.txt_telefono.text(),
            "email": self.txt_email.text(),
            "direccion": self.txt_direccion.toPlainText()
        }
