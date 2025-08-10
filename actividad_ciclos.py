#Calcular el promedio de notas de semestre

nombre = input("Ingresa tu nombre completo ")
materias = 5

contador = 1
sumatoria = 0

while contador <= materias:
    nombre_materia = input("Ingresa el nombre de la ("+str(contador) + ")materia: ")
    calificacion = float(input("calificacion obtenida en " + str(nombre_materia) + ": "))

    sumatoria = sumatoria + calificacion

    contador = contador + 1

#operaciones

promedio = sumatoria/materias
print("***RESULTADO***")
print(F'Hols {nombre} tu promedio para el 5to semestre es: {promedio}')

# Mi nombre es Luis Fernando rincon garces y mi  promedio fue de 4.26