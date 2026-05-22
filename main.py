def mostrar_menu():
    print("\n--- NeonNet Academy: Terminal de Calificaciones ---")
    print("1. Registrar Ingreso (Nuevo Estudiante)")
    print("2. Registrar Nota")
    print("3. Ver Promedio")
    print("4. Salir")
    return input("Selecciona una opción: ")

def registrar_ingreso(db_estudiantes):
    nombre = input("Ingresa el identificador del estudiante: ")
    if nombre not in db_estudiantes:
        db_estudiantes[nombre] = []
        print(f"[*] Estudiante '{nombre}' registrado exitosamente en la red.")
    else:
        print("[!] El estudiante ya existe en el sistema.")

def registrar_nota(db_estudiantes):
    nombre = input("Ingresa el identificador del estudiante: ")
    if nombre in db_estudiantes:
        try:
            nota = float(input(f"Ingresa la nota para {nombre}: "))
            db_estudiantes[nombre].append(nota)
            print("[*] Nota registrada con éxito.")
        except ValueError:
            print("[!] Error: Por favor, ingresa un valor numérico válido.")
    else:
        print("[!] Estudiante no encontrado. Regístralo primero.")

def ver_promedio(db_estudiantes):
    nombre = input("Ingresa el identificador del estudiante: ")
    if nombre in db_estudiantes:
        notas = db_estudiantes[nombre]
        if notas:
            promedio = sum(notas) / len(notas)
            estado = "Aprobado" if promedio >= 3.0 else "Reprobado"
            print(f"\n--- Datos de {nombre} ---")
            print(f"Notas registradas: {notas}")
            print(f"Promedio: {promedio:.2f}")
            print(f"Estado: {estado}")
        else:
            print("[!] El estudiante aún no tiene notas registradas.")
    else:
        print("[!] Estudiante no encontrado.")

def main():
    # Diccionario principal: La clave será el nombre y el valor será una lista de notas
    db_estudiantes = {} 
    
    while True:
        opcion = mostrar_menu()
        
        if opcion == '1':
            registrar_ingreso(db_estudiantes)
        elif opcion == '2':
            registrar_nota(db_estudiantes)
        elif opcion == '3':
            ver_promedio(db_estudiantes)
        elif opcion == '4':
            print("Cerrando la terminal... ¡Adiós!")
            break
        else:
            print("[!] Opción no válida. Intenta de nuevo.")

# Punto de entrada del script
if __name__ == "__main__":
    main()