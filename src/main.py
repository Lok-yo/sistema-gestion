# ============================================================
#  Sistema de Gestión - Archivo Principal
#  Versión final - todos los módulos integrados
# ============================================================

def bienvenida():
    print("=== Sistema de Gestión v1.0 ===")
    print("Proyecto inicial - rama principal")

# ------------------------------------------------------------
# MÓDULO: Autenticación
# Rama: feature/autenticacion
# ------------------------------------------------------------
def autenticar_usuario(usuario, contrasena):
    """Verifica las credenciales del usuario."""
    usuarios_validos = {"admin": "1234", "lok-yo": "pass123"}
    if usuario in usuarios_validos and usuarios_validos[usuario] == contrasena:
        print(f"✅ Acceso concedido para: {usuario}")
        return True
    print("❌ Credenciales incorrectas.")
    return False

def cerrar_sesion(usuario):
    """Cierra la sesión del usuario activo."""
    print(f"👋 Sesión cerrada para: {usuario}")

# ------------------------------------------------------------
# MÓDULO: Gestión de Usuarios
# Rama: feature/usuarios
# ------------------------------------------------------------
usuarios_db = []

def crear_usuario(nombre, correo, rol="lector"):
    """Registra un nuevo usuario en el sistema."""
    usuario = {"nombre": nombre, "correo": correo, "rol": rol}
    usuarios_db.append(usuario)
    print(f"👤 Usuario creado: {nombre} ({rol})")
    return usuario

def listar_usuarios():
    """Muestra todos los usuarios registrados."""
    print("📋 Lista de usuarios:")
    for u in usuarios_db:
        print(f"   - {u['nombre']} | {u['correo']} | {u['rol']}")

def eliminar_usuario(correo):
    """Elimina un usuario por su correo."""
    global usuarios_db
    antes = len(usuarios_db)
    usuarios_db = [u for u in usuarios_db if u["correo"] != correo]
    if len(usuarios_db) < antes:
        print(f"🗑️  Usuario con correo {correo} eliminado.")
    else:
        print("⚠️  Usuario no encontrado.")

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

# ------------------------------------------------------------
# MÓDULO: Reportes
# Rama: feature/reportes
# ------------------------------------------------------------
from datetime import datetime

registros_log = []

def generar_reporte_diario(fecha=None):
    """Genera el reporte de actividad del día."""
    fecha = fecha or datetime.now().strftime("%Y-%m-%d")
    print(f"📄 Reporte diario - {fecha}")
    print(f"   Registros del día: {len(registros_log)}")
    for log in registros_log:
        print(f"   [{log['hora']}] {log['accion']} - {log['detalle']}")

def registrar_evento(accion, detalle):
    """Registra un evento en el log del sistema."""
    evento = {
        "hora": datetime.now().strftime("%H:%M:%S"),
        "accion": accion,
        "detalle": detalle
    }
    registros_log.append(evento)
    print(f"📝 Evento registrado: [{accion}] {detalle}")

def exportar_csv(nombre_archivo="reporte.csv"):
    """Simula la exportación del reporte en formato CSV."""
    print(f"📤 Exportando reporte a {nombre_archivo}...")
    print("   hora,accion,detalle")
    for log in registros_log:
        print(f"   {log['hora']},{log['accion']},{log['detalle']}")
    print(f"✅ Exportación completada: {nombre_archivo}")

# ------------------------------------------------------------
# MÓDULO: Notificaciones
# Rama: feature/notificaciones
# ------------------------------------------------------------
cola_notificaciones = []

def crear_notificacion(destinatario, mensaje, tipo="info"):
    """Crea y encola una nueva notificación."""
    notif = {"destinatario": destinatario, "mensaje": mensaje, "tipo": tipo, "leida": False}
    cola_notificaciones.append(notif)
    icono = {"info": "ℹ️", "alerta": "⚠️", "error": "❌"}.get(tipo, "📢")
    print(f"{icono}  Notificación creada para {destinatario}: {mensaje}")

def enviar_notificaciones():
    """Envía todas las notificaciones pendientes."""
    pendientes = [n for n in cola_notificaciones if not n["leida"]]
    print(f"📬 Enviando {len(pendientes)} notificación(es) pendiente(s)...")
    for n in pendientes:
        n["leida"] = True
        print(f"   ✉️  [{n['tipo'].upper()}] → {n['destinatario']}: {n['mensaje']}")
    print("✅ Todas las notificaciones enviadas.")

def bandeja_entrada(destinatario):
    """Muestra las notificaciones de un destinatario."""
    mis_notifs = [n for n in cola_notificaciones if n["destinatario"] == destinatario]
    print(f"📥 Bandeja de {destinatario} ({len(mis_notifs)} mensaje(s)):")
    for n in mis_notifs:
        estado = "✅ leída" if n["leida"] else "🔵 nueva"
        print(f"   [{estado}] {n['mensaje']}")

# ------------------------------------------------------------
# PUNTO DE ENTRADA PRINCIPAL
# ------------------------------------------------------------
if __name__ == "__main__":
    bienvenida()

    print("\n--- Autenticación ---")
    autenticar_usuario("admin", "1234")
    cerrar_sesion("admin")

    print("\n--- Usuarios ---")
    crear_usuario("León", "lleonalmaza@gmail.com", "admin")
    crear_usuario("Invitado", "guest@example.com")
    listar_usuarios()
    eliminar_usuario("guest@example.com")

    print("\n--- Inventario ---")
    agregar_producto("Laptop", 10, 15000)
    agregar_producto("Mouse", 50, 250)
    agregar_producto("Teclado", 30, 450)
    consultar_stock("Laptop")
    reporte_inventario()

    print("\n--- Reportes ---")
    registrar_evento("LOGIN", "admin inició sesión")
    registrar_evento("CONSULTA", "revisó inventario")
    generar_reporte_diario()
    exportar_csv()

    print("\n--- Notificaciones ---")
    crear_notificacion("admin", "Nuevo usuario registrado", "info")
    crear_notificacion("admin", "Stock bajo en Laptop", "alerta")
    crear_notificacion("lok-yo", "Bienvenido al sistema", "info")
    enviar_notificaciones()
    bandeja_entrada("admin")
