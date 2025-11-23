import os
from file_manager import FileManager
from utils import generar_id, obtener_fecha_actual

class CommitManager:
    """Maneja la creación y lectura de commits"""
    
    def __init__(self, commits_path, objects_path, repo_path):
        self.commits_path = commits_path
        self.objects_path = objects_path
        self.repo_path = repo_path
    
    def crear_commit(self, mensaje, archivos_staging):
        if not archivos_staging:
            return None
        
        commit_content = mensaje + "".join(archivos_staging)
        commit_id = generar_id(commit_content)
        
        archivos_guardados = []
        for filename in archivos_staging:
            file_path = os.path.join(self.repo_path, filename)
            
            if not FileManager.archivo_existe(file_path):
                continue
            
            nombre_base, extension = os.path.splitext(filename)
            object_name = f"{nombre_base}_{commit_id}{extension}"
            object_path = os.path.join(self.objects_path, object_name)
            
            FileManager.copiar_archivo(file_path, object_path)
            
            archivos_guardados.append({
                "nombre_original": filename,
                "nombre_objeto": object_name
            })
        
        if not archivos_guardados:
            return None
        
        commit_data = {
            "id": commit_id,
            "mensaje": mensaje,
            "fecha": obtener_fecha_actual(),
            "archivos": archivos_guardados
        }
        
        commit_file = os.path.join(self.commits_path, f"{commit_id}.json")
        FileManager.escribir_json(commit_file, commit_data)
        
        return commit_id
    
    def obtener_commit(self, commit_id):
        commit_file = os.path.join(self.commits_path, f"{commit_id}.json")
        if not FileManager.archivo_existe(commit_file):
            return None
        return FileManager.leer_json(commit_file)
    
    def listar_commits(self):
        commits = []
        archivos = FileManager.listar_archivos(self.commits_path, ".json")
        
        for filename in archivos:
            commit_file = os.path.join(self.commits_path, filename)
            commits.append(FileManager.leer_json(commit_file))
        
        commits.sort(key=lambda x: x['fecha'], reverse=True)
        return commits
    
    def restaurar_commit(self, commit_id):
        commit_data = self.obtener_commit(commit_id)
        if not commit_data:
            return -1
        
        restaurados = 0
        for archivo in commit_data['archivos']:
            object_path = os.path.join(self.objects_path, archivo['nombre_objeto'])
            file_path = os.path.join(self.repo_path, archivo['nombre_original'])
            
            if not FileManager.archivo_existe(object_path):
                continue
            
            FileManager.copiar_archivo(object_path, file_path)
            restaurados += 1
        
        return restaurados