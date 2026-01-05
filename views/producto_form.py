from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QFormLayout, QLineEdit, 
                             QPushButton, QComboBox, QDoubleSpinBox, QSpinBox, QHBoxLayout)
from database.connection import DatabaseConnection

class ProductoForm(QDialog):
    def __init__(self, parent=None, producto=None):
        super().__init__(parent)
        self.producto = producto
        self.setWindowTitle("Nuevo Producto" if not producto else "Editar Producto")
        self.setFixedWidth(400)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.txt_codigo = QLineEdit()
        self.txt_nombre = QLineEdit()
        
        self.cb_categoria = QComboBox()
        self.cargar_categorias()
        
        self.sp_compra = QDoubleSpinBox()
        self.sp_compra.setRange(0, 999999)
        self.sp_compra.setPrefix("$")
        
        self.sp_venta = QDoubleSpinBox()
        self.sp_venta.setRange(0, 999999)
        self.sp_venta.setPrefix("$")
        
        self.sp_stock = QSpinBox()
        self.sp_stock.setRange(0, 99999)

        form.addRow("Código:", self.txt_codigo)
        form.addRow("Nombre:", self.txt_nombre)
        form.addRow("Categoría:", self.cb_categoria)
        form.addRow("Precio Compra:", self.sp_compra)
        form.addRow("Precio Venta:", self.sp_venta)
        form.addRow("Stock Inicial:", self.sp_stock)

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

        # Cargar datos si es edición
        if self.producto:
            self.txt_codigo.setText(self.producto.codigo)
            self.txt_nombre.setText(self.producto.nombre)
            self.sp_compra.setValue(float(self.producto.precio_compra))
            self.sp_venta.setValue(float(self.producto.precio_venta))
            self.sp_stock.setValue(self.producto.cantidad)
            # Seleccionar categoría (pendiente lógica de ID)

    def cargar_categorias(self):
        db = DatabaseConnection()
        categorias = db.fetch_all("SELECT id, nombre FROM categorias")
        for cat in categorias:
            self.cb_categoria.addItem(cat['nombre'], cat['id'])

    def get_data(self):
        return {
            "codigo": self.txt_codigo.text(),
            "nombre": self.txt_nombre.text(),
            "id_categoria": self.cb_categoria.currentData(),
            "precio_compra": self.sp_compra.value(),
            "precio_venta": self.sp_venta.value(),
            "cantidad": self.sp_stock.value()
        }
