import os
from file_manager import FileManager
from staging import StagingArea
from commit import CommitManager

class MiniGit:
    """Sistema de control de versiones MiniGit"""
    
    def __init__(self, repo_path="."):
        self.repo_path = repo_path
        self.minigit_path = os.path.join(repo_path, ".minigit")
        self.commits_path = os.path.join(self.minigit_path, "commits")
        self.objects_path = os.path.join(self.minigit_path, "objects")
        self.staging_file = os.path.join(self.minigit_path, "staging.json")
        
        if self._esta_inicializado():
            self.staging = StagingArea(self.staging_file)
            self.commit_manager = CommitManager(
                self.commits_path, 
                self.objects_path, 
                self.repo_path
            )
    
    def _esta_inicializado(self):
        return FileManager.archivo_existe(self.minigit_path)
    
    def _verificar_inicializacion(self):
        if not self._esta_inicializado():
            print(" Error: No hay repositorio MiniGit. Ejecuta 'init' primero")
            return False
        return True
    
    def init(self):
        if self._esta_inicializado():
            print(" El repositorio MiniGit ya está inicializado")
            return False
        
        exito = FileManager.crear_estructura_directorios(self.minigit_path)
        
        if exito:
            self.staging = StagingArea(self.staging_file)
            self.commit_manager = CommitManager(
                self.commits_path, 
                self.objects_path, 
                self.repo_path
            )
            print(" Repositorio MiniGit inicializado correctamente")
            return True
        
        return False
    
    def add(self, filename):
        if not self._verificar_inicializacion():
            return False
        
        file_path = os.path.join(self.repo_path, filename)
        
        if not FileManager.archivo_existe(file_path):
            print(f" Error: El archivo '{filename}' no existe")
            return False
        
        if FileManager.es_directorio(file_path):
            print(f" Error: '{filename}' es un directorio, no un archivo")
            return False
        
        agregado = self.staging.agregar_archivo(filename)
        
        if agregado:
            print(f" Archivo '{filename}' agregado al área de preparación")
        else:
            print(f"ℹ El archivo '{filename}' ya está en el área de preparación")
        
        return True
    
    def commit(self, mensaje):
        if not self._verificar_inicializacion():
            return False
        
        if self.staging.esta_vacio():
            print(" Error: No hay archivos en el área de preparación. Usa 'add' primero")
            return False
        
        archivos = self.staging.obtener_archivos()
        commit_id = self.commit_manager.crear_commit(mensaje, archivos)
        
        if not commit_id:
            print(" Error: No se pudo crear el commit")
            return False
        
        commit_data = self.commit_manager.obtener_commit(commit_id)
        self.staging.limpiar()
        
        print(f" Commit creado exitosamente")
        print(f"   ID: {commit_id}")
        print(f"   Mensaje: {mensaje}")
        print(f"   Archivos: {len(commit_data['archivos'])}")
        
        return commit_id
    
    def restore(self, commit_id):
        if not self._verificar_inicializacion():
            return False
        
        commit_data = self.commit_manager.obtener_commit(commit_id)
        
        if not commit_data:
            print(f" Error: No existe un commit con el ID '{commit_id}'")
            return False
        
        print(f" Restaurando commit {commit_id}")
        print(f"   Mensaje: {commit_data['mensaje']}")
        print(f"   Fecha: {commit_data['fecha']}")
        
        restaurados = self.commit_manager.restaurar_commit(commit_id)
        
        if restaurados > 0:
            for archivo in commit_data['archivos']:
                print(f"   ✓ {archivo['nombre_original']}")
            print(f"Se restauraron {restaurados} archivo(s)")
            return True
        else:
            print(" No se pudo restaurar ningún archivo")
            return False
    
    def list_commits(self):
        if not self._verificar_inicializacion():
            return
        
        commits = self.commit_manager.listar_commits()
        
        if not commits:
            print("No hay commits todavía")
            return
        
        print("\n Historial de commits:\n")
        for commit in commits:
            print(f"ID: {commit['id']}")
            print(f"Fecha: {commit['fecha']}")
            print(f"Mensaje: {commit['mensaje']}")
            archivos = [a['nombre_original'] for a in commit['archivos']]
            print(f"Archivos: {', '.join(archivos)}")
            print("-" * 50)