import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
from db import DB
from datetime import datetime

class InventarioApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Inventario")
        self.db = DB()
        self.crear_interfaz()
        self.cargar_productos()
        self.cargar_totales()

    def crear_interfaz(self):
        # --- Barra de búsqueda ---
        frame_busqueda = tk.Frame(self.root)
        frame_busqueda.pack(pady=5)
        tk.Label(frame_busqueda, text="Buscar:").pack(side=tk.LEFT, padx=5)
        self.entry_buscar = tk.Entry(frame_busqueda)
        self.entry_buscar.pack(side=tk.LEFT, padx=5)
        tk.Button(frame_busqueda, text="Buscar", command=self.buscar_producto).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_busqueda, text="Mostrar Todo", command=self.cargar_productos).pack(side=tk.LEFT, padx=5)

        # --- Botones principales ---
        frame_botones = tk.Frame(self.root)
        frame_botones.pack(pady=10)
        tk.Button(frame_botones, text="Agregar Producto", command=self.agregar_producto).grid(row=0, column=0, padx=5)
        tk.Button(frame_botones, text="Editar Producto", command=self.editar_producto).grid(row=0, column=1, padx=5)
        tk.Button(frame_botones, text="Eliminar Producto", command=self.eliminar_producto).grid(row=0, column=2, padx=5)
        tk.Button(frame_botones, text="Entrada/Salida", command=self.movimiento_producto).grid(row=0, column=3, padx=5)
        tk.Button(frame_botones, text="Exportar CSV", command=self.exportar_csv).grid(row=0, column=4, padx=5)
        tk.Button(frame_botones, text="Ver Bajo Stock", command=self.ver_bajo_stock).grid(row=0, column=5, padx=5)
        tk.Button(frame_botones, text="Reporte Rápida Venta", command=self.reporte_rapida_venta).grid(row=0, column=6, padx=5)

        # --- Tabla ---
        columnas = ("Código", "Nombre", "Categoría", "Cantidad", "Precio Compra", "Precio Venta", "Ganancia")
        self.tabla = ttk.Treeview(self.root, columns=columnas, show="headings")
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=100)
        self.tabla.pack(pady=10)

        # --- Totales ---
        frame_totales = tk.Frame(self.root)
        frame_totales.pack(pady=5)
        self.label_invertido = tk.Label(frame_totales, text="Total Invertido: $0.00")
        self.label_invertido.pack(side=tk.LEFT, padx=20)
        self.label_ganancia = tk.Label(frame_totales, text="Total Ganancia: $0.00")
        self.label_ganancia.pack(side=tk.LEFT, padx=20)

    def cargar_productos(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        productos = self.db.obtener_productos_ordenados()
        bajo_stock = []
        for prod in productos:
            self.tabla.insert("", "end", values=prod)
            if prod[3] <= 3:  # Si cantidad <= 3
                bajo_stock.append(prod)
        self.cargar_totales()

        if bajo_stock:
            messagebox.showwarning("Stock Bajo", f"Hay {len(bajo_stock)} productos con stock <= 3.\nUsa 'Ver Bajo Stock' para verlos.")

    def cargar_totales(self):
        total_invertido, total_ganancia = self.db.obtener_totales()
        self.label_invertido.config(text=f"Total Invertido: ${total_invertido or 0:.2f}")
        self.label_ganancia.config(text=f"Total Ganancia: ${total_ganancia or 0:.2f}")

    def ver_bajo_stock(self):
        productos = [p for p in self.db.obtener_productos_ordenados() if p[3] <= 3]
        if not productos:
            messagebox.showinfo("Stock", "No hay productos con bajo stock.")
            return

        ventana = tk.Toplevel(self.root)
        ventana.title("Productos con Bajo Stock")

        columnas = ("Código", "Nombre", "Categoría", "Cantidad")
        tabla_bajo = ttk.Treeview(ventana, columns=columnas, show="headings")
        for col in columnas:
            tabla_bajo.heading(col, text=col)
        tabla_bajo.pack(pady=10)

        for prod in productos:
            tabla_bajo.insert("", "end", values=(prod[0], prod[1], prod[2], prod[3]))

    def reporte_rapida_venta(self):
        datos = self.db.obtener_ventas_rapidas()
        if not datos:
            messagebox.showinfo("Reporte", "No hay datos de ventas rápidas aún.")
            return

        ventana = tk.Toplevel(self.root)
        ventana.title("Productos que se venden más rápido")

        columnas = ("Código", "Nombre", "Categoría", "Días entre ventas")
        tabla_reporte = ttk.Treeview(ventana, columns=columnas, show="headings")
        for col in columnas:
            tabla_reporte.heading(col, text=col)
            tabla_reporte.column(col, width=120)
        tabla_reporte.pack(pady=10, fill="both", expand=True)

        for prod in datos:
            tabla_reporte.insert("", "end", values=prod)

    def buscar_producto(self):
        busqueda = self.entry_buscar.get().strip().lower()
        if not busqueda:
            self.cargar_productos()
            return
        resultados = self.db.buscar_productos(busqueda)
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        for prod in resultados:
            self.tabla.insert("", "end", values=prod)

    def agregar_producto(self):
        form = tk.Toplevel(self.root)
        form.title("Agregar Producto")
        form.grab_set()

        tk.Label(form, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
        entry_nombre = tk.Entry(form)
        entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form, text="Categoría:").grid(row=1, column=0, padx=5, pady=5)
        categorias = ["Herramientas", "Electrónica", "Ferretería", "Otros"]
        combo_categoria = ttk.Combobox(form, values=categorias, state="readonly")
        combo_categoria.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(form, text="Cantidad:").grid(row=2, column=0, padx=5, pady=5)
        entry_cantidad = tk.Entry(form)
        entry_cantidad.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(form, text="Precio Compra:").grid(row=3, column=0, padx=5, pady=5)
        entry_precio_compra = tk.Entry(form)
        entry_precio_compra.grid(row=3, column=1, padx=5, pady=5)

        tk.Label(form, text="Precio Venta:").grid(row=4, column=0, padx=5, pady=5)
        entry_precio = tk.Entry(form)
        entry_precio.grid(row=4, column=1, padx=5, pady=5)

        def guardar():
            nombre = entry_nombre.get().strip()
            categoria = combo_categoria.get().strip()
            try:
                cantidad = int(entry_cantidad.get())
                precio_compra = float(entry_precio_compra.get())
                precio = float(entry_precio.get())
            except ValueError:
                messagebox.showerror("Error", "Cantidad y precios deben ser numéricos")
                return
            if not nombre or not categoria:
                messagebox.showerror("Error", "Todos los campos son obligatorios")
                return

            codigo = self.db.generar_codigo_categoria(categoria)
            self.db.insertar_producto(codigo, nombre, categoria, cantidad, precio_compra, precio)
            self.cargar_productos()
            form.destroy()

        tk.Button(form, text="Guardar", command=guardar).grid(row=5, column=0, columnspan=2, pady=10)

    def editar_producto(self):
        seleccionado = self.tabla.selection()
        if not seleccionado:
            messagebox.showwarning("Advertencia", "Seleccione un producto para editar")
            return
        prod = self.tabla.item(seleccionado[0], "values")

        form = tk.Toplevel(self.root)
        form.title("Editar Producto")
        form.grab_set()

        tk.Label(form, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
        entry_nombre = tk.Entry(form)
        entry_nombre.insert(0, prod[1])
        entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form, text="Categoría:").grid(row=1, column=0, padx=5, pady=5)
        categorias = ["Herramientas", "Electrónica", "Ferretería", "Otros"]
        combo_categoria = ttk.Combobox(form, values=categorias, state="readonly")
        combo_categoria.set(prod[2])
        combo_categoria.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(form, text="Cantidad:").grid(row=2, column=0, padx=5, pady=5)
        entry_cantidad = tk.Entry(form)
        entry_cantidad.insert(0, prod[3])
        entry_cantidad.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(form, text="Precio Compra:").grid(row=3, column=0, padx=5, pady=5)
        entry_precio_compra = tk.Entry(form)
        entry_precio_compra.insert(0, prod[4])
        entry_precio_compra.grid(row=3, column=1, padx=5, pady=5)

        tk.Label(form, text="Precio Venta:").grid(row=4, column=0, padx=5, pady=5)
        entry_precio = tk.Entry(form)
        entry_precio.insert(0, prod[5])
        entry_precio.grid(row=4, column=1, padx=5, pady=5)

        def guardar():
            nombre = entry_nombre.get().strip()
            categoria = combo_categoria.get().strip()
            try:
                cantidad = int(entry_cantidad.get())
                precio_compra = float(entry_precio_compra.get())
                precio = float(entry_precio.get())
            except ValueError:
                messagebox.showerror("Error", "Cantidad y precios deben ser numéricos")
                return
            if not nombre or not categoria:
                messagebox.showerror("Error", "Todos los campos son obligatorios")
                return

            self.db.actualizar_producto(prod[0], nombre, categoria, cantidad, precio_compra, precio)
            self.cargar_productos()
            form.destroy()

        tk.Button(form, text="Guardar", command=guardar).grid(row=5, column=0, columnspan=2, pady=10)

    def eliminar_producto(self):
        seleccionado = self.tabla.selection()
        if not seleccionado:
            messagebox.showwarning("Advertencia", "Seleccione un producto para eliminar")
            return
        prod = self.tabla.item(seleccionado[0], "values")
        confirmar = messagebox.askyesno("Confirmar", f"¿Eliminar {prod[1]}?")
        if confirmar:
            self.db.eliminar_producto(prod[0])
            self.cargar_productos()

    def movimiento_producto(self):
        seleccionado = self.tabla.selection()
        if not seleccionado:
            messagebox.showwarning("Advertencia", "Seleccione un producto")
            return
        prod = self.tabla.item(seleccionado[0], "values")

        form = tk.Toplevel(self.root)
        form.title("Movimiento de Producto")
        form.grab_set()

        tk.Label(form, text="Tipo (entrada/salida):").grid(row=0, column=0, padx=5, pady=5)
        entry_tipo = tk.Entry(form)
        entry_tipo.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form, text="Cantidad:").grid(row=1, column=0, padx=5, pady=5)
        entry_cantidad = tk.Entry(form)
        entry_cantidad.grid(row=1, column=1, padx=5, pady=5)

        def guardar():
            tipo = entry_tipo.get().strip().lower()
            try:
                cantidad = int(entry_cantidad.get())
            except ValueError:
                messagebox.showerror("Error", "Cantidad debe ser numérica")
                return

            if tipo == "entrada":
                nueva_cantidad = int(prod[3]) + cantidad
            elif tipo == "salida":
                nueva_cantidad = int(prod[3]) - cantidad
            else:
                messagebox.showerror("Error", "Tipo inválido")
                return

            self.db.actualizar_producto(prod[0], prod[1], prod[2], nueva_cantidad, prod[4], prod[5])
            self.cargar_productos()
            form.destroy()

        tk.Button(form, text="Guardar", command=guardar).grid(row=2, column=0, columnspan=2, pady=10)

    def exportar_csv(self):
        archivo = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV", "*.csv")])
        if archivo:
            productos = self.db.obtener_productos_ordenados()
            with open(archivo, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Código", "Nombre", "Categoría", "Cantidad", "Precio Compra", "Precio Venta", "Ganancia"])
                writer.writerows(productos)
            messagebox.showinfo("Éxito", "Inventario exportado correctamente")


if __name__ == "__main__":
    root = tk.Tk()
    app = InventarioApp(root)
    root.mainloop()
