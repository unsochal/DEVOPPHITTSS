import signal
import time


def manejar_cierre(signum, frame):
    """Maneja el cierre ordenado de la aplicación (Factor IX)"""
    print("\n⏹️  Señal de cierre recibida. Cerrando app limpiamente...")
    print("✅ App finalizada correctamente")
    raise SystemExit(0)


def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir por cero")
    return a / b


if __name__ == "__main__":
    signal.signal(signal.SIGINT, manejar_cierre)
    signal.signal(signal.SIGTERM, manejar_cierre)
    print("📱 App en espera (escuchando señales)...")
    while True:
        time.sleep(1)
