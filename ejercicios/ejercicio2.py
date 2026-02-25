def datos():
  password = "lunes"
  intentos = 0
  palabra = ""
  return palabra,password,intentos

def proceso(palabra,password,intentos):
  while palabra != password:
    palabra = input("Contraseña : ")
    intentos += 1
    if intentos == 5:
      print("Excediste las oportunidades.")
      break
    elif palabra == password:
      break
  
  return intentos

def resultados(intentos):
  if intentos <= 4:
    print("Contraseña aceptada.")

  elif intentos >> 5:
    print("Excediste las oportunidades")

def ejercicio_2():
    palabra,password,intentos = datos()
    intentos = proceso(palabra,password,intentos)
    resultados(intentos)