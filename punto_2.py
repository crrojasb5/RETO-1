#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERESSS

#PUNTO2

def palindromo(palabra):
    
    primera_letra = 0
    ultima_letra = len(palabra) - 1
    
    if palabra[primera_letra] != palabra[ultima_letra]:
        return False
    elif palabra[primera_letra] == palabra[ultima_letra]:
        primera_letra += 1
        ultima_letra -= 1
    return True
        
palabra: str = input("Ingrese una palabra: ")
resultado = palindromo(palabra)
print("Es un palindromo? ->", resultado ) 

#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARACTERES#CARAC

# La función compara los caracteres de la palabra desde la primera y la
# última letra hacia el centro. A través de la indexación, utilizando 
# corchetes [], se accede a cada carácter de la palabra. Si en algún 
# momento las letras son diferentes, retorna False y si todas coinciden, 
# retorna True, indicando que la palabra es un palíndromo.