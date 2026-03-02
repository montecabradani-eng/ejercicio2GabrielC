class Ejercicio2():
    def __init__(self):
        self.password = 0
        self.intentos = 0
        self.palabra = 0
    
    def datos(self):
        self.password = "lunes"
        self.intentos = 0
        self.palabra = ""

    def proceso(self):
        while self.palabra != self.password:
            self.palabra = input("Contraseña : ")
            self.intentos += 1
            if self.intentos == 5:
                print("Excediste las oportunidades.")
                break
            elif self.palabra == self.password:
                break

    def resultados(self):
        if self.intentos <= 4:
            print("Contraseña aceptada.")

        elif self.intentos >> 5:
            print("Excediste las oportunidades")