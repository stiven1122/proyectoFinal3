import os
import shutil
import json

class FileManager:
    """Gestiona operaciones con archivos y directorios"""
    
    @staticmethod
    def crear_estructura_directorios(ruta_base):
        if os.path.exists(ruta_base):
            return False
        os.makedirs(os.path.join(ruta_base, "commits"))
        os.makedirs(os.path.join(ruta_base, "objects"))
        return True
    
    @staticmethod
    def archivo_existe(ruta):
        return os.path.exists(ruta)
    
    @staticmethod
    def es_directorio(ruta):
        return os.path.isdir(ruta)
    
    @staticmethod
    def copiar_archivo(origen, destino):
        shutil.copy2(origen, destino)
    
    @staticmethod
    def leer_json(ruta):
        with open(ruta, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    @staticmethod
    def escribir_json(ruta, datos, indent=2):
        with open(ruta, 'w', encoding='utf-8') as f:
            json.dump(datos, f, indent=indent, ensure_ascii=False)
    
    @staticmethod
    def listar_archivos(directorio, extension=None):
        archivos = os.listdir(directorio)
        if extension:
            archivos = [f for f in archivos if f.endswith(extension)]
        return archivos