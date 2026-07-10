
class Vehiculo:
    def __init__(self, vin, patente, marca, modelo, ano, combustible, carga_max, observaciones=""):
        self.vin = str(vin)
        self.patente = str(patente)
        self.marca = str(marca)
        self.modelo = str(modelo)
        self.ano_fabricacion = int(ano)
        self.tipo_combustible = str(combustible)
        self.capacidad_carga_max_Kg = float(carga_max)
        self.observaciones_mecanicas = str(observaciones)
    
    # Convierte la instancia de Vehiculo a un diccionario para su almacenamiento en la base de datos.
    def to_dict(self):
        return {
            "vin": self.vin,
            "patente": self.patente,
            "marca": self.marca,
            "modelo": self.modelo,
            "ano_fabricacion": self.ano_fabricacion,
            "tipo_combustible": self.tipo_combustible,
            "capacidad_carga_max_Kg": self.capacidad_carga_max_Kg,
            "observaciones_mecanicas": self.observaciones_mecanicas,
        }