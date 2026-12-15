# Búsqueda binaria y ordenamiento v1.0.0

Se verificó en Magi el HEAD de producción `72abf94eb7aea98a546f01676b2150ef5c6e5f2c` de la rama `dev`. El commit siguiente incorpora únicamente este informe. Se obtiene el HEAD de entrega con `git rev-parse HEAD`, ya que su identificador depende del contenido del propio informe.

## Verificación del máster

Se ejecutó `pytest -q` con resultado `9 passed`. Se verificaron los rótulos de los 1.350 cuadros en el generador y se inspeccionaron los fotogramas del MP4 en 0, 6, 22, 30, 39 y 43,5 s. La portada se extrajo del vídeo a los 30 s.

Se obtuvo el MD5 `2a1e598bc015ea13df4b018503725a95` para `video/busqueda-binaria-ordenamiento-9x16-v100.mp4`. Se transcribe la salida de ffprobe para ambas pistas.

```
stream|codec_name=h264|width=1080|height=1920|r_frame_rate=30/1|duration=45.000000|nb_frames=1350
stream|codec_name=aac|sample_rate=48000|r_frame_rate=0/0|duration=45.000000|nb_frames=2111
```

Se midió con volumedetect un volumen medio de −20,0 dB y un máximo de −5,8 dB respecto a escala completa. Se dedica la música original sintetizada con NumPy al dominio público mediante CC0 1.0.

## Mediciones

Se ejecutó `python3 -m src.busqueda.algoritmos`. Se contó una consulta por punto medio en la lista ordenada del 1 al 1000. Se encontró el 500 en 1 consulta, el 777 en 8 y el 1000 en 10. Se comprobó la ausencia del 1001 en 10 consultas. En la búsqueda lineal se midieron hasta 1.000 comparaciones.

Se fijó el arreglo (12, 5, 15, 2, 9, 14, 4, 11, 7, 1, 16, 6, 13, 3, 10, 8). Se registró cada comparación entre elementos, sin contar operaciones sobre índices. Se obtuvieron 49 comparaciones con merge sort y 47 con quicksort. Ambos resultados coincidieron con sorted de Python.

## Alcance y diferencias

El SPEC no fija la permutación de referencia. Se usó la indicada arriba y se eligió en cada partición el elemento central derecho para longitud par. Se excluyó el pivote de la comparación consigo mismo. Por lo tanto, las cuentas corresponden a esta entrada y a estas implementaciones.

Se usó Pillow en lugar de pygame para dibujar los cuadros con Montserrat y se reunieron los algoritmos en un archivo para compartir las trazas. Para reproducir el máster se ejecuta `python3 -m src.busqueda.render` desde la raíz con Montserrat-Variable.ttf en ~/.fonts. Se mantuvo la pregunta completa en una línea y se ajustó su tamaño al ancho disponible. En el contraste se muestran juntos los dos contadores para conservar la misma escala.

Los textos quedan sujetos a revisión de Francisco. El enlace de YouTube apunta a la ruta prevista en GitHub y queda pendiente de validación pública. Solo se dispone del remoto privado origin. No se creó un repositorio público. La programación en redes queda a cargo del agente principal de la cola, según el SPEC. No se activaron publicaciones.
