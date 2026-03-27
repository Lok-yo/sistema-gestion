# ============================================================
#  Sistema de Gestión - Archivo Principal
# ============================================================

def bienvenida():
    print("=== Sistema de Gestión v1.0 ===")
    print("Proyecto inicial - rama principal")

# ------------------------------------------------------------
# MÓDULO: Inventario
# Rama: feature/inventario
# ------------------------------------------------------------
inventario = {}

def agregar_producto(nombre, cantidad, precio):
    """Agrega o actualiza un producto en el inventario."""
    inventario[nombre] = {"cantidad": cantidad, "precio": precio}
    print(f"📦 Producto agregado: {nombre} | Cant: {cantidad} | Precio: ${precio}")

def consultar_stock(nombre):
    """Consulta el stock disponible de un producto."""
    if nombre in inventario:
        p = inventario[nombre]
        print(f"🔍 {nombre}: {p['cantidad']} unidades a ${p['precio']} c/u")
    else:
        print(f"⚠️  Producto '{nombre}' no encontrado en inventario.")

def reporte_inventario():
    """Imprime el reporte completo del inventario."""
    print("📊 Reporte de Inventario:")
    total = 0
    for nombre, datos in inventario.items():
        subtotal = datos["cantidad"] * datos["precio"]
        total += subtotal
        print(f"   {nombre}: {datos['cantidad']} uds | ${datos['precio']} | Subtotal: ${subtotal}")
    print(f"   💰 Valor total del inventario: ${total}")

if __name__ == "__main__":
    bienvenida()
    agregar_producto("Laptop", 10, 15000)
    agregar_producto("Mouse", 50, 250)
    agregar_producto("Teclado", 30, 450)
    consultar_stock("Laptop")
    reporte_inventario()
