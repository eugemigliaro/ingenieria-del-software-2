# Sistema 8: registro de decisiones

Estado al 7/12/2026. Registra qué cerró el grupo, qué quedó abierto y qué preguntas faltan, para retomar la discusión. Complementa el [árbol de utilidad](arbol-de-utilidad.md) y la [investigación sobre SCATS y SCOOT](investigacion-scats-y-scoot.md).

La defensa sería el 10/12/2026 a las 19 y el informe vence la noche del 9/12; el mes está sin confirmar. [FINAL-2026-12-1, p. 1]

## Decisiones cerradas

| # | Tema | Decisión | Motivo | Dónde quedó |
|---|---|---|---|---|
| 1 | Qué significa «renovar» | Renovación gradual: plataforma central nueva, con controladores viejos y nuevos conviviendo durante la migración | La consigna habla de renovar una infraestructura existente [FINAL-2026-12-1, p. 3]; una capital no se apaga para migrar; no se depende de un único fabricante | INT-4 del árbol |
| 2 | Atributos de calidad y su orden | Seguridad, tolerancia a fallos, performance, disponibilidad, interoperabilidad, confiabilidad y mantenibilidad | Discusión del grupo | Árbol de utilidad |
| 3 | Alcance de «seguridad» | Un solo atributo con dos características: operar sin accidentes y resistir ataques | La definición de clase cubre acciones maliciosas y accidentales [CL07-P, p. 19] | Árbol de utilidad |
| 4 | Atributos descartados | Escalabilidad, testeabilidad, gestionabilidad y auditabilidad no entran al ranking; reaparecen como no riesgo, táctica o decisión de diseño | Discusión del grupo | Árbol de utilidad |
| 5 | Niveles de control | Opción A: dos niveles físicos, centro redundante y esquina inteligente; las zonas son particiones lógicas dentro del centro | El nodo regional no cubre la falla más frecuente ni resuelve la prioridad de emergencia sin el centro, y agrega fronteras, *split brain* y sitios expuestos | [Decisión 5](#decisión-5-niveles-de-control); falta la vista física |

La decisión 1 no se votó de forma explícita: surge del escenario INT-4, que el grupo escribió. Conviene confirmarla.

## Decisión 5: niveles de control

Es la primera decisión de diseño. Condiciona la vista física y los escenarios de tolerancia a fallos. El grupo se inclinó por A el 7/12.

| Opción | Qué es | Estado |
|---|---|---|
| A | Dos niveles físicos: centro redundante y esquina inteligente. Las zonas existen como particiones lógicas dentro del centro, con un optimizador aislado por zona | **Elegida** |
| B | Tres niveles físicos: centro, un nodo regional por zona y esquina, como la jerarquía de SCATS | Descartada: ver los argumentos reunidos y la prioridad de emergencia sin el centro |
| C | Centralizado puro: la esquina solo guarda un plan fijo de respaldo | Descartada: no cumple TOL-1, que pide que la esquina se ajuste sola con sus bucles |

### Cómo se llegó

- **6/12.** Franco había propuesto B para poder extender el sistema a otra ciudad, dado que la consigna no especifica una región. Después propuso A, justificada con el supuesto de que la ciudad es chica y no necesita el nivel de zona. La decisión quedó abierta.
- **7/12.** Andrés planteó una duda contra A: si se cae el centro, la ambulancia parece quedarse sin prioridad. Resuelta esa duda, el grupo se inclinó por A.

### Argumentos reunidos

Todo este apartado es **inferencia** y **conocimiento general**, salvo donde se cita.

| A favor de B | En contra de B |
|---|---|
| Agrega un escalón de degradación: adaptativo completo, adaptativo por zona y esquina sola | La falla más frecuente es el corte del enlace de una esquina, y ahí el nodo regional no ayuda |
| Un nodo regional caído afecta a una zona y no a toda la ciudad | Un despliegue defectuoso del optimizador falla igual en el nodo regional, que corre el mismo software |
| Si una zona queda aislada del centro, pero su red interna sigue viva, la zona sigue optimizando | Ese caso depende de la topología de la red de campo; con anillos o doble salida por zona casi no ocurre |
| | Un nodo regional en un solo local ronda el 99,9 % de disponibilidad, unas 8,7 h caído por año: menos que un centro en dos sitios. Igualarlo exige dos sitios por zona |
| | Las avenidas cruzan varias zonas: sin el centro, la coordinación se corta en cada frontera |
| | Dos autoridades sobre cada esquina obligan a un protocolo para que no manden las dos a la vez (*split brain*) |
| | Tres modos de operación son seis transiciones para probar, contra dos |
| | Cada sitio regional controla cientos de esquinas y está peor custodiado que un centro de datos; empeora SEG-5 |
| | En CABA el tránsito se gestiona a nivel ciudad, no por comuna: no hay una organización que opere los nodos |

La investigación aporta un dato a favor de A: en SCATS, cuando se corta la conexión, la esquina no pasa a depender de la computadora regional, sino de su propio modo de respaldo. El nivel regional sirve para partir el problema de optimización. Ver [Niveles de control](investigacion-scats-y-scoot.md#niveles-de-control). No se pudo confirmar si las computadoras regionales de SCATS están repartidas por la ciudad o juntas en un centro de datos.

### La prioridad de emergencia sin el centro

La duda del 7/12: con A, si se cae el centro entero, ¿la ambulancia pierde la prioridad? Todo este apartado es **inferencia**, salvo donde se indica.

- **No la pierde: pierde la anticipación.** El árbol separa dos mecanismos. En PER-1 el vehículo le pide paso a la esquina y la esquina resuelve sola. En PER-2 el centro programa la onda verde a partir del recorrido que informa el despacho. Sin el centro solo se pierde PER-2: las esquinas se enteran recién cuando el vehículo entra en su rango de detección.
- **B no lo resuelve.** El recorrido llega del despacho al centro. Para que B sirva en este caso, cada nodo regional necesitaría su propio enlace con el SAME y con Bomberos, unas 15 integraciones en lugar de una, y coordinarse con sus vecinos sin el centro, porque los recorridos cruzan zonas.
- **Cómo lo cubre A:**
  1. Que la caída total del centro sea rara: el centro está en dos sitios, y el servicio de prioridad corre separado del optimizador, con su propia redundancia. Es la táctica de aislamiento de TOL-5. DIS-3 ya le pide 99,95 % a la recepción de recorridos.
  2. Que la detección local alcance para despejar la cola sin ayuda. Con supuestos del grupo (60 km/h, unos 5 s para cerrar la fase en curso y unos 15 s para vaciar la cola), la esquina tiene que detectar al vehículo a unos 330 m, tres o cuatro cuadras en CABA. En cuadras cortas ese rango cubre varias esquinas a la vez, así que la onda verde local sale sola.
  3. Opcional: que la esquina que detecta al vehículo reenvíe el pedido, firmado, a las siguientes en su dirección. Solo hace falta si el alcance de la radio no da, y obliga a permitir tráfico entre esquinas en la red de campo.

### Cómo pide paso el vehículo sin el centro

Adelanta la pregunta 8. Postura al 7/12, sin cerrar.

- **Radio directa, sin destinatario.** El vehículo transmite su posición, rumbo, velocidad y el giro que va a hacer. Cada esquina al alcance lo recibe por su propia antena y decide, con la geometría de sus accesos, si el vehículo viene hacia ella. El pedido no pasa por la red de campo ni por el centro, y el vehículo no necesita saber qué semáforo sigue. Esto deja la inteligencia en la esquina, como TOL-1, y simplifica el equipo que instalan el SAME y Bomberos. **Conocimiento general, sin verificar:** existen radios de vehículo a infraestructura (V2X) en 5,9 GHz, con alcance del orden de cientos de metros en ciudad, y los sistemas comerciales de prioridad suelen funcionar así.
- **Firma de clave pública verificada en la esquina.** **Conocimiento general:** es el esquema de seguridad estándar de V2X.
  - Cada vehículo guarda una clave privada en un chip seguro, del que no se puede extraer.
  - Una autoridad certificante de la ciudad, separada del centro de control, firma el certificado de cada vehículo.
  - Cada esquina tiene precargada la clave pública de esa autoridad y valida la firma sin consultar a nadie, así que funciona con el centro caído.
  - El pedido lleva hora y posición. La esquina descarta los que tienen más de un segundo, con la hora GPS de TOL-2, y los que dicen venir de un lugar que no es uno de sus accesos. Un pedido grabado y repetido después no sirve.
  - Los certificados duran un turno o un día: un equipo robado deja de servir solo, aunque el centro no pueda distribuir la revocación.
- **Lo que queda posible:**
  - Robar un equipo en servicio. El certificado corto limita la ventana. Con el centro vivo, también se pueden detectar pedidos que no coinciden con ningún recorrido despachado.
  - Interferir la radio. Eso anula la prioridad, no la concede: la esquina sigue con su operación normal, que es segura.
  - Ningún pedido, ni uno falso aceptado, produce un accidente, porque el monitor de conflictos de SEG-2 es hardware. Lo peor es desordenar el tránsito. Para acotarlo, un mismo vehículo no debería sostener la prioridad en una esquina más de un tiempo máximo.

### Sobre extender el sistema a otra ciudad

**Inferencia:** otra ciudad tiene otro gobierno, otro centro de operaciones y otro despacho de emergencias, así que no sería un nivel subordinado al centro de la primera. Se resolvería con otra instancia del mismo sistema y, si hiciera falta coordinar ciudades vecinas, con una interfaz de centro a centro. Eso es portabilidad y reusabilidad [CL07-P, p. 20], y lo permite A si lo propio de cada ciudad va por configuración: zonas, matrices de conflicto y adaptadores del despacho.

Si el grupo quiere dejarlo escrito, se puede sumar un escenario en mantenibilidad: otra ciudad adopta el sistema desplegando una instancia nueva, y solo cambian configuración y adaptadores.

### Qué queda pendiente

1. **Confirmar que la justificación no usa el supuesto de ciudad chica.** El árbol tiene a CABA como ciudad de referencia, con unos 3.900 cruces semaforizados, y varios escenarios dependen de ella (CON-1, TOL-6, INT-1, MAN-2). Además, la consigna dice «capital metropolitana» y «miles de semáforos interconectados». [FINAL-2026-12-1, p. 3] Los argumentos de este apartado no dependen del tamaño de la ciudad: unos 4.000 cruces no exigen cómputo regional. Así, el árbol mantiene CABA sin cambios. Falta que el grupo lo confirme, porque la postura del 6/12 usaba el supuesto.
2. **Red de campo (pregunta 6).** Es la condición que mantiene válida la decisión: ninguna zona puede depender de una sola salida hacia el centro. Hace falta una red en anillos o con doble salida por zona; una red en estrella con una salida por zona sería un argumento para volver a B.
3. **Vista física.** Dibujarla con dos niveles, con las zonas como particiones lógicas dentro del centro.
4. **Escenario de otra ciudad** en mantenibilidad, si el grupo quiere sumarlo.

### Cambios propuestos al árbol

Surgen de la discusión del 7/12. No están aplicados al [árbol de utilidad](arbol-de-utilidad.md): el grupo tiene que aprobarlos.

| Escenario | Cambio propuesto |
|---|---|
| PER-1 | Sumar la condición de llegada: el vehículo encuentra la cola despejada, o la esquina lo detecta a una distancia mínima |
| TOL nuevo | Se cae el centro entero. Un vehículo de emergencia en servicio obtiene paso en cada esquina de su camino, con la cola despejada al llegar |
| SEG-4 | Sumar la repetición: un pedido válido, grabado y repetido después, también se rechaza |
| SEG-4 o uno nuevo | Un mismo vehículo no sostiene la prioridad en una esquina más de un tiempo máximo |

## Datos sobre el tamaño de la ciudad

| Dato | Valor | Origen | Estado |
|---|---|---|---|
| Cruces semaforizados de CABA | Casi 3.900 en 2026; 3.836 en 2018 | [L] de la [investigación](investigacion-scats-y-scoot.md#datos-de-caba): Alertas Tránsito, 15/1/2026, que cita como fuente al Gobierno de la Ciudad. [K]: Revista Vial, 23/8/2018, que cita a Alan Balfour, gerente operativo de Sistemas Inteligentes de Tránsito de la Ciudad | La cifra de 2026 está verificada contra el texto de la nota, el 7/12. La de 2018 solo contra un resumen, porque no se pudo leer el cuerpo de la nota. Ninguna publicación oficial del Gobierno de la Ciudad da la cifra. Citar la de 2026 |
| Intersecciones totales de CABA | Unas 15.000 | Respuesta de Gemini que trajo Franco | Sin fuente |
| Cruces centralizados de CABA | Cerca del 80 %, en 2018 | [K] de la [investigación](investigacion-scats-y-scoot.md#datos-de-caba) | Sin verificar contra la fuente y posiblemente desactualizado. La nota de 2026 dice que todos los cruces se monitorean en tiempo real, sin dar porcentaje |

**Inferencia:** las cifras de cruces semaforizados y de intersecciones totales son compatibles. La primera cuenta las esquinas con semáforo, que son las que el sistema controla. La segunda cuenta todas las esquinas, y sirve como tamaño del grafo de calles para calcular el recorrido de una ambulancia (PER-2).

## Preguntas que faltan

Orden sugerido. Cada una se discute por separado, con sus opciones y una recomendada.

| # | Tema | Qué hay que decidir | Escenarios que toca |
|---|---|---|---|
| 6 | Red de campo | Topología, medio físico, enlace de respaldo y protocolo entre el centro y la esquina. La decisión 5 exige que ninguna zona dependa de una sola salida hacia el centro | TOL-1, SEG-5 |
| 7 | Cámaras | Si el video se procesa en la esquina o viaja al centro. El árbol ya supone que se procesa en la esquina | PER-3, no riesgo de escalabilidad |
| 8 | Prioridad de emergencias | Cómo pide paso el vehículo. PER-1 y PER-2 suponen un mecanismo híbrido, local y central. Regla de desempate. Hay una postura al 7/12 en la [decisión 5](#cómo-pide-paso-el-vehículo-sin-el-centro) | PER-1, PER-2, SEG-4, SEG-7 |
| 9 | Fuente de hora | Cómo mantiene la hora cada esquina sin el centro y sin energía de red | TOL-2, TOL-6 |
| 10 | Algoritmo adaptativo | Diseño propio o producto existente. SCATS y SCOOT son propietarios | MAN-1, PER-3 |
| 11 | Alojamiento del centro | Centro de datos propio o nube pública solo con IaaS, por la restricción de la consigna [FINAL-2026-12-1, p. 1] | DIS-1, DIS-2 |
| 12 | Tecnologías | Lenguajes, mensajería, bases de datos, despliegue y observabilidad, todo instalado y operado por el equipo | Todos |
| 13 | Puntos críticos | Cuáles se desarrollan en detalle. Los candidatos son los escenarios (A, A) del árbol | SEG-4, SEG-5, TOL-1, PER-2, INT-4 |
| 14 | Documentación | Cómo se combinan las vistas 4+1 con los niveles de C4 [FINAL-2026-12-1, p. 1] | — |

## Pendientes de verificación

- Fuentes públicas para los datos de CABA.
- Las fuentes de la investigación marcadas con «(resumen)».
- Los umbrales numéricos del árbol, que son supuestos del grupo.
- La regla de desempate de SEG-7 y la autonomía de batería de TOL-6.
