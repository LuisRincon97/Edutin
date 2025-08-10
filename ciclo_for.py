#con ***range*** podemos repetir ya sea una palabra o numero dentro de este ciclo 
word = input ("ingresa una palabra ")

for iterar in range(10):
    print(word)

#una buen funcionamiento de u ciclo junto como sumarle a una variable ***+=***

print("Comienzo")

contador = 1

for i in {3,4,5,7,8}:
    print(f'vuelta número: {contador}')
    print(f'Hola, ahora i vale {i} y su cuadrado es: {i**2}')
    contador += 1
    

print("Final")

# TABLA DE MULTIPLICAR creada con el ciclo for

numero = int(input("¿Con que numero quieres una tabla de multiplicar? " ))

print("")

for i in range (1, 11): # EL ultimo numero no se incluye
    print(f'{i} * {numero} = {i*numero}')
print("")    