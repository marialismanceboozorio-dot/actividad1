Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> carreras = ("ingenieria en software","contabilidad","Derecho")
>>>
>>> personas = [
...  ("juan","perez", 30, 0),
...  ("carlos","santana", 29, 1),
...  ("raul", "sosa", 19, 2)
...
...  ]
>>>
>>> estudiantes = [ ]
>>>
>>> for _ in range(6):
...  nombre = input("ingrese el nombre")
...  apellido = input("ingrese el apellido")
...  edad = int(input("ingrese la edad"))
...  carrera = int(input("ingrese la carrera(0, 1 o 2)"))
...  persona = (nombre, apellido, edad, carrera)
...  personas.append(persona)
...  print()
... for p in personas:
...     nombre_carrera = carreras [p [3 ] ]
...     estudiante = {
...          "nombre": p [ 0 ],
...          "apellido": p[1 ],
...          "edad": p[2] ,
...          "carrera": nombre_carrera
...     }
...     estudiantes.append(estudiante)
... for e in estudiantes:
...     print(
...         e["nombre" ],
...         e["apellido" ],
...         "tiene",
...         e["edad" ],
...         "años y estudia",
...         e[ "carrera" ]
...     )
















