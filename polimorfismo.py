# Un objeto puede ser de diferentes tipos, pero se comporta de manera diferente según el contexto.

class Gato():
    def sonido(self):
        print("Miau")

class Perro():
    def sonido(self):
        print("Guau")

class Vaca():
    def sonido(self):
        print("Muuu")   

def escucharSonido(animal):
    animal.sonido()

gato1 = Gato()
perro1 = Perro()
vaca1 = Vaca()

escucharSonido(vaca1)