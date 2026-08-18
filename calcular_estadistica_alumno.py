opc = ""
notas = {"Mauro": 7.0, "Pancho": 6.5, "Carla": 5.9}

def agregarNota():
  nombre = input("Ingrese el nombre del alumno: ")
  
  #Verificamos que el nombre del alumno no este en la lista.
  if nombre in notas:
     print("Este alumno ya existe!.")
     return
  
  #Comprobamos con un try para verificar que se ingrese el tipo de dato que se solicita en el ValueError
  try:
    nro_notas = int(input(f"Cuantas notas desea ingresar para el alumno {nombre}?: "))
  except ValueError:
    print("Valor ingresado no valido!")
    return
  
  suma = 0
  for i in range(nro_notas):
     #Nuevamente agregaremos un try para verificar que se ingrese el tipo de dato correcto
     try:
        nota = float(input(f"Ingrese la nota #{i+1}: "))
        if nota < 1.0 or nota > 7.0:
           print("Debe ingresar una nota entre 1.0 y 7.0: ")
           return
        suma = suma + nota
     except ValueError:
        print("Nota invalida, debe ser un numero.")
        return
     
  #Sacamos el promedio del alumno y el resultado lo redondeamos a 1 digitos
  promedio = round(suma / nro_notas, 1)

  #Ahora agregamos al diccionario el alumno con su nota
  notas[nombre] = promedio

  print(f"El alumno {nombre} agregado con promedio {promedio}")
  input("ingrese enter para continuar...")

def mostrarNotas():
   print(notas.values())

def calcularPromedioGeneral():
   sumaPromedio = 0.0
   for i in notas.values():
      sumaPromedio = sumaPromedio + i
   promedioFinal = round(sumaPromedio / len(notas), 1)

   print(f"El promedio final de todos los alumnos es de {promedioFinal}")
   

def notaAltaYBaja():
   if len(notas) == 0:
      print("No hay notas registradas.")
      return
   
   #La función max() devuelve el mayor elemento de una colección ya sea numero o del alfabeto.
   #Con key le damos la orden a max para que compare por su valor y no la clave. Almacenamos la clave en la variable alumno_max y alumno_min
   alumno_max = max(notas, key=notas.get)
   alumno_min = min(notas, key=notas.get)

   #Creamos otra variable llamado nota_max y nota_min para acceder y almacenar el valor que tiene la clave almacenada en l variable alumno_max y alumno_min. 
   #Entonces al poner  `[]` colchetes estamos accediendo directamente al valor usando como parametro alumno_max y alumno_min quien tiene almacenada la clave.
   nota_max = notas[alumno_max]
   nota_min = notas[alumno_min]

   print(f" Nota más alta: {nota_max} (Alumno: {alumno_max})")
   print(f" Nota más baja: {nota_min} (Alumno: {alumno_min}\n)")
   input("Aprete enter para continuar...")


def buscarNotaPorNombre():
   
   nombre = input("Escriba el nombre del estudiante: ")
   
   if nombre in notas:
         estudiante = notas[nombre]
         print(f"El estudiante {nombre}, tiene nota {estudiante}")
         input("aprete enter para continuar...")
   else:
      print("El alumno ingresado no existe.")
      input("aprete enter para continuar...")

while opc != "s":
    print("==== SISTEMA DE NOTAS ====")
    print("1. Agregar estudiante y su nota")
    print("2. Mostrar todas las notas")
    print("3. Calcular promedio general")
    print("4. Mostrar nota más alta y más baja")
    print("5. Buscar nota por nombre de estudiante")
    print("s. Salir\n")
    opc = input("Ingrese una opcion: ")

    if opc == "1":
        agregarNota()

    elif opc == "2":
       mostrarNotas()

    elif opc == "3":
       calcularPromedioGeneral()
    
    elif opc == "4":
       notaAltaYBaja()
   
    elif opc == "5":
       buscarNotaPorNombre()


