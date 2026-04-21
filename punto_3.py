#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERESSS

# PUNTO 3

def numeros_primos(lista):
    primos = []

    for numero in lista:
        if numero <= 1:
            continue

        primo = True

        for i in range(2, numero):
            if numero % i == 0:
                primo = False
                break

        if primo:
            primos.append(numero)

    return primos

numero = list(map(int, input("Digite números con espacio: ").split()))
print("Los números primos son:", numeros_primos(numero))

#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARAC

# La función recorre una lista de números y verifica cuáles son primos.
# Para cada número, se evalúa si es divisible entre valores desde 2 hasta
# el número anterior (es decir, el mismo número menos uno). Si no tiene
# divisores adicionales, se considera primo y se agrega a una lista,
# la cual se retorna al final. Utilizando los condicionales se evalúan 
# ambas opciones.