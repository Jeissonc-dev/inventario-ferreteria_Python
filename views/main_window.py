from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QLabel, QStackedWidget, QFrame)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

# Importar las nuevas vistas
from views.inventario_view import InventarioView
from views.clientes_view import ClientesView
from views.proveedores_view import ProveedoresView
from views.ventas_view import VentasView
from views.reportes_view import ReportesView

class MainWindow(QMainWindow):
    def __init__(self, usuario):
        super().__init__()
        self.usuario = usuario
        self.setWindowTitle("Sistema de Gestión de Ferretería")
        self.setGeometry(100, 100, 1200, 800)
        
        self.init_ui()

    def init_ui(self):
        # Widget Central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout Principal (Horizontal: Sidebar + Contenido)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # --- SIDEBAR (Menú Lateral) ---
        sidebar = QFrame()
        sidebar.setFixedWidth(250)
        sidebar.setStyleSheet("background-color: #2c3e50; color: white;")
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(0, 20, 0, 20)
        sidebar_layout.setSpacing(10)

        # Info Usuario
        lbl_user = QLabel(f"Usuario:\n{self.usuario.username}")
        lbl_user.setAlignment(Qt.AlignCenter)
        lbl_user.setFont(QFont("Arial", 12, QFont.Bold))
        lbl_user.setStyleSheet("padding: 10px; border-bottom: 1px solid #34495e;")
        sidebar_layout.addWidget(lbl_user)

        # Botones de Navegación
        self.btn_inventario = self.crear_boton_menu("Inventario")
        self.btn_clientes = self.crear_boton_menu("Clientes")
        self.btn_proveedores = self.crear_boton_menu("Proveedores")
        self.btn_ventas = self.crear_boton_menu("Ventas")
        self.btn_reportes = self.crear_boton_menu("Reportes")
        
        sidebar_layout.addWidget(self.btn_inventario)
        sidebar_layout.addWidget(self.btn_clientes)
        sidebar_layout.addWidget(self.btn_proveedores)
        sidebar_layout.addWidget(self.btn_ventas)
        sidebar_layout.addWidget(self.btn_reportes)
        
        sidebar_layout.addStretch() # Empujar botones hacia arriba

        # Botón Salir
        btn_salir = QPushButton("Cerrar Sesión")
        btn_salir.setStyleSheet("""
            QPushButton {
                background-color: #c0392b;
                color: white;
                border: none;
                padding: 15px;
                font-size: 14px;
                text-align: left;
                padding-left: 30px;
            }
            QPushButton:hover {
                background-color: #e74c3c;
            }
        """)
        btn_salir.clicked.connect(self.close)
        sidebar_layout.addWidget(btn_salir)

        main_layout.addWidget(sidebar)

        # --- ÁREA DE CONTENIDO ---
        content_area = QFrame()
        content_area.setStyleSheet("background-color: #ecf0f1;")
        content_layout = QVBoxLayout(content_area)
        content_layout.setContentsMargins(20, 20, 20, 20)

        # Título de Sección
        self.lbl_titulo_seccion = QLabel("Inventario")
        self.lbl_titulo_seccion.setFont(QFont("Arial", 24, QFont.Bold))
        self.lbl_titulo_seccion.setStyleSheet("color: #2c3e50; margin-bottom: 20px;")
        content_layout.addWidget(self.lbl_titulo_seccion)

        # Stacked Widget para cambiar vistas
        self.stacked_widget = QStackedWidget()
        
        # Instanciar las vistas reales
        self.page_inventario = InventarioView()
        self.page_clientes = ClientesView()
        self.page_proveedores = ProveedoresView()
        self.page_ventas = VentasView(self.usuario)
        self.page_reportes = ReportesView()
        
        self.stacked_widget.addWidget(self.page_inventario)
        self.stacked_widget.addWidget(self.page_clientes)
        self.stacked_widget.addWidget(self.page_proveedores)
        self.stacked_widget.addWidget(self.page_ventas)
        self.stacked_widget.addWidget(self.page_reportes)

        content_layout.addWidget(self.stacked_widget)
        main_layout.addWidget(content_area)

        # Conectar señales
        self.btn_inventario.clicked.connect(lambda: self.cambiar_pagina(0, "Inventario"))
        self.btn_clientes.clicked.connect(lambda: self.cambiar_pagina(1, "Clientes"))
        self.btn_proveedores.clicked.connect(lambda: self.cambiar_pagina(2, "Proveedores"))
        self.btn_ventas.clicked.connect(lambda: self.cambiar_pagina(3, "Ventas"))
        self.btn_reportes.clicked.connect(lambda: self.cambiar_pagina(4, "Reportes"))

    def crear_boton_menu(self, texto):
        btn = QPushButton(texto)
        btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                border: none;
                padding: 15px;
                font-size: 16px;
                text-align: left;
                padding-left: 30px;
            }
            QPushButton:hover {
                background-color: #34495e;
                border-left: 5px solid #3498db;
            }
        """)
        return btn

    def cambiar_pagina(self, index, titulo):
        self.stacked_widget.setCurrentIndex(index)
        self.lbl_titulo_seccion.setText(titulo)
