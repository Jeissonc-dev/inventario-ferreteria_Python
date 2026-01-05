from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QFormLayout, QLineEdit, 
                             QPushButton, QHBoxLayout, QTextEdit)

class ProveedorForm(QDialog):
    def __init__(self, parent=None, proveedor=None):
        super().__init__(parent)
        self.proveedor = proveedor
        self.setWindowTitle("Nuevo Proveedor" if not proveedor else "Editar Proveedor")
        self.setFixedWidth(400)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.txt_empresa = QLineEdit()
        self.txt_contacto = QLineEdit()
        self.txt_telefono = QLineEdit()
        self.txt_email = QLineEdit()
        self.txt_direccion = QTextEdit()
        self.txt_direccion.setFixedHeight(60)

        form.addRow("Empresa:", self.txt_empresa)
        form.addRow("Contacto:", self.txt_contacto)
        form.addRow("Teléfono:", self.txt_telefono)
        form.addRow("Email:", self.txt_email)
        form.addRow("Dirección:", self.txt_direccion)

        layout.addLayout(form)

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

        if self.proveedor:
            self.txt_empresa.setText(self.proveedor.nombre_empresa)
            self.txt_contacto.setText(self.proveedor.nombre_contacto)
            self.txt_telefono.setText(self.proveedor.telefono)
            self.txt_email.setText(self.proveedor.email)
            self.txt_direccion.setPlainText(self.proveedor.direccion)

    def get_data(self):
        return {
            "empresa": self.txt_empresa.text(),
            "contacto": self.txt_contacto.text(),
            "telefono": self.txt_telefono.text(),
            "email": self.txt_email.text(),
            "direccion": self.txt_direccion.toPlainText()
        }
