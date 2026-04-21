#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERESSS

# PUNTO 5

def caracteres(lista):

    def contar_letras(palabra):
        contador = {}
        for letra in palabra:
            if letra in contador:
                contador[letra] += 1
            else: 
                contador[letra] = 1
        return contador
                
    iguales = []

    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            if contar_letras(lista[i]) == contar_letras(lista[j]):
                if lista[i] not in iguales:
                    iguales.append(lista[i])
                if lista[j] not in iguales:
                    iguales.append(lista[j])                
    return iguales

lista = input("Ingrese palabras separadas por espacio: ").split()
print(caracteres(lista))

#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARAC

# La función recibe una lista de palabras y compara cada una con las 
# demás. Para ello se utiliza una función que cuenta la cantidad de cada 
# letra en una palabra. Si dos palabras tienen el mismo conteo de letras,
# se consideran iguales y se agregan a una lista.