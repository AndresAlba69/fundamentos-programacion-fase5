# =================================================================
# Evaluación Final POA - Fundamentos de Programación
# Problema 5: Control de Horas Trabajadas
# =================================================================

def clasificar_jornada(total_horas):
    """
    Módulo (función) que recibe el total de horas y devuelve 
    la clasificación según el umbral de 40 horas.
    """
    UMBRAL = 40
    if total_horas > UMBRAL:
        return "Sobretiempo"
    else:
        return "Horario Estándar"

def main():
    # Matriz con 4 recursos y horas de Lunes a Viernes [cite: 155]
    matriz_recursos = [
        ["Ana García", 8, 9, 8, 10, 7],
        ["Luis Pérez", 9, 10, 9, 9, 8],
        ["Marta Ruiz", 8, 8, 8, 8, 8],
        ["José Alba", 6, 5, 7, 6, 6]
    ]
    
    print("-" * 55)
    print(f"{'RECURSO':<15} | {'TOTAL HORAS':<12} | {'CLASIFICACIÓN'}")
    print("-" * 55)
    
    # Recorrido de la matriz para calcular y mostrar resultados [cite: 158]
    for empleado in matriz_recursos:
        nombre = empleado[0]
        # Sumamos desde la posición 1 hasta la 5 (las horas)
        total_horas_semana = sum(empleado[1:])
        
        # Llamada a la función de lógica de negocio [cite: 156]
        estado = clasificar_jornada(total_horas_semana)
        
        # Salida formateada según el requerimiento [cite: 161]
        print(f"{nombre:<15} | {total_horas_semana:<12} | {estado}")
    
    print("-" * 55)

if __name__ == "__main__":
    main()