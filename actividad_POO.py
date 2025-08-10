# Actividad sobre la paga de impuestos

class Persona():

    def __init__(self):                  # No es necesario poner los atributos en cuando se ingresan los datos con teclado
        self.nombre = input("ingrese el nombre ->")
        self.edad = int(input("ingrese el edad ->"))

    def imprimir(self):
        print(f'Nombre, {self.nombre} \nEdad: {self.edad}')


class Ciudadano(Persona):
    def __init__(self):
        super().__init__()
        self.deposito = float(input("Ingrese el dinero a depositar: "))

    def imprimir(self):
        super().imprimir()
        print(f'Depósito: {self.deposito}')

    def impuestos(self):
        if self.deposito > 4000:
            print(f'El ciudadano {self.nombre} debe pagar impuestos')
        else:
            print(f'El ciudadano {self.nombre} no debe pagar impuestos')

ciudadano1 = Ciudadano()

ciudadano1.imprimir()
ciudadano1.impuestos()

"""
Manuel Chima con 27 años debe de pagar impuestos
Fayle García con 56 años no debe de pagar impuestos
Lesly Rodríguez con 34 años debe de pagar impuestos
Mario Herrera con 45 años no debe de pagar impuestos
"""    



