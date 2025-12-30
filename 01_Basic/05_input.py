#La funcion input() se usa para pedirle al usuario que ingrese un valor desde la consola

"""
print("¿Como te llamas?")
nombre = input("Ingresa tu nombre: ")
print(f"Hola {nombre}")
"""

#Una forma mas corta de hacer lo anterior es:
"""
nombre = input("¿Como te llamas? \n") #El \n es para que el usuario ingrese el valor en la siguiente linea
print(f"Hola {nombre}")
"""

# pedir la edad al usuario y convertirla a entero 
"""
edad = int(input("¿Cual es tu edad? \n"))
print(f"Dentro de 20 años tendras {edad + 20}")
"""

#Pedir multiples valores a la vez 
country, city = input("¿Dime tu pais y tu ciudad? \n").split()
print(f"Tu pais es {country} y tu ciudad es {city}")

