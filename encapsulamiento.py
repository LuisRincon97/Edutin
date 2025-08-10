# Ejemplo de encapsulamiento en Python

class persona:
    def __init__(self, identificacion, nombre, edad):
        self.__identificacion = identificacion
        self.nombre = nombre
        self.edad = edad

    def saludo(self):
        return "Hola " + self.nombre
    
    def getIdentificacion(self):
        return self.__identificacion
    
    def setIdentificacion(self, valor):
        self.__identificacion = valor

persona1 = persona("456789", "Luis", 27)

#print(persona1._persona__identificacion)  # Acceso directo al atributo privado (no recomendadose recomienda GET)
persona1.setIdentificacion("123456")
print(persona1.getIdentificacion())
print(persona1.nombre)
print(persona1.edad)