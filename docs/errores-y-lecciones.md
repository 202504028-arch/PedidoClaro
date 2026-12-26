# Errores y lecciones de PedidoClaro

Este archivo registra los errores de planeación y de acompañamiento que se cometieron en el proyecto, por qué pasaron y qué regla se adoptó para que no se repitan. Los errores se detectaron al revisar el trabajo, no al publicarlo, y por eso salieron baratos.

**Cómo se usa:** cuando aparezca un error nuevo, se agrega una fila a la tabla con el siguiente número, su causa y la regla que lo evita. No se borra ninguna fila, aunque el error ya esté corregido.

## Errores registrados

| ID | Fecha | Qué pasó | Causa | Regla para que no se repita |
|---|---|---|---|---|
| E-01 | 2026-11-30 | El plan empezó por el entorno (base de datos, venv) y no incluyó historias de usuario ni bocetos. Juan Carlos lo notó: "siento que se están cometiendo fallas". | Se siguió el orden técnico de siempre y no se contrastó con las lecciones de UniPráctica que ya estaban anotadas. | Antes de proponer un plan, releer las lecciones anotadas y comprobar que el plan incluye cada una. El orden es: historias, bocetos, entorno, código. |
| E-02 | 2026-12-08 | Las "4 a 5 horas" de dedicación se leyeron como semanales y salió un plan de 6 o 7 meses. En realidad eran por día (unas 5 semanas). El Excel equivocado llegó a enviarse. | No se confirmó la unidad del dato y el cálculo no mostraba sus supuestos. | Toda cifra que entra a un cálculo se confirma con su unidad. Los supuestos van en celdas visibles y las fechas se calculan con fórmulas, para que el cambio de un supuesto se vea de inmediato. |
| E-03 | 2026-12-10 | La tabla `producto` se diseñó sin `marca`, `categoria`, `publico` ni `temporada`, y con `codigo` obligatorio. La historia 2.1 pide lo contrario. Se descubrió al empezar la 2.1. | El esquema se diseñó antes de releer los criterios de aceptación de las historias. | El esquema se deriva de los criterios, no al revés. Antes de crear o cambiar una tabla se lee cada criterio de las historias que la usan. |
| E-04 | 2026-12-10 | El criterio "se puede abrir cualquier clienta para ver su estado de cuenta" (historia 5.1) necesita la pantalla de la 5.2, que va un sprint después. La auditoría encontró otros ocho casos iguales. | El criterio mencionaba otra pantalla y esa dependencia no se declaró en "Depende de". | Cada criterio que nombre otra pantalla, otro dato u otra historia genera una dependencia declarada. Si no se puede cumplir ahora, se mueve a la historia que sí lo puede cumplir. |
| E-05 | 2026-12-10 | La revisión de dependencias del backlog pasó sin avisar de E-04. | La comprobación era mecánica y solo miraba la columna "Depende de". El texto de los criterios no se leía. | Una validación que mira una sola columna solo prueba esa columna. La revisión incluye leer el texto de cada criterio. Ver la lista "Antes de empezar una historia". |
| E-06 | 2026-12-10 | El criterio de la 3.1 pedía guardar el subtotal, y el diseño decidió no guardarlo (se calcula). La tensión se vio al implementar. | El criterio se escribió sin pensar si el dato era derivable. | Si un dato se puede calcular a partir de otros, el criterio dice "se calcula", no "se guarda". Si el diseño se aparta de un criterio, se explica antes, se escribe en el PR y se cambia el texto del criterio. |
| E-07 | 2026-12-10 | Se pidieron pruebas de rutas sin haber entregado las plantillas HTML que esas rutas necesitan. Juan Carlos preguntó: "no me dijiste que los creara". | El paso se entregó por partes y la parte de las plantillas quedó "para el siguiente paso". | Cada paso lista **todos** los archivos que hacen falta antes de pedir una prueba. Una prueba no se pide si falta alguno. |
| E-08 | 2026-12-09 | `mysql-connector-python` falló con Python 3.15 (`ssl.PROTOCOL_TLSv1` ya no existe). Se perdió tiempo y se recreó el entorno virtual con Python 3.13. | Se creó el entorno virtual con la versión de Python más nueva sin comprobar que las librerías la soportan. | La versión de Python se fija y se documenta en el README al crear el entorno. Una versión recién publicada se usa solo después de comprobar que las librerías la soportan. |
| E-09 | Se programó la historia 4.1 (registrar abono) sin su boceto P8 | No revisé que la pantalla tuviera boceto antes de empezar | Antes de cada historia, comprobar en la hoja Pantallas que su boceto esté en «Hecho». Si no, dibujarlo primero |
| E-11 | El pedido se diseñó obligando a registrar cada producto antes de venderlo | Asumí un catálogo estable y no pregunté cómo trabaja realmente el negocio (el catálogo cambia por temporada) | Antes de diseñar un dato maestro (productos, clientes), preguntar quién lo mantiene, cada cuánto cambia y si el flujo real lo exige |
E-12 | Dije que la historia 3.2 era el issue #19 sin verificarlo en GitHub; era el #22. Los commits y la rama quedaron con un número equivocado. | Asumí la numeración en vez de leerla del tablero. | Antes de dar un número de issue, leerlo del tablero o de la lista de issues. |
| E-13 | Pediste que «+ Pedido» abriera la pantalla de producto (P5). Dejé una pantalla de pedido con bloques y solo le añadí P5 como ventana: terminaron siendo más pantallas. | No confirmé con un boceto cómo se vería el flujo completo antes de programarlo. | Si el usuario describe una pantalla, dibujar el flujo completo y pedir aprobación antes de programar. |
| E-14 | En la 6.2 te di dos cambios sueltos por número de línea en una consulta SQL casi idéntica, y uno terminó en el lugar del otro. | Pedí editar dos fragmentos parecidos en vez de dar la función completa. | Cuando los fragmentos se parezcan, dar la función completa; los cambios sueltos solo para una línea única. |
| E-14 | Di dos ediciones de SQL casi iguales por número de línea y una terminó en el lugar de la otra | Cuando los fragmentos se parecen, dar la función completa para reemplazarla entera |
| E-15 | Pegué código en el archivo equivocado (validacion_abono.py en vez de abonos.py) y un archivo editado sin guardar (detalle.html), por lo que los cambios no se veían | Al dar código, decir siempre el archivo en un bloque propio y pedir grep -c para comprobar que el cambio quedó; y activar Auto Save en VS Code |

1. Releer **todos** sus criterios de aceptación, uno por uno.
2. Por cada criterio, anotar qué pantalla, tabla y columna necesita, y comprobar que existe o que está en una historia anterior.
3. Si un criterio necesita algo que viene después, moverlo a esa historia o cambiar el orden, y dejarlo anotado.
4. Si hace falta cambiar el esquema, escribir la migración dentro de la misma historia y actualizar `sql/schema.sql`.
5. Si el diseño se aparta de la letra de un criterio, escribirlo en el issue y en el PR.

## Antes de entregar instrucciones paso a paso

1. Listar todos los archivos que se tocan o se crean, con su ruta exacta.
2. Poner un solo comando por línea y decir dónde se ejecuta (terminal normal o dentro de MariaDB).
3. Decir qué resultado se espera de cada prueba, para reconocer un error de inmediato.
4. Revisar la seguridad del paso: contraseñas, claves, datos reales, consultas con valores pegados al texto.
5. Confirmar las versiones de las herramientas antes de instalar.

## Cuando se detecta un error

1. Decirlo apenas se vea, con su causa.
2. Corregir la causa, no solo el síntoma.
3. Agregar una fila a la tabla de este archivo.
4. Si la regla nueva cambia cómo se trabaja, agregarla a las listas de arriba.