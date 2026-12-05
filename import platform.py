import platform
import psutil

def bytes_a_gb(valor):
    """Convierte bytes a gigabytes con un decimal."""
    return round(valor / (1024 ** 3), 1)

def titulo(texto):
    """Imprime un encabezado de sección."""
    print()
    print("=" * 60)
    print(texto)
    print("=" * 60)

def info_sistema():
    titulo("SISTEMA")
    print("Sistema operativo :", platform.system(), platform.release())
    print("Nombre del equipo :", platform.node())
    print("Arquitectura :", platform.machine())

if __name__ == "__main__":
    info_sistema()

def ejecutar(comando):
    """Ejecuta un comando del sistema y devuelve su salida como texto.
    Si el comando falla o no existe, devuelve una cadena vacía."""
    try: