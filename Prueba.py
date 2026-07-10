from config.config import get_db

# 5 registros JSON
registros = [
    {
        "codigo_ruta": "RT-GLOBAL-2024-01",
        "origen": "Santiago",
        "destino": "Valparaíso",
        "tiempo_estimado_dias": 4,
        "estado_viaje": "PLANIFICADO",
        "centro_contacto_despacho": {
            "nombre_contacto": "María López",
            "telefono": "241243",
            "ciudad": "Santiago"
        },
        "vehiculo": {
            "vin": "VIN-001",
            "patente": "AB-1234",
            "marca": "Volvo",
            "modelo": "FH",
            "ano_fabricacion": 2027,
            "tipo_combustible": "Diésel",
            "capacidad_carga_max_Kg": 241,
            "observaciones_mecanicas": "Sin observaciones",
        },
        "conductor": {
            "rut_id": "221782192",
            "nombre": "Juan",
            "apellido": "Pérez",
            "nacionalidad": "Chilena",
            "licencia": {
                "tipo": "A9",
                "fecha_vencimiento": "2026-08-05"
            },
            "capacitaciones": [],
            "observaciones_desempeno": "Buen desempeño",
            "jerarquia": {
                "supervisor_id": "SP-001",
                "nombres_conductores_supervisados": []
            }
        },
        "telemetria": []
    },
    {
        "codigo_ruta": "RT-GLOBAL-2024-02",
        "origen": "Concepción",
        "destino": "Temuco",
        "tiempo_estimado_dias": 3,
        "estado_viaje": "EN_CURSO",
        "centro_contacto_despacho": {
            "nombre_contacto": "Carlos Vega",
            "telefono": "225566",
            "ciudad": "Concepción"
        },
        "vehiculo": {
            "vin": "VIN-002",
            "patente": "CD-5678",
            "marca": "Scania",
            "modelo": "S500",
            "ano_fabricacion": 2025,
            "tipo_combustible": "Diésel",
            "capacidad_carga_max_Kg": 320,
            "observaciones_mecanicas": "Revisión pendiente",
        },
        "conductor": {
            "rut_id": "221782193",
            "nombre": "Pedro",
            "apellido": "Sánchez",
            "nacionalidad": "Chilena",
            "licencia": {
                "tipo": "A5",
                "fecha_vencimiento": "2027-05-12"
            },
            "capacitaciones": [],
            "observaciones_desempeno": "Conductor experimentado",
            "jerarquia": {
                "supervisor_id": "SP-002",
                "nombres_conductores_supervisados": []
            }
        },
        "telemetria": []
    },
    {
        "codigo_ruta": "RT-GLOBAL-2024-03",
        "origen": "La Serena",
        "destino": "Antofagasta",
        "tiempo_estimado_dias": 5,
        "estado_viaje": "PLANIFICADO",
        "centro_contacto_despacho": {
            "nombre_contacto": "Nicolás Ruiz",
            "telefono": "998877",
            "ciudad": "La Serena"
        },
        "vehiculo": {
            "vin": "VIN-003",
            "patente": "EF-9012",
            "marca": "Mercedes",
            "modelo": "Actros",
            "ano_fabricacion": 2026,
            "tipo_combustible": "Diésel",
            "capacidad_carga_max_Kg": 410,
            "observaciones_mecanicas": "Buen estado",
        },
        "conductor": {
            "rut_id": "221782194",
            "nombre": "Clara",
            "apellido": "Muñoz",
            "nacionalidad": "Chilena",
            "licencia": {
                "tipo": "A9",
                "fecha_vencimiento": "2026-11-20"
            },
            "capacitaciones": [],
            "observaciones_desempeno": "Excelente conducta",
            "jerarquia": {
                "supervisor_id": "SP-003",
                "nombres_conductores_supervisados": []
            }
        },
        "telemetria": []
    },
    {
        "codigo_ruta": "RT-GLOBAL-2024-04",
        "origen": "Arica",
        "destino": "Iquique",
        "tiempo_estimado_dias": 2,
        "estado_viaje": "COMPLETADO",
        "centro_contacto_despacho": {
            "nombre_contacto": "Patricia Silva",
            "telefono": "334455",
            "ciudad": "Arica"
        },
        "vehiculo": {
            "vin": "VIN-004",
            "patente": "GH-3456",
            "marca": "Iveco",
            "modelo": "T-Way",
            "ano_fabricacion": 2024,
            "tipo_combustible": "Diésel",
            "capacidad_carga_max_Kg": 280,
            "observaciones_mecanicas": "Mantenimiento reciente",
        },
        "conductor": {
            "rut_id": "221782195",
            "nombre": "Felipe",
            "apellido": "Torres",
            "nacionalidad": "Chilena",
            "licencia": {
                "tipo": "A5",
                "fecha_vencimiento": "2025-09-10"
            },
            "capacitaciones": [],
            "observaciones_desempeno": "Viaje completado sin incidentes",
            "jerarquia": {
                "supervisor_id": "SP-004",
                "nombres_conductores_supervisados": []
            }
        },
    },
    {
        "codigo_ruta": "RT-GLOBAL-2024-05",
        "origen": "Puerto Montt",
        "destino": "Osorno",
        "tiempo_estimado_dias": 1,
        "estado_viaje": "EN_CURSO",
        "centro_contacto_despacho": {
            "nombre_contacto": "Elena Morales",
            "telefono": "112233",
            "ciudad": "Puerto Montt"
        },
        "vehiculo": {
            "vin": "VIN-005",
            "patente": "IJ-7890",
            "marca": "Renault",
            "modelo": "K",
            "ano_fabricacion": 2023,
            "tipo_combustible": "Diésel",
            "capacidad_carga_max_Kg": 260,
            "observaciones_mecanicas": "Sin novedades",

        },
        "conductor": {
            "rut_id": "221782196",
            "nombre": "Andrea",
            "apellido": "Vera",
            "nacionalidad": "Chilena",
            "licencia": {
                "tipo": "A9",
                "fecha_vencimiento": "2027-12-01"
            },
            "capacitaciones": [],
            "observaciones_desempeno": "Muy puntual",
            "jerarquia": {
                "supervisor_id": "SP-005",
                "nombres_conductores_supervisados": []
            }
        },
        "telemetria": []
    }
]


def insertar_registros_prueba():
    db = get_db()
    if db is None:
        raise RuntimeError("No se pudo conectar a MongoDB")

    resultado = db.viajes_monitoreo.insert_many(registros)
    print(f"Se insertaron {len(resultado.inserted_ids)} registros en MongoDB")
    return resultado.inserted_ids


if __name__ == "__main__":
    insertar_registros_prueba()
