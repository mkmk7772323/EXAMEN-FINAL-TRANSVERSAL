#EXAMEN FINALTRANSVERSAL 
import random


trabajadores = ["Juan Pérez”,”María García”,”Carlos López”,”Ana Martínez”,”Pedro Rodríguez”,”Laura Hernández”,”Miguel  Sánchez”,”Isabel Gómez”,”Francisco Díaz”,”Elena Fernández"]
sueldos = []



def asignar_sueldos_aleatorio():
    sueldos.clear()
    for i in range(10):
        sueldo = random.randint(300000, 2500000)
        sueldos.append(sueldo)
    print("Sueldos asignados correctamente\n")


def clasificar_sueldos():
    if len(sueldos) == 0:
        print("Debe asignar sueldos primero\n")
        return
    total = 0


    print("Sueldos menores a $800.000")
    for i in range(10):
        if sueldos[i] < 800000:
            print(trabajadores[i], "$", sueldos[i])
            total += sueldos[i]


    print("\nSueldos entre $800.000 y $2.000.000")
    for i in range(10):
        if sueldos[i] >= 800000 and sueldos[i] <= 2000000:
            print(trabajadores[i], "$", sueldos[i])
            total += sueldos[i]


    print("\nSueldos mayores a $2.000.000")
    for i in range(10):
        if sueldos[i] > 2000000:
            print(trabajadores[i], "$", sueldos[i])
            total += sueldos[i]
    print("\nTOTAL SUELDOS: $", total, "\n")


def ver_estadisticas():
    if len(sueldos) == 0:
        print("Debe asignar sueldos primero\n")
        return

    mayor = max(sueldos)
    menor = min(sueldos)
    promedio = sum(sueldos) / len(sueldos)


    print("Sueldo más alto: $", mayor)
    print("Sueldo más bajo: $", menor)
    print("Promedio de sueldos: $", int(promedio), "\n")


def reporte_sueldos():
    if len(sueldos) == 0:
        print("Debe asignar sueldos primero\n")
        return

    for i in range(10):
        sueldo = sueldos[i]
        salud = sueldo * 0.07
        afp = sueldo * 0.12
        liquido = sueldo - salud - afp
        
        print(trabajadores[i], sueldo, salud, afp, liquido)
        ([trabajadores[i],
            sueldo,
            int(salud),
            int(afp),
            int(liquido)
        ])


def menu_principal():
    while True:
        print(" ---- MENU PRINCIPAL ----")
        print("1.- Asignar sueldos aleatorios")
        print("2.- Clasificar sueldos")
        print("3.- Ver estadisticas")
        print("4.- Reporte de sueldos ")
        print("5.- Salir del programa.")
        opcion = int(input("Ingrese la opcion a realizar: "))
        
        if opcion == 1:
            asignar_sueldos_aleatorio()
        
        elif opcion == 2:
            clasificar_sueldos()
        
        elif opcion == 3:
            ver_estadisticas()
        
        elif opcion == 4:
            reporte_sueldos()
        
        elif opcion == 5:
            print("Finalizando programa...")
            print("Desarrollado por Daniel Gaete")
            print("RUT 22.171.091-6")
            
            break
        else:
            print("La opcion NO es valida, ingresa otra. ")


menu_principal()



mkmk7772323