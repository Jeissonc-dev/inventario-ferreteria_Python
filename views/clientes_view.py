from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, QLineEdit, QMessageBox, QDialog)
from models.cliente import Cliente
from views.cliente_form import ClienteForm

class ClientesView(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.cargar_datos()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(20)

        # Toolbar
        toolbar = QHBoxLayout()
        self.txt_buscar = QLineEdit()
        self.txt_buscar.setPlaceholderText("Buscar cliente (Nombre o Documento)...")
        self.txt_buscar.setFixedWidth(300)
        self.txt_buscar.setStyleSheet("padding: 8px;")
        
        self.btn_nuevo = QPushButton("+ Nuevo Cliente")
        self.btn_nuevo.setStyleSheet("background-color: #2ecc71; color: white; padding: 10px;")
        self.btn_nuevo.clicked.connect(self.abrir_formulario)
        
        toolbar.addWidget(self.txt_buscar)
        toolbar.addStretch()
        toolbar.addWidget(self.btn_nuevo)
        layout.addLayout(toolbar)

        # Tabla
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(5)
        self.tabla.setHorizontalHeaderLabels(["ID", "Nombre", "Documento", "Teléfono", "Email"])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabla.setAlternatingRowColors(True)
        self.tabla.setStyleSheet("""
            QHeaderView::section { background-color: #2c3e50; color: white; font-weight: bold; }
        """)
        
        layout.addWidget(self.tabla)

    def cargar_datos(self):
        try:
            clientes = Cliente.get_all()
            self.tabla.setRowCount(0)
            for c in clientes:
                row = self.tabla.rowCount()
                self.tabla.insertRow(row)
                self.tabla.setItem(row, 0, QTableWidgetItem(str(c.id)))
                self.tabla.setItem(row, 1, QTableWidgetItem(c.nombre))
                self.tabla.setItem(row, 2, QTableWidgetItem(c.documento))
                self.tabla.setItem(row, 3, QTableWidgetItem(c.telefono))
                self.tabla.setItem(row, 4, QTableWidgetItem(c.email))
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudieron cargar los clientes: {e}")

    def abrir_formulario(self):
        form = ClienteForm(self)
        if form.exec_() == QDialog.Accepted:
            data = form.get_data()
            try:
                Cliente.save(**data)
                self.cargar_datos()
                QMessageBox.information(self, "Éxito", "Cliente guardado correctamente.")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"No se pudo guardar: {e}")
