from datetime import datetime 

class Telemetria:
    def __init__(self, latitud, longitud, velocidad, temperatura, combustible, alerta=None):
        self.latitud = float(latitud)
        self.longitud = float(longitud)
        self.velocidad = float(velocidad)
        self.temperatura = float(temperatura)
        self.combustible = float(combustible)
        self.alerta = str(alerta) if alerta else None
    
    # Convierte la instancia de Telemetria a un diccionario para su almacenamiento en la base de datos.    
    def to_dict(self):
        return {
            "timestamp": datetime.now(),
            "ubicacion":{
                "tipo": "Point",
                "coordenadas": [self.longitud, self.latitud]
            },
            "velocidad_kmh": self.velocidad,
            "temperatura_motor_c": self.temperatura,
            "nivel_combustible_porcentaje": self.combustible,
            "alerta_sistema": self.alerta
        }