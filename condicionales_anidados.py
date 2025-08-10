edad = int(input("¿Cuantos años tienes "))
graducacion = input("¿Ya te graduaste? (si) o (no) ")

if edad >= 18:
    print("Felicitaciones!! ya eres mayor de edad")
    if graducacion == 'si':
        print("Felicitaciones por tu graduacion!!")
    

password = input("ingresa la  contraseña: ")

if (len(password) >= 8):
    print("Muy bien contraseña sificiente larga")

    if password == 'prueba123456' :
        print("contraseña correcta")
    else:
        print("pero es incorrecta")

else:
    print("Tu contraseña es muy corta e insegura")
