from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QFrame, QGridLayout, QPushButton)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from database.connection import DatabaseConnection

class ReportesView(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.actualizar_reportes()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)

        # Header con botón refrescar
        header = QHBoxLayout()
        lbl_titulo = QLabel("Panel de Reportes")
        lbl_titulo.setFont(QFont("Arial", 18, QFont.Bold))
        
        self.btn_refrescar = QPushButton("Refrescar Datos")
        self.btn_refrescar.setStyleSheet("background-color: #34495e; color: white; padding: 10px 20px;")
        self.btn_refrescar.clicked.connect(self.actualizar_reportes)
        
        header.addWidget(lbl_titulo)
        header.addStretch()
        header.addWidget(self.btn_refrescar)
        layout.addLayout(header)

        self.grid = QGridLayout()
        layout.addLayout(self.grid)
        layout.addStretch()

    def showEvent(self, event):
        """Se activa cada vez que la pestaña se vuelve visible"""
        super().showEvent(event)
        self.actualizar_reportes()

    def actualizar_reportes(self):
        try:
            db = DatabaseConnection()
            
            # 1. Ventas Totales
            res_total = db.fetch_one("SELECT SUM(total) as total FROM ventas")
            total_v = res_total['total'] if res_total['total'] else 0
            
            # 2. Stock Bajo
            res_stock = db.fetch_one("SELECT COUNT(*) as cuenta FROM productos WHERE cantidad < 5")
            bajo_stock = res_stock['cuenta'] if res_stock else 0
            
            # 3. Total Clientes
            res_clientes = db.fetch_one("SELECT COUNT(*) as cuenta FROM clientes")
            n_clientes = res_clientes['cuenta'] if res_clientes else 0

            # Limpiar grid
            for i in reversed(range(self.grid.count())): 
                self.grid.itemAt(i).widget().setParent(None)

            self.grid.addWidget(self.crear_tarjeta("Ventas Totales", f"${total_v:.2f}", "#e67e22"), 0, 0)
            self.grid.addWidget(self.crear_tarjeta("Stock Crítico (<5)", str(bajo_stock), "#e74c3c"), 0, 1)
            self.grid.addWidget(self.crear_tarjeta("Total Clientes", str(n_clientes), "#2ecc71"), 1, 0)
            self.grid.addWidget(self.crear_tarjeta("Estado Sistema", "Online", "#3498db"), 1, 1)

        except Exception as e:
            print(f"Error en reportes: {e}")

    def crear_tarjeta(self, titulo, valor, color):
        frame = QFrame()
        frame.setStyleSheet(f"background-color: {color}; color: white; border-radius: 15px;")
        frame_layout = QVBoxLayout(frame)
        frame_layout.setContentsMargins(20, 20, 20, 20)
        
        lbl_titulo = QLabel(titulo)
        lbl_titulo.setFont(QFont("Arial", 14))
        
        lbl_valor = QLabel(valor)
        lbl_valor.setFont(QFont("Arial", 28, QFont.Bold))
        lbl_valor.setAlignment(Qt.AlignCenter)
        
        frame_layout.addWidget(lbl_titulo)
        frame_layout.addWidget(lbl_valor)
        
        return frame
