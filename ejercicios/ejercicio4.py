def datos():
  n = int(input("Profundidad del pozo(pulg) = "))
  u = int(input("Energía(pulg/min = )"))
  d = 1
  ascenso = 0
  tiempo = 0

  return n,u,d,ascenso,tiempo

def proceso(n,u,d,ascenso,tiempo):
  while True:
    ascenso += u
    tiempo += 1
    if ascenso >= n:
      break;
    ascenso -=d
    tiempo += 1

  return tiempo

def resultados(tiempo):
  print("Tiempo en salir : ",tiempo)

def ejercicio_4():
    n,u,d,ascenso,tiempo = datos()
    tiempo = proceso(n,u,d,ascenso,tiempo)
    resultados(tiempo)