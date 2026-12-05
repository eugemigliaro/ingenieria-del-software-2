# Final: informe de arquitectura

El final de la materia es un informe escrito y grupal que define la arquitectura de un sistema elegido de una lista, seguido de una defensa oral. [FINAL-2026-12-1, p. 1] Es una instancia evaluada: el trabajo del grupo va en `entregas/`, no en `practica/`. No tiene relación con el [trabajo práctico integrador final](tp-integrador-final.md), que es una PoC sobre el producto de cada grupo.

## Primer llamado de diciembre de 2026

| Qué | Detalle |
|---|---|
| Defensa | Oral y virtual, «el 10» a partir de las 19 |
| Entrega del informe | Por e-mail, a más tardar a la medianoche del día anterior a la defensa, para su revisión |
| Asignación del sistema | Cada grupo elige uno y no puede haber repetidos; se asigna por orden de llegada de los mails al grupo de la materia, con los integrantes y el sistema elegido |

[FINAL-2026-12-1, p. 1]

**Inferencia:** la consigna no dice el mes. El título del documento, «Ingesoft - 2026 - 12 - 1er llamado», indica diciembre de 2026. [FINAL-2026-12-1] Si es así, la defensa es el jueves 10/12/2026 a las 19 y el informe vence la noche del miércoles 9/12. Está registrado en [Dudas y conflictos](dudas-y-conflictos.md).

Al grupo le tocó el **sistema 8**, según informó el usuario el 5/12/2026.

## Qué debe contener el informe

Como mínimo: [FINAL-2026-12-1, p. 1]

1. Carátula.
2. Índice.
3. Breve listado de la funcionalidad requerida, en orden de importancia.
4. Atributos de calidad que el sistema debe garantizar, en orden de importancia y justificando cada uno.
5. Definición de alto nivel de la arquitectura candidata, explicando cómo resuelve cada atributo. Para cada capa o componente: implementación elegida, razones, debilidades. Cuando corresponda, las opciones analizadas para cubrir un requerimiento y por qué se eligió una. Justificar con referencias donde sea apropiado.
6. Cómo se resuelven los puntos críticos del sistema, con su justificación; de ser necesario, bajar a UML de la implementación.
7. Vista física: diagramas con servidores, protocolos, plataforma.
8. Supuestos, riesgos, no riesgos y trade-offs, basados en justificaciones de negocio analizadas.

**Nivel de detalle.** Se espera bastante más detalle que en el parcial, sobre todo en los puntos críticos y la vista física: lenguaje, frameworks, librerías, metodologías y procesos. Toda decisión debe estar justificada. Hay que tener en cuenta lo visto en clase sobre cómo documentar arquitecturas con 4+1 y C4. [FINAL-2026-12-1, p. 1] Para comparar con el formato del parcial, ver [Formato de ejercicio esperable](parcial-2-alcance.md#formato-de-ejercicio-esperable).

**Restricción de infraestructura.** Si la solución tiene componentes en la nube de un proveedor público, solo puede usar servicios de infraestructura (IaaS), para evitar el *vendor lock-in*. Una solución que use servicios gestionados por el proveedor, o peor aún servicios privativos, se reprueba automáticamente. [FINAL-2026-12-1, p. 1]

**Inferencia:** quedan afuera, por ejemplo, las bases, colas, balanceadores u orquestadores gestionados. Cada pieza debe ser software que el grupo instala y opera sobre máquinas propias o virtuales. Conviene declarar en el informe, para cada componente, que es *self-hosted* y por qué.

## Sistema 8: control centralizado de semáforos y tráfico urbano

Se busca renovar la infraestructura de control vehicular de una capital metropolitana. El sistema recopila datos en tiempo real de cámaras de tránsito, bucles magnéticos en el asfalto y reportes de navegación, para sincronizar miles de semáforos interconectados. El objetivo es modificar dinámicamente la duración de los ciclos verdes para descongestionar las avenidas principales y ceder paso prioritario a ambulancias y bomberos. El sistema debe operar con aislamiento de fallas: si se pierde la conexión con el centro, las esquinas deben seguir funcionando de forma autónoma y segura. [FINAL-2026-12-1, p. 3]

### Lectura de la consigna

**Inferencia:** cada frase de la consigna apunta a uno o más atributos y estilos de la materia. La tabla sirve como punto de partida para ordenar los atributos y elegir los puntos críticos; no es una resolución.

| Frase de la consigna | Qué sugiere | Dónde está en la materia |
|---|---|---|
| Datos en tiempo real de cámaras, bucles magnéticos y reportes de navegación | Ingesta de fuentes heterogéneas, de distintos fabricantes y formatos: interoperabilidad y procesamiento de flujos | [Interoperabilidad](temas/arquitectura-y-atributos-de-calidad.md#atributos-de-calidad); *event stream processing* en [sistemas basados en eventos](temas/estilos-arquitectonicos.md#sistemas-basados-en-eventos) [CL08-P, p. 54] |
| Sincronizar miles de semáforos interconectados | Muchos dispositivos de campo que reciben planes y reportan estado: escalabilidad y distribución | [Publish–subscribe](temas/estilos-arquitectonicos.md#sistemas-distribuidos); la clase nombra MQTT como protocolo pub/sub muy usado en IoT [CL08-P, p. 41] |
| Modificar dinámicamente los ciclos verdes para descongestionar | Un algoritmo central que optimiza a partir de datos agregados; detectar una congestión exige correlacionar varias fuentes | *Complex event processing* [CL08-P, p. 54]; modificabilidad del algoritmo en [atributos de calidad](temas/arquitectura-y-atributos-de-calidad.md#atributos-de-calidad) |
| Ceder paso prioritario a ambulancias y bomberos | Reacción inmediata a un evento puntual: performance con latencia acotada; además, que nadie pueda falsificar un pedido de prioridad | *Single* u *online event processing* [CL08-P, p. 54]; seguridad |
| Ante la pérdida de conexión central, las esquinas siguen operando de forma autónoma | Control local en cada esquina con un modo degradado, independiente del centro | Tolerancia a fallos: seguir respondiendo ante fallas de componentes, aunque sea de forma degradada [CL07-P, p. 18] |
| … y segura | Nunca dar verde a flujos que se cruzan, aun sin el centro | Ver la advertencia siguiente |

**Advertencia sobre «segura».** En la consigna, «segura» parece referirse a no provocar accidentes (en inglés, *safety*), no a impedir accesos indebidos (*security*). La clase no tiene un atributo propio para *safety*: su definición de seguridad incluye prevenir acciones maliciosas o *accidentales* fuera del uso previsto, y la confiabilidad trata de permanecer operativo en el tiempo. [CL07-P, p. 19] **Recomendación (inferencia):** nombrarlo explícitamente en el listado de atributos, explicar a cuál de la clase se asimila y tratar la seguridad informática por separado.

**Analogía con la práctica.** El [ejercicio de 2013](consignas-de-practica.md#ejercicio-de-parcial-rotulado-2013-control-de-una-fábrica) también es un sistema de control con sensores, alertas y dispositivos que se reemplazan por otras marcas durante años. [EJ-2013, p. 1] Sirve para practicar la misma lectura a menor escala.

## Qué muestra la resolución de otro grupo

El usuario compartió la resolución de otro grupo del segundo llamado especial de julio de 2026, que resolvió el sistema de liquidación de haberes y RRHH. [RES-FINAL-2026-07-2E]; [FINAL-2026-07-2E, p. 2] No es material de la cátedra y no se conoce su nota ni la devolución recibida, así que sirve como referencia de estructura y nivel de detalle, no como modelo aprobado. Ver [Dudas y conflictos](dudas-y-conflictos.md).

La consigna de julio es idéntica a la de diciembre salvo la defensa, que fue presencial, el 21 a partir de las 17:30. [FINAL-2026-07-2E, p. 1] La copia recibida trae solo el sistema 1. [FINAL-2026-07-2E, p. 2]

### Cómo cubrió cada ítem de la consigna

El informe tiene unas 59 páginas según su índice. [RES-FINAL-2026-07-2E]

| Ítem de la consigna | Cómo lo resolvió el ejemplo |
|---|---|
| Carátula e índice | Carátula con institución, sistema, integrantes y fecha de entrega; tabla de contenidos numerada |
| Funcionalidad en orden de importancia | Siete requisitos funcionales con una oración de detalle cada uno; una sección posterior indica qué contenedor cumple cada uno |
| Atributos ordenados y justificados | Ocho atributos, cada uno con un párrafo anclado en el caso: seguridad, interoperabilidad, auditabilidad, disponibilidad, precisión, escalabilidad, mantenibilidad y usabilidad |
| Arquitectura candidata, componente por componente | Modelo C4 en sus cuatro niveles: contexto, contenedores, componentes de los dos contenedores críticos y código, con diagramas UML de clases de los adapters; una subsección por cada uno de los 17 contenedores o mecanismos |
| Cómo resuelve cada atributo | 33 escenarios agrupados por atributo; cada uno describe la situación y remite a la sección que la resuelve |
| Puntos críticos | Dos, el motor de liquidación y la firma masiva de recibos; cada uno con decisión tecnológica, alternativas descartadas, cómo cubre los atributos y un dimensionamiento por orden de magnitud |
| Vista física | Un diagrama por zonas, con perímetro de entrada y salida, clúster Kubernetes, zona de datos y zona aislada, más los protocolos entre zonas |
| Supuestos, riesgos, no riesgos y trade-offs | Cuatro supuestos, cuatro riesgos, tres no riesgos y nueve trade-offs, cada uno con su justificación |

Además agrega introducción, conclusiones y bibliografía con la documentación oficial de cada tecnología usada. [RES-FINAL-2026-07-2E]

### Patrones que vale la pena imitar

**Inferencia a partir del ejemplo:**

- **Ficha por componente.** Cada contenedor declara su responsabilidad, la tecnología elegida, por qué, qué *no* hace y su debilidad. Las alternativas descartadas aparecen con su motivo: por ejemplo, un motor de reglas con inferencia, hardcodear las reglas, o un HSM gestionado del proveedor de nube descartado por la restricción IaaS. [RES-FINAL-2026-07-2E]
- **Cumplimiento visible de la restricción IaaS.** Todo es *open source* y *self-hosted*: Kubernetes administrado por el propio equipo, HAProxy, PostgreSQL con Patroni, Kafka, MinIO, Vault, Keycloak. El grupo eligió un datacenter alquilado (*colocation*) en lugar de una nube pública. [RES-FINAL-2026-07-2E]
- **Estilos de la materia con nombre propio.** Usa batch secuencial para el cálculo masivo, comparado contra pipes & filters y cómputo distribuido; publish–subscribe con Kafka; adapters por banco y por organismo; y discute monolito modular frente a microservicios como trade-off. [RES-FINAL-2026-07-2E] Ver [Estilos arquitectónicos](temas/estilos-arquitectonicos.md) y [Arquitecturas de integración](temas/arquitecturas-de-integracion.md).
- **Comportamiento ante fallas, componente por componente.** Reintentos, idempotencia, colas de mensajes fallidos y reconciliación aparecen junto a cada componente, no solo en una sección general. [RES-FINAL-2026-07-2E]
- **Dimensionamiento por orden de magnitud.** Estima el volumen del pico para justificar que no hace falta cómputo distribuido, lo que evita la sobreingeniería. [RES-FINAL-2026-07-2E]

### Debilidades que conviene evitar

**Inferencia a partir de la lectura:**

- **No rotula las vistas 4+1.** La consigna pide tener en cuenta 4+1 y C4. [FINAL-2026-12-1, p. 1] El ejemplo documenta C4, la vista física y escenarios, pero no presenta las vistas lógica, de procesos ni de desarrollo como tales. [RES-FINAL-2026-07-2E] Ver [Modelo 4+1](temas/documentacion-de-arquitectura-y-modelo-4-mas-1.md).
- **Inconsistencias internas.** Ubica la proyección de auditoría en immudb en una sección y en PostgreSQL en otra; dice operar en Argentina, pero incluye adapters para organismos de otros países; repite el número de una figura y el índice omite un trade-off que el texto sí desarrolla. [RES-FINAL-2026-07-2E]
- **Un punto único de falla aceptado como riesgo.** El balanceador de entrada no tiene redundancia. [RES-FINAL-2026-07-2E] En el sistema 8, una decisión así chocaría con el requisito de aislamiento de fallas.
- **Prioridad sin árbol de utilidad.** Ordena los atributos con un párrafo de justificación, sin el par [importancia, dificultad] de la clase. [RES-FINAL-2026-07-2E]; [CL09-P, p. 26] La consigna no lo exige, pero ayudaría a justificar el orden.

## Temas de la materia que integra

- [Arquitectura y atributos de calidad](temas/arquitectura-y-atributos-de-calidad.md): listado y orden de atributos, drivers y trade-offs.
- [Documentación y modelo 4+1](temas/documentacion-de-arquitectura-y-modelo-4-mas-1.md): vistas, escenarios y vista física.
- [Estilos arquitectónicos](temas/estilos-arquitectonicos.md): eventos, publish–subscribe, batch y pipes & filters.
- [Evaluación de arquitecturas](temas/evaluacion-de-arquitecturas.md): árbol de utilidad, escenarios, riesgos, no riesgos y trade-offs de ATAM.
- [Persistencia](temas/persistencia.md): la clase propone bases por columnas para telemetría y analítica en tiempo real. [CL11-P, p. 24]
- [Arquitecturas de integración](temas/arquitecturas-de-integracion.md): adapters e integración con sistemas externos.

El modelo C4 no tiene material de clase en el repositorio. Ver [Dudas y conflictos](dudas-y-conflictos.md).

## Cuestiones abiertas

- Si la defensa es el 10/12/2026, como sugiere el título del documento. [FINAL-2026-12-1, p. 1]
- Qué se vio en clase sobre C4. [FINAL-2026-12-1, p. 1]
- Qué nota y qué devolución recibió la resolución de ejemplo. [RES-FINAL-2026-07-2E]

Las tres están registradas en [Dudas y conflictos](dudas-y-conflictos.md).
