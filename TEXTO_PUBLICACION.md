# Propuesta para revisión de Francisco

## Instagram

¿Cuántas comparaciones se necesitan para encontrar el 1000 entre los números ordenados del 1 al 1000?

Se compara primero con el 500. Como el 1000 es mayor, se descartan de una vez los primeros 500 números. Al repetir el procedimiento se encuentra el 1000 en 10 comparaciones.

También se ordenaron los mismos 16 números en Python. Se contaron 49 comparaciones con merge sort y 47 con quicksort al elegir como pivote el elemento central de cada subarreglo.

#ReoxLab #Python #Algoritmos

## Threads

En la lista ordenada del 1 al 1000 se encuentra el 500 en una comparación y el 777 en 8. Para encontrar el 1000 se requieren 10. ¿Cuántas se necesitan para comprobar que el 1001 no está en la lista?

## Facebook

¿Por qué se necesitan tantas comparaciones para encontrar el 1000 como para comprobar que el 1001 está ausente?

En la lista ordenada del 1 al 1000, las dos búsquedas siguen el mismo recorrido hasta llegar al último elemento. En ambos casos se hicieron 10 comparaciones, mientras que al revisar los números uno por uno se hicieron 1.000.

En la simulación con Python también se ordenaron 16 números. Con merge sort se hicieron 49 comparaciones y con quicksort, 47. Para este último se eligió como pivote el elemento de la posición central de cada subarreglo.

## YouTube

### Título

¿Cómo se encuentra el 1000 en 10 comparaciones? | Búsqueda binaria

### Descripción

En la lista ordenada del 1 al 1000 se localizó el 500 en una comparación, el 777 en 8 y el 1000 en 10. Para comprobar que el 1001 está ausente también se necesitaron 10 comparaciones.

Con merge sort se divide el arreglo en mitades y se mezclan las partes ordenadas. En cambio, con quicksort se separan los elementos de acuerdo con su valor respecto al pivote.

Se ordenaron los números 12, 5, 15, 2, 9, 14, 4, 11, 7, 1, 16, 6, 13, 3, 10 y 8. En este orden inicial se midieron 49 comparaciones con merge sort y 47 con quicksort con pivote central. El número de comparaciones puede cambiar al modificar el orden de entrada.

Código en Python
https://github.com/reoxlab/busqueda-binaria-ordenamiento/blob/dev/src/busqueda/algoritmos.py

## X

En la lista ordenada del 1 al 1000 se encontró el 1000 en 10 comparaciones. Se necesitaron otras 10 para comprobar que el 1001 está ausente. Al ordenar los mismos 16 números se midieron 49 comparaciones con merge sort y 47 con quicksort con pivote central.
