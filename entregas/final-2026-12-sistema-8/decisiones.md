# Sistema 8: registro de decisiones

Estado al 6/12/2026. Registra qué cerró el grupo, qué quedó abierto y qué preguntas faltan, para retomar la discusión. Complementa el [árbol de utilidad](arbol-de-utilidad.md) y la [investigación sobre SCATS y SCOOT](investigacion-scats-y-scoot.md).

La defensa sería el 10/12/2026 a las 19 y el informe vence la noche del 9/12; el mes está sin confirmar. [FINAL-2026-12-1, p. 1]

## Decisiones cerradas

| # | Tema | Decisión | Motivo | Dónde quedó |
|---|---|---|---|---|
| 1 | Qué significa «renovar» | Renovación gradual: plataforma central nueva, con controladores viejos y nuevos conviviendo durante la migración | La consigna habla de renovar una infraestructura existente [FINAL-2026-12-1, p. 3]; una capital no se apaga para migrar; no se depende de un único fabricante | INT-4 del árbol |
| 2 | Atributos de calidad y su orden | Seguridad, tolerancia a fallos, performance, disponibilidad, interoperabilidad, confiabilidad y mantenibilidad | Discusión del grupo | Árbol de utilidad |
| 3 | Alcance de «seguridad» | Un solo atributo con dos características: operar sin accidentes y resistir ataques | La definición de clase cubre acciones maliciosas y accidentales [CL07-P, p. 19] | Árbol de utilidad |
| 4 | Atributos descartados | Escalabilidad, testeabilidad, gestionabilidad y auditabilidad no entran al ranking; reaparecen como no riesgo, táctica o decisión de diseño | Discusión del grupo | Árbol de utilidad |

La decisión 1 no se votó de forma explícita: surge del escenario INT-4, que el grupo escribió. Conviene confirmarla.

## Decisión abierta: niveles de control

Es la primera decisión de diseño. Condiciona la vista física y los escenarios de tolerancia a fallos.

| Opción | Qué es | Estado |
|---|---|---|
| A | Dos niveles físicos: centro redundante y esquina inteligente. Las zonas existen como particiones lógicas dentro del centro, con un optimizador aislado por zona | Preferida, sin cerrar |
| B | Tres niveles físicos: centro, un nodo regional por zona y esquina, como la jerarquía de SCATS | En discusión |
| C | Centralizado puro: la esquina solo guarda un plan fijo de respaldo | Descartada: no cumple TOL-1, que pide que la esquina se ajuste sola con sus bucles |

### Postura al cierre del 6/12

Franco propone ir con A y justificarla con un supuesto: la ciudad es chica y, por eso, no necesita el nivel de zona. Antes había propuesto B para poder extender el sistema a otra ciudad, dado que la consigna no especifica una región. La decisión queda abierta para seguir el 7/12.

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

La investigación aporta un dato a favor de A: en SCATS, cuando se corta la conexión, la esquina no pasa a depender de la computadora regional, sino de su propio modo de respaldo. El nivel regional sirve para partir el problema de optimización. Ver [Niveles de control: decisión abierta](investigacion-scats-y-scoot.md#niveles-de-control-decisión-abierta). No se pudo confirmar si las computadoras regionales de SCATS están repartidas por la ciudad o juntas en un centro de datos.

### Sobre extender el sistema a otra ciudad

**Inferencia:** otra ciudad tiene otro gobierno, otro centro de operaciones y otro despacho de emergencias, así que no sería un nivel subordinado al centro de la primera. Se resolvería con otra instancia del mismo sistema y, si hiciera falta coordinar ciudades vecinas, con una interfaz de centro a centro. Eso es portabilidad y reusabilidad [CL07-P, p. 20], y lo permite A si lo propio de cada ciudad va por configuración: zonas, matrices de conflicto y adaptadores del despacho.

Si el grupo quiere dejarlo escrito, se puede sumar un escenario en mantenibilidad: otra ciudad adopta el sistema desplegando una instancia nueva, y solo cambian configuración y adaptadores.

### Qué hay que resolver para cerrarla

1. **El supuesto de ciudad chica choca con lo ya escrito.** El árbol tiene a CABA como ciudad de referencia, con unos 3.900 cruces semaforizados, y varios escenarios dependen de ella (CON-1, TOL-6, INT-1, MAN-2). Además, la consigna dice «capital metropolitana» y «miles de semáforos interconectados». [FINAL-2026-12-1, p. 3] Hay dos caminos:
   - Mantener CABA y justificar A con los argumentos de la tabla. A no necesita el supuesto de ciudad chica: el volumen de unos 4.000 cruces no exige cómputo regional.
   - Cambiar a una ciudad chica y rehacer la sección «Ciudad de referencia» del árbol y los escenarios que dependen de ella.
2. **Topología de la red de campo.** Es lo único que inclinaría la decisión hacia B: una red en estrella, con una sola salida por zona hacia el centro.
3. **Si se suma el escenario de otra ciudad** en mantenibilidad.

## Datos sobre el tamaño de la ciudad

| Dato | Valor | Origen | Estado |
|---|---|---|---|
| Cruces semaforizados de CABA | Entre 3.836 y unos 3.900 | [Investigación](investigacion-scats-y-scoot.md#datos-de-caba), a partir de resúmenes de búsqueda | Sin verificar contra la fuente |
| Intersecciones totales de CABA | Unas 15.000 | Respuesta de Gemini que trajo Franco | Sin fuente |

**Inferencia:** las dos cifras son compatibles. La primera cuenta las esquinas con semáforo, que son las que el sistema controla. La segunda cuenta todas las esquinas, y sirve como tamaño del grafo de calles para calcular el recorrido de una ambulancia (PER-2).

## Preguntas que faltan

Orden sugerido. Cada una se discute por separado, con sus opciones y una recomendada.

| # | Tema | Qué hay que decidir | Escenarios que toca |
|---|---|---|---|
| 5 | Red de campo | Topología, medio físico, enlace de respaldo y protocolo entre el centro y la esquina | TOL-1, SEG-5, y la decisión de niveles |
| 6 | Cámaras | Si el video se procesa en la esquina o viaja al centro. El árbol ya supone que se procesa en la esquina | PER-3, no riesgo de escalabilidad |
| 7 | Prioridad de emergencias | Cómo pide paso el vehículo. PER-1 y PER-2 suponen un mecanismo híbrido, local y central. Regla de desempate | PER-1, PER-2, SEG-4, SEG-7 |
| 8 | Fuente de hora | Cómo mantiene la hora cada esquina sin el centro y sin energía de red | TOL-2, TOL-6 |
| 9 | Algoritmo adaptativo | Diseño propio o producto existente. SCATS y SCOOT son propietarios | MAN-1, PER-3 |
| 10 | Alojamiento del centro | Centro de datos propio o nube pública solo con IaaS, por la restricción de la consigna [FINAL-2026-12-1, p. 1] | DIS-1, DIS-2 |
| 11 | Tecnologías | Lenguajes, mensajería, bases de datos, despliegue y observabilidad, todo instalado y operado por el equipo | Todos |
| 12 | Puntos críticos | Cuáles se desarrollan en detalle. Los candidatos son los escenarios (A, A) del árbol | SEG-4, SEG-5, TOL-1, PER-2, INT-4 |
| 13 | Documentación | Cómo se combinan las vistas 4+1 con los niveles de C4 [FINAL-2026-12-1, p. 1] | — |

## Pendientes de verificación

- Fuentes públicas para los datos de CABA.
- Las fuentes de la investigación marcadas con «(resumen)».
- Los umbrales numéricos del árbol, que son supuestos del grupo.
- La regla de desempate de SEG-7 y la autonomía de batería de TOL-6.
