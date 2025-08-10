"""
*args sirve para tener parametros indenidos 
ya que los normal deberian de ser 2 o 3 parametros
"""

def suma(*args):
    s = 0
    for arg in args:
        s += arg 
    return s

resultado = suma(3,4,5,9,4,99,13)

#print(resultado)

"""
def lenguaje(nombre, *lenguajes): 
    print(f'Hola {nombre}')
    print(f'Tus lenguajes favoritos son: {lenguajes}')

lenguaje("luis rincon", "java", "javascript", "python")
"""

def lenguaje (nombre, **kwargs):
    print(f'Hola {nombre}')
    print("Buscando informacion acerca de tus lenguajes favoritos...")
    print("cargando informacion... \n")

    print("informacion: ")
    contador = 0 
    for clave in kwargs:
        contador += 1
        print(f'Tu {contador} lenguaje favorito es: {kwargs[clave]}')

lenguaje("luis", lenguaje1= "java", lenguaje2= " javascript", lenguaje3= "python")