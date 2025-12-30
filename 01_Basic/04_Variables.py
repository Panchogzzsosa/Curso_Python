#Las variales sirven para guardar datos 

my_name = "Pancho" #Asi es como se guarda una variable ponemos el nombre de la variable un "=" y el valor puede ser de cualquier tipo
age = 22

print(my_name) #Asi es como se imprime una variable 
print(age)

#Tipado dinamico: El tipo de dato se determina en tiempo de ejecucion osea que no tienes que declarar la variable expliscitamente 

print(f"Hola me llamo {my_name} y tengo {age} años")

#No recomedada forma de hacer variables
name, age, city = "Pancho", 22, "Monterrey"
print(name, age, city)

#Convenciones de nombres de variables
mi_nombre_de_la_varible = "OK" #Esta es la forma correcta de hacer nombres de variables (Snake_case)
nombre = "Ok"
MiNombreDeVariable = "Ok"

MI_CONSTANTE = "OK" #Esta es la forma correcta de hacer nombres de constantes osea que no va a cambiar la variable usando el UPPER_CASE

is_user_is_login: bool = True 
print(is_user_is_login)