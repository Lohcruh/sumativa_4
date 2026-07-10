from pymongo import MongoClient

# Configuración centralizada de la base de datos
MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "LogiTrack_Global"

def get_db():
    #Inicializa y retorna la conexión a la base de datos.
    try:
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
        db = client[DB_NAME]
        # Validamos que el servidor responda
        client.server_info()
        return db
    except Exception as e:
        print(f"Error al conectar a MongoDB: {e}")
        return None