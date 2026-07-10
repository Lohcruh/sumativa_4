# main.py
import sys
from views.menu import mostrar_menu
from config.config import get_db

if __name__ == "__main__":
    print("Inicializando componentes del sistema...")
    
    # 1. Verificar la conexión a MongoDB antes de lanzar la interfaz
    db = get_db()
    if db is None:
        print("\n[Error Crítico]: No se pudo establecer la conexión inicial con MongoDB.")
        print("Asegúrate de que el servidor de la base de datos esté corriendo en el puerto 27017.")
        sys.exit(1) # Finaliza la ejecución si la infraestructura falla
        
    # 2. Levantar el menú interactivo si la BD responde correctamente
    mostrar_menu()