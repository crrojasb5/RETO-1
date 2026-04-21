#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERESSS

#PUNTO1

def operaciones_basicas(numero_a, numero_b, operador):
    if operador == "+":
        return numero_a + numero_b
    elif operador == "-": 
        return numero_a - numero_b
    elif operador == "*":
        return numero_a * numero_b
    elif operador == "/":
        if numero_b == 0:
            return "No se puede dividir entre 0"
        return numero_a / numero_b
    
numero_a: int = int(input("Ingrese un numero: "))
numero_b: int = int(input("Ingrese un numero: "))
operador: str = input("Ingrese un operador: ")
resultado = operaciones_basicas(numero_a, numero_b, operador)
print("El resultado es:", resultado) 

#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARAC

# A través de la consola, el usuario ingresa dos números y un operador. 
# Mediante una función y condicionales, se evalúanlas diferentes opciones
# de operación (suma, resta, multiplicación y división) y se ejecuta la 
# correspondiente, mostrando finalmente el resultado.