# Crear clases con metodos y atributos

class bicicleta:
    def __init__(self, color, cambios, rin):
        self.color = color
        self.cambios = cambios
        self.rin = rin

    def frenar(self):
        return "la bicicleta se esta deteniendo"

    def acelerar(self):
        return "la bicicleta esta acelerando"
    
    def girar(self):
        return "la bicicleta esta girando" 

urbana = bicicleta("rojo", 5, 12.5)
hibrid = bicicleta("azul", 7, 14.0)

print("Urbana: " + str(urbana.color))
print("Comportamiento: " + str(urbana.girar()) + "\n")
print()
print("Hibrida: " + str(hibrid.cambios))
print("Comportamiento: " + str(hibrid.acelerar()))
