# Herencia en python, es como una clase hija puede heredar atributos y métodos de una clase padre

class Vehiculo():
    def __init__(self, matricula, marca, modelo, color): # Es necesario poner cada atributo en el constructor
        self.matricula = matricula
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.avanza = False
        self.frena = False
        self.gira = False

    def avanzar(self):
        self.avanza = True

    def frenar(self):
        self.frena = True

    def girar(self):
        self.gira = True

    def imprimir(self):
        print(f'Matricula: {self.matricula} \nMarca: {self.marca} \nModelo: {self.modelo} \n'
              f'Color: {self.color} \nAvanzar: {self.avanza} \nFrenar: {self.frena} \nGirar: {self.gira}')

class Moto(Vehiculo):
    def __init__(self, matricula, marca, modelo, color, cilindraje):
        super().__init__(matricula, marca, modelo, color)
        self.cilindraje = cilindraje

moto1 = Moto("ABCD1234", "Yamaha", 2022, "Negro", 155)

moto1.avanzar()
moto1.frenar()
moto1.girar()

moto1.imprimir()
print(f'Cilindraje: {moto1.cilindraje} cc')
