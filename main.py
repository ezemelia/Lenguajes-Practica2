import csv
import json
import os.path
from pathlib import Path
from datetime import date, datetime

# 2
def dia_de_semana(fecha: str) -> str:
    global dias
    dia_semana = datetime.strptime(fecha.split()[0], '%Y-%m-%d').weekday()
    dia_semana = dias[dia_semana]
    return dia_semana

# 3
def dias_mas_sesiones(conteo_sesiones: dict) -> list:
    maximo_sesiones: int = sorted(
        conteo_sesiones.values(),
        reverse=True
    )[0]

    dias_mas_sesiones: list = list(
        filter(
            lambda dia: conteo_sesiones[dia] == maximo_sesiones,
            conteo_sesiones
        )
    )
    return dias_mas_sesiones

# 5 y 7
def maximo(entrenamientos: dict) -> str:
    maximo_entrenamientos: str = sorted(
        entrenamientos,
        key=entrenamientos.get,
        reverse=True
    )[0]
    return maximo_entrenamientos

# 8 y 9
def crear_carpeta_salida() -> None:
    ruta_actual = Path('.')
    salida = ruta_actual / 'salida'
    salida.mkdir(exist_ok=True)

# 8
def crear_archivo_csv(nombre: str, cabecera: list, datos: list) -> None:
   carpeta = "salida"
   salida = os.path.join(carpeta,nombre)
   with open(salida, "w", newline="") as archivo:
       escritor = csv.writer(archivo)
       escritor.writerow(cabecera)
       archivo.writelines(datos)

# 9
def crear_archivo_json(nombre: str, cantidad_registros: int, entrenamientos: dict) -> None:
    carpeta = "salida"
    salida = os.path.join(carpeta, nombre)
    datos = {
        "cantidad_registros": cantidad_registros,
        "entrenamientos": entrenamientos
    }
    with open(salida, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=4)


dias = ("Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo")
cantidad_entrenamientos = 0

# 1
ruta = Path("actividad_2.csv")
with ruta.open("r", newline="", encoding="utf-8") as archivo:

    lineas = csv.reader(archivo)
    encabezado = next(lineas)

    print(f"1) Se leyó el archivo.")

    timestamp: int = encabezado.index("timestamp")
    campeon: int = encabezado.index("campeon")
    actividad: int = encabezado.index("actividad")
    entrenador: int = encabezado.index("entrenador")

    lineas: list = sorted(
        lineas,
        key=lambda entrenamiento: datetime.strptime(entrenamiento[timestamp], '%Y-%m-%d %H:%M'),
    )

    # 3
    conteo_sesiones = {dia: 0 for dia in dias}

    # 9
    dias_campeones = {dia: {} for dia in dias}

    # 4
    primer_dia_entrenamiento = datetime.strptime(lineas[0][timestamp].split()[0], '%Y-%m-%d')
    ultimo_dia_entrenamiento = datetime.strptime(lineas[-1][timestamp].split()[0], '%Y-%m-%d')
    dias_primero_ultimo = int(str(ultimo_dia_entrenamiento - primer_dia_entrenamiento).split(",")[0].split()[0])

    # 5
    entrenamientos_por_campeon = {}

    # 7
    entrenamientos_por_campeon_findes = {}

    for entrenamiento in lineas:
        dia = dia_de_semana(entrenamiento[timestamp])  # 2
        print(f"2) La fecha {entrenamiento[timestamp]} fue un {dia}.") # 2

        if entrenamiento[campeon] not in entrenamientos_por_campeon: # 5
            entrenamientos_por_campeon[entrenamiento[campeon]] = 0

        if entrenamiento[campeon] not in entrenamientos_por_campeon_findes: # 5
            entrenamientos_por_campeon_findes[entrenamiento[campeon]] = 0

        if entrenamiento[campeon] not in dias_campeones[dia]:  # 9
            dias_campeones[dia][entrenamiento[campeon]] = 0

        cantidad_entrenamientos += 1  # 6

        conteo_sesiones[dia] += 1  # 3

        entrenamientos_por_campeon[entrenamiento[campeon]] += 1  # 5

        dias_campeones[dia][entrenamiento[campeon]] += 1  # 9

        if dia == "Sábado" or dia == "Domingo":
            entrenamientos_por_campeon_findes[entrenamiento[campeon]] += 1  # 7

# 5
mas_entrenamientos: str = maximo(entrenamientos_por_campeon)

# 7
mas_entrenamientos_findes: str = maximo(entrenamientos_por_campeon_findes)

# 6
promedio_entrenamientos: float = cantidad_entrenamientos / 7

# 8
crear_carpeta_salida()

datos = list(
    map(
        lambda personaje: f"{personaje},{entrenamientos_por_campeon[personaje]}\n",
        entrenamientos_por_campeon
    )
)

print(f"3) Días con más sesiones de entrenamiento: {", ".join(dias_mas_sesiones(conteo_sesiones))}")

print(f"4) Días entre el primer y último entrenamiento: {dias_primero_ultimo}")

print(f"5) Campeón con más entrenamientos: {mas_entrenamientos}")

print(f"6) Promedio de entrenamientos por día de la semana: {promedio_entrenamientos:.2f}")

print(f"7) Campeón con más entrenamientos durante fines de semana: {mas_entrenamientos_findes}")

crear_archivo_csv("cantidad.csv", ["campeon", "cantidad"], datos)
print(f"8) Archivo 'cantidad.csv' creado.")

# 9
crear_archivo_json("resumen.json", cantidad_entrenamientos, dias_campeones)
print(f"9) Archivo 'resumen.json' creado.")