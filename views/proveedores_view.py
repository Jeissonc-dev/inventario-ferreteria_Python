from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, QLineEdit, QMessageBox, QDialog)
from models.proveedor import Proveedor
from views.proveedor_form import ProveedorForm

class ProveedoresView(QWidget):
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
        self.txt_buscar.setPlaceholderText("Buscar proveedor...")
        self.txt_buscar.setFixedWidth(300)
        self.txt_buscar.setStyleSheet("padding: 8px;")
        
        self.btn_nuevo = QPushButton("+ Nuevo Proveedor")
        self.btn_nuevo.setStyleSheet("background-color: #9b59b6; color: white; padding: 10px;")
        self.btn_nuevo.clicked.connect(self.abrir_formulario)
        
        toolbar.addWidget(self.txt_buscar)
        toolbar.addStretch()
        toolbar.addWidget(self.btn_nuevo)
        layout.addLayout(toolbar)

        # Tabla
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(4)
        self.tabla.setHorizontalHeaderLabels(["ID", "Empresa", "Contacto", "Teléfono"])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabla.setAlternatingRowColors(True)
        self.tabla.setStyleSheet("""
            QHeaderView::section { background-color: #2c3e50; color: white; font-weight: bold; }
        """)
        
        layout.addWidget(self.tabla)

    def cargar_datos(self):
        try:
            proveedores = Proveedor.get_all()
            self.tabla.setRowCount(0)
            for p in proveedores:
                row = self.tabla.rowCount()
                self.tabla.insertRow(row)
                self.tabla.setItem(row, 0, QTableWidgetItem(str(p.id)))
                self.tabla.setItem(row, 1, QTableWidgetItem(p.empresa))
                self.tabla.setItem(row, 2, QTableWidgetItem(p.contacto))
                self.tabla.setItem(row, 3, QTableWidgetItem(p.telefono))
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudieron cargar los proveedores: {e}")

    def abrir_formulario(self):
        form = ProveedorForm(self)
        if form.exec_() == QDialog.Accepted:
            data = form.get_data()
            try:
                Proveedor.save(**data)
                self.cargar_datos()
                QMessageBox.information(self, "Éxito", "Proveedor guardado correctamente.")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"No se pudo guardar: {e}")
