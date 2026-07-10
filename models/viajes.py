
class ViajeMonitoreo:
    # Clase maestra que unifica la Ruta, el Vehículo embebido y el Conductor embebido.
    def __init__(self, codigo_ruta, origen, destino, tiempo_estimado_dias, nombre_despacho, telefono_despacho, ciudad_despacho):
        self.codigo_ruta = str(codigo_ruta)
        self.origen = str(origen)
        self.destino = str(destino)
        self.tiempo_estimado_dias = float(tiempo_estimado_dias)
        
        # Datos del centro de contacto de despacho (Subdocumento)
        self.centro_contacto_despacho = {
            "nombre_contacto": str(nombre_despacho),
            "telefono": str(telefono_despacho),
            "ciudad": str(ciudad_despacho)
        }
        
        # Inicialmente vacíos, se inyectarán mediante el controlador usando .to_dict() de los otros modelos
        self.vehiculo = None   
        self.conductor = None  
        self.telemetria = []  # Flujo continuo de métricas

    def asignar_componentes(self, dict_vehiculo, dict_conductor):
        # Asigna los subdocumentos validados de Vehículo y Conductor al viaje.
        self.vehiculo = dict_vehiculo
        self.conductor = dict_conductor

    def to_dict(self):
        # Genera el JSON completo estructurado.
        return {
            "codigo_ruta": self.codigo_ruta,
            "origen": self.origen,
            "destino": self.destino,
            "tiempo_estimado_dias": self.tiempo_estimado_dias,
            "estado_viaje": "PLANIFICADO",
            "centro_contacto_despacho": self.centro_contacto_despacho,
            "vehiculo": self.vehiculo,
            "conductor": self.conductor,
            "telemetria": self.telemetria
        }