"""
Programa para almacenar lista de las asignaturas 

asignaturas = [matemáticas, física, español, quimica]


                                    en una lista las coordenadas empiezan desde 0, ejemplo matemáticas es la posición 0, física es la posición 1,
                                    español es la posición 2 y quimica es la posición 3
"""

"""
#loteria

numeros = []
for i in range(6):
    numeros.append(int(input("Ingrese un numero: \n")))                 #Forma para imprimir los datos en una lista

numeros.sort()
print("Los números de la lotería son: ", numeros)

"""

lista= [1,2,3,4,1,5,6,9, "hola", "como esta"]

for i in lista:
    print(i)                                                            #Imprime los datos de la lista

"""
lista.remove(1)                                                         #Elimina el elemento seleccionado,en este caso el elemento 1 de la lista
lista.pop(0)                                                            #Elimina el elemento dependiendo de la posición
del lista[5]                                                            #Elimina el elemento dependiendo de la posición, mismo que el anterior tener simepre presente los elementos ya eliminados
lista.clear()                                                           #Elimina todos los elementos de la lista
lista.append(10)                                                        #Agrega el elemento 10 al final de la lista
print(lista.index("hola"))                                              #Imprime la posición del elemento "hola" en la lista
print(lista.count(1))                                                   #Cuenta el número de veces que aparece el elemento seleccionado en la lista
lista.reverse()                                                         #Invierte el orden de los elementos en la lista
"""

print(lista)