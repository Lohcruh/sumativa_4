from config.config import get_db
from models.viajes import ViajeMonitoreo
from models.vehiculo import Vehiculo
from models.conductor import Conductor

# Registrar un Viaje Monitoreo Completo

def registrar_viaje_completo_controller(datos_ruta, datos_vehiculo, datos_conductor):
    """
    Toma los datos del menú, instancia cada modelo para aplicar la validación estricta,
    ensambla el JSON embebido final y lo inserta en la colección.
    """
    try:
        # Validar y estructurar el Vehículo embebido
        v = Vehiculo(
            datos_vehiculo['vin'], datos_vehiculo['patente'], datos_vehiculo['marca'],
            datos_vehiculo['modelo'], datos_vehiculo['ano_fabricacion'], 
            datos_vehiculo['tipo_combustible'], datos_vehiculo['capacidad_carga_max_Kg'], 
            datos_vehiculo['observaciones_mecanicas']
        )
        
        # Validar y estructurar el Conductor embebido
        c = Conductor(
            datos_conductor['rut_id'], datos_conductor['nombre'], datos_conductor['apellido'],
            datos_conductor['nacionalidad'], datos_conductor['tipo_licencia'], 
            datos_conductor['fecha_vencimiento'], datos_conductor['observaciones_desempeno']
        )
        
        # Inyectar las capacitaciones si vienen en los datos
        if datos_conductor.get('capacitaciones'):
            for cap in datos_conductor['capacitaciones']:
                c.agregar_capacitacion(cap['centro_educativo'], cap['ano'], cap['certificacion_obtenida'])
                
        # Asociar la jerarquía organizacional de supervisión
        c.establecer_jerarquia(datos_conductor.get('supervisor_id'), datos_conductor.get('supervisados'))

        # Instanciar la entidad raíz del Viaje (Ruta)
        viaje = ViajeMonitoreo(
            datos_ruta['codigo_ruta'], datos_ruta['origen'], datos_ruta['destino'], datos_ruta['tiempo_estimado_dias'],
            datos_ruta['nombre_contacto'], datos_ruta['telefono'], datos_ruta['ciudad']
        )
        
        # Ensamblar los componentes embebidos dentro del viaje
        viaje.asignar_componentes(v.to_dict(), c.to_dict())
        
        db = get_db()
        if db is None:
            return False, "Error de infraestructura: Sin conexión a la base de datos."
            
        # Inserción en la colección viajes_monitoreo
        db.viajes_monitoreo.insert_one(viaje.to_dict())
        return True, f"Viaje '{datos_ruta['codigo_ruta']}' registrado exitosamente."
        
    except ValueError as val_err:
        return False, f"Error de validación estructural: {val_err}. Verifique los campos numéricos."
    except Exception as e:
        return False, f"Error inesperado al guardar el viaje: {e}"


# Buscar un Viaje Específico
def obtener_viaje_controller(codigo_ruta):
    """
    Busca un documento por su código único de ruta y extrae toda su información embebida.
    """
    try:
        db = get_db()
        if db is None: return False, "Sin conexión a la base de datos."
        
        viaje = db.viajes_monitoreo.find_one({"codigo_ruta": codigo_ruta})
        if viaje:
            return True, viaje
        return False, f"No se encontró ningún viaje con el código de ruta '{codigo_ruta}'."
    except Exception as e:
        return False, f"Error al buscar el viaje: {e}"



# Listar Todos los Viajes Registrados
def obtener_todos_los_viajes_controller():
    """
    Retorna una lista con todos los documentos almacenados en viajes_monitoreo.
    """
    try:
        db = get_db()
        if db is None: return False, "Sin conexión a la base de datos."
        
        # find() vacío recupera todos los registros
        cursor = db.viajes_monitoreo.find()
        lista_viajes = list(cursor)
        
        if len(lista_viajes) > 0:
            return True, lista_viajes
        return False, "No existen viajes o rutas registradas en el sistema actualmente."
    except Exception as e:
        return False, f"Error al listar los viajes: {e}"


# Modificar Conductor Asignado
def actualizar_conductor_viaje_controller(codigo_ruta, nuevos_datos_conductor):
    """
    Modifica específicamente el subdocumento 'conductor' de una ruta activa usando $set.
    """
    try:
        # Validar estructuralmente los datos del nuevo conductor asignado
        c = Conductor(
            nuevos_datos_conductor['rut_id'], nuevos_datos_conductor['nombre'], nuevos_datos_conductor['apellido'],
            nuevos_datos_conductor['nacionalidad'], nuevos_datos_conductor['tipo_licencia'], 
            nuevos_datos_conductor['fecha_vencimiento'], nuevos_datos_conductor['observaciones_desempeno']
        )
        
        db = get_db()
        if db is None: return False, "Sin conexión a la base de datos."
        
        # Modificación parcial del JSON usando notación de punto NoSQL si fuera necesario, o reemplazo total de la sub-llave
        resultado = db.viajes_monitoreo.update_one(
            {"codigo_ruta": codigo_ruta},
            {"$set": {"conductor": c.to_dict()}}
        )
        
        if resultado.matched_count == 0:
            return False, f"No se encontró el viaje '{codigo_ruta}' para actualizar."
        return True, f"El conductor de la ruta {codigo_ruta} ha sido actualizado con éxito."
        
    except ValueError as val_err:
        return False, f"Error de validación en el nuevo conductor: {val_err}"
    except Exception as e:
        return False, f"Error al actualizar el conductor: {e}"


# Eliminar un Viaje Completo
def eliminar_viaje_controller(codigo_ruta):
    """
    Remueve de forma permanente el documento de la ruta, eliminando en cascada
    el vehículo, conductor e historial IoT embebidos dentro de él.
    """
    try:
        db = get_db()
        if db is None: return False, "Sin conexión a la base de datos."
        
        resultado = db.viajes_monitoreo.delete_one({"codigo_ruta": codigo_ruta})
        if resultado.deleted_count > 0:
            return True, f"El viaje '{codigo_ruta}' ha sido eliminado."
        return False, f"No se pudo eliminar: El código de ruta '{codigo_ruta}' no existe."
    except Exception as e:
        return False, f"Error al intentar eliminar el viaje: {e}"