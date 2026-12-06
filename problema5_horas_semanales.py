# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 5: Horas trabajadas por semana y clasificación de la jornada laboral

Estudiante: Yohannis Carolina Nieto Pereira
Grupo: 213022_519
"""

# ---------------------------------------------------------------
# CONSTANTES
# ---------------------------------------------------------------
UMBRAL_HORAS_SEMANALES = 40          # más de 40 h => "Sobretiempo"
CLASIF_SOBRETIEMPO = "Sobretiempo"
CLASIF_ESTANDAR = "Horario estándar"

# ---------------------------------------------------------------
# DATOS INICIALES (matriz de 4 recursos)
# Formato por fila: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
# ---------------------------------------------------------------
horas_trabajadas = [
    ["Carlos Pérez",   8,  8,  8,  8,  8],   # 40 h -> exactamente en el umbral
    ["Laura Gómez",    9, 10,  9,  8,  9],   # 45 h
    ["Andrés Rojas",   7,  8,  6,  8,  7],   # 36 h
    ["Marcela Díaz",  10,  9, 10,  9,  8],   # 46 h
]


# ---------------------------------------------------------------
# MÓDULO (FUNCIÓN)
# ---------------------------------------------------------------
def calcular_jornada(fila):
    """
    Recibe una fila de la matriz [Nombre, Lunes, ..., Viernes] y devuelve
    una tupla (total_horas, clasificacion):
      - total_horas: suma de las horas de lunes a viernes.
      - clasificacion: "Sobretiempo" si total > 40, de lo contrario
        "Horario estándar".
    """
    total = 0
    # La posición 0 es el nombre; las horas empiezan en la posición 1
    for i in range(1, len(fila)):
        total = total + fila[i]

    if total > UMBRAL_HORAS_SEMANALES:
        clasificacion = CLASIF_SOBRETIEMPO
    else:
        clasificacion = CLASIF_ESTANDAR

    return total, clasificacion


# ---------------------------------------------------------------
# SALIDA / REPORTE
# ---------------------------------------------------------------
def mostrar_reporte(matriz):
    """Recorre la matriz y muestra el reporte de cada recurso."""
    print("=" * 62)
    print("      REPORTE SEMANAL DE HORAS TRABAJADAS")
    print("=" * 62)
    print(f"{'Recurso':<20}{'Total horas':>12}   {'Clasificación':<18}")
    print("-" * 62)

    for fila in matriz:
        nombre = fila[0]
        total, clasificacion = calcular_jornada(fila)
        print(f"{nombre:<20}{total:>12}   {clasificacion:<18}")

    print("=" * 62)
    print(f"Umbral: más de {UMBRAL_HORAS_SEMANALES} horas semanales = {CLASIF_SOBRETIEMPO}")


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------
def main():
    mostrar_reporte(horas_trabajadas)


if __name__ == "__main__":
    main()
