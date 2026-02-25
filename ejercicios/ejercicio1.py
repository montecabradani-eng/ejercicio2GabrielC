import math
def leerDatos():
  x = float(input("x = "))
  tolerancia = float(input("Tolerancia = "))
  valorReal = math.sin(x)
  k = 0
  aprox = 0
  return x,tolerancia,valorReal,k,aprox

def Proceso(x,tolerancia,valorReal,k,aprox):
  while True:
    aprox += ((-1)**k*x**(2*k+1))/math.factorial(2*k+1)
    k += 1
    error = math.fabs((valorReal - aprox)/valorReal) * 100
    if error < tolerancia:
      break

  return valorReal,aprox,error

def resultados(valorReal,aprox,error):
  print("Valor real = ",valorReal)
  print("Aproximación = ",aprox)
  print("Error = ",error)

def ejercicio_1():
    x,tolerancia,valorReal,k,aprox = leerDatos()
    valorReal,aprox,error = Proceso(x,tolerancia,valorReal,k,aprox)
    resultados(valorReal,aprox,error)