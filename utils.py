import hashlib
from datetime import datetime

def generar_id(contenido):
    """Genera un ID único basado en el contenido y timestamp"""
    timestamp = datetime.now().isoformat()
    hash_input = f"{contenido}{timestamp}".encode('utf-8')
    return hashlib.sha256(hash_input).hexdigest()[:10]

def obtener_fecha_actual():
    """Retorna la fecha y hora actual formateada"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")