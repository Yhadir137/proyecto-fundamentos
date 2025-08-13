print("Hola mundo desde python")
#variables numericas
edad = 25 #entero
altura= 1.75 #flotante
bandera= True #booleano
nombre= "Bruno Diaz" #String
print("\n Print tradicional")
print("---------------------------")
print("Mi nombre es:", nombre)
print("Mi edad es:", edad)
print("Mi altura es:", altura)
print("Estoy vivo:", bandera)


#segunda forma de imprimir
print("\n Print moderno")
print("-----------------------------")
print(f"Mi nombre es: {nombre}")
print(f"Mi edad es: {edad}")
print(f"Mi altura es: {altura}")
print(f"Estoy vivo: {bandera}")

#Entrada de datos
print("\n Entrada de datos")
print("---------------------------")
nombre= input("Introduce tu nombre: ")
edad= int(input("Ingresa tu edad: "))
altura = float(input("Ingresa tu altura: "))
bandera = input("Estas vivo? (True/Fasle): ")

#segunda forma de imprimir
print("\n Print moderno")
print("-----------------------------")
print(f"Mi nombre es: {nombre}")
print(f"Mi edad es: {edad}")
print(f"Mi altura es: {altura}")
print(f"Estoy vivo: {bandera}")