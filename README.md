# RETO 1

**Reto 1**

Desarrolle la mayoría de ejercicios en clase. Para cada punto cree un programa individual. Al finalizar suba todo a un repo y súbalo al canal reto_1 en slack.

 1. Crear una función que realice operaciones básicas (suma, resta, multiplicación, división) entre dos números, según la elección del usuario, la forma de entrada de la función será los dos operandos y el caracter usado para la operación. entrada: (1,2,"+"), salida (3).

 2. Realice una función que permita validar si una palabra es un palíndromo. Condición: No se vale hacer slicing para invertir la palabra y verificar que sea igual a la original.

 3. Escribir una función que reciba una lista de números y devuelva solo aquellos que son primos. La función debe recibir una lista de enteros y retornar solo aquellos que sean primos.

 4. Escribir una función que reciba una lista de números enteros y retorne la mayor suma entre dos elementos consecutivos.

 5. Escribir una función que reciba una lista de string y retorne unicamente aquellos elementos que tengan los mismos caracteres. e.g. entrada: ["amor", "roma", "perro"], salida ["amor", "roma"]

P.D. El repositorio debe tener los archivos .py de los 5 puntos, uno por cada ejercicio. Asimismo una corta explicación de como llego a la solución.

Explicación corta de cada uno de los puntos.

- PUNTO #1 A través de la consola, el usuario ingresa dos números y un operador. Mediante una función y condicionales, se evalúanlas diferentes opciones de operación (suma, resta, multiplicación y división) y se ejecuta la correspondiente,
mostrando finalmente el resultado.

- PUNTO #2 La función compara los caracteres de la palabra desde la primera y la última letra hacia el centro. A través de la indexación, utilizando corchetes [], se accede a cada carácter de la palabra. Si en algún momento las letras son diferentes, retorna False y si todas coinciden, retorna True, indicando que la palabra es un palíndromo.

- PUNTO #3 La función recorre una lista de números y verifica cuáles son primos.Para cada número, se evalúa si es divisible entre valores desde 2 hasta el número anterior (es decir, el mismo número menos uno). Si no tiene divisores adicionales, se considera primo y se agrega a una lista, la cual se retorna al final. Utilizando los condicionales se evalúan ambas opciones.

- PUNTO #4 Se recibe una lista de números y calcula la mayor suma entre dos elementos consecutivos. Inicialmente, toma como referencia la suma de los dos primeros valores, se recorre la lista con La indexación se accede a los elementos de la lista y se usa para tomar un elemento y el siguiente, permitiendo operar con valores consecutivos dentro de la lista.

- PUNTO #5 La función recibe una lista de palabras y compara cada una con las demás. Para ello se utiliza una función que cuenta la cantidad de cada letra en una palabra. Si dos palabras tienen el mismo conteo de letras, se consideran iguales y se agregan a una lista.
