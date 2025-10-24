from pueblos import pueblos_perez_zeledon
from horarios import horarios_oficiales  # Aquí estarán los horarios reales

#Función para buscar el distrito de un pueblo
def buscar_distrito(pueblo):
    for distrito, pueblos in pueblos_perez_zeledon.items():
        if pueblo in pueblos:
            return distrito
    return None


def horario_mas_cercano(horarios, hora_usuario):
    from datetime import datetime

    formato = "%H:%M"
    hora_u = datetime.strptime(hora_usuario, formato)

    # Convertir todas las horas a objetos datetime
    horarios_dt = [datetime.strptime(h, formato) for h in horarios]
    posteriores = [h for h in horarios_dt if h >= hora_u]

    if posteriores:
        return posteriores[0].strftime(formato)
    else:
        # Si no hay horarios posteriores, devuelve el primero del día siguiente
        return horarios_dt[0].strftime(formato)

partida = input("Ingrese el lugar de partida: ").strip().title()
destino = input("Ingrese el destino: ").strip().title()
hora_viaje = input("¿A qué hora planea viajar? (HH:MM): ").strip()

if not any(partida in pueblos for pueblos in pueblos_perez_zeledon.values()):
    distrito_partida = buscar_distrito(partida)
    if distrito_partida:
        partida = distrito_partida

if not any(destino in pueblos for pueblos in pueblos_perez_zeledon.values()):
    distrito_destino = buscar_distrito(destino)
    if distrito_destino:
        destino = distrito_destino

rutas_bus = {}
contador = 1

for distrito_origen, pueblos_origen in pueblos_perez_zeledon.items():
    for distrito_destino, pueblos_destino in pueblos_perez_zeledon.items():
        for origen in pueblos_origen:
            for destino_ruta in pueblos_destino:
                if origen != destino_ruta:
                    #ambos pueblos en el mismo distrito
                    if distrito_origen == distrito_destino:
                        distancia = 8
                        tiempo = 15
                        costo = 500
                    else:
                        distancia = 5 + contador % 30
                        tiempo = distancia * 1.8
                        costo = distancia * 40
                    rutas_bus[(origen, destino_ruta)] = {
                        "distancia": distancia,
                        "tiempo": tiempo,
                        "costo": costo
                    }
                    contador += 1

                    if costo >= 900 and costo <= 1000:
                        costo = 1000
                        
def buscar_horario(partida, destino):
    # Primero intenta con los nombres exactos (por si existen así en horarios_oficiales)
    if (partida, destino) in horarios_oficiales:
        return horarios_oficiales[(partida, destino)]
    if (destino, partida) in horarios_oficiales:
        return horarios_oficiales[(destino, partida)]

    # Si no existen, busca el distrito al que pertenece cada pueblo
    distrito_partida = buscar_distrito(partida)
    distrito_destino = buscar_distrito(destino)

    # Y ahora busca si hay horarios entre esos distritos
    if distrito_partida and distrito_destino:
        if (distrito_partida, distrito_destino) in horarios_oficiales:
            return horarios_oficiales[(distrito_partida, distrito_destino)]
        if (distrito_destino, distrito_partida) in horarios_oficiales:
            return horarios_oficiales[(distrito_destino, distrito_partida)]

    # Si no encuentra nada, devuelve None
    return None
# Mostrar resultados
if (partida, destino) in rutas_bus:
    ruta = rutas_bus[(partida, destino)]
    print(f"\nRuta encontrada de {partida} a {destino}:")
    print(f"Distancia: {ruta['distancia']} km")
    print(f"Tiempo estimado: {int(ruta['tiempo'])} minutos")
    print(f"Costo: ₡{ruta['costo']}")

    horarios = buscar_horario(partida, destino)
    if horarios:
        hora_cercana = horario_mas_cercano(horarios, hora_viaje)
        print(f"\nEl próximo bus sale a las {hora_cercana}.")
    else:
        print("\nNo hay horarios oficiales para esta ruta.")
        print("El horario mostrado es un cálculo estimado y podría no ser exacto.")

else:
    print("\nNo se encontró una ruta entre esos lugares, verifique los nombres ingresados.")