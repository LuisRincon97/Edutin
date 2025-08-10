"""
Aplicacion para generar el descuento de compras en una tienda
"""
nombre = input("Nombre de cliente ")
valor_compra = float (input("Ingresa valor de compra "))




if valor_compra < 80000 :
    print ( f'hola {nombre}, el valor a pagar es: $ {valor_compra}')
elif 80000 <= valor_compra < 150000:
    descuento = 0.1
    
elif 150000 <= valor_compra < 300000:
    descuento = 0.15
    
elif 300000 <= valor_compra < 500000:
    descuento = 0.2
    
precio_final = valor_compra - (valor_compra * descuento)

print(f'Hola {nombre} el total a pagar es: $ {precio_final}')
