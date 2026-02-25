from ejercicios.ejercicio1 import ejercicio_1
from ejercicios.ejercicio2 import ejercicio_2
from ejercicios.ejercicio3 import ejercicio_3
from ejercicios.ejercicio4 import ejercicio_4
#referenciar la clase
from poo.clases.ejer1poo import Ejercicio1    #from poo que es la carpeta raíz, clases que es la subcarpeta y ejer1poo que es el archivo


def menuPrincipal():
    while True:
        print("\n :: Menú ::")
        print("1. Ejercicio 1")
        print("2. Ejercicio 2")
        print("3. Ejercicio 3")
        print("4. Ejercicio 4")
        print("5. Salir")
        
        op = int(input("Ingrese la opción deseada : "))
        match(op):
            case 1:
                #Llamada a la función
                #Ejercicio_1()
                
                #crear el objeto de la clase
                e1 = Ejercicio1()
                e1.leerDatos()
                e1.Proceso()
                e1.resultados()
            case 2:
                ejercicio_2()
            case 3:
                ejercicio_3()
            case 4:
                ejercicio_4()
            case 5:
                print("Hasta pronto")
                break
            case _:
                print("Ingrese un dato válido")