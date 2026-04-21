#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERESSS

# PUNTO 4

def suma_mayor(lista):
    
    suma_mayor = lista[0] + lista[1]

    for numero in range(1, len(lista) -1):
        suma = lista[numero] + lista[numero + 1]
        if suma > suma_mayor:
            suma_mayor = suma

    return suma_mayor


lista = list(map(int, input("Ingrese números separados por espacio: ").split()))
print("La mayor suma consecutiva es:", suma_mayor(lista))

#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARAC

# Se recibe una lista de números y calcula la mayor suma entre dos 
# elementos consecutivos. Inicialmente, toma como referencia la suma de
# los dos primeros valores, se recorre la lista con La indexación se 
# accede a los elementos de la lista y se usa para tomar un elemento y 
# el siguiente, permitiendo operar con valores consecutivos dentro de la
# lista.