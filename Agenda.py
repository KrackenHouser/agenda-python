import json

tareas = []  
try:
    with open("agenda.json", "r", encoding="utf-8") as f:
        tareas = json.load(f)
except FileNotFoundError:
    tareas = []
while True:
    print("""
=== Agenda ===
1. Agregar tarea
2. Ver tareas
3. Marcar como hecha
4. Eliminar tarea
0. Salir""")

    try:
        opcion = int(input("Introduce un numero: "))
    except ValueError:
        print("Eso no es un numero")
        continue

    if opcion == 0:
        with open ("agenda.json","w", encoding="utf-8") as f:
            json.dump(tareas, f, ensure_ascii=False, indent=4)
        print("¡Hasta luego!")
        break
    elif opcion == 1:
        titulo = input("Título de la tarea: ")
        tarea = {"titulo": titulo, "hecha": False} #Titulo de la Tarea
        tareas.append(tarea)
        print(f"✅ Tarea '{titulo}' agregada")
    elif opcion == 2:
        if len(tareas) == 0:
            print("No hay tareas todavía")
        else:
            for i, tarea in enumerate(tareas, 1):
                estado = "✅" if tarea["hecha"] else "⬜"
                print(f"{i}. {estado} {tarea['titulo']}")
    elif opcion == 3:
        if len(tareas) == 0:
            print("No hay tareas todavía")
        else:
            for i, tarea in enumerate(tareas, 1):
                estado = "✅" if tarea["hecha"] else "⬜"
            print(f"{i}. {estado} {tarea['titulo']}")
        try:
            n = int(input("¿Cuál tarea marcás como hecha? "))
            tareas[n - 1]["hecha"] = True
            print("✅ Tarea marcada")
        except ValueError:
            print("Escribí un número")
        except IndexError:
            print("Esa tarea no existe")
    elif opcion == 4 :
        for i, tarea in enumerate(tareas, 1):
                estado = "✅" if tarea["hecha"] else "⬜"       
                print(f"{i}. {tarea['titulo']} {estado}")
        try:  
            n = int(input("¿Que numero quieres eliminar?"))
            if n < 1:
                print("Esa tarea no existe")
            else :
                eliminada = tareas.pop(n -1)
            print(f"Tarea '{eliminada['titulo']}' eliminada")

        except ValueError:
            print("Escribí un número")
        except IndexError:
            print("Esa tarea no existe")
            

    else:
        print("Opcion invalida")