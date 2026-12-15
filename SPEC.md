# SPEC — Búsqueda binaria y ordenamiento v1.0.0

## Contexto

Vídeo Reox Lab de la serie «Piensa recursivo» (5 artículos en
reoxlab.com, 2 por semana): cubre 3 problemas de la Familia 2
(Divide y vencerás): la búsqueda binaria, el merge sort y el
quicksort. El artículo F2 (Divide y vencerás) sale el MISMO DÍA,
mar 23 mar 2027 19:30, tras publicar este vídeo (19:00) y
`fibonacci-memoizacion` (22 mar).

Referencia interna (SOLO en SPEC/README internos, NUNCA en el vídeo
ni en el texto de publicación): serie «Piensa recursivo», plan
`~/workspace/reoxlab/plan-videos-recursividad.md` (§4, V5). Sin reel
original: búsqueda binaria y ordenamientos son problemas clásicos
de recursividad; no hay autor a acreditar ni enlace al original.

Repo: Gitea privado `fpena/busqueda-binaria-ordenamiento` + GitHub
público `reoxlab/busqueda-binaria-ordenamiento`, rama `dev`. **SIN
CREAR todavía: los repos se crean cuando llegue el turno de este
vídeo en la cola; cada repo nuevo necesita el sí expreso de
Francisco DESPUÉS de su aviso de control de riesgo (la aprobación
general de la serie NO sustituye esos síes por repo).**
**Publicación: martes 23 de marzo de 2027, 19:00 CST, en las
5 redes** (Facebook, Instagram, Threads, YouTube, X).

## Cifras medidas (re-medir en el repo, no imponer)

El equipo RE-MIDE cada cifra dentro de su propio repo antes de
verificar el render. Las cifras de abajo son la referencia de la
corrida de Magi del 8 dic 2026 (`mediciones-recursividad-ext.py`);
el vídeo publica las de su propia corrida de verificación.

- Búsqueda binaria en 1..1000: el 500 en 1 comparación (justo el
  medio), el 777 en 8, el 1000 en 10, el 1001 ausente en 10
  (lineal: hasta 1.000).
- Ordenamientos sobre el MISMO arreglo de 16 números (el arreglo
  se FIJA en el repo; la corrida de referencia de Magi midió
  merge sort 48 comparaciones y quicksort 67 con pivote central,
  mismo resultado ordenado). El equipo re-mide con su arreglo
  fijado y publica sus propias cifras.
- OBLIGATORIO: el 48 contra 67 vale solo para esos 16 números y
  ese pivote; el vídeo debe decir «en estos 16 números», NO
  «merge sort siempre gana».
- Contar las comparaciones de verdad (contador en el algoritmo),
  no estimarlas. La idea común honesta es «partir por la mitad»
  (binaria y merge) y «partir por un pivote» (quicksort).

## Entrega

- Vídeo: `busqueda-binaria-ordenamiento-9x16-v100.mp4`, **45,0 s
  exactos**, 1080×1920, 30 fps, h264, **con pista de audio real**
  (música propia CC0 1.0, sin voz genérica, sin narración).
- Español en pantalla, valores adimensionales,
  **una cifra por plano**. Coma decimal siempre.
- Sin leyenda de crédito al autor original en el vídeo (no hay
  autor: problemas clásicos).
- Toda función lleva comentario/docstring en español (qué hace,
  parámetros, qué devuelve, lo no obvio).
- Tests en verde (pytest del proyecto).
- Commit en `dev` + push a `origin/dev`. Informe con HEAD, tests,
  md5 del vídeo y números medidos.

## Esqueleto maestro (45 s, guía de marca §2.3)

Capas fijas: logo v2 (gráfico, no solo texto) en cabecera desde el
fotograma 0 junto a `REOX LAB`; pastilla «Simulado con Python»
bajo la cabecera (y ≈ 130–200, NUNCA en la franja inferior);
simulación a cuadro completo 9:16; música propia CC0; zonas seguras
libres. Paleta: vino `#80001E`, dorado `#CCA757`, carbón `#131315`;
Montserrat (DejaVu Sans solo para glifos matemáticos).

1. **0–3 s — Gancho:** la tira ordenada ya partiéndose por la
   mitad desde el fotograma 0, con la pregunta en grande encima
   (1 línea): «¿Buscar el 1000 entre 1.000 números en 10 pasos?».
   Cero código.
2. **3–10 s — Referencia:** la búsqueda binaria: el 500 en 1
   comparación (justo el medio); se señala cómo la tira se parte
   por la mitad en cada paso. Una cifra por plano.
3. **10–20 s — Cambio:** el mismo arreglo de 16 números ordenado
   por los dos métodos, con su contador de comparaciones corriendo;
   mismo encuadre.
4. **20–24 s — Núcleo técnico:** sobre la simulación, fragmento
   FIJO de 1–6 líneas clave del código real, letra grande, sin
   recortar. Usar líneas reales del código (p. ej. el cálculo del
   medio `mid = (lo + hi) // 2`). El archivo completo queda en el
   repo y enlazado en la descripción.
5. **24–36 s — Contraste:** merge sort frente a quicksort sobre
   los mismos 16 números, misma escala: 48 contra 67
   comparaciones, mismo resultado ordenado; se señala que la
   diferencia vale para ESTOS 16 números y ESTE pivote.
6. **36–42 s — Veredicto:** se responde la pregunta inicial con
   los números MEDIDOS: el 1000 se encuentra en 10 pasos; el 1001
   ausente también en 10 (lineal: hasta 1.000). Partir por la
   mitad es la idea.
7. **42–45 s — Tarjeta final (3 s, diseño único):** fondo vino
   `#80001E`, «¡Suscríbete!» en dorado, lema «Ciencia y tecnología
   sin humo» en blanco, `@reoxlab` en dorado. Solo al final.

## Límites y honestidad

- Decir «en estos 16 números», nunca «merge sort siempre gana».
- El arreglo de 16 números se fija en el repo y las cifras de
  ordenamiento son las de la propia corrida del repo, no las de
  la corrida de referencia si el arreglo difiere.
- La búsqueda binaria es sobre 1..1000 ordenado; el lineal de
  referencia es «hasta 1.000 comparaciones» en el peor caso.

## Render

- Estructura sugerida: `src/busqueda/` con el cálculo
  (`binaria.py`, `merge.py`, `quicksort.py`: algoritmos con
  contador de comparaciones) y el render (pygame 2D: tira
  ordenada que se parte por la mitad + los 16 números ordenados
  por los dos métodos con contadores; la simulación llena el
  cuadro 9:16). Música: sintetizar pista propia CC0 1.0 o
  reutilizar `soundtrack()` de `pong-ia/render.py`.
- Modelo de construcción: todo en Skynet (agy en Skynet construye y
  renderiza directo; el piloto a Magi se abandonó el 8 dic 2026).
- Añadir/actualizar tests: binaria 500→1, 777→8, 1000→10, 1001
  ausente→10; merge y quicksort ordenan el mismo arreglo con el
  mismo resultado; duración 45,0 s; 1080×1920; 30 fps; pista de
  audio presente; primer fotograma con la tira partiéndose;
  tarjeta final solo en los últimos 3 s; sin texto «Inspirado
  en» en ningún fotograma.

## Verificación antes de entregar

- `ffprobe`: 1080×1920, 30 fps, 45,0 s, pista de audio presente.
- Fotogramas leídos: t≈0 (gancho en movimiento), t≈6
  (referencia, binaria), t≈22 (núcleo técnico), t≈30
  (contraste merge/quicksort), t≈39 (veredicto), t≈43,5
  (tarjeta).
- `md5sum` del vídeo anotado en el informe.
- `git log --oneline -3` y `git status` limpio tras el push;
  HEAD = origin/dev.
- Crons (SOLO tras verificar, los crea el agente principal):
  IG/Threads el 23 mar 19:00; FB/YT programar el 23 feb 19:00;
  X programar el 23 feb 19:15.
