# ============================================================
#  Sistema de Gestión - Archivo Principal
# ============================================================

def bienvenida():
    print("=== Sistema de Gestión v1.0 ===")
    print("Proyecto inicial - rama principal")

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

if __name__ == "__main__":
    bienvenida()
    crear_notificacion("admin", "Nuevo usuario registrado", "info")
    crear_notificacion("admin", "Stock bajo en Laptop", "alerta")
    crear_notificacion("lok-yo", "Bienvenido al sistema", "info")
    enviar_notificaciones()
    bandeja_entrada("admin")
