"""
esta funcion sirve para saber si un numeroes par o impar
"""

def es_par(numero):
    if numero % 2 == 0:
        # (%) ---> divisible
        print(f'El numero {numero} es par')
    else:
        print(f'El numero {numero} es impar')

"""es_par(11)"""

"""
la siguinete funcion sirve para saludar
"""

def saludar(nombre):
    print("Hola "+ nombre + "eres el mejor programador ")

#saludar("luis ")

"""
def resta(a = None, b = None):
    if a == None or b == None:
        print("Error, debes enviar dos numeros a la funcion")
        return
    return a-b

resultado = resta(2, 3)

print(resultado)
"""

"""
Esta funcion con nos muestra como utilizar tanto, parametros como el ciclo dentro de la funcion 
"""

def multiplicacion(numero = None):
    if numero == None:
        print("ingresa un número")
    else:
        for i in range(1, 11):
            print(f'{i} * {numero} = {i * numero}')

#multiplicacion(3)