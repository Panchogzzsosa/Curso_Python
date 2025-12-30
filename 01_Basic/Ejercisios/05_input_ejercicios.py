# Ejercicios de input
# 1) Pide al usuario su nombre con input y salúdalo con un f-string.
# 2) Pide su edad, conviértela a int y muestra su edad dentro de 10 años.
# 3) Pide país y ciudad en una sola línea y separa con split(); muéstralos.
# 4) Pide un número decimal (por ejemplo, 3.14), conviértelo a float y muestra su tipo.
# 5) Pide nombre y apellido separados por espacios extra, usa strip() para limpiar y muéstralos.
# 6) Pide dos números en una sola entrada separados por espacio, conviértelos a int y muestra la suma.
# 7) Pide una frase y muestra cuántos caracteres tiene con len().
# 8) EXTRA: Valida que la edad ingresada sea un número; si no lo es, muestra un mensaje de error.

nombre = input("¿Como te llamas? \n")
print(f"Hola, {nombre}")

edad = (input("¿Cual es tu edad? \n"))
print(f"Dentro de 10 años tendras {int(edad) + 10}")

pais, ciudad = input("¿Dime tu pais y tu ciudad? \n").split()
print(f"Tu pais es {pais} y tu ciudad es {ciudad}")

numero_decimal = float(input("Dame un numero decimal: \n"))
print(type(numero_decimal))

nombre_apellido = input("Ingresa tu nombre y apellido (con espacios extra): \n").split()

numero1, numero2 = input(("Dame dos numeros separados por espacio: \n")).split()
print(f"La suma de {numero1} y {numero2} es {int(numero1) + int(numero2)}")

frase = input("Dime una frase: ")
print(f"Tu frase '{frase}' tiene {len(frase)} caracteres")
