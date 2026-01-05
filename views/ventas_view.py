from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, QLabel, 
                             QLineEdit, QFrame, QGroupBox, QMessageBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from models.producto import Producto
from models.venta import Venta
from database.connection import DatabaseConnection

class VentasView(QWidget):
    def __init__(self, usuario):
        super().__init__()
        self.usuario = usuario
        self.carrito = [] # Lista de diccionarios {id, nombre, precio, cant, subtotal}
        self.init_ui()

    def init_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(20)

        # --- LADO IZQUIERDO: CARRITO ---
        left_layout = QVBoxLayout()
        
        lbl_carrito = QLabel("Carrito de Ventas")
        lbl_carrito.setFont(QFont("Arial", 16, QFont.Bold))
        left_layout.addWidget(lbl_carrito)

        self.tabla_cart = QTableWidget()
        self.tabla_cart.setColumnCount(5)
        self.tabla_cart.setHorizontalHeaderLabels(["ID", "Producto", "Precio", "Cant.", "Subtotal"])
        self.tabla_cart.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        # Permitir edición pero solo para la cantidad
        self.tabla_cart.itemChanged.connect(self.on_item_changed)
        
        left_layout.addWidget(self.tabla_cart)

        panel_totales = QFrame()
        panel_totales.setStyleSheet("background-color: #d1d8e0; border-radius: 10px;")
        totales_layout = QVBoxLayout(panel_totales)
        
        self.lbl_total = QLabel("TOTAL: $0.00")
        self.lbl_total.setFont(QFont("Arial", 24, QFont.Bold))
        self.lbl_total.setAlignment(Qt.AlignRight)
        totales_layout.addWidget(self.lbl_total)
        
        left_layout.addWidget(panel_totales)
        main_layout.addLayout(left_layout, 2)

        # --- LADO DERECHO: ACCIONES ---
        right_layout = QVBoxLayout()
        
        group_prod = QGroupBox("Agregar Producto")
        group_layout = QVBoxLayout(group_prod)
        
        self.txt_codigo = QLineEdit()
        self.txt_codigo.setPlaceholderText("Código de barras...")
        self.txt_codigo.setStyleSheet("padding: 10px; font-size: 16px;")
        self.txt_codigo.returnPressed.connect(self.buscar_y_agregar)
        
        btn_add = QPushButton("Añadir (Enter)")
        btn_add.setStyleSheet("background-color: #3498db; color: white; padding: 10px;")
        btn_add.clicked.connect(self.buscar_y_agregar)
        
        group_layout.addWidget(QLabel("Código/ID:"))
        group_layout.addWidget(self.txt_codigo)
        group_layout.addWidget(btn_add)
        
        right_layout.addWidget(group_prod)
        
        self.btn_pagar = QPushButton("Finalizar Venta")
        self.btn_pagar.setFixedHeight(100)
        self.btn_pagar.setStyleSheet("background-color: #27ae60; color: white; font-size: 20px; font-weight: bold;")
        self.btn_pagar.clicked.connect(self.finalizar_venta)
        
        btn_cancelar = QPushButton("Vaciar Carrito")
        btn_cancelar.setStyleSheet("background-color: #e74c3c; color: white; padding: 10px;")
        btn_cancelar.clicked.connect(self.vaciar_carrito)
        
        right_layout.addStretch()
        right_layout.addWidget(self.btn_pagar)
        right_layout.addWidget(btn_cancelar)
        
        main_layout.addLayout(right_layout, 1)

    def buscar_y_agregar(self):
        codigo = self.txt_codigo.text().strip()
        if not codigo: return
        
        try:
            db = DatabaseConnection()
            res = db.fetch_one("SELECT * FROM productos WHERE codigo = %s OR id = %s", (codigo, codigo))
            
            if res:
                if res['cantidad'] <= 0:
                    QMessageBox.warning(self, "Sin Stock", f"El producto {res['nombre']} no tiene stock disponible.")
                    return
                
                self.agregar_al_carrito(res)
                self.txt_codigo.clear()
            else:
                QMessageBox.warning(self, "No encontrado", "Código de producto no registrado.")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def agregar_al_carrito(self, p):
        # Verificar si ya está en el carrito
        for item in self.carrito:
            if item['id'] == p['id']:
                item['cant'] += 1
                item['subtotal'] = item['cant'] * float(item['precio'])
                self.actualizar_tabla()
                return
        
        self.carrito.append({
            'id': p['id'],
            'nombre': p['nombre'],
            'precio': float(p['precio_venta']),
            'cant': 1,
            'subtotal': float(p['precio_venta'])
        })
        self.actualizar_tabla()

    def actualizar_tabla(self):
        self.tabla_cart.blockSignals(True)
        self.tabla_cart.setRowCount(0)
        total = 0
        for item in self.carrito:
            row = self.tabla_cart.rowCount()
            self.tabla_cart.insertRow(row)
            
            item_id = QTableWidgetItem(str(item['id']))
            item_id.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)
            
            item_nombre = QTableWidgetItem(item['nombre'])
            item_nombre.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)
            
            item_precio = QTableWidgetItem(f"${item['precio']:.2f}")
            item_precio.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)
            
            item_cant = QTableWidgetItem(str(item['cant']))
            item_cant.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable | Qt.ItemIsEditable)
            
            item_sub = QTableWidgetItem(f"${item['subtotal']:.2f}")
            item_sub.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)
            
            self.tabla_cart.setItem(row, 0, item_id)
            self.tabla_cart.setItem(row, 1, item_nombre)
            self.tabla_cart.setItem(row, 2, item_precio)
            self.tabla_cart.setItem(row, 3, item_cant)
            self.tabla_cart.setItem(row, 4, item_sub)
            
            total += item['subtotal']
        
        self.lbl_total.setText(f"TOTAL: ${total:.2f}")
        self.tabla_cart.blockSignals(False)

    def on_item_changed(self, item):
        if item.column() == 3: # Columna Cantidad
            row = item.row()
            id_prod = int(self.tabla_cart.item(row, 0).text())
            
            try:
                nueva_cant = int(item.text())
                if nueva_cant <= 0: raise ValueError()
                
                # Verificar stock en DB
                db = DatabaseConnection()
                res = db.fetch_one("SELECT cantidad FROM productos WHERE id = %s", (id_prod,))
                
                if res and nueva_cant > res['cantidad']:
                    QMessageBox.warning(self, "Stock Insuficiente", f"Solo hay {res['cantidad']} unidades disponibles.")
                    self.actualizar_tabla() # Revertir
                    return
                
                # Actualizar carrito
                for p in self.carrito:
                    if p['id'] == id_prod:
                        p['cant'] = nueva_cant
                        p['subtotal'] = nueva_cant * p['precio']
                        break
                
                self.actualizar_tabla()
            except ValueError:
                QMessageBox.warning(self, "Error", "Ingrese una cantidad válida (número entero positivo).")
                self.actualizar_tabla()

    def vaciar_carrito(self):
        self.carrito = []
        self.actualizar_tabla()

    def finalizar_venta(self):
        if not self.carrito:
            QMessageBox.warning(self, "Carrito Vacío", "No hay productos para vender.")
            return

        total = sum(item['subtotal'] for item in self.carrito)
        detalles = []
        for item in self.carrito:
            detalles.append({
                'id_producto': item['id'],
                'cantidad': item['cant'],
                'precio_unitario': item['precio'],
                'subtotal': item['subtotal']
            })

        try:
            Venta.registrar(None, self.usuario.id, total, detalles)
            QMessageBox.information(self, "Éxito", "Venta registrada correctamente.")
            self.vaciar_carrito()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al registrar venta: {e}")
