from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, QLabel, 
                             QLineEdit, QFrame, QMessageBox, QDialog)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from models.producto import Producto
from views.producto_form import ProductoForm
from database.connection import DatabaseConnection

class InventarioView(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.cargar_datos()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(20)

        # Barra de Herramientas Superior
        toolbar = QHBoxLayout()
        
        self.txt_buscar = QLineEdit()
        self.txt_buscar.setPlaceholderText("Buscar producto...")
        self.txt_buscar.setFixedWidth(300)
        self.txt_buscar.setStyleSheet("padding: 8px; font-size: 14px;")
        
        self.btn_buscar = QPushButton("Buscar")
        self.btn_buscar.setStyleSheet("background-color: #34495e; color: white; padding: 8px 15px;")
        
        toolbar.addWidget(self.txt_buscar)
        toolbar.addWidget(self.btn_buscar)
        toolbar.addStretch()
        
        self.btn_refrescar = QPushButton("Refrescar")
        self.btn_refrescar.setStyleSheet("background-color: #95a5a6; color: white; padding: 10px;")
        self.btn_refrescar.clicked.connect(self.cargar_datos)
        toolbar.addWidget(self.btn_refrescar)

        self.btn_nuevo = QPushButton("+ Nuevo Producto")
        self.btn_nuevo.setStyleSheet("background-color: #27ae60; color: white; padding: 10px 20px; font-weight: bold;")
        self.btn_nuevo.clicked.connect(self.abrir_formulario)
        toolbar.addWidget(self.btn_nuevo)
        
        layout.addLayout(toolbar)

        # Tabla de Productos
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(7)
        self.tabla.setHorizontalHeaderLabels([
            "ID", "Código", "Nombre", "Categoría", "Stock", "P. Compra", "P. Venta"
        ])
        
        # Estilo de la tabla
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabla.setSelectionBehavior(QTableWidget.SelectRows)
        self.tabla.setEditTriggers(QTableWidget.NoEditTriggers)
        self.tabla.setAlternatingRowColors(True)
        self.tabla.setStyleSheet("""
            QTableWidget {
                background-color: white;
                alternate-background-color: #f9f9f9;
                selection-background-color: #3498db;
                border: 1px solid #ddd;
            }
            QHeaderView::section {
                background-color: #2c3e50;
                color: white;
                padding: 10px;
                border: none;
                font-weight: bold;
            }
        """)
        
        layout.addWidget(self.tabla)

        # Barra de Acciones Inferior
        actions_layout = QHBoxLayout()
        
        self.btn_editar = QPushButton("Editar Seleccionado")
        self.btn_editar.setStyleSheet("background-color: #f39c12; color: white; padding: 10px;")
        self.btn_editar.clicked.connect(self.abrir_formulario_edicion)
        
        self.btn_eliminar = QPushButton("Eliminar Producto")
        self.btn_eliminar.setStyleSheet("background-color: #e74c3c; color: white; padding: 10px;")
        self.btn_eliminar.clicked.connect(self.eliminar_producto)
        
        self.btn_stock = QPushButton("Ajustar Stock")
        self.btn_stock.setStyleSheet("background-color: #3498db; color: white; padding: 10px;")
        
        actions_layout.addWidget(self.btn_editar)
        actions_layout.addWidget(self.btn_eliminar)
        actions_layout.addWidget(self.btn_stock)
        actions_layout.addStretch()
        
        layout.addLayout(actions_layout)

    def cargar_datos(self):
        try:
            productos = Producto.get_all()
            self.tabla.setRowCount(0)
            for p in productos:
                row = self.tabla.rowCount()
                self.tabla.insertRow(row)
                self.tabla.setItem(row, 0, QTableWidgetItem(str(p.id)))
                self.tabla.setItem(row, 1, QTableWidgetItem(p.codigo))
                self.tabla.setItem(row, 2, QTableWidgetItem(p.nombre))
                self.tabla.setItem(row, 3, QTableWidgetItem(p.categoria_nombre or "General"))
                self.tabla.setItem(row, 4, QTableWidgetItem(str(p.cantidad)))
                self.tabla.setItem(row, 5, QTableWidgetItem(f"${p.precio_compra:.2f}"))
                self.tabla.setItem(row, 6, QTableWidgetItem(f"${p.precio_venta:.2f}"))
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudieron cargar los productos: {e}")

    def abrir_formulario(self):
        form = ProductoForm(self)
        if form.exec_() == QDialog.Accepted:
            data = form.get_data()
            try:
                Producto.save(**data)
                self.cargar_datos()
                QMessageBox.information(self, "Éxito", "Producto guardado correctamente.")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"No se pudo guardar: {e}")

    def abrir_formulario_edicion(self):
        selected = self.tabla.currentRow()
        if selected < 0:
            QMessageBox.warning(self, "Atención", "Seleccione un producto para editar.")
            return
        
        id_prod = int(self.tabla.item(selected, 0).text())
        db = DatabaseConnection()
        res = db.fetch_one("SELECT * FROM productos WHERE id = %s", (id_prod,))
        prod_obj = Producto(**res)

        form = ProductoForm(self, prod_obj)
        if form.exec_() == QDialog.Accepted:
            data = form.get_data()
            try:
                # Nota: Necesitamos un ID para el update
                Producto.update(id_prod, **data)
                self.cargar_datos()
                QMessageBox.information(self, "Éxito", "Producto actualizado correctamente.")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"No se pudo actualizar: {e}")

    def eliminar_producto(self):
        selected = self.tabla.currentRow()
        if selected < 0:
            QMessageBox.warning(self, "Atención", "Seleccione un producto para eliminar.")
            return
        
        id_prod = int(self.tabla.item(selected, 0).text())
        nombre = self.tabla.item(selected, 2).text()
        
        respuesta = QMessageBox.question(self, "Confirmar", 
                                       f"¿Está seguro de eliminar '{nombre}'?",
                                       QMessageBox.Yes | QMessageBox.No)
        if respuesta == QMessageBox.Yes:
            try:
                Producto.delete(id_prod)
                self.cargar_datos()
                QMessageBox.information(self, "Éxito", "Producto eliminado correctamente.")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"No se pudo eliminar: {e}")
