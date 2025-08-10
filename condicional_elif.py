"""
En una escuela de conduccion se tiene un programa que dependiendo 
de la edad del usuario debe de mostrar el tipo de licencia a la que
tiene  derecho
"""

edad = int(input("¿Que edad tienes? "))

if edad < 16:
    print ("No tienes edad para conducir")
elif edad < 18:
    print("Puedes obtener un permiso especial para conducir")
elif edad < 70:
    print("Puedes obtener tu licencia estandar")
else:
    print("Necesitas obtener una licencia especial")