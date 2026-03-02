class Ejercicio4():
    def __init__(self):
        self.n = 0
        self.u = 0
        self.d = 0
        self.ascenso = 0
        self.tiempo = 0
        
    def datos(self):
        self.n = int(input("Profundidad del pozo(pulg) = "))
        self.u = int(input("Energía(pulg/min = )"))
        self.d = 1
        self.ascenso = 0
        self.tiempo = 0

    def proceso(self):
        while True:
            self.ascenso += self.u
            self.tiempo += 1
            if self.ascenso >= self.n:
                break;
            self.ascenso -=self.d
            self.tiempo += 1

    def resultados(self):
        print("Tiempo en salir : ",self.tiempo)