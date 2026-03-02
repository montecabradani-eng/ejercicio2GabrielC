from ejercicios.ejercicio1 import ejercicio_1
from ejercicios.ejercicio2 import ejercicio_2
from ejercicios.ejercicio3 import ejercicio_3
from ejercicios.ejercicio4 import ejercicio_4
#referenciar la clase
from poo.clases.ejer1poo import Ejercicio1    #from poo que es la carpeta raíz, clases que es la subcarpeta y ejer1poo que es el archivo
from poo.clases.ejer2poo import Ejercicio2
from poo.clases.ejer3poo import Ejercicio3
from poo.clases.ejer4poo import Ejercicio4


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
                
                e2 = Ejercicio2()
                e2.datos()
                e2.proceso()
                e2.resultados()
                
            case 3:
                
                e3 = Ejercicio3()
                e3.leerPalabra()
                
            case 4:
                
                e4 = Ejercicio4()
                e4.datos()
                e4.proceso()
                e4.resultados()
                
            case 5:
                
                print("Hasta pronto")
                break
            
            case _:
                
                print("Ingrese un dato válido")