# ============================================================
#  Sistema de Gestión - Archivo Principal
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

if __name__ == "__main__":
    bienvenida()
    autenticar_usuario("admin", "1234")
    cerrar_sesion("admin")
