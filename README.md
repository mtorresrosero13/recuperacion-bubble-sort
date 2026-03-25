# recuperacion-bubble-sort
Quiz Recuperacion Python 2674 USFQ
Nombre: Matias Torres
Descripcion: El algoritmo Bubble Sort funciona comparando dos numereos vecinos. Si el de la izquierda es mas grande que el de la derecha se cambian de lugar. Este proceso se repite varias vueltas hasta que todos los numeros queden en orden.
Complejidad computacional: Big O: O(n^2)
    -Se debe a los dos bucles "for". Por cada elemento en la lista, el algoritmo vuelve a recorrerla lista casi por completo para comparar. Esto hace que el numero de operaciones sea n * n
    -Si la lista crece de 10 a 100 elementos (10 veces mas grande), el tiempo de ejecucion no aumenta 10 veces sino 100 veces, debido a que el creciemeto es cuadratico.