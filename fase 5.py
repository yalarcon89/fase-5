# Curso: Fundamentos de Programación (Código: 213022_65)
# Fase 5 - Evaluación Final POA
# Estudiante: Yajaira Alarcon Mendoza
# Problema 5: Registro de Horas Semanales y Clasificación de Jornada


def calcular_y_clasificar_jornada(horas_semana, umbral_horas=40):
    """
    Calcula la suma total de horas trabajadas en la semana (lunes a viernes)
    y clasifica la jornada como 'Sobretiempo' si supera el umbral (40 horas)
    o 'Horario estándar' si no lo excede.
    """
    total_horas = sum(horas_semana)

    if total_horas > umbral_horas:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def mostrar_reporte_semanal(matriz_recursos, umbral_horas=40):
    """Muestra el detalle diario, el total semanal y la clasificación de cada recurso."""
    print("=" * 98)
    print(
        f"{'RECURSO':<18} {'LUN':<6} {'MAR':<6} {'MIÉ':<6} {'JUE':<6} {'VIE':<6} "
        f"{'TOTAL':<8} {'CLASIFICACIÓN':<20}"
    )
    print("=" * 98)

    for fila in matriz_recursos:
        nombre = fila[0]
        horas_diarias = fila[1:6]
        total_horas, clasificacion = calcular_y_clasificar_jornada(
            horas_diarias, umbral_horas
        )

        print(
            f"{nombre:<18} {horas_diarias[0]:<6} {horas_diarias[1]:<6} "
            f"{horas_diarias[2]:<6} {horas_diarias[3]:<6} {horas_diarias[4]:<6} "
            f"{total_horas:<8} {clasificacion:<20}"
        )

    print("=" * 98)


def main():
    # Matriz con 4 recursos: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    registro_horas = [
        ["Andrés Gómez", 8, 8, 8, 8, 8],      # 40 -> Horario estándar
        ["Sofía Martínez", 9, 9, 8, 8, 8],    # 42 -> Sobretiempo
        ["Carlos Mendoza", 7, 8, 8, 7, 8],    # 38 -> Horario estándar
        ["Valentina Ruiz", 8, 8, 9, 8, 9],    # 42 -> Sobretiempo
    ]

    print("--- REPORTE SEMANAL DE HORAS TRABAJADAS (LUNES A VIERNES) ---\n")
    mostrar_reporte_semanal(registro_horas)

    print("\n--- RESUMEN POR RECURSO ---")
    for fila in registro_horas:
        nombre = fila[0]
        total_horas, clasificacion = calcular_y_clasificar_jornada(fila[1:6])
        print(f"- {nombre}: {total_horas} horas | Jornada: {clasificacion}")


if __name__ == "__main__":
    main()
