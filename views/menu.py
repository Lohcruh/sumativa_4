from controllers.controlador_viaje import (
    registrar_viaje_completo_controller,
    obtener_viaje_controller,
    obtener_todos_los_viajes_controller,
    actualizar_conductor_viaje_controller,
    eliminar_viaje_controller
)
from controllers.controlador_telemetria import registrar_lectura_iot_controller

def mostrar_menu():
    """Interfaz de consola interactiva para el MVP de LogiTrack_Global."""
    while True:
        print("\n=========================================")
        print("   SISTEMA DE MONITOREO LOGITRACK GLOBAL ")
        print("=========================================")
        print("1. Planificar Nuevo Viaje Completo")
        print("2. Consultar Detalle de un Viaje")
        print("3. Listar Todas las Rutas Activas")
        print("4. Reasignar Conductor de una Ruta")
        print("5. Transmitir Ráfaga de Telemetría IoT")
        print("6. Eliminar/Cancelar Viaje")
        print("7. Salir")
        print("=========================================")
        
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == "1":
            print("\n--- 1. DATOS DE LA RUTA ---")
            datos_ruta = {
                "codigo_ruta": input("Código único de Ruta (ej: RT-GLOBAL-2026-99A): "),
                "origen": input("Ciudad de Origen: "),
                "destino": input("Ciudad de Destino: "),
                "tiempo_estimado_dias": input("Tiempo estimado de viaje (en días): "),
                "nombre_contacto": input("Nombre encargado de despacho: "),
                "telefono": input("Teléfono de contacto despacho: "),
                "ciudad": input("Ciudad del centro de despacho: ")
            }
            
            print("\n--- 2. DATOS DEL VEHÍCULO ---")
            datos_vehiculo = {
                "vin": input("VIN / Código de barra de la unidad: "),
                "patente": input("Patente del Camión: "),
                "marca": input("Marca: "),
                "modelo": input("Modelo: "),
                "ano_fabricacion": input("Año de Fabricación (Ej:2024): "),
                "tipo_combustible": input("Tipo de Combustible: "),
                "capacidad_carga_max_Kg": input("Capacidad Carga Máxima (Kg): "),
                "observaciones_mecanicas": input("Incidentes mecánicos mayores (Opcional): ")
            }
            
            print("\n--- 3. DATOS DEL CONDUCTOR ---")
            datos_conductor = {
                "rut_id": input("RUT / ID único del Chofer: "),
                "nombre": input("Nombre Completo: "),
                "apellido": input("Apellido: "),
                "nacionalidad": input("Nacionalidad: "),
                "tipo_licencia": input("Tipo de Licencia (ej: A5): "),
                "fecha_vencimiento": input("Fecha Vencimiento Licencia (YYYY-MM-DD): "),
                "observaciones_desempeno": input("Observaciones de Desempeño (Opcional): "),
                "capacitaciones": [],
                "supervisor_id": input("RUT del Supervisor / Jefe de Flota (Opcional): "),
                "supervisados": []
            }
            
            # Agregar opcionalmente una capacitación inicial para probar arreglos embebidos
            print("\n¿Desea registrar una capacitación para el conductor? (s/n): ")
            if input().lower().strip() == 's':
                datos_conductor["capacitaciones"].append({
                    "centro_educativo": input("Centro Educativo: "),
                    "ano": input("Año de certificación: "),
                    "certificacion_obtenida": input("Nombre de la Certificación: ")
                })
                
            # Agregar opcionalmente conductores supervisados si actúa como tutor
            print("¿Este conductor tiene conductores novatos a su cargo? (s/n): ")
            if input().lower().strip() == 's':
                print("Ingrese nombres separados por coma (ej: Diego Muñoz, Cristian Soto):")
                nom_sup = input()
                datos_conductor["supervisados"] = [n.strip() for n in nom_sup.split(",") if n.strip()]

            # Enviar todo el árbol de datos unificado al controlador
            exito, mensaje = registrar_viaje_completo_controller(datos_ruta, datos_vehiculo, datos_conductor)
            print(f"\n[Resultado]: {mensaje}")
            
        elif opcion == "2":
            print("\n--- CONSULTAR DETALLE DE UN VIAJE ---")
            codigo = input("Ingrese el Código de Ruta a buscar: ").strip()
            exito, resultado = obtener_viaje_controller(codigo)
            
            if exito:
                print("\n=====================================================================")
                print(f"INFORME DEL VIAJE: {resultado['codigo_ruta']} [{resultado['estado_viaje']}]")
                print("=====================================================================")
                print(f"Tramo: {resultado['origen']} -> {resultado['destino']} ({resultado['tiempo_estimado_dias']} días)")
                print(f"Contacto Despacho: {resultado['centro_contacto_despacho']['nombre_contacto']} | Tel: {resultado['centro_contacto_despacho']['telefono']}")
                print("---------------------------------------------------------------------")
                print(f"VEHÍCULO ASIGNADO: {resultado['vehiculo']['marca']} {resultado['vehiculo']['modelo']} (Patente: {resultado['vehiculo']['patente']})")
                print(f"VIN: {resultado['vehiculo']['vin']} | Combustible: {resultado['vehiculo']['tipo_combustible']} | Obs: {resultado['vehiculo']['observaciones_mecanicas']}")
                print("---------------------------------------------------------------------")
                print(f"CONDUCTOR: {resultado['conductor']['nombre']} {resultado['conductor']['apellido']} (RUT: {resultado['conductor']['rut_id']})")
                print(f"Licencia: Tipo {resultado['conductor']['licencia']['tipo']} (Vence: {resultado['conductor']['licencia']['fecha_vencimiento']})")
                print(f"Supervisor ID: {resultado['conductor']['jerarquia']['supervisor_id']}")
                print(f"Novatos a Cargo: {', '.join(resultado['conductor']['jerarquia']['nombres_conductores_supervisados'])}")
                print(f"Historial Capacitaciones: {len(resultado['conductor']['capacitaciones'])} registradas.")
                print("---------------------------------------------------------------------")
                print(f"FLUJO HISTÓRICO DE TELEMETRÍA IOT ({len(resultado['telemetria'])} lecturas):")
                for i, tel in enumerate(resultado['telemetria'], 1):
                    print(f"  #{i} [{tel['timestamp']}] Coords: {tel['ubicacion']['coordenadas']} | Vel: {tel['velocidad_kmh']} km/h | Motor: {tel['temperatura_motor_c']}°C | Comb: {tel['nivel_combustible_porcentaje']}% | Alerta: {tel['alerta_sistema']}")
                print("=====================================================================")
            else:
                print(f"\n[Resultado]: {resultado}")
                
        elif opcion == "3":
            print("\n--- LISTADO GENERAL DE RUTAS ACTIVAS ---")
            exito, viajes = obtener_todos_los_viajes_controller()
            if exito:
                print("-" * 110)
                print(f"{'RUTAS':<22} | {'ORIGEN -> DESTINO':<35} | {'PATENTE':<9} | {'CONDUCTOR':<25}")
                print("-" * 110)
                for v in viajes:
                    tramo = f"{v['origen']} -> {v['destino']}"
                    chofer = f"{v['conductor']['nombre']} {v['conductor']['apellido']}"
                    print(f"{v['codigo_ruta']:<22} | {tramo:<35} | {v['vehiculo']['patente']:<9} | {chofer:<25}")
                print("-" * 110)
            else:
                print(f"\n[Resultado]: {viajes}")
                
        elif opcion == "4":
            print("\n--- REASSIGNAR CONDUCTOR DE EMERGENGIA ---")
            codigo = input("Ingrese el Código de Ruta a actualizar: ").strip()
            print("\nIngrese los datos del NUEVO conductor:")
            nuevos_datos = {
                "rut_id": input("RUT / ID único: "),
                "nombre": input("Nombre Completo: "),
                "apellido": input("Apellido: "),
                "nacionalidad": input("Nacionalidad: "),
                "tipo_licencia": input("Tipo de Licencia: "),
                "fecha_vencimiento": input("Fecha Vencimiento (YYYY-MM-DD): "),
                "observaciones_desempeno": "Asignado de emergencia por actualización de ruta administrativa."
            }
            exito, mensaje = actualizar_conductor_viaje_controller(codigo, nuevos_datos)
            print(f"\n[Resultado]: {mensaje}")
            
        elif opcion == "5":
            print("\n--- TRANSMISIÓN DE FLUJO TELEMETRÍA IOT (SIMULADOR SENSOR) ---")
            codigo = input("Ingrese el Código de Ruta del vehículo que transmite: ").strip()
            latitud = input("Métrica - Sensor Latitud: ")
            longitud = input("Métrica - Sensor Longitud: ")
            velocidad = input("Métrica - Velocidad Actual (km/h): ")
            temperatura = input("Métrica - Temp. Motor (°C): ")
            combustible = input("Métrica - Nivel Combustible (%): ")
            alerta = input("Alerta Activa del Sistema (Dejar vacío si no hay, ej: FRENADO_BRUSCO): ").strip()
            
            exito, mensaje = registrar_lectura_iot_controller(
                codigo, latitud, longitud, velocidad, temperatura, combustible, alerta if alerta else None
            )
            print(f"\n[Resultado]: {mensaje}")
            
        elif opcion == "6":
            print("\n--- CANCELACIÓN / ELIMINACIÓN DE VIAJE ---")
            codigo = input("WARNING: Ingrese el Código de Ruta del viaje a ELIMINAR: ").strip()
            confirmar = input(f"¿Confirmar la eliminación permanente de la ruta {codigo} y todo su historial embebido? (s/n): ").lower()
            
            if confirmar == 's':
                exito, mensaje = eliminar_viaje_controller(codigo)
                print(f"\n[Resultado]: {mensaje}")
            else:
                print("\nOperación cancelada.")
                
        elif opcion == "7":
            print("\nCerrando la terminal LogiTrack Global.")
            break
        else:
            print("\n[Error]: Opción inválida. Digite un número del 1 al 7.")