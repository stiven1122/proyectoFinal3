import sys
from minigit import MiniGit

def mostrar_ayuda():
    print("Uso: python cli.py <comando> [argumentos]")
    print("\nComandos disponibles:")
    print("  init                    - Inicializar repositorio")
    print("  add <archivo>          - Agregar archivo al staging")
    print("  commit <mensaje>       - Crear un commit")
    print("  restore <id>           - Restaurar versión anterior")
    print("  list                   - Listar todos los commits")
    print("  help                   - Mostrar esta ayuda")

def main():
    if len(sys.argv) < 2:
        mostrar_ayuda()
        return
    
    minigit = MiniGit()
    comando = sys.argv[1]
    
    if comando == "init":
        minigit.init()
    elif comando == "add":
        if len(sys.argv) < 3:
            print(" Error: Debes especificar un archivo")
        else:
            minigit.add(sys.argv[2])
    elif comando == "commit":
        if len(sys.argv) < 3:
            print(" Error: Debes proporcionar un mensaje")
        else:
            mensaje = " ".join(sys.argv[2:])
            minigit.commit(mensaje)
    elif comando == "restore":
        if len(sys.argv) < 3:
            print(" Error: Debes especificar un ID de commit")
        else:
            minigit.restore(sys.argv[2])
    elif comando == "list":
        minigit.list_commits()
    elif comando == "help":
        mostrar_ayuda()
    else:
        print(f" Comando desconocido: {comando}")

if __name__ == "__main__":
    main()