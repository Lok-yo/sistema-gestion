# ============================================================
#  Sistema de Gestión - Archivo Principal
# ============================================================

def bienvenida():
    print("=== Sistema de Gestión v1.0 ===")
    print("Proyecto inicial - rama principal")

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

if __name__ == "__main__":
    bienvenida()
    registrar_evento("LOGIN", "admin inició sesión")
    registrar_evento("CONSULTA", "revisó inventario")
    generar_reporte_diario()
    exportar_csv()
