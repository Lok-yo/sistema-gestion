# ============================================================
#  Sistema de Gestión - Archivo Principal
# ============================================================

def bienvenida():
    print("=== Sistema de Gestión v1.0 ===")
    print("Proyecto inicial - rama principal")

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

if __name__ == "__main__":
    bienvenida()
    crear_usuario("León", "lleonalmaza@gmail.com", "admin")
    crear_usuario("Invitado", "guest@example.com")
    listar_usuarios()
    eliminar_usuario("guest@example.com")
