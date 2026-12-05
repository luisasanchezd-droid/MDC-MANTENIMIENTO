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
        resultado = subprocess.run(
            comando, capture_output=True, text=True, timeout=10
            )
        return resultado.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""

def nombre_procesador():
    """Obtiene el nombre comercial del procesador según el sistema."""
    sistema = platform.system()
    if sistema == "Linux":
        try:
            with open("/proc/cpuinfo", encoding="utf-8") as archivo:
                for linea in archivo:
                    if linea.startswith("model name"):
                        return linea.split(":", 1)[1].strip()
        except OSError:
            pass
    elif sistema == "Windows":
        texto = ejecutar(["powershell", "-NoProfile", "-Command",
                          "(Get-CimInstance Win32_Processor).Name"])
        if texto:
            return texto
    elif sistema == "Darwin":
        texto = ejecutar(["sysctl", "-n", "machdep.cpu.brand_string"])
        if texto:
            return texto
    return platform.processor() or "No disponible"

def info_procesador():
    titulo("PROCESADOR")
    print("Modelo :", nombre_procesador())
    print("Núcleos físicos :", psutil.cpu_count(logical=False))
    print("Núcleos lógicos :", psutil.cpu_count(logical=True))
    frecuencia = psutil.cpu_freq()
    if frecuencia:
        print("Frecuencia máxima :", round(frecuencia.max), "MHz")

def info_memoria():
    titulo("MEMORIA RAM")
    ram = psutil.virtual_memory()
    swap = psutil.swap_memory()
    print("RAM total :", bytes_a_gb(ram.total), "GB")
    print("Memoria virtual :", bytes_a_gb(swap.total), "GB")

def modelos_disco():
    """Devuelve el texto con los modelos de disco, según el sistema."""
    sistema = platform.system()
    if sistema == "Linux":
        return ejecutar(["lsblk", "-d", "-o", "NAME,MODEL,SIZE"])
    if sistema == "Windows":
        return ejecutar(["powershell", "-NoProfile", "-Command",
                         "Get-CimInstance Win32_DiskDrive | "
                         "ForEach-Object { $_.Model }"])
    return ""