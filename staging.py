from file_manager import FileManager

class StagingArea:
    """Maneja el área de preparación de archivos"""
    
    def __init__(self, staging_file):
        self.staging_file = staging_file
        self._inicializar_staging()
    
    def _inicializar_staging(self):
        if not FileManager.archivo_existe(self.staging_file):
            FileManager.escribir_json(self.staging_file, [])
    
    def agregar_archivo(self, nombre_archivo):
        archivos = self.obtener_archivos()
        if nombre_archivo in archivos:
            return False
        archivos.append(nombre_archivo)
        FileManager.escribir_json(self.staging_file, archivos)
        return True
    
    def obtener_archivos(self):
        return FileManager.leer_json(self.staging_file)
    
    def limpiar(self):
        FileManager.escribir_json(self.staging_file, [])
    
    def esta_vacio(self):
        return len(self.obtener_archivos()) == 0