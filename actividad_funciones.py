print("Hola, bienvenido al conversor de monedas \n")

def conversor(moneda_actual, valor, moneda_a_convetir):
    if moneda_actual == 1:

        def dolarTo():
            if moneda_a_convetir == "1":
                print(f'{valor} dolares equivalen a ${valor * 3750} pesos colombianos')
            elif moneda_a_convetir == "2":
                print(f'${valor} dolares equivalen a ${valor * 6.37} yuanes')
            elif moneda_a_convetir == "3":
                print(f'${valor} dolares equivalen a ${valor * 0.76} libras esterlinas')
            else:
                print("Moneda no valida")
        dolarTo()

    elif moneda_actual == 2:
        def euroTo():
            if moneda_a_convetir == "1":
                print(f'{valor} euros equivalen a ${valor * 4000} pesos colombianos')
            elif moneda_a_convetir == "2":
                print(f'${valor} euros equivalen a ${valor * 6.93} yuanes')
            elif moneda_a_convetir == "3":
                print(f'${valor} euros equivalen a ${valor * 0.83} libras esterlinas')
            else:
                print("Moneda no valida")
        euroTo()
    else:
        print("Moneda no valida")

moneda_actual = int(input("Ingrese la moneda actual: \n 1. Dolar \n 2. Euro \n"))


valor = float(input("Ingrese el valor a convertir: \n"))

moneda_a_convertir = input("A cual moneda desea convertir? \n 1. Pesos colombianos \n 2. Yuanes \n 3. Libras esterlinas \n")


conversor(moneda_actual, valor, moneda_a_convertir)

"""
50 dolares equivalen a 187500 pesos colombianos
30 euros equivalen a 207.899 yuanes
15 euros equivalen a 12.45 libras esterlinas
"""