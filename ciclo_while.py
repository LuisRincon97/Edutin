#calculadora de indice de masa muscular (IMC)

contador = 0

print("CALCULADORA DE INDICE DE MASA CORPORAL (IMC) \n")

while contador != 2:
    contador = int(input("¿Quieres seguir calculando el IMC? 1.Si o 2.No \n"))

    if contador == 1:
        estatura = float(input("ingrese su estatura en metros: "))
        peso = float(input("ingrese su peso en kilogramos: "))
        resultado = round (peso / (estatura ** 2))

        if resultado < 18.5:
            print(f'IMC {resultado} = BAJO DE PESO ')
        elif 18.5 < resultado < 24.99:
            print(f'IMC {resultado} = PESO NORMAL')
        elif 25 < resultado < 30:
            print(f'IMC {resultado} = SOBRE PESO')
        elif resultado>30:
            print(f'IMC {resultado} = OBESIDAD')

    elif contador == 2:
        print("Hasta luego")


print("Gracias por utilizar IMC")