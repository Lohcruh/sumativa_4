
class Conductor:
    def __init__(self, rut_id, nombre, apellido, nacionalidad, tipo_licencia, fecha_vencimiento, observaciones_desempeno=""):
        self.rut_id = str(rut_id)
        self.nombre = str(nombre)
        self.apellido = str(apellido)
        self.nacionalidad = str(nacionalidad)
        self.tipo_licencia = str(tipo_licencia)
        self.fecha_vencimiento = str(fecha_vencimiento)  # Puede guardarse como string YYYY-MM-DD
        self.observaciones_desempeno = str(observaciones_desempeno)
        
        # Estructuras embebidas solicitadas por el dominio
        self.capacitaciones = []  # Arreglo de diccionarios: {"centro_educativo", "ano", "certificacion_obtenida"}
        self.jerarquia = {
            "supervisor_id": None,  # RUT o ObjectId del supervisor/jefe de flota
            "nombres_conductores_supervisados": []  # Lista de strings si es tutor
        }

    def agregar_capacitacion(self, centro, ano, certificacion):
        # Añade un subdocumento de capacitación al historial del conductor.
        self.capacitaciones.append({
            "centro_educativo": str(centro),
            "ano": int(ano),
            "certificacion_obtenida": str(certificacion)
        })

    def establecer_jerarquia(self, supervisor_id, lista_supervisados=None):
        # Define la estructura organizacional de supervisión del chofer.
        self.jerarquia["supervisor_id"] = str(supervisor_id) if supervisor_id else None
        if lista_supervisados:
            self.jerarquia["nombres_conductores_supervisados"] = [str(n) for n in lista_supervisados]

    def to_dict(self):
        # Retorna el subdocumento listo para ser embebido en el viaje.
        return {
            "rut_id": self.rut_id,
            "nombre": self.nombre,
            "apellido": self.apellido,
            "nacionalidad": self.nacionalidad,
            "licencia": {
                "tipo": self.tipo_licencia,
                "fecha_vencimiento": self.fecha_vencimiento
            },
            "capacitaciones": self.capacitaciones,
            "observaciones_desempeno": self.observaciones_desempeno,
            "jerarquia": self.jerarquia
        }