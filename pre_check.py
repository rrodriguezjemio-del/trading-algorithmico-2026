# pre_check.py
import subprocess
import sys
import socket
import os

def check_port_available(port):
    # Devuelve True si el puerto está disponible, False si está en uso.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.bind(("127.0.0.1", port))
            return True # El puerto está disponible
        except socket.error:
            return False # El puerto está en uso

def check_ib_gateway_installed(path=r"C:\Jts"):
    # Comprueba si el directorio de instalación predeterminado existe.
    return os.path.isdir(path)

def check_installation():
    print("🔍 Verificando preparación para el curso...")
    print("=" * 50)

    # --- Realizar las comprobaciones ---
    try:
        python_version_ok = sys.version_info.major == 3 and sys.version_info.minor >= 8
    except:
        python_version_ok = False

    try:
        import ib_insync
        ib_insync_installed = True
    except ImportError:
        ib_insync_installed = False
    
    ib_gateway_installed = check_ib_gateway_installed()
    port_7497_available = check_port_available(7497)

    # --- Imprimir resultados de la comprobación inicial ---
    if python_version_ok:
        print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    else:
        py_version = f"{sys.version_info.major}.{sys.version_info.minor}" if 'sys' in locals() and hasattr(sys, 'version_info') else "no detectada"
        print(f"❌ Python 3.8+ no encontrado (tienes la versión {py_version})")

    if ib_insync_installed:
        print("✅ ib_insync instalado")
    else:
        print("❌ ib_insync no instalado. Ejecuta: pip install --upgrade ib_insync")

    print("\n📋 Para el 31 de diciembre necesitas:")
    print("1. IB Gateway INSTALADO")
    print("2. Seleccionar 'IB API' al iniciar")
    print("3. Puerto 7497 configurado para la API")
    print("4. Usuario y contraseña de IBKR a mano")

    # --- Imprimir el estado actual de la configuración clave ---
    print("\n🎯 Estado actual:")
    status_symbol_gw = "✅" if ib_gateway_installed else "❌"
    print(f"{status_symbol_gw} IB Gateway instalado")

    status_symbol_port = "✅" if port_7497_available else "❌"
    print(f"{status_symbol_port} Puerto 7497 disponible para usar")
    
    if not port_7497_available:
        print("   (Parece que un programa ya está usando el puerto 7497, ¿quizás TWS o Gateway ya están abiertos?)")

    print("\n🚀 ¡Nos vemos el 31 a las 10:00 AM para completar la configuración!")

if __name__ == "__main__":
    check_installation()