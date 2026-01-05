# Sistema de Gestión de Ferretería (SGF) 🔨

Este proyecto es una aplicación de escritorio profesional para la gestión integral de una ferretería. Permite administrar inventarios, registrar ventas en tiempo real, gestionar carteras de clientes/proveedores y visualizar reportes estadísticos.

## Características Destacadas

- **Gestión de Inventario Sincronizada**: CRUD completo de productos con integración de categorías y alertas de stock crítico.
- **Punto de Venta (POS) Inteligente**: 
  - Búsqueda instantánea de productos por código o ID.
  - Carrito de compras con **edición dinámica de cantidades**.
  - Validación de stock en tiempo real antes de finalizar la transacción.
- **Panel de Reportes Interactivo**: Visualización de ventas totales, clientes registrados y productos con bajo stock, con actualización automática y manual.
- **Gestión de Contactos**: Módulos dedicados para Clientes y Proveedores con persistencia total en base de datos.
- **Seguridad**: Sistema de autenticación de usuarios con roles (Administrador/Empleado).

## Tecnologías Utilizadas

- **Lenguaje**: Python 3.12
- **Interfaz Gráfica**: PyQt5
- **Base de Datos**: MySQL (vía PyMySQL)
- **Arquitectura**: Patrón MVC (Modelo-Vista-Controlador)

## Instalación y Configuración

1. **Requisitos Previos**: Tener instalado Python 3.x y un servidor MySQL (como XAMPP o MariaDB).
2. **Instalar Dependencias**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Inicializar Base de Datos**: Asegúrate de que MySQL esté corriendo y ejecuta:
   ```bash
   python setup_db.py
   ```
   Esto creará la base de datos `ferreteria_db` y las tablas necesarias.
4. **Poblar Categorías**:
   ```bash
   python -c "from database.connection import DatabaseConnection; db=DatabaseConnection(); db.execute_query(\"INSERT IGNORE INTO categorias (nombre) VALUES ('General'), ('Herramientas'), ('Construcción'), ('Electricidad'), ('Plomería')\")"
   ```

## 🚀 Uso Rápido

1. Ejecuta el archivo principal:
   ```bash
   python main.py
   ```
2. Inicia sesión con las credenciales por defecto:
   - **Usuario**: `admin`
   - **Contraseña**: `admin123`
3. Explora las pestañas laterales para gestionar tu negocio.


