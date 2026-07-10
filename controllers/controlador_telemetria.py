from config.config import get_db
from models.telemetria import Telemetria

# Inyectar lectura IoT

def registrar_lectura_iot_controller(codigo_ruta, latitud, longitud, velocidad, temperatura, combustible, alerta=None):
    """
    Busca la ruta por su código identificador único e inyecta ($push) un nuevo 
    subdocumento de métricas en el arreglo temporal 'telemetria'.
    """
    try:
        # Instanciar el modelo para aplicar validación estricta de tipos flotantes
        nueva_lectura = Telemetria(latitud, longitud, velocidad, temperatura, combustible, alerta)
        subdocumento_telemetria = nueva_lectura.to_dict()
        
        db = get_db()
        if db is None:
            return False, "Error de infraestructura: Sin conexión a la base de datos."
            
        # Operación NoSQL clave: Buscamos el viaje y empujamos la lectura al arreglo histórico
        resultado = db.viajes_monitoreo.update_one(
            {"codigo_ruta": codigo_ruta},
            {"$push": {"telemetria": subdocumento_telemetria}}
        )
        
        if resultado.matched_count == 0:
            return False, f"No se puede registrar telemetría: No existe la ruta '{codigo_ruta}'."
            
        return True, f"Métrica integrada correctamente  '{codigo_ruta}'."
        
    except ValueError as val_err:
        return False, f"Error en los tipos de datos de los sensores: {val_err}"
    except Exception as e:
        return False, f"Error inesperado al actualizar el flujo IoT: {e}"