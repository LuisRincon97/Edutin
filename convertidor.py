#convertidor de moneda de cop,soles,reais a usd
"""
Situacion: Estuvimos de viaje por 
latinoamerica y nos quedaron algunos 
vueltos de las compras 
"""

Q1 = int(input("¿Cuantos nos queda en pesos? "))
Q2 = int(input("¿Cuantos nos queda en soles? "))
Q3 = int(input("¿Cuantos nos queda en reais? "))

pesos = float(0.00023 * Q1)
soles = float(0.23 * Q2)
reais = float(0.19 * Q3)

total = pesos + soles +reais

print(f' {total} usd')