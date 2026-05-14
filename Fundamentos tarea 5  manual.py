# =================================================================
# Evaluación Final POA - Fundamentos de Programación
# Problema 5: Control de Horas Trabajadas (Versión Interactiva)
# =================================================================

def clasificar_jornada(total_horas):
    """Módulo que clasifica la jornada según el umbral de 40 horas."""
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario Estándar"

def main():
    matriz_recursos = []
    cantidad_recursos = 4  # Requisito mínimo de la guía [cite: 155]
    
    print("--- REGISTRO DE HORAS TRABAJADAS ---")
    
    for i in range(cantidad_recursos):
        print(f"\nDatos del Recurso #{i+1}:")
        nombre = input("Nombre del empleado: ")
        
        # Lista temporal para almacenar las horas del empleado
        horas_diarias = [nombre]
        
        # Pedimos las horas de Lunes a Viernes [cite: 152]
        dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
        for dia in dias:
            while True:
                try:
                    h = float(input(f"  Horas trabajadas el {dia}: "))
                    horas_diarias.append(h)
                    break
                except ValueError:
                    print("  Error: Ingrese un valor numérico válido.")
        
        # Agregamos la fila a nuestra matriz principal
        matriz_recursos.append(horas_diarias)

    # Generación del Informe Final
    print("\n" + "="*55)
    print(f"{'RECURSO':<15} | {'TOTAL HORAS':<12} | {'CLASIFICACIÓN'}")
    print("="*55)
    
    for empleado in matriz_recursos:
        nombre_emp = empleado[0]
        total_semanal = sum(empleado[1:])
        estado = clasificar_jornada(total_semanal)
        
        print(f"{nombre_emp:<15} | {total_semanal:<12} | {estado}")
    
    print("="*55)

if __name__ == "__main__":
    main()