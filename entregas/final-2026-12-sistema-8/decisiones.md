# Sistema 8: registro de decisiones

Estado al 9/12/2026. Registra qué cerró el grupo, qué quedó abierto y qué preguntas faltan, para retomar la discusión. Complementa el [árbol de utilidad](arbol-de-utilidad.md) y la [investigación sobre SCATS y SCOOT](investigacion-scats-y-scoot.md).

La defensa sería el 10/12/2026 a las 19 y el informe vence la noche del 9/12; el mes está sin confirmar. [FINAL-2026-12-1, p. 1]

## Decisiones cerradas

| # | Tema | Decisión | Motivo | Dónde quedó |
|---|---|---|---|---|
| 1 | Qué significa «renovar» | Renovación gradual: plataforma central nueva, con controladores viejos y nuevos conviviendo durante la migración | La consigna habla de renovar una infraestructura existente [FINAL-2026-12-1, p. 3]; una capital no se apaga para migrar; no se depende de un único fabricante | INT-4 del árbol |
| 2 | Atributos de calidad y su orden | Seguridad, tolerancia a fallos, performance, disponibilidad, interoperabilidad, confiabilidad y mantenibilidad | Discusión del grupo | Árbol de utilidad |
| 3 | Alcance de «seguridad» | Un solo atributo con dos características: operar sin accidentes y resistir ataques | La definición de clase cubre acciones maliciosas y accidentales [CL07-P, p. 19] | Árbol de utilidad |
| 4 | Atributos descartados | Escalabilidad, testeabilidad, gestionabilidad y auditabilidad no entran al ranking; reaparecen como no riesgo, táctica o decisión de diseño | Discusión del grupo | Árbol de utilidad |
| 5 | Niveles de control | Opción A: dos niveles físicos, centro redundante y esquina inteligente; las zonas son particiones lógicas dentro del centro | El nodo regional no cubre la falla más frecuente ni resuelve la prioridad de emergencia sin el centro, y agrega fronteras, *split brain* y sitios expuestos | [Decisión 5](#decisión-5-niveles-de-control); falta la vista física |
| 6 | Red de campo | Se usa la red de tránsito que ya tiene la Ciudad, con doble salida por zona donde hay fibra y un módem celular en cada gabinete. Las esquinas solo hablan con el centro. El protocolo es MQTT 5 sobre TLS, con un certificado por equipo, y hay adaptadores en el centro para los controladores viejos. Los tópicos forman un árbol por esquina, `v1/esquina/{id}/{tipo}`, con siete tipos de mensaje en Protocol Buffers | La red ya existe y se renueva con su propio contrato; el celular evita que un corte de fibra deje al centro a ciegas; la segmentación acota SEG-5; ningún estándar del sector es abierto y usado en la región; con el ID en el tópico, el broker impide que una esquina publique como otra | [Decisión 6](#decisión-6-red-de-campo); falta la vista física; los tópicos, que el grupo los confirme |
| 7 | Cámaras | Los bucles siguen siendo la detección principal y las cámaras los complementan. El video se analiza en una computadora del gabinete y solo salen conteos y eventos. La esquina guarda los últimos minutos y sube un clip ante un incidente o cuando un operador lo pide; no hay video en vivo en el centro | Las cámaras rinden peor que los bucles para el control adaptativo y cuestan más; analizar en la esquina funciona por celular y sin el centro; la Ley 2602 de la Ciudad exige intervención mínima | [Decisión 7](#decisión-7-cámaras) |
| 8 | Prioridad de emergencias | El vehículo pide paso por V2X, con radio directa en 5,9 GHz y mensajes estándar firmados con un certificado corto, según el perfil estadounidense (SAE J2735 y J2945/B, e IEEE 1609.2). La radio de banda libre queda como plan alternativo. Ambulancias y bomberos tienen el mismo nivel y gana el primero que pide. La transición corta el «camine», pero nunca el despeje peatonal, el amarillo ni el todo rojo | Seguir un estándar favorece la interoperabilidad y evita el *vendor lock-in*: da varios proveedores, seguridad ya especificada y equipos certificables. Además, la Ciudad ya lo prueba en la calle; un código fijo se puede repetir; la seguridad está primera en el orden de atributos | [Decisión 8](#decisión-8-prioridad-de-emergencias); revisada el 8/12 y confirmada por el grupo el 9/12 |
| 9 | Hora y energía | Cada esquina toma la hora de un receptor satelital, la sostiene con un reloj local si falta la señal y la contrasta con la del centro mientras hay conexión. Todas las esquinas llevan batería: las críticas, de 4 a 6 h, y el resto, 2 h | El GPS da la hora sin el centro y sin luz; la frecuencia de la red desaparece en los cortes; en CABA los cortes son frecuentes y masivos | [Decisión 9](#decisión-9-hora-y-energía) |
| 10 | Algoritmo adaptativo | Algoritmo estratégico propio, con métodos publicados, detrás de una interfaz que publica parámetros por zona. Cambia los tiempos con ajustes chicos y frecuentes. Un algoritmo nuevo se prueba en un simulador, después en modo sombra y después se activa por zonas | SCATS y SCOOT son propietarios y traen sus propios protocolos y controladores; los algoritmos descentralizados necesitan datos de las vecinas; los ajustes chicos respetan TOL-3 | [Decisión 10](#decisión-10-algoritmo-adaptativo) |
| 11 | Alojamiento del centro | Los servidores del centro corren replicados en dos centros de datos comerciales de Buenos Aires (*colocation*), uno en zona Edenor y otro en zona Edesur, con un testigo en un tercer lugar que solo vota. La autoridad certificante de los vehículos la opera la ASI, con la clave raíz fuera de línea | Un sitio puede caer entero por causas que su grupo electrógeno no cubre, como un incendio o un generador que no arranca, y el otro toma el control en minutos; la distribuidora distinta es un criterio secundario. Sin nube, la restricción IaaS se cumple sin discusión; el testigo evita el *split brain*; otro organismo emite los certificados | [Decisión 11](#decisión-11-alojamiento-del-centro); justificación revisada el 9/12 |
| 12.1 | Broker MQTT | RabbitMQ, con su plugin MQTT, en un cluster de tres nodos: uno por sitio y un tercero en el lugar del testigo. Lo que publican las esquinas va a *streams* replicados por consenso, que son también el bus interno (12.2); las sesiones de las esquinas no se replican | Es el único candidato *open source* con el clustering incluido: EMQX pasó a una licencia que cobra el cluster, y Mosquitto es de un solo nodo. Su consenso coincide con los dos sitios más un tercer voto de la decisión 11 | [12.1](#121-broker-mqtt); confirmada por el grupo el 9/12 |
| 12.2 | Bus interno del centro | *Streams* de RabbitMQ, en el mismo cluster de la 12.1, sin Kafka. Los conteos validados van en un *super stream* con una partición por zona. La prioridad de emergencia no depende del bus | Da relectura, varios lectores y un optimizador por zona con relevo automático (decisión 5, DIS-2) sin sumar otro sistema ni un puente. El cruce de fuentes de SEG-8 y el último valor por esquina son código propio. Se acepta que el cluster de las esquinas atienda también a los lectores internos | [12.2](#122-bus-interno-del-centro); revisada el 9/12 y confirmada por el grupo el 9/12 |
| 12.3a | Base de datos transaccional | PostgreSQL, con un primario en un sitio y una réplica sincrónica en el otro. Patroni cambia de primario solo, y etcd desempata con un miembro por sitio y un tercero en el lugar del testigo | No hace falta escalar escrituras, y primario–secundario es el modelo más soportado [JC05, p. 16]. El tercer voto no guarda datos del sistema, como pide la decisión 11. La réplica sincrónica cumple el «sin perder los planes vigentes» de DIS-2 | [12.3a](#123a-base-de-datos-transaccional); confirmada por el grupo el 9/12 |
| 12.3b | Base de telemetría | ClickHouse, con una réplica en cada sitio y replicación asincrónica, alimentado desde los *streams* de RabbitMQ por un cargador propio. Guarda el dato crudo, tal como lo publicó la esquina; no guarda agregados precalculados | Es una base columnar, la categoría que la clase da para consultas sobre pocas columnas [JC05, p. 32]. El crudo permite recalibrar, comparar el modo sombra y volver a simular; un agregado pierde información que no se recupera. No está en el camino crítico, porque los *streams* conservan días de mensajes | [12.3b](#123b-base-de-telemetría); confirmada por el grupo el 9/12 |
| 12.3c | Almacenamiento de clips | Ceph, con su puerta de objetos compatible con S3, en modo extendido: datos en los dos sitios y un monitor de desempate en el lugar del testigo. Los clips vencen solos a los 60 días, y los vinculados a una investigación quedan bloqueados. Guarda también las copias de respaldo | Su esquema de dos sitios más un desempate sin datos es el de la decisión 11. El vencimiento y el bloqueo de objetos cumplen la Ley 2602 sin código propio. MinIO, la elección habitual, quedó sin mantenimiento | [12.3c](#123c-almacenamiento-de-clips); confirmada por el grupo el 9/12 |
| 12.4 | Plataforma de despliegue del centro | Los servicios propios corren en contenedores sobre Kubernetes (RKE2), con un cluster independiente en cada sitio, desplegados por GitOps con Argo CD, primero en un sitio y después en el otro. Los sistemas con estado van fuera de Kubernetes, en servidores dedicados instalados con Ansible. Los servicios encuentran al primario de PostgreSQL con la lista de nodos del cliente, y hay dos nodos de PostgreSQL por sitio | Un error de plataforma no alcanza a los dos sitios, como en el argumento de la decisión 5. El relevo entre sitios ya lo dan el consumidor activo único de RabbitMQ y Patroni, y el testigo sigue sin guardar estado de Kubernetes. RKE2 parte endurecido contra el estándar CIS. Se acepta operar dos modelos y dos clusters | [12.4](#124-plataforma-de-despliegue-del-centro) |
| 12.5 | Software y hardware de la esquina | Controlador con hardware según la norma ATC 5201, comprado por licitación, que corre una aplicación de control de la Ciudad, escrita en Rust sobre la interfaz ATC 5401. El monitor de conflictos sigue siendo hardware certificado. En el gabinete, un Mosquitto local une el control, el video y la unidad de vía, y un agente de enlace guarda los datos en SQLite hasta que el centro los confirma. La computadora de video es una PC industrial con modelos en ONNX Runtime u OpenVINO. Las actualizaciones van firmadas, por tandas y con vuelta atrás | Un solo software en todas las esquinas, sin importar el fabricante, así que MAN-3 depende de la Ciudad, como el algoritmo propio de la decisión 10. La seguridad la garantiza el monitor de conflictos, no el software propio. El grupo puede diseñar TOL-1 en detalle | [12.5](#125-software-y-hardware-de-la-esquina) |
| 12.6 | Lenguajes y frameworks del centro | Java 25 con Spring Boot 4 en todos los servicios del centro, sobre Eclipse Temurin, con el soporte de *streams* de Spring AMQP para leer y escribir el bus. Los mensajes van en Protocol Buffers: los `.proto` son el formato publicado por la Ciudad y generan el código de Java y de Rust. La consola es una aplicación React en TypeScript, con MapLibre GL JS sobre teselas de OpenStreetMap propias. Python solo para la simulación y el análisis | El relevo por zona de los *streams* está documentado para Java y Spring, así que un solo lenguaje en el *backend* ayuda a la mantenibilidad. Lo que se comparte con la esquina es el formato, no el lenguaje. Temurin y MapLibre evitan licencias que ya cambiaron | [12.6](#126-lenguajes-y-frameworks-del-centro) |
| 12.7 | Clip a pedido | Sin video en vivo. El operador pide los últimos 2 min de una cámara; la esquina los sube a Ceph por el camino de los clips de la 12.3c, a un *bucket* que vence a 1 día, y la consola los reproduce. El servicio de clips verifica el rol y registra el acceso | Conserva la confirmación visual que usan hoy los operadores sin sumar componentes. El video en vivo (MediaMTX, SRT y WebRTC) se descartó: no está en ningún camino crítico, y su caso principal, la pérdida de comunicación, es justo cuando el video no llega | [12.7](#127-clip-a-pedido) |
| 12.8 | Observabilidad, identidad y secretos | OpenBao guarda los secretos y tiene una autoridad intermedia que emite los certificados de las esquinas y de los servicios, bajo una raíz X.509 propia, fuera de línea en el HSM de la ASI. Cada esquina genera su clave en un chip TPM y se enrola con un token de un solo uso. Los servicios usan TLS mutuo con cert-manager. Los operadores entran por Keycloak con segundo factor. Cada sitio tiene OpenTelemetry, Prometheus, Alertmanager, Loki, Tempo y Grafana, y vigila al otro | Ningún componente del centro puede emitir identidades por su cuenta. Una clave que no sale del chip no se puede clonar (SEG-5). Vault dejó de ser *open source* en 2023. La observabilidad no cae junto con lo que observa | [12.8](#128-observabilidad-identidad-y-secretos) |
| 12.9 | Variante de radio V2X | Unidades de vía y flota del SAME y de Bomberos solo en C-V2X (LTE-V2X). El pliego no exige una radio ITS-G5 | Hay más fabricantes de unidades C-V2X que de unidades duales con ITS-G5, que hoy solo lista Kapsch. Con el perfil estadounidense, una radio ITS-G5 no entiende a ningún vehículo. C-V2X es la dirección de Estados Unidos y de Brasil. Cambiar de variante cambia el equipo de radio, no el software | [12.9](#129-variante-de-radio-v2x); revisada el 9/12 y confirmada por el grupo el 9/12 |
| 12.10 | Metodologías y procesos | Metodología híbrida: plan predictivo para licitaciones, obras y migración por zonas; Scrum para el software; Kanban para la operación. Un pipeline para el centro, con pruebas de integración reales, control de compatibilidad del formato, firma y despliegue de a un sitio, y otro para la esquina, con banco de pruebas, simulación, firma y tandas. El código va en un monorepo, en un servidor Git *open source* autoalojado, con dos aprobaciones obligatorias en todo cambio y un dueño de carpeta en la esquina y en el formato. El informe nombra las herramientas de cada etapa, salvo el servidor Git y Kyverno, que queda como mejora | Cada tipo de trabajo usa el método que le corresponde, según los criterios de la clase. Los procesos críticos van codificados en un pipeline, como pide la clase del jefe de cátedra | [12.10](#1210-metodologías-y-procesos) |
| 13 | Puntos críticos | Seis, por componente: la esquina autónoma (TOL-1), la prioridad de emergencia (PER-2), la identidad de los equipos de campo (SEG-5), la validación cruzada de las fuentes (SEG-8), la convivencia con los controladores viejos (INT-4) y el centro en dos sitios. Cada uno sigue la misma plantilla: escenarios, decisión, diseño con UML, modos de falla, verificación y riesgos | Cubre los cinco escenarios (A, A) [CL09-P, p. 26] sin repetir componentes. El centro en dos sitios no es (A, A), pero es la parte de mayor riesgo técnico | [Decisión 13](#decisión-13-puntos-críticos) |
| 14 | Documentación | Enfoque híbrido de la clase: C4 de contexto, contenedores y componentes para la estructura; UML de secuencia y de estados para los procesos, y UML de despliegue para la vista física; escenarios del árbol. Una tabla al principio de la arquitectura dice a qué vista 4+1 corresponde cada diagrama | Es la propuesta de la clase [JC03, p. 19], con los diagramas que listan las dos series para cada vista [CL08-P, p. 14]; [CL08-P, p. 15]; [JC03, p. 9]. La tabla muestra las vistas 4+1, que el final de ejemplo no rotula | [Decisión 14](#decisión-14-documentación) |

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
  2. Que la detección local alcance para despejar la cola sin ayuda. Con supuestos del grupo (60 km/h, unos 5 s para cerrar la fase en curso y unos 15 s para vaciar la cola), la esquina tiene que detectar al vehículo a unos 330 m, tres o cuatro cuadras en CABA. En cuadras cortas ese rango cubre varias esquinas a la vez, así que la onda verde local sale sola. **Corregido por la [decisión 8](#decisión-8-prioridad-de-emergencias):** como no se acorta el despeje peatonal, en una avenida ancha la distancia sube a unos 580 m.
  3. Opcional: que la esquina que detecta al vehículo reenvíe el pedido, firmado, a las siguientes en su dirección. Solo hace falta si el alcance de la radio no da. **Descartado por la red de campo:** la [decisión 6](#decisión-6-red-de-campo) no permite tráfico entre esquinas. Si hiciera falta, el reenvío iría por radio.

### Cómo pide paso el vehículo sin el centro

Adelanta la pregunta 8. Postura al 7/12, que la [decisión 8](#decisión-8-prioridad-de-emergencias) confirmó. Ese día la radio pasó a una banda libre; la revisión del 8/12 volvió a V2X en 5,9 GHz, con pedidos dirigidos a cada esquina.

- **Radio directa, sin destinatario.** El vehículo transmite su posición, rumbo, velocidad y el giro que va a hacer. Cada esquina al alcance lo recibe por su propia antena y decide, con la geometría de sus accesos, si el vehículo viene hacia ella. El pedido no pasa por la red de campo ni por el centro, y el vehículo no necesita saber qué semáforo sigue. Esto deja la inteligencia en la esquina, como TOL-1, y simplifica el equipo que instalan el SAME y Bomberos. **Conocimiento general, sin verificar:** existen radios de vehículo a infraestructura (V2X) en 5,9 GHz, con alcance del orden de cientos de metros en ciudad. La verificación del 7/12 no encontró que esa banda esté atribuida a transporte inteligente en Argentina. La revisión del 8/12 la adoptó igual, con ese riesgo declarado, y cambió un punto: con V2X el pedido nombra la esquina, que de todos modos verifica la posición. Ver la [decisión 8](#decisión-8-prioridad-de-emergencias).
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

1. ~~**Confirmar que la justificación no usa el supuesto de ciudad chica.**~~ El árbol tiene a CABA como ciudad de referencia, con unos 3.900 cruces semaforizados, y varios escenarios dependen de ella (CON-1, TOL-6, INT-1, MAN-2). Además, la consigna dice «capital metropolitana» y «miles de semáforos interconectados». [FINAL-2026-12-1, p. 3] Los argumentos de este apartado no dependen del tamaño de la ciudad: unos 4.000 cruces no exigen cómputo regional. Así, el árbol mantiene CABA sin cambios. La postura del 6/12 usaba el supuesto; el grupo confirmó la nueva el 9/12.
2. ~~**Red de campo (pregunta 6).**~~ Resuelta en la [decisión 6](#decisión-6-red-de-campo): doble salida por zona y un módem celular en cada gabinete, así que ninguna zona depende de una sola salida hacia el centro.
3. **Vista física.** Dibujarla con dos niveles, con las zonas como particiones lógicas dentro del centro.
4. **Escenario de otra ciudad** en mantenibilidad, si el grupo quiere sumarlo.

### Cambios propuestos al árbol

Surgen de la discusión del 7/12 y de las decisiones 6 a 11. Andrés los aplicó al [árbol de utilidad](arbol-de-utilidad.md) el 9/12. Los escenarios nuevos son TOL-7 (se cae el centro entero), TOL-8 (corte de fibra), SEG-9 (tiempo máximo de prioridad), SEG-10 (falsificación de la señal satelital), INT-5 (otra jurisdicción) y DIS-4 (autoridad certificante). Sus pares (I, D) son una propuesta y hay que validarlos con el resto del árbol.

| Escenario | Cambio propuesto |
|---|---|
| PER-1 | Sumar la condición de llegada: el vehículo encuentra la cola despejada, o la esquina lo detecta a una distancia mínima |
| TOL nuevo | Se cae el centro entero. Un vehículo de emergencia en servicio obtiene paso en cada esquina de su camino, con la cola despejada al llegar |
| SEG-4 | Sumar la repetición: un pedido válido, grabado y repetido después, también se rechaza |
| SEG-4 o uno nuevo | Un mismo vehículo no sostiene la prioridad en una esquina más de un tiempo máximo |
| TOL nuevo | Surge de la decisión 6. Se corta la fibra de un tramo. Sus esquinas pasan al enlace celular y el centro no deja de ver su estado por más de 1 min |
| TOL-4 | Surge de la decisión 7. Si falla un bucle o una cámara, el acceso sigue con la otra fuente; el plan horario fijo queda para cuando no queda ninguna. La falla se detecta, además, porque las dos fuentes dejan de coincidir |
| SEG-5 | Surge de la decisión 7. Quien compromete un gabinete obtiene, a lo sumo, los minutos de video del búfer |
| SEG-6 | Surge de la decisión 7. Un usuario sin permiso intenta ver un clip preservado o abrir una cámara. Se le niega y queda registrado; todo acceso permitido también queda registrado |
| SEG-3 | Surge de la decisión 8. Reemplazar «respeta el verde mínimo peatonal» por: la transición puede cortar el «camine», pero nunca el despeje peatonal, el amarillo ni el todo rojo |
| SEG-7 | Surge de la decisión 8. Fijar la regla: ambulancias y bomberos tienen el mismo nivel y gana el primer pedido válido; los colectivos van en un nivel inferior y siempre ceden |
| PER-1 | Surge de la decisión 8. La distancia mínima de detección es de unos 580 m en una avenida ancha |
| SEG-4 | Surge de la revisión de la decisión 8. El pedido falso llega por radio, no desde un equipo conectado en un gabinete. Revisar la redacción y la dificultad, que el árbol tiene en baja |
| MAN-2 | Surge de la revisión de la decisión 8. Sumar colectivos es configurar un rol y su nivel, sin equipos ni mensajes nuevos en la esquina |
| INT nuevo | Surge de la revisión de la decisión 8. Un vehículo de emergencia de otra jurisdicción, con un equipo que cumple el estándar (C-V2X y el perfil estadounidense, 12.9) y un certificado de una autoridad reconocida, obtiene paso sin cambios en las esquinas |
| TOL-2 | Surge de la decisión 9. Sin el centro, las ondas verdes se mantienen sin límite de tiempo, con la hora satelital. Si además falta la señal satelital, el reloj local sostiene un desfasaje de menos de 1 s entre esquinas vecinas durante al menos 24 h |
| TOL-6 | Surge de la decisión 9. La autonomía es de 4 a 6 h en las esquinas críticas y de 2 h en el resto. Al volver la energía, la esquina completa su secuencia de arranque antes de atender un pedido de prioridad |
| SEG nuevo | Surge de la decisión 9. Alguien falsifica la señal satelital en una zona. Cada esquina detecta el salto de hora o la diferencia con la hora del centro, pasa a su reloj local y avisa al centro |
| PER-3 | Surge de la decisión 10. Se detecta una congestión en una zona. El centro empieza a corregir el reparto y el desfase desde el ciclo siguiente, con ajustes de pocos segundos por ciclo, sin saltos bruscos |
| MAN-1 | Surge de la decisión 10. Antes de su aprobación, el algoritmo nuevo pasa por el simulador con datos grabados y por el modo sombra. Después se activa zona por zona, y si las métricas empeoran se vuelve atrás sin desplegar nada |
| DIS-2 | Surge de la decisión 11. Se cae un sitio entero, por ejemplo por un incendio o porque su grupo electrógeno no arranca durante un corte de luz. El otro sitio toma el control en menos de 5 min, sin perder los planes vigentes, y el testigo impide que manden los dos a la vez |
| DIS nuevo | Surge de la decisión 11. La autoridad certificante queda fuera de servicio durante varias horas. Ningún vehículo pierde la prioridad, porque los certificados duran un día y se renuevan con anticipación |

## Decisión 6: red de campo

La red de campo es el enlace entre el gabinete de cada esquina y el centro. No incluye el cableado del gabinete a los semáforos del mismo cruce ni los enlaces del centro con sistemas externos. El grupo la decidió el 7/12, después de verificar las fuentes; los datos están en [Red de campo](investigacion-scats-y-scoot.md#red-de-campo), en la investigación. Las letras entre corchetes de este apartado remiten a esa lista de fuentes.

### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Medio y topología | Se usa la red de comunicaciones para tránsito que ya tiene la Ciudad, que combina fibra, enlaces inalámbricos y módems 4G o 5G y se renueva con un contrato propio [O]. El sistema le exige doble salida por zona donde hay fibra, con nodos de agregación con UPS que lleguen a los dos sitios del centro. Cada gabinete suma un módem celular con APN privado: de respaldo donde hay fibra y como enlace principal donde no | Solo celular: una caída del operador corta toda la ciudad y las antenas se apagan en los cortes de luz. Solo la red existente: un corte de fibra deja al centro a ciegas |
| Segmentación | Las esquinas solo hablan con el centro, nunca entre sí. Un firewall entre la red de campo y el centro deja pasar únicamente MQTT hacia el broker y, desde la [decisión 7](#decisión-7-cámaras), la subida de clips hacia la puerta de objetos del centro (12.3c, 12.7). Todas las conexiones las abre la esquina hacia el centro. La red de campo no tiene salida a Internet. Desde la [12.8](#enrolamiento-de-las-esquinas), también pasan las rutas de enrolamiento de OpenBao | Permitir tráfico entre vecinas: ampliaría lo que alcanza un atacante desde un gabinete comprometido |
| Protocolo | MQTT 5 sobre TLS, con un certificado por equipo. La Ciudad publica y versiona el formato de los mensajes, y lo incluye en el pliego de cada licitación de controladores. Los controladores viejos conservan su protocolo: un adaptador por familia de equipos, en el centro, lo traduce a los mismos tópicos | NTCIP 1202: estándar estadounidense basado en consultas SNMP [S]. OCIT-O: protocolo publicado de un grupo de fabricantes con sede en Alemania, que no es un estándar abierto [T]. Protocolo de cada fabricante: *lock-in* |

### Por qué

- **La red no se construye: se le exigen condiciones.** CABA ya tiene fibra, enlaces inalámbricos y módems para tránsito, con un contrato de obras y mantenimiento de cinco años. [O] El sistema fija qué debe cumplir esa red, y donde no llega la fibra alcanza con el módem del gabinete. **Inferencia.**
- **Cumple la condición de la decisión 5.** Con doble salida por zona, un corte de fibra no aísla a nadie. Si se cortan la fibra y el celular a la vez, se aplica TOL-1: la esquina sigue sola.
- **Corrige una falla que hoy existe.** Según el manual de operaciones del centro de la Ciudad, cuando se pierde la conexión con una esquina, el centro no sabe si el semáforo está apagado o funcionando y lo confirma con cámaras o agentes. [P, p. 17] Con el celular de respaldo y el registro local de CON-4, el centro sigue viendo el estado de la esquina o lo recupera al reconectarse.
- **MQTT sigue el estilo de la materia.** La clase lo presenta como el protocolo pub/sub muy usado en IoT. [CL08-P, p. 41] Tolera enlaces intermitentes como el celular, y sus sesiones persistentes sirven para CON-4. **Conocimiento general.**
- **Un formato propio evita el *lock-in* sin inventar un estándar.** Ningún estándar del sector es abierto y se usa en la región: NTCIP es estadounidense [S], OCIT-O depende de un grupo de fabricantes [T] y UTMC no cubre la interfaz con el controlador [U]. Publicar el formato en el pliego permite que cada licitación la gane un fabricante distinto (INT-1, INT-4). **Inferencia.**

### Consecuencias

- **Revocación de SEG-5.** El broker bloquea la identidad del equipo y el firewall bloquea su dirección. No hace falta que la esquina comprometida se entere.
- **Entrega repetida.** Los eventos y los planes viajan con QoS 1, que garantiza al menos una entrega. La esquina descarta un plan repetido por su identificador.
- **Opción 3 de la decisión 5.** Queda descartado el reenvío del pedido de prioridad entre esquinas por la red de campo.
- **Dependencia con la pregunta 7.** Si el video se procesa en la esquina, la ciudad entera mueve menos de 200 Mbps. Si viaja crudo al centro, unos 30 Gbps, con cuatro cámaras por esquina, que es un supuesto, y unos 2 Mbps por cámara [W]. Solo el primer caso permite el celular como enlace principal. La [decisión 7](#decisión-7-cámaras) eligió el primero.

### Tópicos y mensajes

Francisco la decidió el 9/12. **El grupo la confirmó el 9/12.** Resuelve el pendiente 3 de esta decisión y el de la [12.6](#126-lenguajes-y-frameworks-del-centro). Parte de cuatro condiciones ya fijadas: el plugin MQTT de RabbitMQ traduce la barra al punto, así que los tópicos no llevan puntos y conviene que tengan pocos niveles [AX]; el usuario sale del certificado y los permisos por tópico admiten `{username}` [EK]; [EL]; las zonas son lógicas y viven en el centro (decisión 5); y no se usan mensajes retenidos (12.1).

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Estructura | Un árbol por esquina: `v1/esquina/{id}/{tipo}`. El ID de la esquina no lleva puntos, por ejemplo `E01234`, y coincide con el nombre de su certificado (12.8). El centro lee con comodines, por ejemplo `v1/esquina/+/conteo`. La esquina no sabe a qué zona pertenece: la validación cruzada la agrega al escribir los conteos validados (12.2) | Por zona, `v1/zona/{z}/esquina/{id}/{tipo}`: la zona deja de ser lógica, porque mover una esquina de zona obliga a reconfigurarla, y suma niveles y permisos más difíciles. Por tipo, con el ID dentro del mensaje, `v1/conteo`: el broker no puede impedir que una esquina publique con el ID de otra, en contra de SEG-5, ni mandarle una orden a una sola esquina |
| Permisos | Cada esquina escribe solo en `v1/esquina/{username}/(conteo\|estado\|evento\|respuesta)` y lee solo `v1/esquina/{username}/(parametros\|prioridad\|orden)`. Sin permisos definidos, todo queda permitido [EK]; [EL] | — |
| Sobre común | Todo mensaje lleva el ID de la esquina, que el centro compara con el certificado; el número de secuencia de CON-4, para descartar repetidos y detectar huecos; la hora satelital (decisión 9) y la versión del formato | — |
| Vencimiento | Los parámetros, las prioridades y las órdenes llevan dentro del mensaje la hora en que vencen, medida con la hora satelital de la esquina | El *message expiry* de MQTT 5: depende del broker, y no se verificó cómo lo trata RabbitMQ. **Inferencia** |
| Confirmación | El agente de enlace borra un mensaje de SQLite al recibir el PUBACK, que RabbitMQ envía recién cuando una mayoría de réplicas del *stream* lo guardó [EI]; [FP] | Una confirmación propia del centro: repite lo que ya garantiza el PUBACK |

**De la esquina al centro**, con QoS 1:

| Tipo | Contenido | Cuándo |
|---|---|---|
| `conteo` | Por acceso: vehículos, ocupación, fuente (bucle o cámara) y estado del detector | Uno por ciclo. La validación cruzada lo agrupa por minuto para SEG-8 |
| `estado` | Modo (plan central, adaptativo local, horario fijo o intermitente), parámetros vigentes, fase en curso, versión del software, fuente de hora, batería y enlace activo (fibra o celular) | Al conectarse y cada minuto. Si deja de llegar, la esquina está caída o aislada |
| `evento` | Cambio de fase o de modo, falla de un detector, actuación del monitor de conflictos, prioridad atendida por V2X (PER-1), clip preservado y puerta abierta | Cuando ocurre |
| `respuesta` | Si aplicó o rechazó una orden o unos parámetros, y por qué; por ejemplo, porque no pasaron la matriz de conflictos (SEG-1) | Ante cada mensaje del centro |

**Del centro a la esquina**, con QoS 1:

| Tipo | Contenido |
|---|---|
| `parametros` | Ciclo, reparto y desfase, con su ID, la hora desde la que valen y la hora en que vencen. Si vencen sin reemplazo, la esquina pasa a su modo local (decisión 10) |
| `prioridad` | Pedido de PER-2: ID del pedido, vehículo, acceso, hora estimada de llegada y vencimiento |
| `orden` | Subir un clip, de consulta (12.7) o para preservarlo (decisión 7), con la cámara, la duración y el enlace temporal de subida (12.3c); o instalar una actualización, con el paquete, la firma y la tanda (12.5); o cambiar el plan local, con el ciclo y el desfase de cada franja horaria y su versión, que la esquina valida como a los parámetros (revisado el 9/12) |

#### Por qué

- **El broker controla quién publica como quién.** Con el ID en el tópico y `{username}` en los permisos, una esquina comprometida no puede publicar ni leer en nombre de otra. Es la única estructura en la que eso no depende del código del centro (SEG-5). **Inferencia.**
- **La zona sigue siendo del centro.** Rezonificar es un cambio de configuración en el centro, sin tocar las esquinas, como pide la decisión 5.
- **Siete tipos alcanzan para todos los escenarios de la esquina.** Cubren el control estratégico (decisión 10), la prioridad (PER-2), la validación (SEG-8), el registro (CON-4), el video (decisión 7) y las actualizaciones (CON-3). **Inferencia.**
- **El vencimiento en el mensaje hace segura la desconexión.** Unos parámetros viejos que llegan tarde, después de un corte, no se aplican. **Inferencia.**

#### Consecuencias

- **Una orden a toda la ciudad son 3.900 mensajes.** El centro los publica en un bucle. Pasa poco: por ejemplo, al cambiar de versión del formato.
- **La versión del tópico solo cambia ante una ruptura.** Las versiones compatibles del formato solo agregan campos (12.6) y conviven bajo `v1`.
- ***Streams* del centro.** Se derivan de estos tipos en la [12.2](#streams-del-centro).
- **Diagrama.** El modelo de mensajes en Protobuf va en la vista lógica (decisión 14).

### Qué queda pendiente

1. **Vista física.** Dibujar los gabinetes, con su computadora de análisis de video, los anillos con doble salida, los nodos de agregación, el módem celular, el firewall, el broker y el almacenamiento de clips en los dos sitios del centro.
2. ~~**Broker MQTT.** Elegir uno *open source* y *self-hosted* en la pregunta 12.~~ Resuelto en la [12.1](#121-broker-mqtt): RabbitMQ.
3. ~~**Formato de los mensajes.**~~ Resuelto el 9/12 en [Tópicos y mensajes](#tópicos-y-mensajes): un árbol de tópicos por esquina y siete tipos de mensaje.

## Decisión 7: cámaras

El grupo la decidió el 7/12, después de verificar las fuentes. Los datos están en la sección [Cámaras](investigacion-scats-y-scoot.md#cámaras) de la investigación, y las letras entre corchetes remiten a su lista de fuentes. Las cifras suponen cuatro cámaras por esquina y unos 2 Mbps por cámara [W].

### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Papel de las cámaras | Los bucles siguen siendo la detección principal de la esquina. Las cámaras miden lo que el bucle no ve: la cola, los giros, los peatones y los incidentes. Además, sirven para contrastar los bucles | Que las cámaras reemplacen a los bucles: el estudio de Oregón y la FHWA recomienda usarlas con cautela para el control adaptativo y las encontró más caras en su vida útil [Z, p. i]. Usar una u otra según el acceso: son dos comportamientos para probar y mantener |
| Dónde se analiza el video | En una computadora del gabinete, con software del sistema. Lee el video estándar de cualquier cámara y publica por MQTT solo conteos y eventos | En la cámara: el algoritmo y su calidad cambiarían con cada licitación. En el centro: unos 30 Gbps, fibra obligatoria en todas las esquinas, en contra de la decisión 6, y video que identifica personas concentrado en un solo lugar |
| Video en el centro | Solo un clip corto cuando un operador lo pide, para confirmar una falla o un incidente, como hace hoy el centro de la Ciudad [P, p. 17]. La esquina lo sube desde su búfer (12.7) | Nunca: los operadores perderían la confirmación visual que usan hoy. Siempre: unos 30 Gbps. En vivo, a pedido: suma un subsistema de video en vivo para algo que no es crítico (revisión de la 12.7) |
| Grabación | La esquina guarda los últimos minutos, unos 15 como supuesto, y va pisando lo más viejo. Un clip se preserva si la esquina detecta un incidente o si un operador lo pide mientras sigue en el búfer. Los clips preservados van al centro | Días en la esquina: un gabinete comprometido expondría días de video. Solo en vivo: se perdería siempre lo previo al aviso. 60 días en el centro: unos 20 PB, desproporcionado |

### Por qué

- **Cada fuente hace lo que mejor sabe.** El bucle es la detección probada para actuar el semáforo, y el video aporta lo que el bucle no mide. El mismo estudio encontró fallas en más de la mitad de los bucles y recomienda monitorear su salud [Z, p. i]: tener dos fuentes por acceso permite detectar cuándo una falla. **Inferencia.**
- **Analizar en la esquina sostiene las decisiones 5 y 6.** La esquina conserva su detección por video sin el centro (TOL-1), y lo que envía cabe en un enlace celular. Procesar en cada intersección y enviar solo datos derivados es la propuesta de Ranka y otros [AA, p. 1].
- **Cumple la ley sin forzarla.** La Ley 2602 de la Ciudad pide intervención mínima [X, art. 2]. Si de la esquina solo salen conteos y eventos, y el video llega al centro únicamente cuando un operador lo pide, la intromisión es la menor posible para la finalidad. **Inferencia.**
- **Lo que hizo el semáforo se reconstruye sin video.** El registro de fases, planes y pedidos de prioridad, con la hora GPS de TOL-2, dice qué luz mostraba cada semáforo en cada instante. Si un juez pide video al día siguiente y el clip no se preservó, ese video saldría del sistema de cámaras de seguridad de la Ciudad, que es otro sistema. **Inferencia.**

### Cómo llega el video al centro

**Inferencia y conocimiento general.** Así quedó con la revisión de la [12.7](#127-clip-a-pedido).

1. El operador elige una cámara en su consola. El centro publica por MQTT la orden de subir un clip de los últimos minutos de esa cámara.
2. La esquina recorta el clip de su búfer y lo sube a un almacenamiento del centro. La esquina nunca acepta conexiones entrantes: el firewall de la [decisión 6](#decisión-6-red-de-campo) solo deja pasar conexiones que abre la esquina.
3. El operador lo ve en la consola. El clip de consulta se borra solo al día siguiente, salvo que el operador lo preserve.
4. Para preservar un clip, el operador pide un rango de minutos que todavía esté en el búfer, o la esquina lo preserva sola al detectar un incidente. Va al mismo almacenamiento, con los 60 días de la ley.

### Consecuencias

- **Ley 2602.** Los clips se destruyen a los 60 días corridos, salvo que estén vinculados a una infracción, una investigación o un procedimiento abierto [X, art. 9]. Solo los ven los funcionarios designados, y no se ceden ni se copian [X, art. 8]. No se capta audio [X, art. 4]. Hace falta un registro de cámaras, carteles en la vía pública y publicar las ubicaciones en la web de la Ciudad [X, arts. 11 y 12]. El inventario de equipos del sistema puede cumplir el registro.
- **Hardware del gabinete.** Cada esquina suma una computadora capaz de analizar video, que tiene que soportar el calor del gabinete en verano. Son unos 3.900 equipos más para mantener.
- **Actualización de modelos.** Los modelos de análisis de video se despliegan por tandas, con el mismo mecanismo que el software de los controladores (MAN-3, CON-3).
- **Red de campo.** El firewall suma la subida de clips. Que un clip en baja resolución suba por el enlace celular en un tiempo útil es un **supuesto a validar**.

### Qué queda pendiente

1. ~~**Tecnologías (pregunta 12).** Cómo ve el operador una cámara, almacenamiento de clips, *runtime* de los modelos y hardware del gabinete, todo *open source* o propio y *self-hosted*.~~ Resuelto: el almacenamiento de clips en la [12.3c](#123c-almacenamiento-de-clips), el *runtime* y el hardware en la [12.5](#125-software-y-hardware-de-la-esquina), y cómo ve el operador una cámara en la [12.7](#127-clip-a-pedido).
2. **Duración del búfer.** Los 15 minutos son un supuesto: dependen de cuánto tarda hoy en llegar un aviso al centro.
3. **Detección automática de incidentes.** Qué cuenta como incidente y qué tasa de falsas alarmas se tolera. Una falsa alarma solo preserva un clip de más.

## Decisión 8: prioridad de emergencias

El grupo la decidió el 7/12, después de verificar las fuentes. Franco la revisó el 8/12: la radio pasa de una banda libre a V2X en 5,9 GHz. **El grupo confirmó el cambio del 8/12 el 9/12.** Los datos están en la sección [Prioridad de emergencia](investigacion-scats-y-scoot.md#prioridad-de-emergencia) de la investigación, y las letras entre corchetes remiten a su lista de fuentes. Define cómo funciona PER-1. PER-2, la onda verde que programa el centro a partir del recorrido que informa el despacho, no cambia.

V2X (*vehicle-to-everything*) es un conjunto de estándares para que un vehículo intercambie mensajes cortos y firmados con otros vehículos y con la infraestructura. Usa radio directa en 5,9 GHz, sin pasar por una red ni por el centro. **Conocimiento general.**

### Cómo se llegó

- **7/12.** El grupo eligió una radio con GPS en una banda libre, de 900 MHz o 2,4 GHz, con un formato de mensaje definido por la Ciudad. Descartó V2X porque no encontró ninguna resolución de ENACOM que atribuya 5,9 GHz a transporte inteligente.
- **8/12.** Franco trajo dos notas. Desde septiembre de 2026, Kapsch TrafficCom prueba V2X en 5,9 GHz en calles de la Ciudad, y el plan de la prueba incluye prioridad semafórica [AV]; [AW]. La banda se usa, al menos, de forma experimental, y la Ciudad evalúa esa tecnología. Con ese dato pesó más seguir un estándar que la certeza regulatoria de la banda libre, que quedó como plan alternativo. Los dos motivos principales del cambio son la interoperabilidad y evitar el *vendor lock-in*.

### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Medio (PER-1) | V2X por radio directa en 5,9 GHz. Cada esquina tiene una unidad de vía, que difunde la geometría del cruce y el estado de sus fases. La unidad de a bordo del vehículo ubica su posición GPS en un acceso y envía un pedido de prioridad con la esquina, el acceso por el que entra, el giro que va a hacer y la hora estimada de llegada. La esquina decide sola y responde si lo aceptó. Los mensajes son los del estándar, no un formato propio | Radio en banda libre con formato propio, que fue la decisión del 7/12: obliga a cada proveedor a desarrollar un protocolo a medida y deja la seguridad y las pruebas de conformidad a cargo de la Ciudad. Queda como plan alternativo. Infrarrojo: necesita línea de vista y no transmite posición ni giro. Celular vía el centro: sin el centro no habría prioridad, en contra de la decisión 5 |
| Variante de radio | La radio queda detrás de un adaptador en la esquina. V2X tiene dos variantes, ITS-G5 y C-V2X, que no se entienden entre sí, pero comparten los mensajes y la seguridad (**conocimiento general**). La [12.9](#129-variante-de-radio-v2x) eligió C-V2X | Atar el diseño a una variante: Estados Unidos ya obligó a abandonar la anterior, DSRC, en dos años [AF, párr. 60] |
| Autenticación (SEG-4) | Cada vehículo firma el pedido con una clave guardada en un chip seguro. Su certificado dura un turno o un día y lo emite una autoridad certificante de la Ciudad, separada del centro de control. La esquina tiene precargada la clave pública de esa autoridad, verifica sola y descarta los pedidos de más de un segundo o de posiciones que no corresponden a sus accesos. Es el esquema de certificados de V2X [AH], sin seudónimos | Código fijo por vehículo, como los sistemas comerciales: se puede grabar y repetir. Clave compartida por flota: un equipo robado compromete a toda la flota |
| Desempate (SEG-7) | Ambulancias y bomberos tienen el mismo nivel. Gana el primer pedido válido; el segundo pasa apenas termina el despeje del primero. Los colectivos, si se suman (MAN-2), van en un nivel inferior y siempre ceden ante una emergencia | Por tipo de vehículo: no hay un motivo para ordenar a bomberos y ambulancias. Por menor tiempo de llegada: depende de estimaciones que cambian durante la transición |
| Peatones (SEG-3) | La transición corta el «camine»: no empieza a cruzar nadie más. Nunca acorta el despeje peatonal, el amarillo ni el todo rojo | Respetar también el «camine» mínimo: alarga la transición sin proteger a nadie que ya esté cruzando. Acortar el despeje peatonal: lo admite la norma estadounidense [AG, p. 710], pero puede dejar peatones en medio de la calzada |

### Por qué

Los dos primeros motivos son los principales.

- **Favorece la interoperabilidad, que es el quinto atributo del árbol.** Los equipos de distintos fabricantes se entienden porque cumplen el mismo estándar, sin un adaptador por marca. Es lo que el árbol pide para las cámaras en INT-1 y para los controladores en INT-4, llevado a la prioridad de emergencia. La Unión Europea definió especificaciones comunes con ese mismo fin [AW]. **Inferencia.**
- **Evita el *vendor lock-in*.** Varias empresas fabrican unidades de vía y de a bordo, así que cada licitación la puede ganar un fabricante distinto. Con un formato propio, cada oferente tendría que desarrollarlo a medida, lo que reduce los oferentes, sube el costo y ata a la Ciudad a quien ya lo implementó. Es el mismo criterio de la decisión 6 y de la consigna, que lo exige para la nube [FINAL-2026-12-1, p. 1]. **Inferencia y conocimiento general.**
- **La seguridad no se inventa.** La firma, los certificados y la revocación de V2X ya están especificados y analizados [AH]. El esquema del 7/12 era ese mismo esquema montado sobre una radio propia, sin que nadie más lo revisara. **Inferencia.**
- **Se puede exigir certificación en el pliego.** Existen pruebas de conformidad para los equipos V2X. La Ciudad pide un equipo certificado, en vez de escribir y mantener sus propias pruebas. **Conocimiento general, sin verificar.**
- **Va en la dirección de la Ciudad.** La prueba de Kapsch ya tiene unidades de vía en 5,9 GHz en la calle, y su plan incluye casos de prioridad semafórica [AV]. Usar otra radio obligaría a montar una infraestructura paralela. No se anunció ningún convenio ni contrato [AW], así que es una dirección probable y no un compromiso. **Inferencia.**
- **La misma unidad de vía sirve para otros usos.** Atiende la prioridad de los colectivos (MAN-2), que es el caso que plantea la prueba [AV], y los avisos a los conductores. La inversión se reparte entre varios usos. **Inferencia.**
- **Sirve para vehículos de otras jurisdicciones.** Una ambulancia de la Provincia que entra a la Ciudad puede pedir paso si su equipo cumple el estándar y la autoridad certificante de la Ciudad reconoce a la suya. **Inferencia.**
- **La banda dedicada protege, pero todavía no existe.** Las bandas de 900 MHz y 2,4 GHz son de uso compartido [AE]: otro equipo que transmite ahí está en regla. En una banda atribuida a transporte inteligente, interferir es una infracción. Ese beneficio depende de que ENACOM atribuya la banda; hasta entonces es un riesgo. **Inferencia.**
- **La interferencia no es un riesgo para la seguridad vial.** Si otro equipo interfiere la radio, el vehículo pierde la prioridad y la esquina sigue con su operación normal, que es segura.
- **La seguridad está en el mensaje, no en la radio.** El pedido va firmado de punta a punta. Por eso se puede cambiar de una variante de V2X a la otra, o pasar a la banda libre, sin rediseñar la verificación. **Inferencia.**
- **No hacen falta seudónimos.** El esquema de V2X para autos particulares usa certificados cortos que cambian para proteger la privacidad del conductor [AH]. Un vehículo de emergencia en servicio no necesita esa protección, así que alcanza con un certificado corto por vehículo. **Inferencia.**
- **Firma más hora y posición cubren lo que la firma sola no cubre.** Una firma válida prueba quién envió el pedido, no que sea cierto [AH]. La hora descarta los pedidos repetidos y la posición descarta los que vienen de un lugar imposible. El tiempo máximo de prioridad por vehículo acota el daño de un equipo robado.
- **Primero en pedir es la regla habitual,** y es predecible y fácil de probar (resumen) [AD].
- **La seguridad está primera en el orden de atributos.** Acortar el despeje peatonal ahorra segundos a costa de peatones que ya están cruzando. La performance es el tercer atributo, así que se acepta una transición más larga. El amarillo y el todo rojo nunca se acortan, igual que en la norma estadounidense [AG, p. 710].

### Riesgos que asume

| Riesgo | Cómo se acota |
|---|---|
| **La banda no está atribuida.** No se encontró ninguna resolución de ENACOM que atribuya 5,9 GHz a transporte inteligente [FA], y no se sabe con qué autorización opera la prueba de Kapsch | Plan alternativo: el mismo mensaje firmado sobre una radio de banda libre, con otro adaptador. Falta leer el Cuadro de Atribución de Bandas de Frecuencias |
| **Alcance.** A 5,9 GHz la señal se atenúa más que a 900 MHz y rodea peor los edificios (**conocimiento general**). Los 580 m no están validados | El vehículo suele venir por la misma avenida, con línea de vista hacia la esquina. Mientras el centro funciona, PER-2 anticipa el pedido. Hay que medirlo en el terreno |
| **Costo.** Una unidad de vía cuesta más que un receptor de radio simple (**conocimiento general**), y son unas 3.900 esquinas | Se despliega por etapas, junto con la renovación gradual de la decisión 1, empezando por las avenidas. Una esquina sin unidad de vía solo recibe la prioridad de PER-2 |
| **Variante de radio equivocada.** Si se elige la que después se abandona, hay que cambiar las radios | La radio queda detrás de un adaptador; los mensajes y la seguridad no cambian. La [12.9](#129-variante-de-radio-v2x) eligió C-V2X en las esquinas y en la flota: si la región eligiera ITS-G5, se cambian las unidades de vía instaladas hasta ese momento, no la aplicación de control |

### Consecuencias

- **Distancia de detección.** Con unos 15 s de despeje peatonal en una avenida ancha (supuesto), unos 5 s de amarillo y todo rojo, unos 15 s para vaciar la cola y 60 km/h, la esquina tiene que detectar al vehículo a unos 580 m. Eso corrige los 330 m de la decisión 5. En las avenidas anchas, la anticipación de PER-2 pesa más. **Inferencia.**
- **Equipos nuevos.** Cada esquina suma una unidad de vía, con su radio y su antena en el poste, conectada al controlador dentro del gabinete. Cada vehículo de emergencia lleva una unidad de a bordo con GPS, radio y chip seguro, que instalan el SAME y Bomberos.
- **Red de campo.** La unidad de vía no tiene conexión propia con el centro. El controlador del gabinete la configura y reporta su estado por MQTT. Así se mantiene la regla de la [decisión 6](#decisión-6-red-de-campo): todas las conexiones las abre la esquina. **Inferencia.**
- **Energía.** La unidad de vía es el receptor de prioridad que la [decisión 9](#decisión-9-hora-y-energía) mantiene encendido con batería.
- **Certificados de las unidades de vía.** Los mensajes que difunde la esquina también van firmados, así que cada unidad de vía necesita un certificado de la misma autoridad. **Conocimiento general.**
- **Colectivos (MAN-2).** El pedido estándar ya lleva el rol del vehículo. Sumar colectivos es configurar un rol nuevo y su nivel, sin equipos ni mensajes nuevos en la esquina. **Conocimiento general, sin verificar.**
- **Autoridad certificante.** Es un componente nuevo, separado del centro de control. Al empezar cada turno, el equipo del vehículo pide un certificado nuevo y se autentica con su clave de largo plazo. Si la autoridad está caída, el vehículo sigue con su certificado hasta que vence. La [decisión 11](#decisión-11-alojamiento-del-centro) definió quién la opera.
- **Rotación de la clave de la autoridad.** La clave pública precargada en las esquinas se cambia con el mismo mecanismo de actualización por tandas del software de los controladores (MAN-3).

### Unidad de vía y controlador

Francisco la decidió el 9/12. **El grupo la confirmó el 9/12.** Resuelve el pendiente 5. Las fuentes [FB] y [FC] se leyeron el 9/12. El perfil de firma y la biblioteca de ECDSA los propuso Andrés el mismo día, con las fuentes [FV] a [GA], y el grupo también los confirmó el 9/12.

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Quién verifica la firma | La aplicación de control: verifica la firma IEEE 1609.2 con la clave de la autoridad de la ASI, que tiene precargada, y después la hora, la posición y el rol (SEG-4). La unidad de vía no verifica: reenvía el mensaje tal como llegó. La especificación del USDOT no la obliga a verificar lo que recibe por radio [FB, p. 44] | Que verifique la unidad de vía: la seguridad de SEG-4 quedaría en una caja de un tercero, y una unidad comprometida podría inyectar pedidos «ya verificados» en el bus del gabinete. Que verifiquen las dos: si difieren, por ejemplo en la tolerancia de hora, aparecen rechazos difíciles de diagnosticar |
| Recepción | La unidad de vía reenvía por UDP los mensajes con el PSID del pedido de prioridad a un adaptador en el controlador. Es una función obligatoria de la especificación del USDOT [FB, p. 27] | Que la unidad de vía publique en el Mosquitto del gabinete con el formato de la Ciudad: exige software a medida de cada fabricante |
| Adaptador | Un proceso separado en el controlador, como el agente de enlace (12.5). Publica los bytes firmados, sin tocarlos, en el Mosquitto local, y la aplicación los lee de ahí | — |
| Difusión | La aplicación arma la respuesta (SSM), el estado de las fases (SPaT) y la geometría del cruce (MAP). El adaptador se los entrega a la unidad de vía por *Immediate Forward*, por UDP, con la instrucción de firmarlos; la unidad los firma con su certificado [FB, p. 15]; [FB, p. 40] | Que firme la aplicación: obligaría a darle al controlador el certificado de la unidad de vía |
| Gestión | El controlador configura la unidad de vía por SNMPv3 [FB, p. 15], como pedía la decisión 8 | — |
| Controladores viejos | No tienen prioridad por V2X. Las unidades de vía se instalan con la renovación (decisión 8), así que una esquina vieja solo tiene PER-2, a través de su adaptador | Conectar unidades de vía a los controladores viejos: un adaptador más por cada protocolo viejo, para esquinas que se van a reemplazar |
| Perfil de firma | **Propuesta.** Dentro de IEEE 1609.2, la Ciudad fija un subconjunto: certificados explícitos, ECDSA sobre NIST P-384, una cadena de un solo nivel desde la autoridad de la ASI, con su clave precargada, y un único PSID con sus permisos. La norma admite P-384 [FV] y los dos tipos de certificado [FW]. El código propio queda en decodificar, verificar dos firmas (la de la autoridad sobre el certificado y la del vehículo sobre el pedido) y comprobar la vigencia, la región y los permisos | Todo 1609.2: más código de seguridad propio, para casos que una flota cerrada no usa. Certificados implícitos, como en el SCMS [FW]: la clave del vehículo se reconstruye con aritmética de curvas [FX, p. 10], que el código propio tendría que hacer con una biblioteca sin auditar [FY]. NIST P-256: es la curva más usada en V2X, pero en diciembre de 2026 RustCrypto la desaconsejó para aplicaciones nuevas y Let's Encrypt pasó a recomendar P-384 [FY]; [GA] |
| Bibliotecas | La aplicación decodifica con rasn, que tiene licencia MIT o Apache 2.0 [FV]: rasn-its trae las estructuras de IEEE 1609.2 [FC]. No hay *crate* de J2735 [FC], así que los módulos ASN.1 de J2735 se compilan con el compilador de rasn (**conocimiento general, sin verificar**). Como rasn-its no verifica firmas [FC], la verificación ECDSA usa aws-lc-rs en su variante FIPS, abierta, con licencia Apache 2.0 o ISC, y con un módulo que completó las pruebas de validación FIPS [FZ] | Las bibliotecas de RustCrypto: abiertas, pero nunca auditadas [FY]. Una pila de seguridad V2X comercial: es software privativo, que la consigna reprueba [FINAL-2026-12-1, p. 1] |

#### Por qué

- **La confianza queda en el software de la Ciudad.** Es el mismo en todas las esquinas, sin importar el fabricante (12.5), y lo prueba el pipeline de la 12.10 con su banco de pruebas. La unidad de vía pasa a ser una radio que reenvía bytes, así que cualquier fabricante que cumpla la especificación sirve. **Inferencia.**
- **Un compromiso de la unidad de vía no da prioridades.** Una unidad comprometida puede descartar pedidos, pero no inventarlos: no tiene la clave de ningún vehículo. **Inferencia.**
- **El tiempo alcanza.** Verificar una firma ECDSA lleva del orden de milisegundos, también sobre P-384, frente a los 2 s del punto crítico 2. **Conocimiento general, sin verificar.**
- **Una flota cerrada permite un perfil chico.** La Ciudad opera la autoridad y equipa a sus vehículos, así que no necesita aceptar todo lo que admite la norma. El perfil reducido deja como código propio solo lo que no hace la biblioteca. **Inferencia.**
- **P-384 por precaución.** Ninguna fuente primaria dice que P-256 esté rota [GA], pero el sistema se licita en 2027 y va a durar años. P-384 está dentro de la norma [FV] y es la recomendación por defecto de Let's Encrypt desde diciembre de 2026 [GA]. **Inferencia.**
- **Se usan las funciones estándar de la unidad.** El reenvío por PSID, el *Immediate Forward* y la gestión por SNMPv3 están en la especificación [FB], así que el pliego las pide sin desarrollos a medida.

#### Riesgos que asume

| Riesgo | Qué pasa | Cómo se acota |
|---|---|---|
| Implementar la verificación 1609.2 | Es código de seguridad propio, sin una biblioteca que lo haga entero [FC] | El perfil reducido lo acota a decodificar, verificar dos firmas con aws-lc-rs [FZ] y comprobar campos. Se prueba contra mensajes firmados por equipos certificados, en el banco de pruebas de la 12.10, y la revisa un tercero en la prueba de penetración anual |
| Equipos sin el perfil reducido | No se pudo leer SAE J2945/B, y no se verificó que los equipos de los vehículos y las unidades de vía firmen con P-384 ni que acepten certificados explícitos | El pliego exige el perfil, y el banco de pruebas lo verifica. Si el mercado no lo ofrece, el grupo tiene que elegir entre P-256 y certificados implícitos con aritmética propia. **Inferencia** |
| Migración poscuántica | IEEE 1609.2-2022 no tiene algoritmos poscuánticos [FV], y en diciembre de 2026 varias empresas adelantaron su migración a 2027 [GA] | El algoritmo y la clave de la autoridad se cambian con la actualización por tandas del software de los controladores (MAN-3), como la rotación de la clave de la autoridad. **Inferencia** |
| La especificación es de 2016 y para DSRC | La flota usa C-V2X (12.9) | El pliego pide las mismas funciones, citando el estándar de unidades de vía de la ITE y NTCIP 1218 (resumen) [FB] |
| Bytes reenviados incompletos | La especificación habla de reenviar el mensaje WSMP [FB, p. 27], y no dice expresamente que incluya la envoltura firmada completa | El pliego exige reenviar el mensaje con su firma, y el banco de pruebas lo verifica. **Inferencia** |

### Perfil de mensajes

Francisco lo decidió el 9/12. **El grupo lo confirmó el 9/12.** Resuelve el pendiente 4.

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Perfil | El estadounidense: pedido y respuesta de prioridad con SRM y SSM de SAE J2735, los requisitos mínimos de prioridad de SAE J2945/B y la firma según IEEE 1609.2 [EY]. Lo usan la flota y las unidades de vía. Que la unidad de vía también pueda hablar el perfil europeo, aunque no se active, suma puntos en la licitación, pero no es obligatorio, para no reducir los oferentes (revisado el 9/12, con la 12.9); la RIS-9260 soporta los dos [DC] | El europeo, con SREM y SSEM de ETSI TS 103 301 y la firma de ETSI TS 103 097 [EY]: sus normas son gratuitas y la prueba de Kapsch tiene un vínculo europeo [AW], pero combina una flota C-V2X con mensajes europeos, una mezcla con menos equipos en el mercado (**conocimiento general, sin verificar**), y no tiene una norma de requisitos de prioridad equivalente a J2945/B (**inferencia**: no aparece en [EY]). Los dos perfiles activos en la unidad de vía: duplica las pruebas de conformidad y obliga a la ASI a emitir certificados en dos perfiles |

- **Coincide con la radio.** La 12.9 puso la flota y las unidades de vía en C-V2X, la dirección de Estados Unidos y de Brasil, y anticipó este perfil como el candidato natural. En el corredor de Colorado, unidades de vía con C-V2X ya funcionan con la pila estadounidense [DD].
- **Hay una norma hecha para este caso.** J2945/B fija los requisitos mínimos de la prioridad semafórica [EY], así que el pliego la cita en vez de escribirlos.
- **Cambiar de perfil no toca la aplicación de control.** La seguridad está en el mensaje firmado y la unidad de vía traduce el pedido al bus del gabinete. Un cambio de perfil afectaría a la unidad de vía y a la flota. **Inferencia.**
- **Costo aceptado.** Las normas de SAE son pagas, y la Ciudad las compra una vez para redactar el pliego.

### Qué queda pendiente

1. ~~**Confirmación del grupo.**~~ El cambio del 8/12 lo decidió Franco, y el grupo lo aprobó el 9/12.
2. ~~**Variante de radio.** ITS-G5 o C-V2X, en la pregunta 12. La nota de Kapsch no dice cuál usa la prueba [AV].~~ Resuelto en la [12.9](#129-variante-de-radio-v2x): unidades de vía y flota en C-V2X (revisada el 9/12; antes, unidades de vía duales).
3. **Autorización de la banda.** Con qué permiso opera la prueba y qué haría falta para un despliegue permanente.
4. ~~**Perfil de mensajes.**~~ Resuelto el 9/12 en [Perfil de mensajes](#perfil-de-mensajes): el perfil estadounidense.
5. ~~**Interfaz entre la unidad de vía y el controlador.**~~ Resuelto el 9/12 en [Unidad de vía y controlador](#unidad-de-vía-y-controlador): verifica la aplicación de control, y los controladores viejos no tienen prioridad por V2X.
6. **Despeje peatonal en CABA.** Los 15 s son un supuesto: dependen del ancho de las avenidas y de la velocidad de cruce que use la Ciudad.
7. **Tiempo máximo de prioridad por vehículo** en una misma esquina.
8. **Perfil de firma en los equipos.** Leer SAE J2945/B y confirmar con los fabricantes que los equipos de los vehículos y las unidades de vía admiten P-384 y certificados explícitos. Confirmar también que aws-lc-rs compila para el procesador de la placa ATC; la validación FIPS vale para los entornos en que se probó el módulo (**conocimiento general, sin verificar**).
9. ~~**Aviso de la NSA del 2/12/2026.**~~ Leído el 9/12: el comunicado no nombra ninguna curva. Pide agilidad criptográfica y exigir CNSA 2.0 en las compras, y advierte que las firmas de *firmware* son difíciles de cambiar durante la vida del equipo [GA]. El PDF del aviso no se leyó. Lo de la agilidad coincide con el riesgo «Migración poscuántica».

## Decisión 9: hora y energía

El grupo la decidió el 7/12, después de verificar las fuentes. Los datos están en la sección [Hora y energía](investigacion-scats-y-scoot.md#hora-y-energía) de la investigación, y las letras entre corchetes remiten a su lista de fuentes.

### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Hora (TOL-2) | Cada gabinete tiene un receptor satelital de varias constelaciones, con la antena arriba del poste y un diagrama que bloquea lo que llega desde el horizonte. Un oscilador compensado en temperatura (TCXO) sostiene la hora si falta la señal. Mientras hay conexión, la esquina compara la hora satelital con la del centro | Solo la hora del centro y un reloj local: si la esquina se reinicia durante un corte de luz y sin el centro, arranca sin hora. Frecuencia de la red eléctrica: desaparece justo en los cortes de TOL-6 |
| Energía (TOL-6) | Todas las esquinas llevan batería. Las críticas, según la tabla de criticidad que ya usa la Ciudad [P, p. 32], tienen de 4 a 6 h de autonomía; el resto, 2 h. Con batería, la esquina apaga el análisis de video y mantiene el controlador, las lámparas, el receptor de prioridad, el receptor satelital y el módem | Todas con 2 h: las esquinas críticas quedarían igual de cubiertas que el resto. Solo las críticas, como hoy: un corte por zona apaga decenas de esquinas y obliga a mandar agentes |

### Por qué

- **El GPS cubre los dos casos difíciles a la vez.** Da la hora sin el centro y sin la red eléctrica. Así TOL-2 deja de depender del centro, y una esquina que se reinicia después de un corte recupera la hora sola. **Inferencia.**
- **Es la misma hora que la del vehículo.** La esquina descarta los pedidos de prioridad de más de un segundo comparando su hora con la del vehículo, que también sale del GPS (decisión 8).
- **Dos fuentes y un reloj local, como recomienda el DHS.** Las prácticas para usos críticos piden un reloj que sostenga la hora si falta la señal, fuentes distintas para detectar manipulaciones y antenas que bloqueen lo que llega desde el suelo. [AI, pp. 13-14] Un TCXO deriva menos de 0,1 s por día, frente a 1,7 s de un cuarzo común (**conocimiento general**).
- **En CABA los cortes son frecuentes y masivos.** Cada usuario de Edesur estuvo en promedio 7,37 h sin luz en un semestre [AK], y un solo corte dejó sin luz a unos 923.000 usuarios del AMBA [AL]. Hoy solo los cruces críticos tienen UPS [P, p. 14].
- **La autonomía según criticidad gasta las baterías donde más rinden.** En las esquinas críticas una esquina apagada es más peligrosa, y hoy son las que necesitan agentes. Las 4 a 6 h son el rango habitual con lámparas LED [AJ]. **Inferencia.**

### Consecuencias

- **Detección de falsificaciones.** Si la hora satelital salta o se aleja de la del centro más allá de un umbral, la esquina deja de usarla, sigue con su reloj local y avisa al centro. Sin el centro, solo puede detectar los saltos.
- **Arranque después de un corte.** La esquina completa su secuencia de arranque antes de atender un pedido de prioridad, una de las opciones que da el MUTCD [AG, p. 709].
- **Lámparas LED.** El manual de Texas exige que la intersección sea LED para tener respaldo de batería [AJ]. En 2017, la Ciudad informó que el 100 % de sus semáforos era LED [FL]; es prensa y no hay fuente oficial vigente, así que queda como supuesto.
- **Hora del centro.** Desde la [decisión 13](#hora-de-los-controladores-viejos), cada sitio tiene un servidor NTP con receptor satelital, contra el que la esquina compara su hora.
- **Nodos de agregación.** Sus UPS de la decisión 6 tienen que durar al menos lo mismo que las esquinas críticas, de 4 a 6 h, para que esas esquinas no pierdan la conexión. **Inferencia.**
- **Gabinete.** Cada esquina suma un receptor satelital con su antena, un TCXO y un banco de baterías dimensionado según su criticidad.

### Qué queda pendiente

1. **Umbral de falsificación.** Cuánta diferencia entre la hora satelital y la del centro dispara la alarma.
2. **Vista física.** Sumar al gabinete el receptor satelital y las baterías, y la autonomía de los nodos de agregación.
3. **Tabla de criticidad.** El manual la menciona, pero no la describe [P, p. 32], y el 9/12 no se encontró ninguna publicación con sus criterios: el pliego de mantenimiento deja la prioridad de los reclamos a criterio de la Gerencia de Sistemas Inteligentes de Tránsito [FK]. Presentarla en el informe como supuesto del diseño.

## Decisión 10: algoritmo adaptativo

El grupo la decidió el 7/12, después de verificar las fuentes. Los datos están en la sección [Algoritmo adaptativo](investigacion-scats-y-scoot.md#algoritmo-adaptativo) de la investigación, y las letras entre corchetes remiten a su lista de fuentes.

### Qué se decidió

La estructura de dos niveles ya venía de la decisión 5. La esquina hace el control táctico: extiende, corta o saltea fases con sus bucles, atiende la prioridad y aplica las reglas de seguridad. El centro hace el control estratégico: fija el ciclo, el reparto del verde y el desfase de cada zona y de cada corredor. Esta decisión define el nivel estratégico.

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Quién pone el algoritmo | El equipo lo implementa con métodos publicados: Webster como punto de partida para el ciclo y el reparto, y ajustes por zona y por corredor. Queda detrás de una interfaz: recibe conteos agregados, ya validados por SEG-8, y publica parámetros por zona. Así se puede reemplazar, por ejemplo por max-pressure, sin tocar la ingesta ni los controladores | Licenciar SCATS o SCOOT: son propietarios [A]; [F], traen sus propios protocolos y controladores, en contra de las decisiones 6 y 7, y atan la ciudad a un proveedor. Descentralizado, como max-pressure [AO] o SURTRAC [AP]: necesita datos de las vecinas, que tendrían que pasar por el centro o reabrir la decisión 6, y no garantiza las ondas verdes de las avenidas |
| Ritmo (PER-3) | Ajustes chicos y frecuentes, como SCOOT: el reparto cambia de a pocos segundos por ciclo, el desfase una vez por ciclo y el ciclo cada pocos minutos [E] | Reemplazar el plan completo: los saltos bruscos chocan con la transición gradual de TOL-3. Elegir entre planes guardados: menos adaptativo de lo que pide la consigna |
| Validación (MAN-1) | Primero, el simulador SUMO con datos grabados de la ciudad [AQ]. Segundo, el modo sombra: el algoritmo nuevo calcula pero no aplica, y sus planes se comparan con los vigentes. Tercero, se activa zona por zona con un *feature flag*, y si las métricas empeoran se vuelve atrás | Pasar del simulador a una zona piloto sin modo sombra. Probar directo en una zona real, sin simulador |

### Por qué

- **Un algoritmo propio mantiene coherentes las decisiones anteriores.** El centro publica parámetros por MQTT con el formato de la Ciudad (decisión 6), y la esquina corre software propio (decisión 7). Un producto propietario traería su propia lógica de esquina y su protocolo. **Inferencia.**
- **La interfaz convierte la elección en reversible.** Si después se quiere un algoritmo descentralizado, alcanza con implementar la misma interfaz y pasarlo por la misma validación. Es lo que pide MAN-1.
- **Lo descentralizado choca con la segmentación.** Max-pressure y SURTRAC necesitan datos de las esquinas vecinas [AO]; [AP], y la decisión 6 no deja que se hablen entre sí. Además, el objetivo de la consigna es descongestionar las avenidas principales [FINAL-2026-12-1, p. 3], y para eso hace falta coordinar corredores enteros. **Inferencia.**
- **Ajustes chicos, como los sistemas reales.** SCOOT corrige de a pocos segundos [E], y un cambio brusco de plan es justo lo que TOL-3 quiere evitar.
- **La validación en tres pasos es la práctica de la materia.** Los *feature flags* permiten lanzamientos graduales [CL04-A, p. 5]. El modo sombra mide el algoritmo con tránsito real sin que los conductores sufran sus errores. **Inferencia.**
- **El respaldo coincide con lo que pide la FHWA.** Si el algoritmo falla o se desactiva, cada esquina sigue con los últimos parámetros y después con su horario local, como piden los documentos modelo de la FHWA [AN].

### Consecuencias

- **Historial de conteos.** Para simular con datos grabados y para comparar en modo sombra hay que guardar los conteos por acceso. La clase propone bases por columnas para telemetría [CL11-P, p. 24]; la elección concreta queda para la pregunta 12.
- **Métricas de comparación.** Tiempo de viaje, demora, detenciones y largo de cola, medidas con bucles, cámaras y reportes de navegación. Son las mismas que usó la evaluación de SURTRAC [AP].
- **Zonas lógicas.** Como las zonas viven en el centro (decisión 5), un corredor que cruza varias zonas se coordina sin fronteras físicas, y el *feature flag* se puede aplicar por zona o por corredor.
- **Capacidad del centro.** En modo sombra corren dos algoritmos a la vez. Con unos 3.900 cruces es poco cómputo. **Inferencia.**

### Qué queda pendiente

1. ~~**Interfaz del algoritmo.**~~ Resuelto el 9/12 por Francisco y confirmado por el grupo. Sale de los [*streams* del centro](#streams-del-centro):

   | | Contenido | De dónde |
   |---|---|---|
   | Entra | Los conteos validados por acceso: vehículos, ocupación y calidad | `conteos-validados`, por zona |
   | Entra | El modo de cada esquina y sus detectores con fallas | `estados` |
   | Entra | La configuración de la zona: fases, corredores y mínimos de seguridad (verde mínimo y despeje peatonal) | PostgreSQL (12.3a) |
   | Sale | Por cada esquina: ciclo, común al corredor; reparto por fase; desfase respecto del corredor; y desde cuándo y hasta cuándo vale | `parametros` |
   | Regla | Nunca publica un plan por debajo de los mínimos. Si lo hiciera, la esquina lo rechaza igual (SEG-1) y lo informa en `respuesta` | — |
2. **Umbrales de vuelta atrás.** Qué empeoramiento en qué métrica desactiva un algoritmo en una zona.
3. **Red de SUMO.** Cómo se arma el modelo de CABA, por ejemplo a partir de OpenStreetMap, y cómo se calibra con los conteos.

## Decisión 11: alojamiento del centro

El grupo la decidió el 8/12, después de verificar las fuentes. Los datos están en la sección [Alojamiento del centro](investigacion-scats-y-scoot.md#alojamiento-del-centro) de la investigación, y las letras entre corchetes remiten a su lista de fuentes.

Andrés revisó la justificación el 9/12. Un centro de datos Tier III tiene su propio grupo electrógeno [GB], así que el corte de una distribuidora no alcanza para justificar dos sitios. El grupo consideró un solo sitio y mantuvo los dos, por los motivos de «Por qué» y de [Un solo sitio](#un-solo-sitio). La decisión no cambia.

Un **sitio** es el edificio donde están instalados los servidores del centro: el broker MQTT, el algoritmo estratégico, el servicio de prioridad, las bases de datos y el almacenamiento de clips. «Centro redundante», como dice la decisión 5, quiere decir que todo eso corre replicado en dos sitios. La sala donde trabajan los operadores, en el centro de monitoreo de Parque Patricios, es otra cosa: desde ahí se conectan a los servidores, estén en el sitio que estén.

### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Sitios | Dos centros de datos comerciales de Buenos Aires, diseñados como Tier III, uno en zona Edenor y otro en zona Edesur. La Ciudad alquila espacio, energía y refrigeración (*colocation*), y es dueña de los servidores y de todo el software | El centro de datos de la ASI en Av. Independencia como uno de los sitios: su propia auditoría encontró un inventario incompleto, sistemas operativos obsoletos y un registro de acceso en papel [AR, p. 1]. Nube pública solo con IaaS: la zona local de AWS en Buenos Aires depende de Virginia para su plano de control [AS], las regiones completas están en otros países y la red de campo no tiene salida a Internet. Un solo centro de datos, o uno activo y otro de respaldo en frío: una caída del edificio se resuelve en horas y no en los 5 min de DIS-2; ver [Un solo sitio](#un-solo-sitio) |
| Árbitro | Un testigo en un tercer lugar: un servidor chico, sin datos, que solo vota. Con tres votos, los sitios conmutan solos y nunca mandan los dos a la vez | Conmutación manual: depende de que haya alguien de guardia y no asegura los 5 min de DIS-2. Que un sitio mande siempre: si se corta el enlace entre sitios, el secundario no distingue ese corte de la caída del principal |
| Autoridad certificante | La opera la ASI, un organismo separado del equipo de tránsito. La clave raíz se guarda fuera de línea, en un módulo de seguridad de hardware (HSM), y la autoridad emisora corre en una red aislada | El equipo de tránsito en una red aparte: los mismos administradores controlarían el centro y los certificados. Una autoridad por servicio de emergencia: más claves raíz para cuidar y rotar |

### Por qué

- **Un sitio se cae entero por causas que su energía de respaldo no cubre.** Un centro de datos Tier III tiene grupos electrógenos y UPS redundantes, y al menos 12 h de combustible en el lugar [GB], así que un corte de su distribuidora no lo apaga. El segundo sitio cubre otras fallas, que esa redundancia no evita:
  - **La propia cadena de respaldo.** Tier III se puede mantener sin detener la operación, pero no tolera fallas: eso recién lo agrega Tier IV [GB]. La energía sigue siendo la primera causa de las caídas graves de centros de datos, y dominan las fallas de los UPS, de los conmutadores de transferencia y de los grupos electrógenos [GC].
  - **Lo que se lleva el edificio.** En 2021, un incendio destruyó el edificio SBG2 de OVHcloud en Estrasburgo, y se cortó la energía de todo el predio, con sus cuatro centros de datos [GD].
  - **Lo demás**, como un corte de la fibra que entra, un error del proveedor durante un mantenimiento o un problema con el contrato. **Inferencia.**
- **Tier III mide el edificio, no el sistema.** Sus definiciones se centran en la infraestructura del centro de datos [GB]. No dicen nada del software ni de la red que corren adentro, así que por sí solas no aseguran DIS-2. **Inferencia.**
- **La distribuidora distinta es un criterio secundario.** Edenor atiende el norte de la Ciudad y Edesur, el sur y el oeste [AT]. Los cortes masivos suelen afectar a una sola distribuidora [AL]; [AU]: en ese caso, solo un sitio pasa a depender de su grupo electrógeno, y el otro sigue con la red. **Inferencia.** No cubre un apagón general: el del 16/6/2019 alcanzó a casi todo el país, con usuarios de Edenor y de Edesur sin luz, y tardó unas 15 h en resolverse del todo [GE]. Ahí solo cuenta el respaldo propio de cada sitio.
- **Con colocation, la restricción de la consigna se cumple sin discusión.** No hay nube: la Ciudad alquila espacio y es dueña de todo el software. Es lo mismo que hizo la resolución de ejemplo [RES-FINAL-2026-07-2E]. La consigna reprueba los servicios gestionados por un proveedor de nube [FINAL-2026-12-1, p. 1].
- **El testigo resuelve el *split brain* sin un tercer centro de datos.** Los sistemas de consenso necesitan un número impar de votos para decidir quién manda. El testigo no guarda datos, así que alcanza con un equipo chico. **Conocimiento general.**
- **Separar quién emite los certificados.** Si alguien toma el centro, no puede emitir certificados de vehículos y conseguir prioridad: el atacante tendría que comprometer también a otro organismo. **Inferencia.**
- **Una caída de la autoridad certificante no corta la prioridad.** Los certificados duran un día y se renuevan al empezar cada turno, así que la autoridad solo necesita estar disponible a esa hora. **Inferencia.**

### Un solo sitio

El grupo lo consideró el 9/12 y lo descartó. Todo este apartado es **inferencia**, salvo donde se indica.

- **Es defendible, pero no alcanza.** Como la esquina sigue sola (TOL-1, decisión 5), sin el centro se pierden la optimización y PER-2, no la seguridad. DIS-1 le pide al centro 99,9 %, unas 8,7 h caído por año. Un sitio solo podría cumplirlo en un año sin incidentes, pero una sola caída del edificio consume ese margen. DIS-2 pide que otro sitio tome el control en menos de 5 min, y la tolerancia a fallos y la disponibilidad están segunda y cuarta en el orden de atributos.
- **Lo que se simplificaría está en los sistemas con estado.** Desaparecerían el testigo y sus cuatro votos, el Ceph extendido entre dos sitios, la réplica sincrónica entre sitios (pendiente 3 de la [12.4](#124-plataforma-de-despliegue-del-centro)) y los dos juegos de direcciones que conocen la consola, el despacho y los consumidores de los *streams*. Pero ese mecanismo es justamente lo que cumple DIS-2: sin él, si se cae el sitio, hay que reconstruir el centro desde las copias en otro lugar, en horas y perdiendo lo último que no se copió. Un sitio de respaldo en frío tiene el mismo problema.
- **Kubernetes casi no se simplifica.** La 12.4 ya usa un cluster independiente en cada sitio, y ninguno sabe del otro. Con un solo sitio se ahorran un cluster, un Argo CD, un Harbor y el riesgo de que los sitios diverjan, pero siguen haciendo falta los tres nodos de control, las réplicas y GitOps.
- **Con un solo sitio, el software queda más expuesto.** La 12.4 despliega primero en un sitio y después en el otro, así que una actualización de Kubernetes que sale mal se detecta mientras el otro sitio sigue atendiendo. Con un solo cluster, frena todo el centro. Un despliegue gradual dentro del cluster, con una herramienta como Argo Rollouts, cubre los servicios propios, pero no una actualización del propio Kubernetes. **Conocimiento general, sin verificar.**

### Consecuencias

- **Energía del testigo.** El testigo no está en un centro de datos, así que necesita respaldo de energía propio, con grupo electrógeno y no solo UPS. Si se apaga, los dos sitios siguen, porque suman dos de tres votos. Pero si además cae un sitio, el que queda no tiene mayoría y no puede tomar el control solo. La sala de operadores de Parque Patricios es un buen candidato, porque necesita grupo electrógeno de todos modos. **Inferencia.**
- **Red de campo.** Los nodos de agregación de la decisión 6 tienen que llegar a los dos centros de datos. Conviene elegir centros de datos neutrales, que admitan enlaces de cualquier operador, para conectar la red de tránsito de la Ciudad.
- **Replicación entre sitios.** Dentro de la ciudad, la latencia entre dos centros de datos es del orden de un milisegundo, así que la base de datos de planes puede replicarse en forma sincrónica. Así DIS-2 se cumple sin perder los planes vigentes. **Conocimiento general.**
- **Control de acceso de la autoridad certificante.** La auditoría de la ASI marcó un registro de acceso en papel [AR, p. 1]. Para custodiar la clave de la autoridad hace falta control de acceso físico con registro electrónico y una ceremonia de claves documentada.
- **Tomar el centro no provoca accidentes.** En un centro de datos comercial, el personal del proveedor y los otros clientes entran al mismo edificio. Pero aunque alguien tome el centro, la esquina rechaza los verdes en conflicto (SEG-1, SEG-2) y resuelve sola la prioridad de emergencia (decisión 8). Tampoco puede emitir certificados de vehículos, porque la autoridad certificante está en la ASI. Un ataque al sitio afecta la disponibilidad y la performance, no la operación sin accidentes. **Inferencia.**
- **Seguridad física en cada sitio.** Los servidores van en una sala o rack exclusivo, con control de acceso que registre quién entra y con el cableado separado del de los otros clientes. Los discos van cifrados, con las claves fuera de ellos, así que robar un servidor no expone datos ni claves. Así lo resolvió la resolución de ejemplo [RES-FINAL-2026-07-2E], que es de otro grupo y cuya nota no se conoce. Las tareas sensibles no se delegan en el personal del proveedor. **Conocimiento general.**
- **Enlaces y contrato.** Los enlaces de cada sitio pasan por la sala de interconexión del proveedor, así que todo el tráfico que entra y sale del sitio va cifrado: MQTT sobre TLS (decisión 6) y un túnel cifrado entre los dos sitios. El contrato exige una certificación de seguridad del proveedor, como ISO 27001, el derecho a auditarlo y la entrega de los registros de acceso. **Conocimiento general.**
- **Costo.** Alquilar dos espacios cuesta más que usar el centro de datos de la ASI. Es la tensión entre disponibilidad y costo de la clase [CL07-P, p. 28].

### Qué queda pendiente

1. **Proveedores concretos.** Elegir los dos centros de datos. Primero, que no compartan las fallas que se llevan un edificio: que no estén en el mismo predio, porque en Estrasburgo se cortó la energía de todo el predio [GD], que tengan rutas de fibra y operadores distintos, y que no estén en la misma zona inundable. Después, confirmar que cada uno esté en la zona de una distribuidora distinta; el límite entre Edenor y Edesur no es una línea recta [AT]. Pedirle a cada proveedor la autonomía de combustible de sus grupos electrógenos, cómo se reabastecen en un corte largo y cada cuánto los prueban con carga. El mínimo de Tier III es de 12 h [GB], y el apagón de 2019 tardó unas 15 h en resolverse en todo el país [GE].
2. **Ubicación del testigo** y su respaldo de energía.
3. ~~**Tecnología de consenso.** Qué componentes usan el testigo: base de datos, broker y orquestación.~~ Resuelto en la pregunta 12: el testigo aloja un nodo de RabbitMQ (12.1), un miembro de etcd (12.3a), un ClickHouse Keeper (12.3b) y un monitor de Ceph (12.3c). Kubernetes no tiene nada en el testigo (12.4).
4. ~~**Verificar los datos de la revisión del 9/12.**~~ Resuelto el 9/12: ver [Energía y caídas de los centros de datos](investigacion-scats-y-scoot.md#energía-y-caídas-de-los-centros-de-datos), en la investigación. Quedan sin leer el texto del estándar Tier y los informes completos del Uptime Institute, que son pagos.

## Decisión 12: tecnologías

La pregunta 12 se partió en subpreguntas, que se cierran de a una. Los datos están en la sección [Tecnologías](investigacion-scats-y-scoot.md#tecnologías) de la investigación, y las letras entre corchetes remiten a su lista de fuentes. Todo lo que se elige es *open source*, y lo instala y lo opera el equipo, por la restricción de la consigna [FINAL-2026-12-1, p. 1]. No hay excepciones: la herramienta de desarrollo de la [12.10](#repositorio-y-plataforma) también es *open source*.

| # | Subpregunta | Estado |
|---|---|---|
| 12.1 | Broker MQTT entre las esquinas y el centro | Cerrada: RabbitMQ |
| 12.2 | Bus interno del centro e historial de eventos | Cerrada: *streams* de RabbitMQ, sin Kafka (revisada el 9/12) |
| 12.3a | Base de datos transaccional: planes, configuración, usuarios y auditoría | Cerrada: PostgreSQL, con Patroni y etcd |
| 12.3b | Base de telemetría: historial de conteos y eventos | Cerrada: ClickHouse, con el dato crudo y sin agregados |
| 12.3c | Almacenamiento de clips de video | Cerrada: Ceph, con su puerta S3 |
| 12.4 | Plataforma de despliegue del centro | Cerrada: Kubernetes (RKE2), un cluster por sitio, con los sistemas con estado afuera |
| 12.5 | Software y hardware de la esquina | Cerrada: hardware ATC con aplicación de control de la Ciudad en Rust |
| 12.6 | Lenguajes y frameworks del centro | Cerrada: Java con Spring Boot, mensajes en Protocol Buffers y consola en React |
| 12.7 | Clip a pedido | Cerrada: clips de consulta por el camino de la 12.3c, sin video en vivo (revisada el 9/12) |
| 12.8 | Observabilidad, identidad y secretos | Cerrada: OpenBao, Keycloak, cert-manager y Prometheus con Loki, Tempo y Grafana |
| 12.9 | Variante de radio V2X | Cerrada: unidades de vía y flota solo en C-V2X (revisada el 9/12) |
| 12.10 | Metodologías y procesos | Cerrada: metodología híbrida y dos pipelines, con las herramientas nombradas |

### 12.1 Broker MQTT

Franco la decidió el 8/12, después de verificar las fuentes. **El grupo la confirmó el 9/12.** Resuelve el pendiente 2 de la [decisión 6](#decisión-6-red-de-campo).

El broker es la única puerta entre las esquinas y el centro. Tiene que hablar MQTT 5 sobre TLS con un certificado por equipo (decisión 6), correr replicado en los dos sitios con un tercer voto (decisión 11), ser *open source* con el clustering incluido y no perder lo que la esquina ya dio por entregado (CON-4).

#### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Broker | RabbitMQ, con su plugin MQTT, en un cluster de tres nodos: uno en cada sitio y un tercero, chico, en el lugar del testigo | EMQX: desde la versión 5.9.0 usa la licencia BSL 1.1, que permite un solo nodo en producción; un cluster exige licencia comercial [AZ]. Mosquitto: es de un solo nodo, y el clustering está solo en la edición paga [BA]; [BB]. VerneMQ: los binarios oficiales tienen una licencia con cuota anual para uso comercial, y por defecto, durante una partición, deja de aceptar conexiones y publicaciones [BC]; [BD] |
| Sesiones de las esquinas | Cada esquina se conecta con su certificado X.509, del que el broker toma el usuario y el identificador de cliente [AX]. Sus colas no se replican. Si cae un nodo, la esquina se conecta al otro sitio, se vuelve a suscribir y el centro le reenvía los parámetros vigentes | Una cola replicada por esquina: la documentación las recomienda para unos cientos de clientes de larga vida [AX], y son unas 3.900 esquinas. Mensajes retenidos: se guardan en un solo nodo y no se replican [AX] |
| Ingesta en el centro | Los conteos y los eventos que publican las esquinas se enrutan a *streams* replicados por consenso, de los que leen los servicios del centro. Desde la revisión de la [12.2](#122-bus-interno-del-centro), son el bus interno, sin una cola intermedia. Se declaran ligados al exchange de tópicos antes de que publiquen las esquinas: el plugin MQTT crea colas clásicas por defecto, y un mensaje sin cola destino se confirma igual y se pierde [EI]; [EK] | Colas sin replicar: si cae el nodo, se pierde lo que la esquina ya dio por entregado, en contra de CON-4 |

#### Por qué

- **Es el único candidato con clustering libre.** El servidor y sus plugins principales, entre ellos el de MQTT, tienen licencia MPL 2.0 [AY]. EMQX es la elección habitual, pero dejó de ser *open source* para lo que el sistema necesita [AZ], y la consigna reprueba lo privativo [FINAL-2026-12-1, p. 1].
- **El consenso coincide con la decisión 11.** Las colas replicadas de RabbitMQ necesitan al menos tres réplicas [AX], que es el esquema de dos sitios más un tercer voto. **Conocimiento general:** usan Raft, que exige mayoría para aceptar una escritura, así que dos sitios nunca mandan a la vez.
- **Responde a las dos advertencias de la clase.** El estilo *broker* tiene una desventaja: el broker es un punto único de falla con estado [JC02, p. 24]. Acá el broker es un cluster repartido en tres lugares, y la esquina sigue con su plan local si no lo alcanza (decisión 5). El estilo *publish–subscribe* exige tratar la pérdida de eventos [JC02, p. 26]. Acá la cubren el QoS 1, los *streams* replicados y las 24 h que la esquina guarda sin enlace (CON-4).
- **Consistencia donde no se puede perder, disponibilidad donde se puede rehacer.** Es la elección del teorema CAP, que la clase de persistencia incluye [JC05, p. 21], aplicada por tipo de dato. Los conteos y los eventos van a *streams* replicados. Las sesiones de las esquinas no se replican, porque la esquina conserva sus últimos parámetros (decisión 10) y el centro puede reenviarlos. **Inferencia.**
- **Cumple la decisión 6 sin agregados.** Soporta MQTT 5.0, TLS y autenticación con certificado de cliente, y puede exigir que el identificador de cliente coincida con el del certificado [AX].
- **Los servicios del centro no hablan MQTT.** Una cola o un *stream* enlazado al *exchange* de MQTT recibe lo que publican las esquinas [AX], y los servicios lo leen con el cliente de *streams* ([12.2](#122-bus-interno-del-centro)).
- **El volumen es un no riesgo.** Con uno o dos clientes por esquina y un mensaje por segundo cada uno (supuesto), son unas 8.000 conexiones y menos de 10.000 mensajes por segundo. La documentación describe como carga habitual cientos de miles de dispositivos [AX].

#### Consecuencias

- **Reenvío al reconectar.** Como los mensajes retenidos no se replican [AX], no se usan. Cuando una esquina se conecta, publica su estado y el centro le responde con los parámetros vigentes.
- **El tercer nodo guarda datos.** La decisión 11 describe un testigo «sin datos, que solo vota». Para RabbitMQ, el tercer voto es un nodo chico, pero miembro pleno del cluster, con su réplica de los *streams*. Hay que ajustar esa descripción en la decisión 11.
- **Límites del plugin.** No soporta QoS 2 ni suscripciones compartidas [AX]. No hacen falta: la decisión 6 usa QoS 1 y la esquina descarta los repetidos.
- **Formato de los tópicos.** El plugin traduce la barra de MQTT al punto de AMQP, así que los tópicos no pueden llevar puntos, y conviene que tengan pocos niveles [AX]. Condiciona el formato de mensajes pendiente de la decisión 6.
- **Permisos por esquina.** Cada esquina solo puede leer su propia cola de suscripción y publicar en sus tópicos [AX]. Refuerza SEG-5: un gabinete comprometido no lee lo de otra esquina.
- **Revocación.** Para cumplir los 15 min de SEG-5, se borra el usuario de la esquina en el broker y se cierra su conexión.

#### Qué queda pendiente

1. ~~**Confirmación del grupo.**~~ El grupo la confirmó el 9/12.
2. ~~**Confirmación del QoS 1.**~~ Resuelto el 9/12: el PUBACK sale recién cuando confirma la última cola destino, y en una cola de quórum eso es una mayoría de réplicas [EI]; [EJ], y en un *stream*, también [FP]. Condición: los *streams* tienen que existir antes de que publiquen las esquinas.
3. **Reconexión masiva.** Si cae un sitio, unas 3.900 esquinas se reconectan a la vez. Hay que acotar ese tiempo frente a los 5 min de DIS-2, por ejemplo con una espera aleatoria en cada esquina.
4. ~~**Tipo de cola de la ingesta,** en la 12.2.~~ Resuelto en la [12.2](#122-bus-interno-del-centro), revisada el 9/12: *streams*, sin cola intermedia.

### 12.2 Bus interno del centro

Franco la decidió el 8/12 con Kafka. Andrés la revisó el 9/12, después de verificar las fuentes, y la pasó a RabbitMQ solo. **El grupo la confirmó el 9/12.**

Lo que publican las esquinas tiene varios lectores dentro del centro, y cada uno lee a su ritmo: el algoritmo estratégico, el algoritmo nuevo en modo sombra (decisión 10), la validación cruzada de fuentes (SEG-8), la base de telemetría y la consola de los operadores. Además, la saturación de una fuente no puede frenar la optimización (TOL-5), y la prioridad de emergencia no puede depender de nada de lo anterior (PER-2, DIS-3).

#### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Bus | *Streams* de RabbitMQ, en el mismo cluster de la [12.1](#121-broker-mqtt). Un *stream* es un log replicado y persistente: cada lector lee a su ritmo, desde el principio, desde un offset o desde una hora, y los mensajes se borran solo por antigüedad o por tamaño [FP] | Kafka, alimentado por un puente desde RabbitMQ, que era la versión del 8/12: suma un segundo sistema de mensajería con su propio consenso, un puente que repite mensajes y un tercer sistema en serie en el camino de la optimización, para un volumen que RabbitMQ maneja solo. Lo que Kafka trae y RabbitMQ no, la compactación y el procesamiento por ventanas [FT], se resuelve con poco código (ver «Por qué»). Colas de quórum como bus: el mensaje se borra al confirmarlo, así que no hay relectura para el modo sombra. Sin bus: un lector caído pierde mensajes |
| Entrada | Cada tipo de mensaje de las esquinas tiene su *stream*, enlazado al *exchange* de tópicos del plugin MQTT; por ejemplo, `conteos`, con la clave `v1.esquina.*.conteo`. El broker escribe directo en el *stream*, sin puente, y el PUBACK sale recién cuando lo guardó una mayoría de réplicas [AX]; [EI]; [FP]. Los reportes de navegación entran a su *stream* desde su adaptador | Una cola de quórum de ingesta con un puente hacia el bus: es la versión del 8/12, con un salto y un servicio más |
| Salida | El optimizador publica los parámetros en el *exchange* de tópicos, con la clave de cada esquina. El broker los entrega a la sesión de la esquina y, por otro enlace, al *stream* `parametros`, que queda como registro | Un publicador que lea el log y reenvíe a las esquinas: es un servicio más para hacer lo que el *exchange* ya hace |
| Prioridad de emergencia | No depende del bus. Va del despacho al servicio de prioridad, y de ahí a las esquinas por el *exchange*. Un enlace copia cada pedido al *stream* `prioridades`, para el registro | Que el servicio de prioridad lea del bus: PER-2 y DIS-3 dependerían de sus lectores |
| Zonas | La validación cruzada escribe los conteos validados en un *super stream*, `conteos-validados`, con una partición por zona: usa la zona como clave para elegir la partición [FQ] | Particionar la entrada por zona: el broker no sabe a qué zona pertenece cada esquina, y en un *super stream* la partición la elige el cliente que publica [FP]. Haría falta otro servicio solo para agregar la zona |
| Relevo | Cada lector usa el consumidor activo único: entre las instancias con el mismo nombre, solo una lee, y si se detiene o cae, otra toma su lugar. En el *super stream* hay un consumidor activo por partición, así que cada zona tiene su optimizador con relevo automático. El lector guarda en el broker hasta dónde leyó y retoma desde ahí [FP]; [FQ] | — |
| Dos sitios | Los *streams* se replican en los tres nodos de la 12.1: uno en cada sitio y el tercero en el lugar del testigo. Son sistemas de quórum, y con tres réplicas toleran la caída de una sin perder disponibilidad [FP] | — |

#### Streams del centro

Francisco derivó los tópicos el 9/12 de los [tópicos y mensajes](#tópicos-y-mensajes) de la decisión 6, para Kafka. Con la revisión del 9/12 pasaron a *streams* de RabbitMQ. **El grupo los confirmó el 9/12.**

| *Stream* | Quién escribe | Quién lee | Retención |
|---|---|---|---|
| `conteos` | Las esquinas, desde `conteo` | La validación cruzada y el cargador de ClickHouse (12.3b) | 7 días |
| `navegacion` | El adaptador del proveedor de navegación | La validación cruzada y el cargador | 7 días |
| `conteos-validados` | La validación cruzada. Es un *super stream*, con una partición por zona | El optimizador y el modo sombra, con un consumidor activo por zona, y el cargador | 7 días |
| `estados` | Las esquinas, desde `estado` | La consola y el cargador | 7 días |
| `eventos` | Las esquinas, desde `evento` y `respuesta` | La consola, el servicio de clips y el cargador | 7 días |
| `parametros` | El broker, con una copia de cada mensaje `parametros` que sale hacia las esquinas | La comparación del modo sombra y el cargador | 7 días |
| `parametros-sombra` | El algoritmo en modo sombra | La comparación del modo sombra y el cargador | 7 días |
| `prioridades` | El broker, con una copia de cada pedido de prioridad | El cargador | 7 días |

- **Los 7 días son un supuesto.** Tienen que cubrir la caída más larga de ClickHouse que se quiera tolerar (12.3b) y las relecturas del modo sombra. Las relecturas más largas se hacen sobre ClickHouse.
- **Sin compactación, el último valor sale de otro lado.** Los *streams* solo borran por antigüedad o por tamaño [FP]. Los parámetros vigentes los conoce el optimizador de cada zona: cuando una esquina se reconecta, publica su `estado`, y si trae parámetros distintos de los vigentes, el optimizador se los vuelve a enviar. Si el optimizador se reinicia, relee `parametros` desde el comienzo de su vigencia. La consola arma el último estado de cada esquina leyendo los últimos minutos de `estados`, porque cada esquina lo publica cada minuto. **Inferencia.**
- **Las órdenes no pasan por el bus.** Como la prioridad, las de video, clips y actualizaciones van del servicio que las emite al *exchange*, y quedan en la auditoría de PostgreSQL (12.3a).
- **Mover una esquina de zona** cambia la partición de sus conteos validados. La validación cruzada toma la zona de cada esquina de la configuración en PostgreSQL (12.3a), y el optimizador de la zona nueva tiene que publicar sus parámetros. **Inferencia.**

#### Por qué

- **Cubre lo que se le pedía al bus con el broker que ya está.** Varios lectores, cada uno a su ritmo; relectura para el modo sombra; un optimizador por zona con relevo automático. Lo dan los *streams*, los *super streams* y el consumidor activo único [FP]; [FQ]. El cluster de la 12.1 ya está repartido en los dos sitios y el testigo. Es DIS-2 casi sin código propio. **Inferencia.**
- **Menos piezas en serie.** Con Kafka, un conteo pasaba por RabbitMQ, el puente y Kafka, y para cumplir el 99,9 % de DIS-1 cada uno necesitaba cerca de 99,97 %. Ahora pasa por un solo sistema. **Inferencia.**
- **El cruce por ventanas es chico.** La validación cruzada de SEG-8 compara, por zona y por minuto, lo que dicen los bucles, las cámaras y los reportes de navegación. Con menos de 10.000 mensajes por segundo (supuesto), las ventanas de un minuto de toda la ciudad son un estado chico, que el servicio guarda en memoria. Si la instancia activa cae, la que la reemplaza relee los últimos minutos desde una hora dada [FP]. Kafka Streams trae ventanas y joins [FT], pero exige Kafka. **Inferencia.**
- **Un solo sistema de mensajería.** El equipo aprende, opera y monitorea uno solo, con un solo consenso menos que mantener. Es mantenibilidad, el séptimo atributo del árbol. **Inferencia.**
- **El estilo de la materia no depende de la marca.** La clase usa Kafka como ejemplo de *pipes and filters*, con los tópicos como *pipes* [CL08-P, p. 33], y lo da como tecnología típica del procesamiento de flujos de eventos [CL08-P, p. 54]. Acá los *pipes* son *streams* de RabbitMQ, y la validación cruzada es un filtro. **Inferencia.**
- **Disponibilidad al caer un sitio.** El sitio que queda y el testigo son mayoría, así que los *streams* siguen aceptando escrituras [FP]. Es la pérdida de eventos que el estilo *publish–subscribe* obliga a considerar [JC02, p. 26], acotada a una segunda falla. **Inferencia.**

#### Trade-off que se acepta

El cluster de RabbitMQ, del que dependen las 3.900 esquinas, atiende también a los lectores internos: si el modo sombra relee días de conteos o un lector se traba, la carga cae sobre el mismo cluster. Además, el cruce por ventanas y el último valor por esquina son código propio. El grupo lo acepta a cambio de operar un solo sistema de mensajería. El volumen es chico, menos de 10.000 mensajes por segundo (supuesto), y las relecturas largas van a ClickHouse. Si en el piloto la carga de los lectores se nota en las esquinas, los *streams* pasan a un segundo cluster de RabbitMQ: la misma tecnología, con un salto más. **Inferencia.**

#### Consecuencias

- **Repetidos.** Con QoS 1, la esquina vuelve a publicar un mensaje si no recibe el PUBACK. Cada mensaje lleva el identificador de la esquina y un número de secuencia, y los lectores descartan los repetidos.
- **Escritura a disco.** Los *streams* no fuerzan la escritura a disco: si un nodo se apaga de golpe, su réplica puede perder datos, y la documentación da a las colas de quórum como más seguras [FP]. Un mensaje confirmado se pierde solo si se apagan de golpe dos de los tres nodos, que están en lugares distintos. Como la esquina lo borra de su registro al recibir el PUBACK (decisión 6), esa doble falla es el límite de CON-4. **Inferencia.**
- **Latencia.** El conteo llega al optimizador con un salto por el broker y otro por la validación cruzada. Cada uno es del orden de milisegundos, lejos de los 2 s de PER-4. **Conocimiento general.**
- **Clientes.** El consumidor activo único y los *super streams* están documentados en el cliente Java del protocolo de *streams* [FQ] y en Spring AMQP [FR]. No se encontró si funcionan con clientes AMQP 0.9.1. Condiciona la 12.6.
- **ClickHouse lee con un cargador propio.** Su motor de tablas RabbitMQ lee cada mensaje una sola vez y su documentación no menciona los *streams* [FS]. Lo resuelve la 12.3b.
- **Historial.** Los *streams* guardan días de mensajes para relecturas y para el modo sombra. El historial largo va a la base de telemetría de la 12.3b.

#### Qué queda pendiente

1. ~~**Confirmación del grupo.**~~ El grupo la confirmó el 9/12.
2. **Retención y tamaño de los *streams*.** Fijar la antigüedad máxima y el tamaño de los segmentos con el volumen medido en el piloto.
3. **Carga de los lectores.** Medir en el piloto si las relecturas afectan a las sesiones de las esquinas, que es la condición para separar los *streams* en otro cluster.
4. **Fuentes por resumen.** La creación de *super streams* y el filtrado del cliente Java se vieron solo por resumen [FQ].

### 12.3a Base de datos transaccional

Franco la decidió el 8/12. Las fuentes se abrieron el 9/12, salvo las marcadas «(resumen)». **El grupo la confirmó el 9/12.**

La pregunta 12.3 se partió en tres, porque son tres clases de datos: los transaccionales (12.3a), el historial de telemetría (12.3b) y los clips de video (12.3c).

La base transaccional guarda lo que no se puede perder ni contradecir: los planes semafóricos y sus versiones, la configuración y la ubicación de cada esquina, los usuarios y sus roles (que después pasaron a Keycloak, en la 12.8), el registro de auditoría y el estado de la activación por zonas de la decisión 10. Tiene tres exigencias:

- **Consistencia.** Un plan confirmado tiene que estar en los dos sitios antes de darse por guardado. DIS-2 pide relevar un nodo «sin perder los planes vigentes».
- **Relevo sin intervención.** Si cae un sitio, la base sigue en el otro dentro de los 5 min de DIS-2.
- **Consultas geográficas.** Para PER-2 hay que resolver qué esquinas toca el recorrido de una ambulancia.

El volumen es chico: unas 3.900 esquinas y pocos operadores. No hay que escalar escrituras.

#### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Motor | PostgreSQL, con la extensión PostGIS para los datos geográficos | CockroachDB: desde el 18/11/2024 no tiene edición *open source*; quedó una sola oferta, con licencia propia, gratuita solo para individuos y empresas chicas [BK]; [DS]. La consigna reprueba lo privativo [FINAL-2026-12-1, p. 1]. YugabyteDB: la base es Apache 2.0 [BL], pero reparte los datos por consenso entre tres nodos, así que el tercer lugar guardaría datos (**conocimiento general, sin verificar**), y resuelve un problema de escala que el sistema no tiene. MariaDB con Galera: es primario–primario, con un costo de sincronización que crece con el cuadrado de los nodos y requisitos adicionales [JC05, pp. 18–19]; su árbitro no guarda datos, pero recibe todo el tráfico de replicación [BM] |
| Topología | Un primario en un sitio y una réplica en el otro. Es el modelo primario–secundario de la clase [JC05, p. 16] | Primario–primario: sirve cuando el cuello de botella son las escrituras [JC05, p. 18], y acá no lo son |
| Relevo | Patroni promueve la réplica si cae el primario. El desempate lo da un cluster de etcd de tres miembros: uno en cada sitio y el tercero en el lugar del testigo. Es la disposición que pide la documentación de Patroni para tolerar la caída de un sitio [BI] | Dos sitios sin tercer voto: la misma documentación dice que ahí el relevo tiene que ser manual, porque un sitio no puede saber el estado del otro [BI] |
| Replicación | Sincrónica entre los dos sitios, en el modo no estricto de Patroni: si la réplica no está, el primario sigue aceptando escrituras, sin garantía de replicación [BJ] | Asincrónica: al relevar se puede perder un plan ya confirmado, en contra de DIS-2. Sincrónica estricta: sin réplica, el primario deja en espera todas las escrituras hasta que vuelve una [BJ], así que la caída de un sitio impediría cambiar planes |
| Lógica | La lógica va en los servicios, no en la base: no hay procedimientos almacenados | Lógica dentro de la base: la clase la da como práctica en desuso, con problemas de versionado, *rollback* y despliegue gradual [JC05, p. 8] |

#### Por qué

- **Es el modelo más soportado, y alcanza.** La clase del jefe de cátedra describe primario–secundario como el modelo más ampliamente soportado, en el que los secundarios eligen un nuevo primario si el primero falla [JC05, p. 16]. Primario–primario es para escalar escrituras, y trae límites de tamaño y requisitos adicionales [JC05, pp. 18–19].
- **El tercer voto no guarda datos del sistema.** El miembro de etcd del tercer lugar guarda solo el estado del cluster: quién es el primario. Coincide con el testigo «que solo vota» de la decisión 11, a diferencia del tercer nodo de RabbitMQ de la 12.1. **Inferencia.**
- **Consistencia para elegir al primario, disponibilidad para replicar.** Es otra aplicación del teorema CAP [JC05, p. 21]. Ante una partición, solo el lado que conserva la mayoría de etcd puede tener primario, así que nunca hay dos (**conocimiento general, sin verificar**). En cambio, si se pierde la réplica, el primario sigue aceptando escrituras [BJ]. **Inferencia.**
- **Cumple DIS-2 sin perder planes.** Mientras los dos sitios están en pie, un plan confirmado está en los dos. Si cae el sitio del primario, la réplica promovida ya lo tiene. **Inferencia.**
- **Son datos relacionales.** Planes, esquinas, zonas, usuarios y roles se relacionan entre sí y necesitan reglas de integridad. Es el uso que la clase da a las bases relacionales transaccionales [JC05, p. 9].
- **Licencias.** PostGIS va bajo GPL versión 2 o posterior, Patroni bajo MIT y etcd bajo Apache 2.0 [DX]; los tres se instalan y operan por cuenta propia. Que PostgreSQL es *open source* es **conocimiento general, sin verificar**.

#### Riesgos que asume

| Riesgo | Qué pasa | Cómo se acota |
|---|---|---|
| Ventana sin réplica | Mientras un sitio está caído, lo que se confirma queda en un solo sitio. Si ese sitio también falla antes de que vuelva el otro, se pierde | Es una segunda falla. Se respalda con copias y archivo continuo del registro de transacciones en el almacenamiento de objetos de la [12.3c](#123c-almacenamiento-de-clips), y una alarma avisa que la base opera sin réplica |
| Corte al cambiar de primario | Durante el relevo, que tarda decenas de segundos (**conocimiento general, sin verificar**), nadie puede escribir | Está lejos de los 5 min de DIS-2. Los servicios reintentan, y lo urgente no depende de la base (ver «Consecuencias») |
| Segundo sistema de consenso | etcd se suma al consenso de RabbitMQ. Son dos mecanismos para operar y monitorear | La [12.4](#124-plataforma-de-despliegue-del-centro) descartó compartir el etcd de Kubernetes: con un cluster por sitio, no cruza sitios. Todos los mecanismos siguen el mismo esquema y se instalan con Ansible desde el mismo repositorio |

#### Consecuencias

- **La prioridad de emergencia no consulta la base en caliente.** El servicio de prioridad mantiene en memoria las esquinas y sus ubicaciones, y las refresca cuando cambian. Así los 5 s de PER-2 no dependen de un relevo de la base. Además, la esquina resuelve sola el pedido por radio (decisión 8). **Inferencia.**
- **El optimizador tampoco.** Lee los planes al arrancar y recibe los cambios como eventos. Un relevo de la base frena los cambios de planes, no la optimización. **Inferencia.**
- **Encontrar al primario.** Después de un relevo, los servicios tienen que conectarse al primario nuevo. La [12.4](#124-plataforma-de-despliegue-del-centro) lo resuelve con la lista de nodos del cliente de PostgreSQL y la opción `target_session_attrs=read-write`.
- **Lecturas en la réplica.** Las consultas pesadas de la consola pueden ir a la réplica, que atiende lecturas en forma independiente [JC05, p. 16].
- **Latencia.** Cada confirmación espera a la réplica del otro sitio. Dentro de la ciudad es del orden de un milisegundo (decisión 11), y el volumen de escrituras es bajo.
- **Cifrado.** La replicación viaja por el túnel cifrado entre sitios, y los discos van cifrados (decisión 11).
- **Qué no guarda.** El historial de conteos y eventos va a la base de telemetría (12.3b), y los clips, a su propio almacenamiento (12.3c). Desde la [12.8](#128-observabilidad-identidad-y-secretos), tampoco los usuarios ni sus roles: los administra Keycloak, en una base aparte, y la auditoría guarda solo el identificador de cada persona (revisado el 9/12).

#### Qué queda pendiente

1. ~~**Confirmación del grupo.**~~ El grupo la confirmó el 9/12.
2. ~~**Abrir las fuentes.**~~ Resuelto el 9/12: se leyeron las de Patroni, CockroachDB, YugabyteDB y Galera, y las licencias de PostGIS, Patroni y etcd. Falta la de PostgreSQL.
3. **Nodos por sitio.** Resuelto en la [12.4](#124-plataforma-de-despliegue-del-centro): dos por sitio. Queda verificar cómo se asegura que la réplica sincrónica esté en el otro sitio.
4. ~~**Punto de entrada al primario.**~~ Resuelto en la [12.4](#124-plataforma-de-despliegue-del-centro).
5. ~~**Copias de respaldo.**~~ Resuelto el 9/12 en [Copia fuera de los dos sitios](#copia-fuera-de-los-dos-sitios), en la 12.3c: una tercera copia en la ASI y una restauración de prueba por mes.
6. **Tiempo de relevo.** Medirlo o tomarlo de la documentación de Patroni, para poner un número en el informe.

### 12.3b Base de telemetría

Franco la decidió el 8/12. Las fuentes se abrieron el 9/12, salvo las marcadas «(resumen)». **El grupo la confirmó el 9/12.**

Es el historial de conteos y eventos de las esquinas. Lo usan los reportes, la calibración del algoritmo, la comparación del modo sombra y el simulador (decisión 10), y la investigación de incidentes. Se distingue de la base transaccional por dos rasgos:

- **Mucho volumen, y solo se agrega.** Con un mensaje por segundo por esquina (supuesto), son unos 340 millones de filas por día. Una fila nunca se modifica, y las consultas son por rangos de tiempo.
- **No está en el camino crítico.** El optimizador lee de los *streams* de RabbitMQ, no de esta base. Y los *streams* conservan días de mensajes (12.2), así que si la base se cae, después se pone al día.

#### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Motor | ClickHouse, una base columnar con licencia Apache 2.0 [BR] | TimescaleDB: los agregados continuos y el almacenamiento columnar están bajo una licencia propia que prohíbe ofrecerla como servicio; la edición Apache no los trae [BN]. Que esa licencia no es *open source* es **Inferencia**. InfluxDB 3 Core: tiene licencia libre, pero es de un solo nodo; la alta disponibilidad está en la edición paga [BO]; [DT]. Solo PostgreSQL: con el cargador propio, escribir en PostgreSQL costaría lo mismo y se ahorraría Keeper, pero sin compresión el crudo ocupa del orden de terabytes por año, y un reporte de meses recorre fila por fila miles de millones de filas (**conocimiento general, sin verificar**). Tampoco podría ser el cluster de la [12.3a](#123a-base-de-datos-transaccional): los reportes competirían con el guardado de los planes [JC05, pp. 9–10] |
| Qué se guarda | El dato crudo: cada conteo y cada evento, tal como lo publicó la esquina, y los parámetros que publicó el centro (revisado el 9/12). No se guardan agregados precalculados; los totales se calculan al consultar | Guardar solo agregados por minuto: ocupa mucho menos, pero lo que se descarta no se recupera. Guardar el crudo y además agregados: son dos versiones del mismo dato, que hay que mantener iguales |
| Entrada | Un cargador propio lee los *streams* de la 12.2, inserta en la tabla final, sin agregar, lotes de un rango fijo de offsets, y recién entonces guarda en el broker hasta dónde leyó [FQ]. Si ClickHouse no responde, deja de avanzar y retoma desde ahí | El motor de tablas RabbitMQ de ClickHouse: lee cada mensaje una sola vez y su documentación no menciona los *streams* [FS], así que leería de colas propias, sin relectura, que crecerían en el cluster de las esquinas si ClickHouse se cae. **Inferencia** |
| Dos sitios | Una réplica en cada sitio, con replicación asincrónica. La inserción se confirma con una sola réplica [BP]. El coordinador, ClickHouse Keeper, tiene tres nodos: uno por sitio y el tercero en el lugar del testigo, que solo desempata, como en el ejemplo de la documentación [BS] | Exigir la confirmación de las dos réplicas: con un sitio caído se frena la ingesta. No hace falta, porque lo que se pierda se vuelve a leer de los *streams* |

#### Por qué

- **Es la categoría de la clase para este uso.** Una base columnar guarda los datos ordenados por columna: las búsquedas y las proyecciones sobre pocas columnas son más rápidas, y cuestan más las escrituras y las consultas de muchas columnas [JC05, p. 32]. La telemetría se consulta así: pocas columnas, sobre rangos largos de tiempo.
- **Lo analítico se separa de lo transaccional.** La clase distingue las bases transaccionales de las de uso analítico, que guardan grandes volúmenes históricos y solo reciben agregados de filas [JC05, pp. 9–10]. Separarlas evita que un reporte pesado compita con el guardado de un plan. **Inferencia.**
- **El crudo no cierra ninguna puerta.** De un agregado no se puede volver al dato original. La recalibración del algoritmo, la comparación del modo sombra y una nueva corrida del simulador necesitan los mismos datos que vio el algoritmo en su momento (decisión 10). La investigación de un incidente necesita el evento exacto, no un promedio. **Inferencia.**
- **No repite a otro sistema.** La 12.2 sacó Kafka para operar un sistema menos, y el mismo criterio se podría aplicar a ClickHouse y a Keeper. No se aplica porque Kafka repetía lo que los *streams* de RabbitMQ ya hacían, mientras que ClickHouse no repite a PostgreSQL: PostgreSQL no resuelve consultas analíticas sobre este volumen. Perder el motor de tablas Kafka le quitó a ClickHouse una comodidad, la entrada sin código propio, pero no ninguno de los motivos de esta lista. **Inferencia.**
- **Una sola versión del dato.** Sin agregados guardados, no hay dos tablas que puedan contradecirse ni un proceso que las mantenga iguales. **Inferencia.**
- **Se aparta de la clase en un punto, a propósito.** La clase dice que en una base analítica se precalculan las agregaciones posibles [JC05, p. 10]. El grupo no lo hace: la compresión columnar vuelve pagable guardar el crudo, y precalcular exige saber de antemano qué se va a preguntar. **Inferencia.**
- **Disponibilidad antes que consistencia.** Es otra aplicación del teorema CAP [JC05, p. 21]: una réplica atrasada unos segundos no afecta a un reporte. Por eso la replicación es asincrónica.
- **Todas las réplicas aceptan inserciones, sin el problema del primario–primario.** En términos de la clase es primario–primario [JC05, p. 18]. El problema que la clase marca es la concurrencia sobre los mismos datos. Acá no aparece: las filas solo se agregan, nunca se modifican, y son dos réplicas. **Inferencia.**
- **El tercer voto no guarda telemetría.** El nodo de Keeper del tercer lugar guarda los metadatos de la replicación. Coincide con el testigo de la decisión 11. **Conocimiento general, sin verificar.**

#### Riesgos que asume

| Riesgo | Qué pasa | Cómo se acota |
|---|---|---|
| Consultas largas sobre el crudo | Un reporte de meses recorre miles de millones de filas | La tabla se particiona por día y se ordena por esquina y hora. Si no alcanza, se agregan vistas derivadas del crudo: como el crudo sigue guardado, se pueden crear y borrar sin perder nada |
| Volumen | El tamaño depende de un supuesto: un mensaje por segundo por esquina | Medirlo en el piloto y fijar con ese número cuánto tiempo se conserva el crudo |
| Pérdida al caer un sitio | Una inserción confirmada por una sola réplica se pierde si ese sitio cae antes de replicarla [BP] | El cargador vuelve a leer los *streams* desde antes de la caída. Su retención tiene que cubrir la caída más larga que se quiera tolerar |
| Tercer sistema de consenso | Keeper se suma a los de RabbitMQ y etcd | Todos siguen el mismo esquema: uno por sitio y un tercer voto. Se instalan con Ansible, fuera de Kubernetes ([12.4](#124-plataforma-de-despliegue-del-centro)) |

#### Consecuencias

- **Repetidos.** El cargador entrega al menos una vez: si cae entre insertar y guardar hasta dónde leyó, repite filas. Para que el reintento no las duplique, arma cada lote con un rango fijo de offsets del *stream*, no con un tiempo de espera: el lote que repite es idéntico al primero, con las mismas filas en el mismo orden, y ClickHouse escribe una sola vez los bloques idénticos, sin importar a qué réplica llegue el reintento [BP]. Como respaldo, cada mensaje ya lleva el identificador de la esquina y un número de secuencia (12.2), y con esa clave se descarta lo que se escape. Cuántos bloques recientes recuerda ClickHouse para comparar no se verificó. **Inferencia.**
- **Escritura a disco.** La documentación de los motores de integración advierte que una fila ya insertada se puede perder si se descarta la caché del sistema operativo antes de escribirla a disco, y recomienda activar `fsync_after_insert` en la tabla final [BQ]; [FS]. Eso achica la ventana de pérdida, pero no la elimina; lo que se pierda se vuelve a leer de los *streams*.
- **Quién lee.** La consola, los reportes, la calibración y el simulador leen de ClickHouse. El optimizador en vivo sigue leyendo de los *streams*.
- **Datos de las esquinas.** Para agrupar por zona o por avenida, ClickHouse necesita una copia de la tabla de esquinas de la base transaccional. Hay que definir cómo se actualiza.
- **Cifrado.** La replicación viaja por el túnel cifrado entre sitios, y los discos van cifrados (decisión 11).
- **Privacidad.** Son conteos y eventos, sin imágenes ni patentes (decisión 7), así que guardar el crudo no suma datos personales. **Inferencia.**

#### Qué queda pendiente

1. ~~**Confirmación del grupo.**~~ El grupo la confirmó el 9/12.
2. ~~**Abrir las fuentes.**~~ Resuelto el 9/12: se leyeron todas.
3. **Retención del crudo.** Cuánto tiempo se conserva, y si lo más viejo pasa al almacenamiento de objetos de la [12.3c](#123c-almacenamiento-de-clips). Depende del volumen medido.
4. **Esquema.** Columnas, partición y orden de la tabla, junto con el formato de mensajes de la decisión 6.
5. **Descarte de repetidos.** El primer filtro son los lotes por rango de offsets (ver «Consecuencias»). Falta verificar cuántos bloques recuerda ClickHouse y elegir el mecanismo de respaldo que elimina repetidos por esquina y secuencia.
6. **Copia de la tabla de esquinas** desde la base transaccional.

### 12.3c Almacenamiento de clips

Franco la decidió el 8/12. Las fuentes se abrieron el 9/12, salvo las marcadas «(resumen)». **El grupo la confirmó el 9/12.** Resuelve el almacenamiento de clips que dejó pendiente la [decisión 7](#decisión-7-cámaras).

Son los clips que la esquina preserva cuando detecta un incidente o cuando un operador lo pide (decisión 7). El volumen es chico, pero la Ley 2602 de la Ciudad impone tres exigencias:

- **Borrado a los 60 días corridos,** salvo que el clip esté vinculado a una infracción, una investigación o un procedimiento abierto [X, art. 9].
- **Retención de los clips vinculados,** sin que nadie pueda borrarlos ni alterarlos mientras dure el procedimiento. **Inferencia** a partir de [X, art. 9].
- **Acceso restringido.** Solo los ven los funcionarios designados, y no se ceden ni se copian [X, art. 8].

La ley no exige redundancia, inmutabilidad ni un registro de accesos; son decisiones de diseño para cumplirla y para custodiar la evidencia [X, arts. 8 a 10]. Tampoco dependen de la auditabilidad, que el grupo descartó como atributo (decisión 4): las justifican esta restricción legal, la seguridad y la tolerancia a fallos. **Inferencia.**

El mismo almacenamiento recibe las copias de respaldo de la base transaccional (12.3a) y, si hace falta, la telemetría más vieja (12.3b).

#### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Tipo de almacenamiento | Un almacenamiento de objetos replicado en los dos sitios | Un disco o un NAS en un sitio: si se pierde ese sitio, se pierden los 60 días de clips, incluidos los vinculados a un procedimiento, y las copias de respaldo de la 12.3a. El vencimiento y la retención quedan en código propio, y quien accede al disco puede borrar un clip vinculado. **Inferencia** |
| Motor | Ceph, con su puerta de objetos, que es compatible con la API de S3 [BX] | MinIO: era la elección habitual, pero en 2025 la edición comunitaria perdió las funciones de administración de la consola [BT], dejó de publicar binarios, y el 25/4/2026 se archivó el repositorio, sin mantenimiento ni parches de seguridad [BU]; [EB]. SeaweedFS: es Apache 2.0 y más liviano, tiene versionado, bloqueo de objetos y vencimiento, y su replicación de volúmenes entre centros de datos es sincrónica: la escritura no termina hasta que la confirman todas las copias [FU]. Se descarta porque no se repara solo: si falta una copia, el volumen queda de solo lectura hasta que alguien corre `volume.fix.replication` a mano [FU]. Con un sitio caído dejaría de aceptar escrituras (**Inferencia** a partir de esa regla); Ceph sigue en modo degradado y vuelve solo al modo normal [BV]. Garage: está pensado para varios sitios, pero su documentación sigue diciendo que no tiene versionado ni bloqueo de objetos (página de 2022, consultada el 9/12) [BY] |
| Dos sitios | Modo extendido de Ceph: los discos de datos están en los dos sitios, y un monitor de desempate, sin datos, va en el lugar del testigo [BV] | Dos clusters independientes con copia asincrónica: un clip recién subido puede no estar en el otro sitio cuando cae el primero. **Conocimiento general, sin verificar** |
| Borrado a los 60 días | Una regla de ciclo de vida del *bucket* de clips vence cada objeto a los 60 días (`Expiration`) y borra las versiones no vigentes (`NoncurrentVersionExpiration`), porque el *bucket* está versionado. Un clip bloqueado no se borra hasta que se levanta el bloqueo [BX]; [EE] | Un proceso propio que recorra y borre: es código que hay que probar, y si falla, se incumple la ley sin que nadie lo note |
| Clips vinculados | Cuando un clip se vincula a un procedimiento, se le aplica el bloqueo de objetos: no se puede borrar ni sobrescribir hasta que se levanta. El bloqueo exige versionado [BW] | Una marca en la base de datos: quien tiene acceso al almacenamiento podría borrar el clip igual |
| Acceso | Nadie accede al almacenamiento en forma directa. Un servicio del centro verifica el rol del funcionario, registra el acceso en la auditoría de la 12.3a y le entrega un enlace temporal al clip | Credenciales del almacenamiento para cada operador: no queda registro por persona, y la copia no se controla |
| Subida desde la esquina | El centro le da a la esquina un enlace temporal que sirve para subir ese clip y nada más. La esquina abre la conexión, como pide la decisión 6. **Inferencia** | Una credencial fija en cada gabinete: quien compromete un gabinete podría leer o pisar clips de otras esquinas, en contra de SEG-5 |

#### Por qué

- **Es la decisión 11 tal cual.** En el modo extendido, los discos de datos están en exactamente dos sitios, y el monitor del tercero no guarda datos ni recibe conexiones de los discos [BV]. Es el testigo «que solo vota».
- **La ley se cumple con funciones del almacenamiento.** El vencimiento a los 60 días y el bloqueo de los clips vinculados son reglas declaradas, no procesos propios que puedan fallar en silencio. **Inferencia.**
- **Un clip confirmado está en los dos sitios.** Con los dos sitios arriba, cada escritura se guarda en los dos antes de confirmarse, según la documentación en desarrollo; la de Tentacle impide que un grupo de ubicación se active con copias de un solo sitio, para no confirmar escrituras sin redundancia [BV]. Un clip es evidencia y no se puede volver a pedir: la esquina ya lo pisó.
- **Consistencia antes que disponibilidad.** Si se corta el enlace entre los sitios, el monitor de desempate elige uno y el otro deja de atender [BV]. Es la elección contraria a la de la telemetría (12.3b), y a propósito: acá no hay de dónde releer. Mientras tanto, la esquina retiene el clip.
- **La interfaz es un estándar de hecho.** PostgreSQL, ClickHouse y los servicios propios hablan S3. Si mañana se cambia Ceph por otro almacenamiento, los clientes no se tocan. Es el mismo argumento contra el *vendor lock-in* de la decisión 8. **Conocimiento general.**
- **La lección de MinIO.** Una licencia abierta no garantiza que el proyecto se siga manteniendo. Ceph tiene varias empresas detrás y una fundación que lo gobierna (**conocimiento general, sin verificar**), así que no depende de la decisión comercial de una sola.
- **Licencia.** Ceph es LGPL 2.1 o 3.0, a elección [EC].

#### Riesgos que asume

| Riesgo | Qué pasa | Cómo se acota |
|---|---|---|
| Peso operativo | Es la pieza más compleja de operar del centro, para un volumen chico | No está en el camino crítico: si Ceph cae, los semáforos, la optimización y la prioridad siguen, y los clips esperan en las esquinas. El equipo necesita capacitación específica |
| Video que identifica personas | Es el dato más sensible del centro, concentrado en un lugar | Discos cifrados (decisión 11), acceso solo a través del servicio, auditoría por persona y borrado automático a los 60 días |
| Recuperación lenta | Después de un corte entre sitios, la resincronización tarda. La documentación de la versión estable recomienda discos de estado sólido para acortarla [BV] | Usar discos de estado sólido; el volumen chico lo permite |
| Cuarto mecanismo de consenso | Los monitores de Ceph se suman a RabbitMQ, etcd y ClickHouse Keeper | Todos siguen el mismo esquema: los dos sitios y un tercer voto. Se instalan con Ansible, fuera de Kubernetes ([12.4](#124-plataforma-de-despliegue-del-centro)) |

#### Consecuencias

- **La esquina retiene el clip hasta la confirmación.** Un clip preservado sale del búfer circular y queda en la esquina hasta que el centro confirma que lo guardó. Si el almacenamiento no responde, reintenta.
- **Los metadatos van a PostgreSQL.** De cada clip se guarda la esquina, la hora, el motivo, quién lo pidió y si está vinculado a un procedimiento. Ahí queda también el registro de accesos.
- **Tamaño.** Un incidente con cuatro cámaras, 15 min y 2 Mbps por cámara ocupa unos 900 MB. Con 100 incidentes por día (supuesto), son unos 90 GB por día y unos 5,4 TB en los 60 días. El modo extendido guarda cuatro copias, dos por sitio [BV]: unos 22 TB de disco.
- **Monitores.** La documentación describe dos monitores en cada sitio y uno de desempate en el tercero [BV].
- **Cuatro usos, cuatro *buckets*.** Clips, clips de consulta (12.7), copias de respaldo y telemetría vieja van separados, cada uno con sus permisos y su regla de vencimiento.
- **Red de campo.** El firewall de la decisión 6 suma la subida de clips hacia la puerta de objetos. La decisión 7 ya lo preveía.

#### Copia fuera de los dos sitios

Francisco la decidió el 9/12. **El grupo la confirmó el 9/12.** Resuelve el pendiente 6 de esta sección y el 5 de la [12.3a](#123a-base-de-datos-transaccional). Una réplica no es un respaldo: el modo extendido copia a los dos sitios también un borrado, un error de administración o un *ransomware*, y quien tome el centro con permisos de administrador alcanza las dos copias. **Conocimiento general.**

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Qué se respalda | PostgreSQL, que incluye los usuarios de Keycloak y la auditoría (12.3a, 12.8); las instantáneas de OpenBao (12.8), y los repositorios de Git, que con GitOps guardan toda la configuración (12.4, 12.10) | ClickHouse: se reconstruye en parte desde los *streams*, y su historial es el dato más voluminoso. Los clips: la Ley 2602 los borra a los 60 días, y los vinculados ya quedan bloqueados |
| Primera copia | En el *bucket* de respaldo de Ceph, versionado y con bloqueo en modo *compliance*, que nadie levanta, ni el administrador [BW] | — |
| Tercera copia | Todo pasa primero por el *bucket* de respaldo: PostgreSQL con pgBackRest (12.10). Un servidor de respaldo en un centro de datos de la ASI, que ya custodia las raíces fuera de línea (decisión 11). Ese servidor **trae** las copias desde el centro y las guarda inmutables: las credenciales del centro no pueden borrarlas | Solo el bloqueo en Ceph: no cubre una falla del propio Ceph ni un error de configuración del cluster. Cintas o discos llevados a otro lugar cada semana: es manual, lento para restaurar y pierde hasta una semana. Un almacenamiento de objetos de una nube pública: es un servicio gestionado, que la consigna reprueba [FINAL-2026-12-1, p. 1] |
| Prueba | Una restauración automática por mes en el entorno de pruebas, que verifica que la copia levanta y que los datos están completos. Se suma a la prueba anual de caída de un sitio de la 12.10 | Probar solo cuando hace falta restaurar |

- **Otro organismo custodia lo que no se puede reconstruir.** Es el criterio de la decisión 11 con las raíces, extendido a los datos. Quien tome el centro no alcanza la tercera copia. **Inferencia.**
- **Traer en vez de enviar** hace que una credencial robada del centro no sirva para borrar las copias. **Inferencia.**
- **Riesgo que asume:** suma un servidor y un acuerdo con la ASI, y concentra en ese organismo la custodia de las raíces y de los datos. Los dos van en lugares y con permisos distintos dentro de la ASI. **Inferencia.**

#### Qué queda pendiente

1. ~~**Confirmación del grupo.**~~ El grupo la confirmó el 9/12.
2. ~~**Abrir las fuentes.**~~ Resuelto el 9/12: el repositorio de MinIO confirma las fechas, y Ceph va bajo LGPL 2.1 o 3 [EC].
3. ~~**Vencimiento y bloqueo juntos.**~~ Resuelto el 9/12: el bloqueo exige versionado, y un clip bloqueado no se borra por vencimiento [BW]; [EE]. La regla necesita `Expiration` y `NoncurrentVersionExpiration`. La referencia de Ceph y su blog no coinciden en si el bloqueo se puede habilitar después de crear el *bucket* [EF]; [BW]: crear el *bucket* de clips con el bloqueo habilitado evita la duda.
4. **Quién levanta un bloqueo.** El bloqueo tiene un modo que pueden levantar los usuarios con un permiso especial y otro que nadie puede, ni el administrador [BW]. Hay que elegir cuál, y quién tiene el permiso.
5. **Cifrado en el servidor.** La puerta de objetos soporta SSE-KMS con Vault o KMIP, y SSE-S3 solo con Vault [EF]; OpenBao no aparece en la documentación de Ceph. Falta decidir si conviene sumarlo al cifrado de discos.
6. ~~**Copia fuera de los dos sitios.**~~ Resuelto el 9/12 en [Copia fuera de los dos sitios](#copia-fuera-de-los-dos-sitios).
7. **Tamaño real.** Los 100 incidentes por día son un supuesto.

### 12.4 Plataforma de despliegue del centro

Andrés la decidió el 9/12. Las fuentes se abrieron el 9/12, salvo las marcadas «(resumen)». Francisco la confirmó el 9/12. Resuelve el punto de entrada al primario y los nodos por sitio de la [12.3a](#123a-base-de-datos-transaccional), la replicación de los lectores de la [12.2](#122-bus-interno-del-centro), y cómo se operan juntos los mecanismos de consenso.

En el centro corren dos clases de software:

- **Servicios propios, sin estado.** El cargador de ClickHouse (12.3b), el optimizador por zona y el modo sombra (decisión 10), la validación cruzada de SEG-8, el servicio de prioridad (decisión 8), los adaptadores de los controladores viejos (decisión 6) y del navegador, el servicio de clips (12.3c) y la consola de los operadores. Si una instancia muere, otra la reemplaza sin perder nada, porque el estado está en los *streams* o en las bases.
- **Sistemas con estado.** RabbitMQ, PostgreSQL, ClickHouse y Ceph. Cada uno ya tiene su propio cluster repartido entre los dos sitios y el testigo (12.1 a 12.3c).

#### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Servicios propios | Corren en contenedores sobre Kubernetes, con **un cluster independiente en cada sitio**. Los dos clusters reciben los mismos manifiestos | Un cluster estirado entre los dos sitios, con un nodo de control en el testigo: es un solo dominio de falla, de modo que una actualización mala o un plano de control roto afecta a los dos sitios. Además, el testigo guardaría el estado del cluster, secretos incluidos, y dejaría de ser un equipo que solo vota. Sin orquestador, con máquinas virtuales y servicios del sistema: los reinicios, las réplicas y los despliegues graduales quedarían a mano |
| Sistemas con estado | Fuera de Kubernetes, en servidores dedicados con discos locales. Se instalan y se configuran con Ansible, desde el mismo repositorio Git | Todo dentro de Kubernetes, con operadores como el de RabbitMQ, CloudNativePG o Rook: obliga a usar el cluster estirado, apila el consenso del cluster sobre el de cada sistema y reabre la 12.3a, porque CloudNativePG reemplaza a Patroni. **Conocimiento general, sin verificar** |
| Distribución | RKE2, que está pensada para estar endurecida por defecto contra el estándar CIS [CA] y tiene licencia Apache 2.0 [CF] | kubeadm: es el Kubernetes sin agregados, y el endurecimiento queda a cargo del equipo. Talos: su sistema operativo inmutable suma un modelo de operación más. **Conocimiento general.** Nomad: desde la versión 1.7.0 tiene licencia BSL [CB], que no es *open source* (**conocimiento general**). OpenShift: se paga por suscripción. **Conocimiento general, sin verificar** |
| Tamaño de cada cluster | Tres nodos de control y al menos tres de trabajo por sitio | Un solo nodo de control: si se cae, el sitio no puede reemplazar contenedores |
| Despliegue | GitOps: una instancia de Argo CD en cada cluster lee el repositorio y aplica los cambios [CE]. Un cambio llega primero a un sitio y, si anda, al otro | Una sola instancia de Argo CD que maneje los dos clusters: si cae su sitio, el otro no puede desplegar. Desplegar a mano con `kubectl`: no queda registro de qué corre en cada sitio |
| Imágenes | Un registro de imágenes propio en cada sitio, Harbor, replicado entre los dos. Los clusters solo bajan imágenes de ahí. **Conocimiento general, sin verificar** | Bajar de registros públicos: un despliegue dependería de Internet y de un tercero |
| Entrada al primario de PostgreSQL | Los servicios se conectan con la lista de los nodos de PostgreSQL y la opción `target_session_attrs=read-write`: el cliente prueba en orden y solo se queda con el que acepta escrituras [CC]. Hay un nombre por servidor, porque si un nombre resuelve a varias direcciones, libpq puede no probarlas todas [DU] | Un HAProxy por sitio que consulte a Patroni: es un componente más, que también hay que replicar. Una IP virtual: no cruza entre dos centros de datos. **Conocimiento general** |
| Nodos de PostgreSQL | Dos por sitio. Una falla de servidor se resuelve dentro del sitio, y una falla de sitio, en el otro | Uno por sitio: cualquier falla del primario cambia de sitio |
| etcd de Patroni | Queda el suyo, de tres miembros, como dice la 12.3a | Usar el etcd de Kubernetes: con un cluster por sitio, ese etcd no cruza sitios y no puede desempatar entre ellos. Además, se recomienda no darle a etcd otras cargas (resumen) [CD] |

#### Por qué

- **Un sitio, un dominio de falla.** Es el argumento con que el grupo descartó el nodo regional en la decisión 5: un despliegue defectuoso falla igual en todos los lugares que comparten el software. Con dos clusters, un error de configuración o una actualización de Kubernetes que sale mal se detecta en el primer sitio, mientras el otro sigue atendiendo. **Inferencia.**
- **El relevo entre sitios no depende de Kubernetes.** Ya lo resuelven el consumidor activo único de los *streams* (12.2) y Patroni (12.3a). Si cae un sitio, las instancias del otro toman los *streams* y la base, y Kubernetes solo tiene que mantener vivas las instancias de su propio sitio. **Inferencia.**
- **Kubernetes asegura la cantidad de instancias.** La clase lo presenta como lo que simplifica la gestión de contenedores: decide dónde corre cada uno y asegura que siempre esté la cantidad deseada [JC06, p. 43]. Eso cubre las fallas de servidor dentro de un sitio sin intervención, como pide DIS-2.
- **El testigo sigue siendo testigo.** Solo aloja votos: un miembro de etcd, un ClickHouse Keeper y un monitor de Ceph. La excepción es el nodo de RabbitMQ de la 12.1, que guarda colas y *streams*. Ningún estado de Kubernetes sale de los sitios. **Inferencia.**
- **Los sistemas con estado ya tienen su replicación.** Ponerlos dentro de Kubernetes sumaría una capa de consenso arriba de la que ya trae cada uno. Afuera, cada sistema usa discos locales y se opera con su documentación. Es lo que hizo la resolución de ejemplo [RES-FINAL-2026-07-2E].
- **Seguridad primero.** RKE2 parte endurecido contra el estándar CIS [CA], y la seguridad encabeza el orden de atributos. El registro propio acota qué código entra al centro. **Inferencia.**
- **Ayuda a MAN-1.** Un algoritmo nuevo es una imagen y un cambio en Git. Se despliega en un sitio, se observa y pasa al otro, sin tocar la ingesta ni los controladores. **Inferencia.**

#### Trade-off que se acepta

El grupo opera dos modelos: Kubernetes para los servicios propios y Ansible para los sistemas con estado, y además dos clusters en lugar de uno. Lo acepta a cambio de que ningún error de plataforma alcance a los dos sitios a la vez, y de que el testigo no guarde estado.

#### Riesgos que asume

| Riesgo | Qué pasa | Cómo se acota |
|---|---|---|
| Sitios que divergen | Los dos clusters quedan con versiones distintas por más tiempo del previsto | Argo CD muestra en cada sitio qué difiere del repositorio, y una alarma avisa si un sitio queda atrás. **Inferencia** |
| Réplica sincrónica en el mismo sitio | Con dos nodos de PostgreSQL por sitio, la réplica que confirma puede ser la del mismo sitio. Si cae ese sitio, se pierde lo último confirmado | Hay que configurar Patroni para que toda confirmación incluya un nodo del otro sitio. Falta verificar cómo (ver pendientes) |
| Conocimiento | Kubernetes, Ansible y cuatro sistemas con consenso piden un equipo capacitado | El grupo ya operó contenedores en el TPIF. Todos los sistemas con estado siguen el mismo esquema: los dos sitios y un tercer voto |

#### Consecuencias

- **Instancias en los dos sitios.** Cada servicio propio corre con al menos dos instancias por sitio. Los que leen de los *streams*, como el optimizador o la validación cruzada, usan el consumidor activo único con el mismo nombre en los dos sitios: lee una instancia por *stream* o por partición, y si cae su sitio, toma el lugar una del otro [FP]. **Inferencia.**
- **Servicio de prioridad.** Corre en los dos sitios. La central de despacho conoce las direcciones de los dos y, si una no responde, prueba la otra. Cada pedido lleva un identificador, así que la esquina descarta los repetidos. **Inferencia.**
- **Entrada desde afuera.** Cada sitio publica sus servicios en sus propias direcciones, detrás de un balanceador. La consola, la central de despacho y el adaptador del navegador conocen las de los dos sitios. **Inferencia.**
- **Lenguajes.** Los contenedores no imponen un lenguaje: la 12.6 queda libre, salvo que el relevo por zona de los *streams* está documentado para Java (12.2).
- **Secretos e identidad.** Cómo reciben los contenedores sus certificados y claves queda para la 12.8.
- **Vista física.** Cada sitio tiene seis servidores de Kubernetes, más los de RabbitMQ, PostgreSQL, ClickHouse y Ceph. El testigo, uno o dos servidores chicos. El número exacto sale de la vista física.

#### Qué queda pendiente

1. ~~**Confirmación del grupo.**~~ Francisco la confirmó el 9/12.
2. ~~**Abrir las fuentes.**~~ Resuelto el 9/12: RKE2, Argo CD y Harbor van bajo Apache 2.0 [CF]; [CE]; [DM], y la página de libpq se leyó [CC].
3. **Réplica sincrónica en el otro sitio.** Patroni no tiene ninguna opción para agrupar nodos por sitio [DY]. Con dos nodos por sitio, `synchronous_mode: quorum` y `synchronous_node_count: 2`, el primario espera a dos de sus tres réplicas, y como solo una es de su sitio, cada confirmación incluye al menos una del otro, esté donde esté el primario. **Inferencia.** Si cae el otro sitio, en el modo no estricto Patroni baja la cantidad solo y el primario confirma con la réplica local: se pierde la garantía mientras el sitio no vuelve. Falta verificar qué hace el modo estricto en ese caso, y no dejar activo `maximum_lag_on_syncnode` sin revisarlo, porque puede sacar del conjunto a una réplica remota atrasada.
4. **Sistema operativo** de los servidores.
5. ~~**Firma de imágenes.**~~ Resuelto en la [12.10](#1210-metodologías-y-procesos): los clusters solo aceptan imágenes firmadas por el pipeline.
6. **Copias del estado de cada cluster.** Cada cuánto se respalda el etcd de cada sitio y a dónde va. El almacenamiento de objetos de la 12.3c es el candidato.

### 12.5 Software y hardware de la esquina

Andrés la decidió el 9/12. Las fuentes se abrieron el 9/12, salvo las marcadas «(resumen)». Francisco la confirmó el 9/12. Resuelve el *runtime* de los modelos y el hardware del gabinete que dejó pendientes la [decisión 7](#decisión-7-cámaras).

Lo que hay en el gabinete ya lo fijaron otras decisiones: la unidad de vía V2X (decisión 8), el receptor satelital, el reloj local y la batería (decisión 9), el módem celular (decisión 6) y la computadora de video (decisión 7). Esa computadora va separada del controlador, porque con batería se apaga y el controlador sigue (decisión 9). El monitor de conflictos es hardware que se compra (SEG-2).

Faltaba decidir de quién es el software del controlador. Ahí viven casi todos los escenarios de la esquina: el control con los bucles sin el centro (TOL-1), el rechazo de verdes en conflicto (SEG-1), la transición de prioridad (PER-1, SEG-3), la vuelta gradual al plan central (TOL-3), el registro de 24 h (CON-4), el *watchdog* (CON-2), la actualización con vuelta atrás (CON-3) y la corrección en dos semanas (MAN-3).

#### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Controlador | Hardware según la norma ATC 5201: una placa con Linux, enchufada en un módulo de entradas y salidas [CG]. Se compra por licitación, y lo venden varios fabricantes [CI] | Controlador cerrado de fabricante que hable el formato de la Ciudad: habría un software distinto por cada fabricante que gane una licitación, MAN-3 dependería de todos ellos y TOL-1 se reduciría a «lo hace el fabricante», cuando la consigna pide detallar los puntos críticos [FINAL-2026-12-1, p. 1]. Una sola computadora para todo: una falla del video arrastraría al control, y con batería no se podría apagar solo el video, como pide la decisión 9 |
| Software de control | Una aplicación de la Ciudad, igual en todas las esquinas nuevas, que usa la interfaz de la norma ATC 5401. Esa interfaz permite que una aplicación corra en cualquier controlador ATC, sin importar el fabricante [CH] | La aplicación de control del fabricante: es el mismo *lock-in* de la opción cerrada, con hardware abierto |
| Seguridad | El monitor de conflictos es hardware certificado e independiente de la aplicación. Si aparecen dos verdes en conflicto o la aplicación deja de dar señales de vida, pasa la esquina a amarillo intermitente (SEG-2); el color del intermitente se programa por canal. La señal de vida es una salida que la interfaz ATC 5401 solo hace cambiar si todas las aplicaciones lo pidieron, y el monitor falla si no cambia en 1,5 s [CH]; [EO] | Confiar la seguridad a la validación de la aplicación: SEG-1 la exige, pero no alcanza sola |
| Procesos | En el controlador corren procesos separados: la aplicación de control, el agente de enlace con el centro y un Mosquitto local. Si falla el agente o el bus, el control sigue | Todo en un proceso: una falla de comunicaciones podría tirar el control |
| Bus del gabinete | Un Mosquitto de un solo nodo une la aplicación de control, la computadora de video y la unidad de vía. Ahí no hace falta cluster, que era lo que le faltaba para el centro (12.1) | Conexiones directas entre cada par de equipos: cada equipo nuevo obliga a cambiar los demás |
| Registro de 24 h (CON-4) | El agente de enlace guarda cada conteo y cada evento en una base SQLite local, con su número de secuencia, y lo borra cuando el centro confirma que lo recibió | La cola del puente de Mosquitto: tiene un tope de mensajes, 1000 por defecto, y descarta en silencio lo que supera el tope en bytes; la cola persistente en disco que no depende de la memoria es una función paga de la edición Pro de Cedalo [CK]. Perder datos de un corte largo es lo que CON-4 prohíbe |
| Lenguaje | Rust para la aplicación de control y el agente de enlace, con un enlace a las funciones en C de la ATC 5401 [CH] | C o C++: son lo habitual en el sector, pero los errores de memoria que Rust evita son justo los que pueden colgar un controlador. Java o Go: las pausas del recolector de basura no convienen para el tiempo real, y la placa tiene pocos recursos. **Conocimiento general** |
| Actualizaciones (CON-3, MAN-3) | Paquetes firmados por la Ciudad, que la esquina descarga del centro por una conexión que abre ella (decisión 6). La computadora de video usa dos particiones con RAUC: si la versión nueva no se marca como buena, el cargador de arranque agota sus intentos y vuelve a la anterior, configurado para eso [CJ]. En el controlador, la aplicación tiene dos versiones instaladas y un supervisor vuelve a la anterior si la nueva no arranca. El pliego exige lo mismo para el sistema base del fabricante. El centro las distribuye por tandas, empezando por una zona piloto | Actualizar en el lugar, sin copia anterior: una actualización fallida deja la esquina fuera de servicio, en contra de CON-3. Visitar los gabinetes: no cumple las dos semanas de MAN-3 en unas 3.900 esquinas |
| Computadora de video | PC industrial sin ventilador, apta para el calor del gabinete, con un acelerador de inferencia. Los modelos corren en ONNX Runtime, con licencia MIT, u OpenVINO, con licencia Apache 2.0 [EN] | Pilas cerradas de un fabricante de aceleradores: atan cada licitación a ese fabricante. Modelos de Ultralytics: su licencia AGPL alcanza a los modelos entrenados, o hay que pagar una comercial [CL] |

#### Por qué

- **Es el mismo criterio de las decisiones 6, 8 y 10.** El hardware se compra a cualquier fabricante que cumpla una norma, y la lógica es de la Ciudad. La norma ATC existe para eso: separar el hardware del software de aplicación [CH]. **Inferencia.**
- **MAN-3 depende de la Ciudad.** Con una sola aplicación en todas las esquinas, una corrección se escribe una vez y se distribuye por tandas. Con controladores cerrados, cada fabricante tendría su propio ciclo de corrección. **Inferencia.**
- **La seguridad no depende del software propio.** El árbol ya lo planteaba: el monitor de conflictos se especifica y se compra, no se desarrolla. Si la aplicación de la Ciudad falla, lo peor es el amarillo intermitente, no un choque. **Inferencia.**
- **El grupo puede diseñar los puntos críticos.** TOL-1, SEG-1 y PER-1 pasan a ser componentes propios, que se pueden mostrar en UML: los modos de la esquina, la validación de un plan y la transición de prioridad. **Inferencia.**
- **Cada equipo cae solo.** El video, el enlace y el control son procesos o equipos distintos, así que la falla de uno no se lleva a los otros. Es la táctica de aislamiento de TOL-5, aplicada al gabinete. **Inferencia.**
- **Un registro propio para no perder datos.** Con número de secuencia y borrado recién al confirmar, el centro detecta huecos y la esquina reenvía lo que falta. Los mismos números permiten que los lectores del centro descarten repetidos (12.2). **Inferencia.**

#### Riesgos que asume

| Riesgo | Qué pasa | Cómo se acota |
|---|---|---|
| La Ciudad desarrolla software de control | Un error en la aplicación puede dejar una esquina mal sincronizada o en amarillo intermitente | El monitor de conflictos impide los verdes en conflicto. Antes de llegar a la calle, la aplicación pasa por pruebas con el controlador en banco y por el simulador de la decisión 10, y después se despliega por tandas |
| Pocos programadores de Rust y de la norma ATC | Cuesta formar y mantener el equipo | La parte en Rust es chica: el control, la validación y el enlace. El video y el centro no dependen de ese lenguaje. **Inferencia** |
| Diferencias entre fabricantes | Dos controladores que cumplen la norma pueden comportarse distinto en detalles | El pliego exige pasar la suite de validación de la interfaz ATC (API Validation Suite) [CH] y una prueba en banco con la aplicación de la Ciudad antes de aceptar un modelo |
| Placa con pocos recursos | La placa motor puede quedar justa para el control, el agente y el bus | El video va en su propia computadora. Hay que medir el consumo en un controlador real |

#### Consecuencias

- **Cambia el pliego de la decisión 6.** El formato MQTT de la Ciudad lo implementa la aplicación propia, así que el pliego de controladores pide hardware ATC que pase la validación de la ATC 5401, en lugar de pedir que el fabricante implemente el formato. Los controladores viejos siguen con los adaptadores del centro (INT-4).
- **Detección local para TOL-1.** La computadora de video publica sus conteos en el bus del gabinete, y la aplicación de control los usa sin el centro. Si la computadora de video se apaga por batería, el control sigue con los bucles.
- **Prioridad.** La unidad de vía entrega los pedidos de prioridad en el bus del gabinete, y la aplicación de control decide y ejecuta la transición. Quién verifica la firma, la unidad de vía o la aplicación, depende de la interfaz que queda pendiente en la decisión 8.
- **Un servicio de actualizaciones en el centro.** Corre en Kubernetes (12.4), decide las tandas por zona y guarda los paquetes firmados en el almacenamiento de objetos de la 12.3c.
- **Firma de paquetes.** La clave que firma los paquetes queda fuera de los servidores del centro, como la de la autoridad certificante (decisión 11). Si alguien toma el centro, no puede instalar software en las esquinas. **Inferencia.**
- **Lenguajes del centro.** La 12.6 no tiene que coincidir con el de la esquina: se hablan por MQTT con el formato de la Ciudad.

#### Qué queda pendiente

1. ~~**Confirmación del grupo.**~~ Francisco la confirmó el 9/12.
2. ~~**Abrir las fuentes.**~~ Resuelto el 9/12: se leyeron las normas ATC, RAUC va bajo LGPL 2.1 [CJ], ONNX Runtime bajo MIT, OpenVINO bajo Apache 2.0 y Mosquitto bajo EPL 2.0 o EDL 1.0 [EN].
3. ~~**Señal de vida entre la aplicación y el monitor de conflictos.**~~ Resuelto el 9/12 para los gabinetes Caltrans con ATC: la interfaz ATC 5401 hace cambiar una salida de *watchdog* solo si todas las aplicaciones registradas lo pidieron [CH], y el monitor pasa a falla, con el gabinete en intermitente, si esa salida no cambia en 1,5 ± 0,1 s [EO]. Falta el tiempo equivalente en los monitores de NEMA TS 2 y de la ATC 5301, cuyos textos son pagos.
4. **Acelerador de la computadora de video** y su rango de temperatura. Queda para la vista física.
5. **Modelos de video.** Con qué modelos y con qué datos se entrenan, con licencias que permitan usarlos sin pagar ni publicar el sistema.
6. **Recursos de la placa motor.** Medir si alcanzan para el control, el agente y el bus.

### 12.6 Lenguajes y frameworks del centro

Andrés la decidió el 9/12. Las fuentes se abrieron el 9/12, salvo las marcadas «(resumen)». Francisco la confirmó el 9/12.

Son los servicios propios del centro: el cargador de ClickHouse (12.3b), el optimizador por zona y el modo sombra (decisión 10), la validación cruzada de SEG-8, el servicio de prioridad, los adaptadores, el servicio de clips, el de actualizaciones y la consola de los operadores. Dos decisiones anteriores ponen condiciones. La 12.2 se apoya en los *super streams* con consumidor activo único, documentados en el cliente Java de RabbitMQ y en Spring AMQP [FQ]; [FR]. La 12.5 puso la esquina en Rust, y los dos lados tienen que compartir el formato de los mensajes (pendiente 3 de la [decisión 6](#decisión-6-red-de-campo)).

#### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Servicios del centro | Java 25, la versión con soporte extendido vigente (resumen) [CN], con Spring Boot 4, que la admite [CM]. Todos los servicios en el mismo lenguaje | Un lenguaje por servicio (Java para los flujos, Python para el optimizador, Go para el cargador): cuatro lenguajes para mantener sin una ganancia clara, porque Webster es poco cómputo (decisión 10). TypeScript, como los *workers* del TPIF, o Rust, como la esquina: no se verificó que sus clientes de RabbitMQ tengan *super streams* con consumidor activo único, que la 12.2 usa para el relevo por zona. Rust tiene, además, un ecosistema más chico para servicios web. **Conocimiento general** |
| JDK | Eclipse Temurin, una distribución de OpenJDK gratuita para siempre, con licencia GPL 2.0 con la excepción de *classpath* [CO] | El JDK de Oracle: las actualizaciones del JDK 21 publicadas desde octubre de 2026 no cubren la producción comercial sin una suscripción, y las del JDK 25 son gratuitas solo hasta septiembre de 2028 (resumen) [CN] |
| Procesamiento de flujos | Spring AMQP con su soporte de *streams*: publica en los *super streams* y los consume con un consumidor activo por partición [FR]. Las ventanas de un minuto de la validación cruzada son código propio, en memoria (12.2) | Kafka Streams: trae ventanas y joins [FT], pero exige Kafka, que la 12.2 descartó. Un motor de flujos aparte, como Flink: es un cluster más para operar, para un volumen chico. **Conocimiento general** |
| Formato de los mensajes | Protocol Buffers. Los archivos `.proto` son el formato que la Ciudad publica y versiona (decisión 6). Generan el código de Java en el centro y el de Rust en la esquina, con prost, que está en mantenimiento pasivo pero sigue publicando correcciones [CQ]. Una versión nueva solo agrega campos, nunca reutiliza un número de campo y reserva los números y los nombres de los campos borrados [ES] | JSON con JSON Schema: es más legible, pero ocupa más en el enlace celular y no genera el código de los dos lados tan directo. Avro: está más atado al ecosistema de Kafka y a un registro de esquemas. **Conocimiento general** |
| Consola | Aplicación React en TypeScript, servida como archivos estáticos desde Kubernetes (12.4). El mapa usa MapLibre GL JS, con licencia BSD [CR], sobre teselas de OpenStreetMap generadas y servidas desde el centro. Los estados llegan en vivo por WebSocket | Mapbox GL JS: dejó de ser *open source* en diciembre de 2020 [CR]. Google Maps: es un servicio privativo, que la consigna reprueba [FINAL-2026-12-1, p. 1]. Next.js con render en el servidor, como en el TPIF: una consola interna no lo necesita, y suma un servidor de Node que operar |
| Simulación y análisis | Python para los guiones de SUMO (decisión 10) y los análisis fuera de línea. No corre en producción | Escribir esas herramientas en Java: el ecosistema de SUMO y de análisis de datos está en Python. **Conocimiento general** |

#### Por qué

- **El relevo por zona está documentado para Java.** Los *super streams* con consumidor activo único están en el cliente Java de RabbitMQ y en Spring AMQP [FQ]; [FR]. Si se usa Java también en los demás servicios, el centro queda con un solo lenguaje en el *backend*, y cualquiera del equipo puede tocar cualquier servicio. Es mantenibilidad, el séptimo atributo del árbol. **Inferencia.**
- **Es la tecnología de la materia.** La clase da a Spring Framework como ejemplo de aplicación web típica en capas, y describe los servicios que procesan flujos de Kafka como los filtros de un estilo *pipes and filters* [CL08-P, p. 33]. La validación cruzada es un filtro de ese estilo, aunque sus *pipes* sean *streams* de RabbitMQ. La resolución de ejemplo también usó Java con Spring [RES-FINAL-2026-07-2E].
- **Las pausas de la JVM no afectan a los escenarios.** PER-2 da 5 s y PER-4 da 2 s. Un recolector moderno como ZGC pausa del orden de milisegundos. **Conocimiento general, sin verificar.** Lo que no admite pausas está en la esquina, en Rust (12.5).
- **Lo que se comparte con la esquina es el formato, no el lenguaje.** Con Protocol Buffers, los `.proto` son el contrato. Cualquier fabricante o equipo genera su código a partir de ellos, en el lenguaje que quiera. Es lo que pide la decisión 6 para que cada licitación la pueda ganar otro (INT-1, INT-4). **Inferencia.**
- **Un formato binario cabe mejor en el celular.** Los mensajes de Protocol Buffers ocupan menos que el mismo contenido en JSON. **Conocimiento general.**
- **La lección del JDK de Oracle.** Como con MinIO y CockroachDB (12.3a, 12.3c), una licencia gratuita puede cambiar. Temurin lo publica Adoptium, gratis y para siempre [CO], así que no depende de una decisión comercial de Oracle (resumen) [CN]. **Inferencia.**
- **La consola aprovecha el TPIF.** El grupo ya hizo una interfaz en React con TypeScript que recibía eventos en vivo.

#### Riesgos que asume

| Riesgo | Qué pasa | Cómo se acota |
|---|---|---|
| Tres lenguajes en el sistema | Rust en la esquina, Java en el centro y TypeScript en la consola, más Python para las herramientas | Cada uno tiene un lugar claro y una razón: el tiempo real, el cliente de *streams* y el navegador. Python no llega a producción |
| Mensajes binarios | Un mensaje de Protocol Buffers no se lee a simple vista al depurar | Las herramientas de Protocol Buffers lo traducen a texto con el `.proto`. La consola y los registros muestran los mensajes ya decodificados |
| Spring Boot pesa más que otras opciones | Cada servicio usa más memoria y tarda más en arrancar | Los servicios corren siempre, no se crean a pedido. Con unos 3.900 cruces, el centro necesita pocas instancias (12.4). **Inferencia** |

#### Consecuencias

- **El dato crudo es el mensaje de la esquina.** Los *streams* guardan los bytes que publicó la esquina, sin traducirlos, y ClickHouse guarda el dato tal como lo publicó (12.3b). El cargador lo inserta con el formato `ProtobufSingle` [EG].
- **Una carpeta versionada para el formato.** Los `.proto` van en la carpeta `formato/` del monorepo de la 12.10, con versiones propias, que la Ciudad publica y adjunta a cada pliego. El centro y la esquina dependen de una versión publicada, nunca de la carpeta en curso.
- **El formato avanza en dos pasos.** Primero se actualiza el centro, que acepta la versión vieja y la nueva. Después las esquinas, por tandas (12.5). Así conviven versiones durante la renovación gradual de la decisión 1. **Inferencia.**
- **Pruebas e integración continua,** en la 12.10.
- **Identidad de los operadores en la consola,** en la 12.8.

#### Qué queda pendiente

1. ~~**Confirmación del grupo.**~~ Francisco la confirmó el 9/12.
2. ~~**Abrir las fuentes.**~~ Resuelto el 9/12: las reglas de compatibilidad están en la guía oficial de Protocol Buffers [ES], y prost sigue en mantenimiento pasivo, con correcciones [CQ]. Spring Boot 4.0 admite hasta Java 27 [CM]. Las páginas de Oracle rechazaron la lectura, así que [CN] sigue por resumen.
3. ~~**Contenido del formato.**~~ Resuelto el 9/12 en [Tópicos y mensajes](#tópicos-y-mensajes), en la decisión 6.
4. ~~**ClickHouse y Protocol Buffers.**~~ Resuelto el 9/12: ClickHouse lee `ProtobufSingle`, con el `.proto` en el directorio de esquemas del servidor [BQ]; [EG]. Desde la revisión de la 12.2, lo usa el cargador propio.
5. **Teselas del mapa.** Con qué herramienta se generan las teselas de OpenStreetMap y cómo se sirven desde el centro, sin depender de un servicio externo.

### 12.7 Clip a pedido

Andrés la decidió el 9/12, con video en vivo por MediaMTX, SRT y WebRTC, y Francisco confirmó esa versión ese mismo día. Andrés la revisó el 9/12: el video en vivo se reemplaza por un clip corto a pedido. **El grupo confirmó el cambio el 9/12.** Resuelve cómo ve el operador una cámara, que dejó pendiente la [decisión 7](#decisión-7-cámaras).

- **Revisión.** El video en vivo sumaba cuatro piezas nuevas (MediaMTX en los dos sitios, SRT desde la esquina, WebRTC hacia la consola y una clave por sesión), además de una regla UDP en el firewall y tráfico WebRTC desde la sala de operadores, para una función que no está en ningún camino crítico ni en ningún escenario del árbol de utilidad. El caso que la justificaba, confirmar una falla cuando el centro pierde la comunicación con la esquina [P, p. 17], es justo el caso en que el video tampoco llega, porque usa el mismo enlace. Ese caso ya lo cubren el respaldo celular de la decisión 6 y el registro local de CON-4. La Ciudad, además, ya recibe imágenes de más de 2.400 puntos [AC] por otro sistema. **Inferencia.** La investigación de MediaMTX y SRT queda en la sección [Video a pedido](investigacion-scats-y-scoot.md#video-a-pedido) como alternativa analizada.

#### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Qué ve el operador | Un clip de los últimos 2 min de la cámara que elige (supuesto), sacado del búfer de la esquina (decisión 7). Dos minutos alcanzan para ver al menos un ciclo completo del semáforo. **Inferencia** | Video en vivo, la versión anterior de esta decisión: ver la revisión. Una foto: no muestra si las luces cambian, que es lo que el operador quiere confirmar |
| Cómo llega | El servicio de clips de la 12.3c publica la orden por MQTT, con la cámara, la duración y un enlace temporal que sirve para subir ese clip y nada más. La esquina lo recorta del búfer y lo sube a la puerta S3 de Ceph. Es el mismo camino que un clip preservado. **Inferencia** | Un camino propio para el video a pedido: duplica el enlace temporal, la autorización y la auditoría que ya existen para los clips |
| Formato | MP4 con H.264 en baja resolución, del orden de 0,5 a 1 Mbps (supuesto a validar): unos 8 a 15 MB por clip. La computadora de video lo codifica a partir de la cámara (12.5) | La resolución completa de la cámara: unos 2 Mbps por cámara [W], el doble de subida por el celular |
| Dónde se guarda | Un *bucket* de consultas en Ceph, aparte del de clips, que vence a 1 día con la misma regla de ciclo de vida (`Expiration`) [BX]; [EE]. Si el operador ve algo que hay que conservar, lo preserva, y el clip se copia al *bucket* de clips, con sus 60 días (12.3c) | Guardarlo en el *bucket* de clips: amplía el video guardado sin una finalidad, en contra de la intervención mínima de la Ley 2602 [X, art. 2]. No guardarlo: no hay dónde dejarlo mientras el operador lo mira |
| Cómo lo ve | El servicio de clips verifica el rol del operador, registra el acceso en la auditoría de la 12.3a y le entrega un enlace temporal de lectura. La consola de React (12.6) lo reproduce con el reproductor de video del navegador. **Conocimiento general** | WebRTC o HLS: hacen falta para video en vivo, no para un archivo |

#### Por qué

- **El operador conserva la confirmación visual.** Es lo que la decisión 7 no quiso perder al descartar «nunca video en el centro», y lo que hacen hoy los operadores de la Ciudad [P, p. 17]. Con un clip pierde el vivo, pero no la confirmación. **Inferencia.**
- **No suma componentes.** El centro usa Ceph, el servicio de clips y la auditoría de la 12.3c; la esquina ya sabe subir un clip. Lo único nuevo es el *bucket* de consultas y un motivo más en la orden. **Inferencia.**
- **Un archivo tolera mejor el celular que un flujo.** Si se pierden paquetes, la subida tarda más, pero el clip llega entero. La esquina puede subirlo con menor prioridad que los mensajes de control, sin que nadie esté mirando un video cortado. **Inferencia.**
- **La Ley 2602 se cumple con lo que ya existe.** Solo los funcionarios designados ven las imágenes [X, art. 8], cada acceso queda registrado por persona y el clip de consulta se borra solo. **Inferencia.**
- **No es un camino crítico.** Si falla, los semáforos, la optimización y la prioridad siguen, y los clips se preservan igual en la esquina. **Inferencia.**

#### Riesgos que asume

| Riesgo | Qué pasa | Cómo se acota |
|---|---|---|
| Retraso | El operador ve el clip unos segundos después de pedirlo por fibra, y tal vez decenas de segundos por celular (supuesto). No puede seguir un incidente en vivo | Si necesita ver más, pide otro clip. Seguir un incidente en vivo es tarea del sistema de cámaras de seguridad de la Ciudad, no del de semáforos. **Inferencia** |
| Pedidos repetidos | Un operador puede pedir clips uno tras otro para seguir una esquina | Un límite de pedidos por esquina y por operador, y cada pedido queda en la auditoría |
| Video que identifica personas | El *bucket* de consultas guarda video de la vía pública durante un día | El mismo esquema que el de clips: discos cifrados, acceso solo a través del servicio y auditoría por persona (12.3c) |

#### Consecuencias

- **Firewall de la red de campo.** No suma reglas: la subida va por el mismo camino que los clips preservados (12.3c).
- **Mensajes.** La orden de subir un clip lleva un motivo, consulta o preservación, y el enlace temporal. Cabe en el tipo `orden` que ya existe.
- **Tamaño.** Con 2 min a 1 Mbps son unos 15 MB por consulta. Mil consultas por día (supuesto) son unos 15 GB, que el vencimiento borra al día siguiente.
- **Despliegue.** Nada nuevo en Kubernetes (12.4).

#### Qué queda pendiente

1. ~~**Confirmación del grupo** del cambio.~~ El grupo lo confirmó el 9/12.
2. **Bitrate y duración reales.** Medir cuánto tarda la subida por el enlace celular sin afectar los mensajes de control.
3. **Límite de pedidos** por esquina y por operador.
4. **Vencimiento exacto.** Una regla de ciclo de vida vence por días enteros: hay que verificar en Ceph si el clip se borra a las 24 h o al cumplirse el día siguiente. **Conocimiento general, sin verificar.**

### 12.8 Observabilidad, identidad y secretos

Andrés la decidió el 9/12. Las fuentes se abrieron el 9/12, salvo las marcadas «(resumen)». Francisco la confirmó el 9/12. Resuelve tres pendientes: cómo reciben los servicios sus certificados y claves (12.4), la identidad de los operadores en la consola (12.6) y quién emite el certificado de cada esquina (decisión 6). La autoridad certificante de la ASI de la [decisión 11](#decisión-11-alojamiento-del-centro) es solo para los vehículos.

#### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Secretos | OpenBao, en los dos sitios. Guarda las credenciales de las bases y de los brokers, y se las entrega a cada servicio. Es un *fork* de Vault con licencia MPL 2.0, que busca ser compatible con su API cuando es posible [CW] | HashiCorp Vault, que usó la resolución de ejemplo [RES-FINAL-2026-07-2E]: tiene licencia BSL desde agosto de 2023 [CW], así que no es *open source* (**conocimiento general**: la OSI no la aprobó). Secretos de Kubernetes cargados a mano: no rotan, y quedan copiados en cada cluster |
| Autoridad interna | Una raíz X.509 propia, fuera de línea, en el HSM de la ASI, con la misma custodia que la de los vehículos (decisión 11). Debajo, una autoridad intermedia en OpenBao, que emite los certificados de las esquinas y de los servicios del centro | Una raíz en línea en el centro: quien tome el centro podría emitir certificados de esquina. Usar la raíz de los vehículos: los certificados de V2X tienen otro formato, IEEE 1609.2 [EY], y mezclar las dos jerarquías ampliaría lo que se pierde si una se compromete |
| Certificados de las esquinas | Cada equipo genera su clave dentro de su propio chip (TPM) y nunca la saca. El pliego de la 12.5 lo exige para el controlador y la computadora de video. En la instalación, el técnico da de alta el equipo en la consola y recibe un token de un solo uso, con el que el equipo pide su primer certificado. Después lo renueva solo, antes de que venza. **Conocimiento general** | Cargar la clave en fábrica: la clave pasa por manos del fabricante. Un certificado que no vence: un equipo robado sirve hasta que alguien lo revoque |
| Servicios del centro | TLS mutuo entre todos los servicios, con certificados cortos que emite cert-manager, con su emisor Vault [CZ], contra la autoridad de OpenBao, y que se renuevan solos. La documentación de OpenBao propone ese esquema [GG] | Una malla de servicios como Istio: cubre lo mismo con más piezas, para unos diez servicios. Sin TLS adentro del centro: quien entra a la red de un sitio lee todo |
| Operadores | Keycloak, con OpenID Connect y segundo factor obligatorio [CY]. Roles: operador, supervisor, funcionario habilitado para ver video y clips, y administrador. Se federa con el directorio de la Ciudad si existe, para que las altas y bajas de personal lleguen solas | Usuarios propios en la base de la 12.3a: es un sistema de identidad hecho a mano, con su segundo factor y su recuperación de cuentas |
| Instrumentación | OpenTelemetry en todos los servicios, que es el estándar neutral para métricas, registros y trazas [DA] | La biblioteca de un proveedor de monitoreo: ata la instrumentación a ese proveedor |
| Métricas y alertas | Prometheus y Alertmanager en cada sitio [DB]. El Prometheus de cada sitio también vigila al otro, y los Alertmanager de los dos sitios forman un cluster, así que una alerta llega aunque se caiga un sitio entero. **Conocimiento general, sin verificar** | Un solo Prometheus central: cae junto con su sitio, justo cuando más hace falta |
| Registros, trazas y tableros | Loki para los registros, Tempo para las trazas y Grafana para los tableros, en cada sitio y con discos propios. Tienen licencia AGPL desde 2021, aprobada por la OSI [CX] | Llevar los registros a ClickHouse o a Ceph, que ya se operan: si se cae la base, también se pierde la forma de ver por qué se cayó. OpenSearch: es otro motor pesado para un volumen chico. **Conocimiento general** |

#### Por qué

- **Ningún componente del centro puede emitir identidades válidas por su cuenta.** La raíz de los equipos y la de los vehículos están fuera de línea en la ASI. Si alguien toma el centro, se revoca la autoridad intermedia y se emite otra desde la raíz, sin tocar las claves precargadas en las esquinas. Es el mismo criterio de la decisión 11. **Inferencia.**
- **Una clave que no sale del chip no se puede copiar.** Quien roba un gabinete se lleva un equipo cuyo certificado se revoca, pero no puede clonar su identidad en otro equipo. Es lo que pide SEG-5. **Inferencia.**
- **Las licencias ya cambiaron una vez.** Vault pasó a BSL en 2023. La resolución de ejemplo lo eligió como si fuera *open source* [RES-FINAL-2026-07-2E]. OpenBao busca mantener la misma API, cuando es posible, con licencia MPL 2.0 [CW]. **Inferencia.**
- **Los roles de Keycloak alimentan la Ley 2602.** El servicio de clips (12.3c, 12.7) autoriza según el rol del operador, y el registro de auditoría guarda la identidad real de cada persona, no una cuenta compartida. **Inferencia.**
- **La observabilidad no puede caer junto con lo que observa.** Por eso cada sitio tiene la suya, con discos propios, y vigila al otro. No depende de Ceph, de ClickHouse ni del otro sitio. **Inferencia.**
- **Los SLO del árbol se miden.** DIS-1 (99,9 % de la optimización) y DIS-3 (99,95 % de la recepción de recorridos) se calculan en Prometheus, con alertas cuando se consume el margen de error del mes. Las trazas de un pedido de prioridad, desde el despacho hasta la confirmación de la esquina, miden los 5 s de PER-2. **Inferencia.**
- **El estado de las esquinas también se vigila.** Las esquinas que dejaron de reportar, las que están con el enlace celular y las que funcionan con batería se derivan de lo que publican por MQTT y llegan como métricas a Prometheus. Así el servicio de mantenimiento ve las fallas de CON-1. **Inferencia.**

#### Riesgos que asume

| Riesgo | Qué pasa | Cómo se acota |
|---|---|---|
| OpenBao sellado | Después de un reinicio, OpenBao arranca sellado y no entrega secretos hasta que se lo abre | Los certificados vigentes siguen sirviendo mientras tanto, así que un sellado breve no corta nada. Se abre con claves Shamir, con 3 de 5 custodios (pendiente 3) |
| Datos del testigo | OpenBao guarda sus datos replicados por consenso, con un miembro en cada sitio y otro en el testigo. El testigo guarda una copia | OpenBao cifra todo lo que guarda, así que el testigo solo tiene datos cifrados, inútiles sin la clave de apertura. **Conocimiento general, sin verificar** |
| Esquina con el certificado vencido | Una esquina que pasa semanas sin conexión no puede renovar a tiempo, y al volver el broker la rechaza | Sin el centro, la esquina sigue operando sola (TOL-1). Una alerta avisa qué esquinas no renovaron, y el técnico la vuelve a enrolar. La duración de los certificados tiene que ser bastante más larga que un corte habitual |
| Keycloak caído | Los operadores no pueden iniciar sesión en la consola | Corre en los dos sitios. Los semáforos, la optimización y la prioridad no dependen de la consola |
| Más componentes | Se suman OpenBao, Keycloak y la pila de observabilidad | Son proyectos estándar en Kubernetes. Keycloak guarda sus datos en el PostgreSQL de la 12.3a, en una base aparte |

#### Consecuencias

- **El pliego de la 12.5 suma un chip seguro** en el controlador ATC y en la computadora de video.
- **La clave que firma los paquetes** de la 12.5 se guarda en el HSM de la ASI, junto a las raíces.
- **Auditoría y registros son dos cosas distintas.** Quién vio qué cámara o qué clip queda en la auditoría de PostgreSQL (12.3a), con la retención que fije la Ley 2602. Los registros técnicos van a Loki, con una retención corta.
- **Dónde corre.** Keycloak, la pila de observabilidad y cert-manager corren en el Kubernetes de cada sitio (12.4). OpenBao va con los sistemas con estado, fuera de Kubernetes, porque su consenso cruza sitios.
- **Las guardias.** Alertmanager avisa a la guardia por correo y por un servicio de mensajes. Cuál se usa, sin depender de un servicio privativo, queda para la 12.10.

#### Qué queda pendiente

1. ~~**Confirmación del grupo.**~~ Francisco la confirmó el 9/12.
2. ~~**Emisor de cert-manager con OpenBao.**~~ Resuelto el 9/12: Prometheus y cert-manager van bajo Apache 2.0 [DB]; [CZ], y la guía del motor PKI de OpenBao propone cert-manager respaldado por su autoridad [GG].
3. ~~**Apertura de OpenBao.**~~ Resuelto el 9/12 por Francisco y confirmado por el grupo: claves Shamir, con 3 de 5 custodios de la Ciudad. El HSM de la ASI está fuera de línea, y para abrir OpenBao tendría que estar en línea, lo que rompería esa custodia; además, desde la 2.7 el soporte de HSM es un *plugin* externo [ET]. Transit depende de otro OpenBao en línea [ET]. Como OpenBao tiene un nodo en cada sitio y otro en el testigo, el reinicio de uno no corta el servicio: los custodios solo hacen falta si caen los tres (**inferencia**). Los certificados de los servicios que emite cert-manager duran 24 h y se renuevan a los dos tercios, para dar tiempo a reunir a los custodios, y una alerta avisa cuando un nodo queda sellado.
4. ~~**Protocolo de enrolamiento.**~~ Resuelto el 9/12 en [Enrolamiento de las esquinas](#enrolamiento-de-las-esquinas): la API de OpenBao y certificados de 30 días.
5. **Federación con la Ciudad.** Un informe de la Auditoría General de la Ciudad de 2024 menciona el «Active Directory del GCBA» y el correo oficial @buenosaires.gob.ar [FO]. Keycloak se federa con Active Directory [CY]. No se encontró qué otros proveedores de identidad usa la Ciudad: queda como supuesto que la federación es con ese directorio.
6. **Retención** de registros y trazas.

#### Enrolamiento de las esquinas

Francisco lo decidió el 9/12. **El grupo lo confirmó el 9/12.** Resuelve el pendiente 4. La fuente [FD] se leyó el 9/12.

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Protocolo | La API de OpenBao, sin un protocolo de enrolamiento estándar. El primer certificado se pide con un token de OpenBao de un solo uso, que el técnico recibe al dar de alta el equipo. Las renovaciones se autentican con el método `cert`, con el certificado vigente [FD]. En los dos casos, el agente de enlace envía un CSR firmado por el TPM, así que la clave no sale del chip. Que el token se limite a un uso es **conocimiento general, sin verificar** | EST (RFC 7030): es el estándar para dispositivos, pero OpenBao no lo trae [FD], así que haría falta un servicio propio que lo traduzca, con código propio en el camino de la seguridad. ACME con EAB: OpenBao lo trae, pero lo documenta para certificados de servidor, y sus desafíos exigen que la autoridad llegue al equipo o que el equipo controle un DNS [FD], en contra de la decisión 6 |
| Duración | 30 días, con renovación a partir de los 15. Los servicios del centro siguen con los certificados cortos de cert-manager | 7 días: un corte de más de tres o cuatro días obliga a mandar un técnico. Un año: un certificado robado sirve meses si falla la revocación |
| Revocación | Además de borrar el usuario del broker y bloquear la dirección (decisión 6), OpenBao revoca el certificado, y el método `cert` lo rechaza por OCSP, así que el equipo no puede renovarlo [FD] | — |
| Red | El firewall de la decisión 6 deja pasar, desde la red de campo, solo las rutas de autenticación y de firma de OpenBao, detrás de un proxy en cada sitio. **Inferencia** | — |

- **Un estándar no aporta acá.** Sirve para que equipos de distintos fabricantes hablen con la autoridad, pero todo lo que se enrola corre el software de la Ciudad (12.5). La unidad de vía no entra, porque su certificado es de la autoridad de los vehículos de la ASI (decisión 8). **Inferencia.**
- **No se escribe código en el centro.** El token, el método `cert`, la firma y la revocación son funciones de OpenBao [FD].
- **La duración no es la defensa de SEG-5.** La revocación de 15 minutos no espera a que el certificado venza. La duración solo fija cuánto puede pasar una esquina sin conexión antes de que haya que volver a enrolarla: 15 días, con margen sobre las 24 h de TOL-2. **Inferencia.**
- **Riesgo que asume:** la esquina queda atada a la API de OpenBao. Si se cambia la autoridad, se cambia el agente de enlace, que es software de la Ciudad y se actualiza por tandas (12.5).

### 12.9 Variante de radio V2X

Andrés la decidió el 9/12, con unidades de vía duales, y Francisco confirmó esa versión ese mismo día. Andrés la revisó el 9/12: las unidades de vía pasan a ser solo C-V2X. **El grupo confirmó el cambio el 9/12.** Las fuentes se abrieron el 9/12, salvo las marcadas «(resumen)». Resuelve el pendiente 2 de la [decisión 8](#decisión-8-prioridad-de-emergencias).

La decisión 8 dejó la radio detrás de un adaptador, porque V2X tiene dos variantes en 5,9 GHz que no se entienden entre sí [DG]: ITS-G5, basada en 802.11p como el DSRC estadounidense, y C-V2X, de origen celular, que sigue con LTE-V2X y 5G NR-V2X. Las dos comparten los mensajes y la seguridad (**conocimiento general**). Las letras entre corchetes remiten a la sección [Variante de radio V2X](investigacion-scats-y-scoot.md#variante-de-radio-v2x) de la investigación.

#### Cómo se llegó

- **Primera versión.** El pliego exigía unidades de vía de modo dual, con una radio ITS-G5 y una C-V2X activas a la vez, y la flota iba en C-V2X. La idea era cubrir la incertidumbre donde un error sale más caro: las unidades de vía son unas 3.900, montadas en postes, y la flota son unos cientos de vehículos. Si la región elegía ITS-G5, se cambiaban unidades de a bordo y no esquinas.
- **Revisión.** Dos datos le quitaron valor a la radio ITS-G5. Solo la RIS-9260 de Kapsch lista ITS-G5 junto con C-V2X [DC]; Commsignia y Cohda combinan 802.11p y C-V2X, pero no nombran ITS-G5 [EV]; [EW]. El pliego quedaba atado a un fabricante, justo lo que la decisión 8 quería evitar. Además, el perfil de mensajes que se eligió después es el estadounidense (ver [Perfil de mensajes](#perfil-de-mensajes)). Un vehículo europeo con ITS-G5 manda sus pedidos con los mensajes y la firma europeos, que la esquina no tiene activos, y una radio 802.11p con la pila estadounidense es, en la práctica, DSRC, que Estados Unidos ordenó abandonar [AF, párr. 60]. **Inferencia.**

#### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Unidades de vía | Solo C-V2X, en su versión LTE-V2X. El pliego no exige una radio ITS-G5. Hay unidades de vía con C-V2X de varios fabricantes: Kapsch [DC], Commsignia [EV] y Cohda [EW] | Modo dual, con ITS-G5 y C-V2X activas a la vez, que fue la primera versión: solo Kapsch lista ITS-G5 [DC], y con el perfil estadounidense esa radio no entiende a ningún vehículo. Solo ITS-G5: Estados Unidos abandonó la misma radio física, DSRC [AF, párr. 60], y Brasil apuesta a C-V2X [DE] |
| Unidades de a bordo | La flota del SAME y de Bomberos usa C-V2X, igual que las esquinas | Unidades de a bordo duales: no hay esquinas ITS-G5 con las que hablar |
| Canales | La unidad de vía usa el canal que ENACOM atribuya a C-V2X. Con una sola variante, la unidad no reparte la banda entre dos radios propias. **Conocimiento general, sin verificar** | — |

#### Por qué

- **Más oferentes en la licitación.** Hay más fabricantes de unidades de vía C-V2X que de unidades duales con ITS-G5: de las que se revisaron, las tres traen C-V2X [DC]; [EV]; [EW] y solo una lista ITS-G5 [DC]. Es el motivo principal de la decisión 8, evitar el *vendor lock-in*, llevado al pliego. **Inferencia.**
- **La radio ITS-G5 no tenía con quién hablar.** Con el perfil estadounidense en la flota y en las esquinas, la segunda radio solo serviría si además se activara el perfil europeo, que la decisión 8 descartó porque duplica las pruebas de conformidad y los certificados de la ASI. **Inferencia.**
- **C-V2X es la dirección de la región.** Estados Unidos dejó el tramo superior de la banda para C-V2X [AF, párr. 2], y Brasil reservó espectro [DE]; [DF] y apuesta a C-V2X [DE]. Lo que haga ENACOM probablemente tome en cuenta al Mercosur. **Inferencia.**
- **Cambiar de variante ya no toca el software.** La unidad de vía reenvía los pedidos por UDP al adaptador [FB, p. 27] y la seguridad está en el mensaje firmado (decisión 8). Si la región eligiera ITS-G5, se cambia el equipo de radio de la esquina, no la aplicación de control. **Inferencia.**
- **La cobertura dual tampoco cubría el cambio más probable.** El sucesor de LTE-V2X es 5G NR-V2X, que no se entiende con LTE-V2X (**conocimiento general, sin verificar**). Ni las unidades duales ni las de una sola variante lo cubren.
- **Una radio menos.** Cada unidad de vía cuesta menos y consume menos de la batería de la decisión 9. Es una ventaja secundaria: el consumo de las lámparas pesa mucho más que el de una radio. **Conocimiento general, sin verificar.**

#### Riesgos que asume

| Riesgo | Qué pasa | Cómo se acota |
|---|---|---|
| La región elige ITS-G5 | Europa sigue neutral [EX], y el vínculo de la Ciudad con ASFINAG [AW] podría inclinarla hacia el modelo europeo. Habría que cambiar las unidades de vía instaladas | El despliegue va por etapas, empezando por las avenidas (decisión 8): cuanto antes se defina la región, menos unidades hay montadas. La aplicación de control y la seguridad no cambian |
| Vehículos ITS-G5 de otras jurisdicciones | No obtienen paso por la esquina | Solo tienen PER-2, si el despacho de la Ciudad conoce su recorrido. Con el perfil estadounidense tampoco lo obtenían con unidades duales. **Inferencia** |
| La banda sigue sin atribuir | Es el riesgo de la decisión 8, que esta elección no cambia | El plan alternativo de la decisión 8: el mismo mensaje firmado sobre una radio de banda libre |

#### Consecuencias

- **La flota define el perfil de mensajes.** Con la flota en C-V2X, el perfil estadounidense de mensajes y de firma (SAE J2735 y J2945/B, e IEEE 1609.2) [EY] es el candidato natural para el pendiente 4 de la decisión 8. **Inferencia.** El 9/12 se eligió el estadounidense: ver [Perfil de mensajes](#perfil-de-mensajes).
- **El perfil europeo deja de ser excluyente.** Pedirle a la unidad de vía que también pueda hablar el perfil europeo reduciría los oferentes a los que traen las dos pilas. Pasa a sumar puntos en la licitación, sin ser obligatorio. **Inferencia.**
- **Certificados de las unidades de vía.** Cada unidad firma con el certificado que le emite la autoridad de los vehículos de la ASI (decisión 8).
- **Energía.** La unidad de vía, con una sola radio, se suma al cálculo de autonomía de la decisión 9.

#### Qué queda pendiente

1. ~~**Confirmación del grupo.**~~ Francisco confirmó la primera versión, con unidades duales, y el grupo confirmó el cambio a C-V2X solo el 9/12.
2. ~~**Abrir las fuentes.**~~ Resuelto el 9/12. La decisión europea más reciente es la 2026/1800, que sigue neutral [EX]. Sigue abierta la diferencia de Brasil, 60 MHz según la prensa [DE] y 70 MHz según la UIT [DF]: falta el acto de Anatel.
3. **Mercado de unidades C-V2X con la pila estadounidense.** Confirmar que varios fabricantes ofrecen unidades de vía C-V2X con SAE J2735 y las funciones que pide el pliego: el reenvío por PSID, el *Immediate Forward* y la gestión por SNMPv3 [FB]. Solo la hoja de Kapsch nombra J2735 [DC]. Reemplaza al pendiente de los fabricantes de unidades duales con ITS-G5, que ya no hace falta.
4. **Qué variante usa la prueba de Kapsch** en Buenos Aires: la nota no lo dice [AV], ni la página de Kapsch [EZ]. Pesa más que antes: si la prueba usa ITS-G5, la Ciudad ya tendría en la calle equipos de la otra variante.
5. **Canal de C-V2X,** cuando ENACOM atribuya la banda. No se encontró ninguna atribución a ITS en 5,9 GHz [FA]; falta confirmarlo en el cuadro de atribución de bandas.

### 12.10 Metodologías y procesos

Andrés la decidió el 9/12. Francisco la confirmó el 9/12. Se decidieron la metodología y las etapas de los procesos, sin nombrar productos. Las [herramientas](#herramientas), verificadas en sus fuentes, se eligieron el 9/12. La consigna pide detallar «metodologías, procesos» [FINAL-2026-12-1, p. 1]. Resuelve tres pendientes: la firma de imágenes y paquetes (12.4), las pruebas y la integración continua (12.6) y el canal de avisos de la guardia (12.8). Las letras entre corchetes remiten a la sección [Metodologías y procesos](investigacion-scats-y-scoot.md#metodologías-y-procesos) de la investigación.

El proyecto mezcla tres tipos de trabajo: licitaciones y obras en la calle, que son predecibles y tienen plazos legales; desarrollo de software, que va a cambiar con lo que se mida en la calle (decisión 10); y operación y mantenimiento, con unas 11 esquinas con fallas por día (CON-1).

#### Qué se decidió

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Metodología | Híbrida. Un plan predictivo para el programa: licitaciones, obras y migración por zonas (INT-4). Scrum para los equipos de software del centro y de la esquina. Kanban para operación y mantenimiento | Scrum para todo: una licitación pública no entra en un sprint, y el mantenimiento de urgencia no espera a la planificación. Predictivo para todo: la clase reserva los enfoques estructurados para requisitos claros y estables [CL02-P, p. 3], y el algoritmo y la esquina van a cambiar. Kanban para todo: sin iteraciones ni revisiones, cuesta planificar y mostrar avances de un desarrollo grande |
| Repositorio e integración continua | Un monorepo en un servidor Git *open source*, instalado y operado por el equipo. Ramas cortas sobre una rama principal y revisión de código obligatoria: dos revisores en todo cambio, y uno de ellos dueño de la carpeta en la esquina y en el formato. Ver [Repositorio y plataforma](#repositorio-y-plataforma) | Un servicio de repositorios en la nube: el código y los pipelines dependerían de un tercero |
| Pipeline del centro | 1. Pruebas unitarias. 2. Pruebas de integración contra RabbitMQ y PostgreSQL reales, levantados en contenedores. 3. Control de compatibilidad del formato de los mensajes contra la última versión publicada. 4. Inventario de dependencias (SBOM) y escaneo de vulnerabilidades. 5. Firma de la imagen. 6. Publicación en el registro de imágenes de cada sitio (12.4). 7. Despliegue en un sitio, prueba de humo y recién entonces el otro | Pruebas de integración contra servicios simulados: no detectan los problemas de configuración de los brokers ni de la base. Desplegar en los dos sitios a la vez: pierde la protección de la 12.4 |
| Pipeline de la esquina | 1. Pruebas unitarias. 2. Banco de pruebas con un controlador ATC real, el monitor de conflictos y bucles simulados. 3. Simulación del tránsito con datos grabados (decisión 10). 4. Firma del paquete con la clave del HSM (12.8). 5. Distribución por tandas: zona piloto, 5 %, 20 % y el resto, con esperas entre tandas y vuelta atrás automática (12.5). Es el pipeline de release automático de la clase [JC07, p. 17] | Probar solo en simulación: no ejercita el hardware ni el monitor de conflictos. Distribuir a todas las esquinas a la vez: un error llega a 3.900 esquinas antes de detectarse |
| Cambios de algoritmo | Se activan con *feature flags* por zona, como pide la decisión 10 | Desplegar una versión nueva por cada cambio de algoritmo: mezcla el despliegue con la activación |
| Operación | SLO con presupuesto de error para DIS-1 y DIS-3 (12.8). Guardia con avisos por correo y SMS desde las alertas de la 12.8. Análisis de incidentes sin buscar culpables. Prueba anual de recuperación ante la caída de un sitio. Restauración de prueba de las copias, una por mes ([12.3c](#copia-fuera-de-los-dos-sitios)) | Descubrir que el relevo entre sitios no funciona el día que se cae uno |
| Seguridad del proceso | Cada dependencia nueva pasa por una revisión de licencia antes de entrar. Prueba de penetración anual del centro y de un gabinete | Revisar las licencias una sola vez: Vault, MinIO y el JDK de Oracle cambiaron después de que muchos los adoptaran (12.3c, 12.6, 12.8) |

#### Repositorio y plataforma

Francisco la decidió el 9/12 con GitLab Premium. Andrés la revisó el 9/12, después de verificar las fuentes: el servidor Git pasa a ser uno *open source*, y el informe no nombra el producto. **El grupo confirmó el cambio el 9/12.** Resuelve el pendiente 4 de la [decisión 14](#decisión-14-documentación). La versión anterior era la única excepción a la regla de *open source*: GitLab Premium tiene licencia Enterprise [DH], y la consigna reprueba lo privativo [FINAL-2026-12-1, p. 1].

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Plataforma | Un servidor Git *open source*, instalado y operado por el equipo en los servidores del centro, con revisión obligatoria y CI propio. El informe dice qué garantiza y dónde corre, sin nombrar el producto. El 9/12 se verificó que existe uno que hace todo lo de esta tabla: ver [Metodologías y procesos](investigacion-scats-y-scoot.md#metodologías-y-procesos), en la investigación | GitLab Premium: cumple lo técnico [FG], pero es privativo [DH], y arriesgar la reprobación por una herramienta de desarrollo no se justifica. GitLab Community Edition: no puede exigir aprobaciones [FG], así que los dos revisores serían una regla del proceso y no de la herramienta. Un servicio de repositorios en la nube: sería un servicio gestionado, que la consigna reprueba [FINAL-2026-12-1, p. 1] |
| Organización | Un monorepo con las carpetas `formato/` (los `.proto`), `centro/` (los servicios Java y la consola), `esquina/` (la aplicación de control, el agente de enlace, el adaptador de la unidad de vía y el software de la computadora de video), `plataforma/` (los manifiestos de Argo CD y los *playbooks* de Ansible) y `simulacion/` (SUMO y los análisis) | Un repositorio por producto: permitiría pedir una sola aprobación en el centro, pero un cambio que cruza carpetas dejaría de entrar de una vez. Un repositorio por servicio: unos quince pipelines casi iguales para un equipo chico |
| Revisión | Dos aprobaciones obligatorias en la rama principal, para todo cambio. Si el cambio toca `esquina/` o `formato/`, una de las dos tiene que ser de un dueño de esa carpeta, según el archivo CODEOWNERS. El CI tiene que pasar antes de aceptar, y la regla obliga también a los administradores | Dos aprobaciones en la esquina y en el formato y una en el resto: el servidor fija una sola cantidad de aprobaciones por rama, así que exigiría separar repositorios |
| Pipelines | Cada carpeta dispara su propio pipeline de la 12.10 cuando cambia | Un solo pipeline para todo: cada cambio de la consola probaría el banco de la esquina |

- **Se cumple lo que promete la 12.10.** La aplicación de control toca SEG-1 y CON-3, y la herramienta obliga a que la revisen dos personas, una de ellas dueña de la carpeta.
- **Todo es *open source*, sin excepciones.** La herramienta de desarrollo cumple la misma regla que el sistema en funcionamiento.
- **Un cambio que cruza carpetas entra de una vez,** con las mismas herramientas y versiones para todos. No cambia el despliegue: el formato sigue avanzando en dos pasos (12.6).
- **El centro también pide dos aprobaciones.** Es el costo de no separar repositorios: las revisiones de la consola y de los servicios son más lentas. La regla queda más estricta, no más laxa. **Inferencia.**
- **Está en el camino del despliegue, no en el de la operación.** Argo CD toma de este servidor los manifiestos de `plataforma/` (12.4). Si se cae, los semáforos, la optimización y la prioridad siguen; lo que se frena son los cambios y los despliegues. **Inferencia.**

| Riesgo | Qué pasa | Cómo se acota |
|---|---|---|
| En la defensa preguntan qué servidor Git es | El informe no lo nombra | Se responde con el producto verificado en la investigación, que cumple la licencia y las tres reglas de revisión |
| Se cae el servidor Git | No entran cambios ni despliegues nuevos | Lo que corre sigue funcionando, y el código está en cada copia local. Una urgencia espera a que vuelva el servidor o se reinstala desde una copia |
| Las licencias cambian | Como con Vault o MinIO | La revisión de licencias de cada dependencia nueva también cubre las herramientas |

#### Herramientas

Francisco decidió el 9/12 que el informe las nombre, salvo Kyverno (pendiente 2). Andrés sumó el 9/12 una segunda excepción, el servidor Git: ver [Repositorio y plataforma](#repositorio-y-plataforma). **El grupo lo confirmó el 9/12.** La consigna pide entrar en «lenguaje, frameworks, librerías, metodologías, procesos» [FINAL-2026-12-1, p. 1], y cada una cumple una etapa distinta del pipeline. Kyverno no se nombra en la arquitectura, porque Harbor ya bloquea las imágenes sin firmar; aparece como mejora en los riesgos y trade-offs del informe. Se verificaron el 9/12 leyendo el archivo de licencia y la documentación de cada una; las letras remiten a la sección [Metodologías y procesos](investigacion-scats-y-scoot.md#metodologías-y-procesos) de la investigación. Harbor y Argo CD no son sugerencias: ya los eligió la 12.4.

| Etapa | Herramienta | Licencia verificada | Qué confirma la fuente | Cuidado |
|---|---|---|---|---|
| Repositorio e integración continua | Un servidor Git *open source*, instalado por el equipo, que el informe no nombra. Cambió el 9/12: era GitLab Premium, y antes GitLab Community Edition | MIT, la del producto verificado [GF] | Exige una cantidad mínima de aprobaciones por rama, el visto bueno de un dueño de carpeta con CODEOWNERS y que pase el CI, y trae CI propio [GF] | Fija una sola cantidad de aprobaciones por rama [GF]: por eso son dos en todo el monorepo. Ver [Repositorio y plataforma](#repositorio-y-plataforma) |
| Pruebas de integración | Testcontainers para Java | MIT [DJ] | Tiene módulos para RabbitMQ y PostgreSQL [DJ] | La imagen de RabbitMQ de las pruebas tiene que habilitar el plugin de *streams* [FQ] |
| Compatibilidad del formato | `buf breaking` | Apache 2.0 [DI] | Compara los `.proto` contra una rama de Git u otra versión y reporta lo que rompería a clientes, servidores o al código generado [DI] | Elegir la categoría de reglas: `FILE`, la predeterminada y más estricta, o `WIRE`, que solo cuida la compatibilidad binaria [DI]. Para mensajes entre equipos de distintos fabricantes, conviene la estricta. **Inferencia** |
| Inventario y vulnerabilidades | Trivy | Apache 2.0 [DK] | Genera inventarios en CycloneDX y SPDX a partir de imágenes [DK] | Al pedir CycloneDX, el escaneo de vulnerabilidades se desactiva si no se agrega `--scanners vuln` [DK] |
| Firma | cosign | Apache 2.0 [DL] | Firma con una clave guardada en un HSM por PKCS#11 [DL] | El soporte de PKCS#11 no viene en la versión estándar: hay que compilarla con la etiqueta `pkcs11key` [DL] |
| Imágenes solo firmadas | Harbor, ya elegido en la 12.4 | Apache 2.0, graduado en la CNCF [DM] | Puede exigir firmas de cosign y solo dejar bajar imágenes verificadas. Replica con otros registros en modo *push* o *pull* [DM] | No replica entre versiones distintas de Harbor [DM], así que los dos sitios se actualizan juntos. Como los clusters solo bajan de Harbor (12.4), su control ya cubre el caso. **Inferencia** |
| Segundo control en el cluster, como mejora (no se nombra en la arquitectura) | Kyverno o el controlador de políticas de Sigstore | Apache 2.0 los dos [DO] | Kyverno verifica imágenes contra una clave pública de cosign [DO]. En la 1.20 se bloquea con una `ImageValidatingPolicy` y `validationActions: [Deny]` [EU] | Opcional, porque Harbor ya lo controla. La 1.20 ya no ejecuta las `ClusterPolicy` con `verifyImages` [EU] |
| Despliegue | Argo CD, ya elegido en la 12.4 | Apache 2.0; Argo, graduado en la CNCF [DN] | — | — |
| Respaldo de PostgreSQL | pgBackRest, elegido el 9/12. Guarda en el *bucket* de respaldo de Ceph, cifrado, y toma la copia desde la réplica. El servidor de la ASI copia ese *bucket* con credenciales de solo lectura ([12.3c](#copia-fuera-de-los-dos-sitios)) | MIT [FE] | Repositorios S3, recuperación a un momento dado, copia desde una réplica y cifrado del lado del cliente [FE] | No se encontró una mención a Patroni [FE]: hay que configurar el archivado del WAL en Patroni. Con qué herramienta copia la ASI queda sin decidir; rclone es un candidato, **sin verificar** |
| Simulación | SUMO, con TraCI desde Python | Eclipse Public License 2.0 [DP] | TraCI tiene cliente de Python y libtraci para Java; libsumo es mucho más rápido porque corre en el mismo proceso [DP] | La EPL obliga a publicar los cambios que se hagan al propio SUMO si se distribuye. Usarlo sin modificarlo no obliga a nada. **Conocimiento general, sin verificar** |
| Alertas | Alertmanager, ya elegido en la 12.8. El SMS sale por un módem GSM en cada sitio, con Gammu y un puente propio que recibe el *webhook* de Alertmanager; el correo queda como segundo canal. Elegido el 9/12 | Apache 2.0 [DQ]. La de Gammu no se pudo confirmar [FF] | Alertmanager no tiene receptor de SMS propio, salvo el de AWS, así que hace falta un puente por *webhook* [FF] | El módem funciona aunque el sitio pierda su salida a Internet, como pide la 12.8. Se descartó un contrato SMPP con un operador, por ejemplo con Jasmin [FF]: depende del enlace y del contrato |

#### Por qué

- **Cada tipo de trabajo usa el método que le corresponde.** La clase elige la metodología según el tamaño del proyecto, el equipo y la estabilidad de los requisitos [CL02-P, p. 3]. Las licitaciones tienen requisitos estables y plazos fijos; el software, no; y el mantenimiento es un flujo continuo de pedidos. **Inferencia.**
- **Los procesos críticos van codificados.** La clase del jefe de cátedra pide un pipeline automático con *canary* y porcentajes crecientes en lugar de describir los pasos [JC07, p. 17]. Las tandas de la esquina son ese pipeline, y cubren MAN-3 y CON-3.
- **Entregar rápido sin romper producción.** Es el desafío que plantea la clase, con CI/CD, pruebas automáticas y *feature flags* [CL11-INT, p. 14]; [CL04-A, p. 5]. Acá se suma la protección física: un sitio antes que el otro, y una zona antes que la ciudad.
- **Los niveles de prueba son los de la materia.** Unitarias, de integración, de sistema y de humo [CL06-P, p. 21]. El banco con el controlador real es la prueba de sistema de la esquina.
- **El formato no se rompe sin querer.** El control de compatibilidad de los `.proto` impide publicar un cambio que deje a las esquinas viejas sin entender al centro, que es la convivencia en dos pasos de la 12.6.
- **Solo llega a producción lo que salió del pipeline.** Las imágenes y los paquetes van firmados, y los clusters y las esquinas rechazan lo que no lo está. Así se cierra el pendiente 5 de la 12.4. **Inferencia.**

#### Riesgos que asume

| Riesgo | Qué pasa | Cómo se acota |
|---|---|---|
| Tres ritmos para coordinar | El plan, los sprints y el tablero de operación pueden desalinearse | Los hitos del plan coinciden con el fin de los sprints, y operación entra a la revisión de cada sprint con los problemas que vio en la calle |
| El banco de pruebas es un cuello de botella | Pocos bancos con controladores reales frenan las entregas de la esquina | Un banco por cada modelo de controlador aceptado, y las pruebas unitarias y de simulación primero, para llegar al banco con menos errores |
| Más herramientas para operar | El repositorio con integración continua, el registro de imágenes y el despliegue continuo son sistemas más del equipo | Son el soporte de todo lo demás, y no están en el camino de los semáforos |

#### Qué queda pendiente

1. ~~**Confirmación del grupo.**~~ Francisco la confirmó el 9/12.
2. ~~**Cuánto detallar en el informe.**~~ Resuelto el 9/12 en [Herramientas](#herramientas): se nombran todas, salvo Kyverno.
3. ~~**Cómo bloquea Kyverno.**~~ Resuelto el 9/12: en la 1.20, con una `ImageValidatingPolicy` y `validationActions: [Deny]` [EU].
4. ~~**Canal de SMS de la guardia.**~~ Resuelto el 9/12 en [Herramientas](#herramientas): un módem GSM por sitio, con Gammu y un puente propio.

## Decisión 13: puntos críticos

Andrés la decidió el 9/12. Francisco la confirmó el 9/12. La consigna pide detallar cómo se resuelven los puntos críticos del sistema, con UML si hace falta, y con un nivel de detalle «bastante superior al del parcial» [FINAL-2026-12-1, p. 1]. Los candidatos naturales son los escenarios (A, A) del árbol [CL09-P, p. 26]: SEG-5, SEG-8, TOL-1, PER-2 e INT-4.

### Qué se decidió

Seis puntos críticos, organizados por componente. Cubren los cinco escenarios (A, A) sin repetir contenido, y suman el centro en dos sitios.

| # | Punto crítico | Escenario (A, A) | Otros escenarios que cubre | UML | Se apoya en |
|---|---|---|---|---|---|
| 1 | La esquina autónoma | TOL-1 | TOL-2, TOL-3, TOL-4, TOL-6, TOL-8, SEG-1, SEG-2, SEG-10, CON-2, CON-3, CON-4 | Diagrama de estados de los modos de la aplicación de control | Decisiones 5, 9 y 10; 12.5 |
| 2 | La prioridad de emergencia, por el centro y por la esquina | PER-2 | PER-1, TOL-7, SEG-3, SEG-4, SEG-7, SEG-9, DIS-3, DIS-4, INT-5 | Una secuencia por cada camino | Decisión 8; 12.2, 12.3a, 12.4, 12.9 |
| 3 | Identidad y compromiso de los equipos de campo | SEG-5 | SEG-6 | Secuencia de enrolamiento, y secuencia de compromiso y revocación | Decisiones 6 y 11; 12.1, 12.5, 12.8 |
| 4 | Validación cruzada de las fuentes | SEG-8 | TOL-5, INT-2 | Topología de la validación cruzada | Decisión 7; 12.2, 12.6 |
| 5 | Convivencia con los controladores viejos | INT-4 | INT-1 | Componentes del adaptador, y secuencia de una onda verde que cruza de una zona vieja a una nueva | Decisiones 1, 5, 6 y 7; 12.10 |
| 6 | El centro en dos sitios | — | DIS-1, DIS-2, DIS-3 | Secuencia del relevo cuando se cae un sitio | Decisiones 5 y 11; 12.1 a 12.4, 12.8 |

Cada punto sigue la misma plantilla:

1. **Escenarios que cubre,** con su estímulo y su respuesta medible.
2. **Decisión y alternativas,** en resumen, remitiendo a las decisiones 5 a 12.
3. **Diseño detallado,** con su diagrama UML.
4. **Modos de falla:** qué pasa cuando falla cada pieza.
5. **Cómo se verifica:** con qué pruebas del pipeline (12.10) y con qué métricas en producción (12.8).
6. **Riesgos y trade-offs que quedan,** que alimentan la sección de riesgos del informe.

| Alternativa descartada | Por qué |
|---|---|
| Un punto por cada escenario (A, A) | TOL-1 y PER-2 viven los dos en el controlador, así que se repetiría el mismo componente. Y deja sin cubrir el riesgo técnico del centro |
| Cuatro puntos, con SEG-5 y SEG-8 juntos | Son dos mecanismos distintos: uno responde quién habla y el otro, si lo que dice es creíble. Juntos, uno queda en segundo plano, y la seguridad es el primer atributo del orden |
| Dos puntos, como el final de ejemplo [RES-FINAL-2026-07-2E] | Deja tres escenarios (A, A) sin detalle, entre ellos los dos de seguridad |

### Qué tiene que mostrar cada punto

Es la base para escribir cada sección. Todo sale de decisiones ya tomadas.

**1. La esquina autónoma.**

- **Modos:** plan central, con los parámetros del centro; adaptativo local con los bucles, si se corta el enlace, dentro del ciclo en curso (TOL-1); plan horario fijo para un acceso sin detectores (TOL-4); amarillo intermitente, por el monitor de conflictos (SEG-2) o por una falla grave.
- **Transiciones:** la vuelta al plan central, en no más de 3 ciclos (TOL-3), y el arranque seguro después de un corte de luz, antes de atender una prioridad (TOL-6, decisión 9).
- **Seguridad:** la aplicación valida cada plan contra la matriz de conflictos local antes de aplicarlo (SEG-1), y el monitor de conflictos es hardware independiente (SEG-2).
- **Hora:** receptor satelital, reloj compensado en temperatura y comparación con el centro, con detección de falsificaciones (TOL-2, decisión 9).
- **Robustez:** el *watchdog* (CON-2), las dos versiones instaladas (CON-3) y el registro en SQLite con número de secuencia (CON-4), en procesos separados (12.5).

**2. La prioridad de emergencia.**

- **Camino por el centro (PER-2):** despacho → interfaz versionada (INT-3) → servicio de prioridad, con las esquinas en memoria y sin consultar la base en caliente (12.3a) → esquinas del recorrido, calculadas con PostGIS → órdenes por el *exchange* de RabbitMQ, sin pasar por el bus (12.2) → onda verde en menos de 5 s.
- **Camino por la esquina (PER-1):** vehículo C-V2X → unidad de vía C-V2X (12.9), que reenvía por UDP sin verificar → adaptador → bus del gabinete → la aplicación verifica la firma, la hora y la posición (SEG-4) y decide en menos de 2 s. La respuesta vuelve por *Immediate Forward* y la firma la unidad de vía ([decisión 8](#unidad-de-vía-y-controlador)).
- **Reglas:** la transición corta el «camine», pero no el despeje peatonal, el amarillo ni el todo rojo (SEG-3); gana el primer pedido válido, y el segundo pasa apenas termina el despeje del primero (SEG-7); un mismo vehículo no sostiene la prioridad más de un tiempo máximo (SEG-9).
- **Disponibilidad (DIS-3):** el servicio corre en los dos sitios, la central de despacho conoce las dos direcciones y la esquina descarta los pedidos repetidos por su identificador (12.4).

**3. Identidad y compromiso de los equipos de campo.**

- **Enrolamiento:** la clave se genera en el TPM, el técnico da de alta el equipo con un token de un solo uso y la autoridad intermedia de OpenBao emite el certificado, bajo la raíz de la ASI (12.8).
- **Qué obtiene un atacante:** la credencial de ese equipo y los minutos de video del búfer (decisión 7). No alcanza otras esquinas, porque las esquinas solo hablan con el centro (decisión 6). No puede publicar en nombre de otra esquina, no puede emitir prioridades, porque los certificados de los vehículos son de otra autoridad (decisión 11), y no puede instalar software, porque los paquetes van firmados (12.5).
- **Detección:** un sensor de apertura en la puerta, contrastado con las órdenes de trabajo, y reglas de anomalías en el centro ([Detección del compromiso](#detección-del-compromiso)).
- **Revocación en menos de 15 min:** el broker bloquea la identidad y el firewall bloquea la dirección, sin que la esquina se entere (decisión 6), y OpenBao revoca el certificado para que no se renueve (12.8). Es automática ante una puerta abierta sin orden de trabajo, y la decide un operador ante una anomalía.
- **Acceso de los operadores (SEG-6):** los roles de Keycloak y la auditoría de cada acceso a los clips (12.3c, 12.7, 12.8).

**4. Validación cruzada de las fuentes.**

- **Topología:** bucles, cámaras y reportes de navegación → ventanas por zona y por minuto → comparación → *super stream* de conteos validados, con una partición por zona, que es lo único que lee el optimizador (12.2, decisión 10).
- **Reglas:** un reporte de navegación solo no cambia los tiempos; si no coincide con bucles y cámaras, se descarta (SEG-8). Cuando la esquina detecta un bucle o una cámara que falla (TOL-4, punto 1), el centro sigue optimizando con las demás fuentes.
- **Aislamiento (TOL-5):** si el proveedor de navegación se cae o se satura, el optimizador sigue con bucles y cámaras, y la prioridad no depende del bus (12.2).
- **Cambio de proveedor (INT-2):** solo cambia su adaptador.

**5. Convivencia con los controladores viejos.**

- **Adaptadores:** uno por familia de equipos, en el centro, que traduce su protocolo a los mismos mensajes que publica una esquina nueva (decisión 6).
- **Migración:** por zonas, con el plan predictivo de la 12.10 (decisión 1).
- **Onda verde entre zonas:** las zonas son lógicas (decisión 5), así que el optimizador coordina el corredor entero. El adaptador les fija la hora del centro a los controladores viejos ([Hora de los controladores viejos](#hora-de-los-controladores-viejos)).
- **Cámaras de otro fabricante (INT-1):** la computadora de video lee video estándar, así que se integran sin tocar el optimizador (decisión 7).

**6. El centro en dos sitios.**

- **Qué hace cada sistema al caer un sitio:** RabbitMQ, Patroni con etcd, ClickHouse con su Keeper, Ceph y OpenBao, cada uno con su tercer voto en el testigo (12.1 a 12.3c, 12.8). Kubernetes, un cluster por sitio (12.4).
- **Cómo se reconectan los servicios:** con la lista de nodos de PostgreSQL y el consumidor activo único de los *streams* (12.3a, 12.2).
- **Qué se pierde y qué no,** contra los 5 min y el «sin perder los planes vigentes» de DIS-2.
- **Por qué se incluye sin ser (A, A):** DIS-2 es (M, M), pero el centro en dos sitios, con el testigo y cuatro mecanismos de consenso, es la parte de mayor riesgo técnico del diseño. La consigna habla de «puntos críticos del sistema», no solo de escenarios (A, A). **Inferencia.**

### Hora de los controladores viejos

Francisco la decidió el 9/12. **El grupo la confirmó el 9/12.** Resuelve el pendiente 2. Una onda verde que cruza de una zona vieja a una nueva necesita que los dos lados tengan la misma hora, y los controladores viejos no tienen receptor satelital.

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Hora del centro | Un servidor NTP con receptor satelital en cada sitio, del mismo tipo que el de las esquinas. Es también la hora con la que la esquina compara la suya (decisión 9), que ninguna decisión había definido | — |
| Controladores viejos | El adaptador de cada familia les fija la hora con su propio protocolo, cada hora, a partir de la hora del centro | Receptor satelital en los gabinetes viejos: es hardware para equipos que se van a reemplazar, y exige que el controlador acepte un reloj externo (**sin verificar**). Que la esquina nueva siga a la vieja, ajustando su desfase al ciclo observado del controlador viejo: agrega lógica al optimizador para un caso que desaparece con la migración. Queda como plan alternativo para una familia cuyo protocolo no permita fijar la hora |

- **Alcanza para INT-4,** que se plantea con el centro funcionando. Con un ajuste por hora, la deriva de un cuarzo común, unos 1,7 s por día (decisión 9), queda muy por debajo de 0,1 s. **Inferencia.**
- **No suma hardware** en equipos que la renovación va a reemplazar.
- **Riesgo que asume:** sin el centro, la frontera entre una zona vieja y una nueva se desfasa de a poco, así que TOL-2 no se cumple en los corredores mixtos. Se acepta porque son temporales y porque las esquinas viejas hoy tampoco lo cumplen. Además, depende de que cada protocolo viejo permita fijar la hora, que se sabrá con el pendiente 3.

### Detección del compromiso

Francisco la decidió el 9/12. **El grupo la confirmó el 9/12.** Resuelve el pendiente 5. El reloj de los 15 min de SEG-5 corre desde que el centro detecta el compromiso. La clase no trae tácticas de detección, así que todo este apartado es **conocimiento general** e **inferencia**.

| Parte | Decisión | Alternativas descartadas |
|---|---|---|
| Ataque físico | Un sensor de apertura en la puerta del gabinete, cableado al controlador. El agente de enlace publica un `evento` de puerta abierta ([tópicos y mensajes](#tópicos-y-mensajes)). El centro lo compara con las órdenes de trabajo abiertas para esa esquina (12.10). El aviso sale aunque corten la luz o la fibra, por la batería (decisión 9) y el módem celular (decisión 6) | Solo anomalías: no detectan a quien abre el gabinete y se queda quieto |
| Ataque lógico | Reglas en el centro sobre lo que ya se registra (12.8): el mismo certificado conectado desde dos direcciones, intentos de publicar o leer en tópicos ajenos que RabbitMQ rechaza, renovaciones fuera de término y conteos que la validación cruzada descarta seguido (SEG-8) | Solo el sensor: no detecta un ataque remoto ni a quien lo anula |
| Revocación | Automática ante una puerta abierta sin orden de trabajo. Ante una anomalía, la decide un operador | Todo automático: las anomalías dan más falsos positivos. Todo manual: una apertura de noche espera a que alguien mire |
| Atestación con TPM | Queda como mejora futura | Hoy: OpenBao no la trae [FD], y suma otra herramienta para operar |

- **Revocar cuesta poco.** Una esquina revocada sigue funcionando sola con sus bucles (TOL-1) y vuelve con un enrolamiento nuevo (12.8). Por eso un falso positivo del sensor, que es raro, se tolera sin que lo mire nadie.
- **Las anomalías las mira una persona** porque son más frecuentes: un corte de fibra que pasa al celular también cambia la dirección de origen.
- **Riesgo que asume:** un atacante que anula el sensor y se queda quieto no se detecta hasta que haga algo. Lo acota el alcance que ya tiene un gabinete comprometido (punto 3): su propia credencial y unos minutos de video.

### Por qué

- **Cubre todo el árbol sin repetir.** Los cinco escenarios (A, A) tienen su punto, y cada componente aparece una sola vez.
- **La seguridad tiene dos puntos.** Es el primer atributo del orden, y sus dos escenarios (A, A) responden a amenazas distintas.
- **Cada punto ya está decidido.** No hace falta investigar de nuevo, solo detallar y dibujar.
- **La plantilla conecta con el resto del informe.** Los modos de falla y los riesgos de cada punto pasan a la sección de riesgos, y la verificación remite a los procesos de la 12.10.

### Qué queda pendiente

1. ~~**Confirmación del grupo.**~~ Francisco la confirmó el 9/12.
2. ~~**Hora de los controladores viejos.**~~ Resuelto el 9/12 en [Hora de los controladores viejos](#hora-de-los-controladores-viejos): el adaptador les fija la hora del centro.
3. **Protocolos de los controladores viejos de CABA.** Qué familias hay y qué protocolo usa cada una. El pliego de la Licitación Pública 10241-0044-LPU26 no nombra marcas ni protocolos [FK]: queda como supuesto del diseño, cubierto por un adaptador por familia.
4. ~~**Permisos por tópico en RabbitMQ.**~~ Resuelto el 9/12: con `ssl_cert_login` el usuario sale del certificado, y los permisos por tópico con `{username}` limitan dónde publica cada esquina [EK]; [EL]. Hay que definirlos siempre, porque sin ellos todo queda permitido.
5. ~~**Detección del compromiso.**~~ Resuelto el 9/12 en [Detección del compromiso](#detección-del-compromiso): sensor de apertura y anomalías en el centro.
6. ~~**TOL-2 en el árbol.**~~ Resuelto el 9/12: Francisco aprobó que va dentro del punto 1, y se aplicó al árbol.
7. **Los diagramas.** Son nueve: uno de estados, cinco de secuencia, uno de topología, uno de componentes y la secuencia del relevo, que se apoya en la vista física. La [decisión 14](#decisión-14-documentación) los ubica en las vistas 4+1.

## Decisión 14: documentación

Andrés la decidió el 9/12, después de que otra sesión revisara la primera versión contra el material de clase. Francisco la confirmó el 9/12. La consigna pide tener en cuenta lo visto en clase sobre cómo documentar arquitecturas con 4+1 y C4 [FINAL-2026-12-1, p. 1]. La clase propone un enfoque híbrido: C4 para la vista estática, vistas de procesos para lo que pasa en tiempo de ejecución y escenarios para validar los atributos [JC03, p. 19]. El detalle de lo leído está en la [investigación](investigacion-scats-y-scoot.md#documentación).

### Qué se decidió

El enfoque híbrido de la clase, con UML para la vista física y la de procesos, y una tabla al principio de la sección de arquitectura que diga a qué vista 4+1 corresponde cada diagrama.

| Vista 4+1 | Diagramas | Sección del informe | Respaldo |
|---|---|---|---|
| Escenarios (+1) | Árbol de utilidad. Cada punto crítico remite a sus escenarios | Atributos de calidad; puntos críticos | [JC03, p. 11]; [CL09-P, p. 26] |
| Lógica | C4 de contexto, y C4 de contenedores del centro y de la esquina. Diagrama de entidades y relaciones de la base transaccional (12.3a), y modelo de mensajes en Protobuf (12.6) | Arquitectura candidata | Modelo de dominio y de persistencia, con clases o DER [JC03, p. 8]; [JC03, p. 9]. La clase admite componentes en esta vista [CL08-P, p. 14]. Ubicar ahí los niveles 1 y 2 de C4 es **Inferencia** |
| Desarrollo | C4 de componentes de los cuatro contenedores críticos: aplicación de control, servicio de prioridad, validación cruzada y adaptador de controladores viejos. Organización del monorepo en carpetas, con los dos pipelines de la 12.10 | Puntos críticos; metodologías y procesos | Componentes o paquetes, repositorios y dependencias entre módulos [CL08-P, p. 15] |
| Procesos | En UML: las cinco secuencias, la topología de la validación cruzada y la secuencia del relevo de la decisión 13, y el diagrama de estados de la esquina | Puntos críticos | Secuencia, actividades o comunicación [CL08-P, p. 14]; [JC03, p. 9]; ejemplo de Netflix [CL08-P, p. 20] |
| Física | En UML de despliegue: el centro en dos sitios con el testigo; el gabinete con la red de campo; el entorno de pruebas del pipeline | Vista física | Despliegue de UML [CL08-P, p. 15]; [JC03, p. 9]. Varias configuraciones, de pruebas y de despliegue [B01, p. 9]; [B02, p. 8] |

Son unos 21 diagramas: 3 de C4 de contexto y contenedores, 2 más de la vista lógica, 4 de componentes, 1 de repositorios, 8 de procesos y 3 de despliegue. El de componentes del adaptador es el mismo que pide el punto crítico 5.

| Alternativa descartada | Por qué |
|---|---|
| Solo C4, como el final de ejemplo [RES-FINAL-2026-07-2E] | No muestra las vistas 4+1, que la consigna también pide. Sin vista de procesos, los puntos críticos, casi todos dinámicos, quedan sin su diagrama principal |
| 4+1 completo en UML, con C4 solo para el contexto | Desaprovecha el zoom de C4 donde más ayuda: unos 20 contenedores entre el centro y la esquina |
| La primera versión de la C, con los diagramas de despliegue y dinámicos de C4 | Están en el sitio de C4 [DR], pero la clase solo vio los cuatro niveles [JC03, p. 14], y las dos series piden UML para la física y los procesos [CL08-P, p. 14]; [CL08-P, p. 15]; [JC03, p. 9] |

### Por qué

- **Sigue la propuesta de la clase.** El enfoque híbrido es el de [JC03, p. 19], y cada vista usa los diagramas que listan las dos series.
- **Cada notación va donde sirve más.** C4 para la estructura, por su zoom; UML para el comportamiento y el despliegue.
- **La tabla corrige la debilidad del ejemplo.** El jurado ve que se aplicó 4+1 sin buscarlo diagrama por diagrama. Kruchten tiene una sección sobre la correspondencia entre vistas [B01, p. 11], y la actividad de la clase 8 es justamente asignar figuras a vistas [CL08-P, p. 22].
- **Es *tailoring*, no una vista inventada.** La clase permite combinar vistas y usar distintos diagramas, mientras no se contradigan [JC03, p. 13]; [B01, p. 14].
- **El nivel de código va solo donde aporta.** El diagrama de entidades y relaciones y los mensajes son los contratos entre equipos. El sitio de C4 recomienda ese nivel solo para lo más importante o complejo [DR].

### Riesgos que asume

| Riesgo | Mitigación |
|---|---|
| Las vistas se contradicen: un contenedor con un nombre en C4 y otro en el despliegue | Usar los mismos nombres de contenedores en todos los diagramas, y revisar la tabla de correspondencia antes de entregar. Hacer los diagramas como código, desde un solo modelo, lo resolvería de raíz (pendiente 3) |
| El jurado discute la ubicación del diagrama de estados | Justificarla en el informe con las dos fuentes: la clase 8 lo pone en procesos [CL08-P, p. 22] y Kruchten en la lógica [B01, p. 4] |
| Ubicar los niveles 1 y 2 de C4 en la vista lógica | Es **Inferencia**. Se apoya en que la clase admite componentes en la vista lógica [CL08-P, p. 14]; hay que decirlo en el informe |
| Son muchos diagramas | Cada uno responde a un punto crítico o a una sección que pide la consigna. Si hay que recortar, el primero en salir es el del entorno de pruebas |

### Consecuencias

- **Resuelve el pendiente 7 de la decisión 13:** sus nueve diagramas van a la vista de procesos, menos el de componentes del adaptador, que va a la de desarrollo.
- **La vista física se dibuja en UML,** con los servidores de cada sitio (12.4), el testigo (decisión 11) y el gabinete (decisiones 6, 7, 9 y 12.5).
- **La sección de arquitectura empieza con la tabla de correspondencia.**

### Qué queda pendiente

1. ~~**Confirmación del grupo.**~~ Francisco la confirmó el 9/12.
2. **Diagrama de estados.** Decidir si va en procesos, como la actividad de la clase 8, o en la lógica, como Kruchten. Esta decisión lo pone en procesos, porque los modos son el comportamiento de la esquina en tiempo de ejecución. **Inferencia.**
3. **Herramienta de diagramas.** Decidir si se hacen como código desde un solo modelo, por ejemplo con Structurizr DSL o C4-PlantUML, o a mano. **Conocimiento general, sin verificar.** Verificarlo antes de elegir, como se hizo con las herramientas de la 12.10.
4. ~~**Repositorios.**~~ Resuelto el 9/12 en la [12.10](#repositorio-y-plataforma): un monorepo en un servidor Git *open source* autoalojado.

## Informe

Redactado el 9/12 en [`informe.md`](informe.md), a partir de este registro y del [árbol de utilidad](arbol-de-utilidad.md). `python3 render.py` genera `informe.docx` e `informe.pdf` con el formato de `plantilla.docx`, la plantilla de informes que trajo Francisco: 49 páginas, 20 diagramas y 35 tablas con epígrafe. Una revisión independiente lo comparó con este registro y con la consigna: no encontró contradicciones con las decisiones, y sus observaciones ya están aplicadas.

El grupo lo revisó el 9/12 en Google Docs hasta la sección 4.10. Ese mismo día, `informe.md` pasó a tener sus cambios de redacción, sobre todo siglas desarrolladas, y los comentarios que pedían ediciones:

- La introducción, las vistas 4+1, las opciones de niveles de control, los tipos de mensaje y los modos de falla de cada punto crítico pasaron de tabla a viñetas.
- Las alternativas descartadas van con una viñeta por alternativa dentro de su celda, en todas las tablas.
- Se aclararon los términos que el grupo preguntó: doble salida, *watchdog*, *batch*, Webster y las herramientas del centro.
- Se aclaró que el balanceador existe en cada sitio, y que «RabbitMQ ×3» son los nodos del cluster.
- Salió el riesgo de integrar cert-manager con OpenBao, que ya está verificado (12.8).
- El modelo de datos (figura 5) ya no tiene usuarios ni roles, porque los administra Keycloak (12.8): la auditoría guarda el identificador de la persona. Se corrigieron tres relaciones: la familia de controlador viejo es opcional, la auditoría se une a un clip solo cuando registra un acceso a video, y un conflicto une dos fases. Salió `controlador_nuevo`, que repetía si la esquina tiene familia.
- Se revisó el modelo de datos completo, no solo el diagrama:
  - `PLAN` es el plan local por franja horaria, con sus versiones. El informe decía que guardaba también los parámetros que publica el optimizador, lo que contradecía la 12.2: los parámetros vigentes salen del *stream* `parametros`, y un relevo de PostgreSQL no frena la optimización. Su historial va a ClickHouse.
  - El plan local no tenía cómo llegar a la esquina: ahora viaja en una `orden`, y la esquina lo valida como a los parámetros. Las fases, los conflictos y los mínimos no se cambian desde el centro: los carga un técnico junto con la programación del monitor, así que un centro tomado no puede tocar las reglas de seguridad (N2).
  - Cada fase dice a qué accesos da verde: el reparto de Webster sale del flujo de cada acceso, y sin esa relación el optimizador no podía calcularlo.
  - `evento` suma los cambios de fase. Sin ellos, ClickHouse no tenía las fases que la tabla de atributos le atribuye, ni alcanzaba para reconstruir un incidente; el volumen sigue debajo de la cota de S6.
  - La frase que decía que cada clase de datos elige distinto ante CAP contradecía T8: planes y clips eligen consistencia. Y el modo de falla del *ransomware* decía que la tercera copia lo cubre todo, pero ClickHouse no se respalda (ver [Copia fuera de los dos sitios](#copia-fuera-de-los-dos-sitios)): ahora lo dice, también como debilidad de la telemetría.
- CON-2 cambió, en el informe y en el árbol. Según Caltrans [EO], el monitor que pierde la señal de vida queda en falla hasta que lo restablecen. Por eso la esquina no vuelve sola a su plan local: el *watchdog* reinicia la aplicación y avisa, y la esquina sigue en intermitente hasta que un técnico restablece el monitor. Se descartaron reiniciar antes de que salte el monitor, que no está verificado y es muy ajustado, y que el centro lo restablezca a distancia, porque abriría un camino del centro hacia la seguridad vial.

La consigna salió de la bibliografía. Entraron la auditoría de 2024 que menciona el Active Directory [FO] y la nota sobre C-V2X en Brasil [DE], que se releyó el 9/12. Pendiente de Francisco: separar en la figura 1 las responsabilidades de RabbitMQ. Para generar el PDF en Linux hace falta `MMDC_JOBS=1`, porque mmdc 11.17 se cuelga al dibujar en paralelo con Chrome 152.

La redacción completó detalles que este registro no fija. Todo lo de la tabla es **inferencia**, y **falta que el grupo lo valide**.

| Tema | Qué puso el informe | Sección |
|---|---|---|
| Carátula | Integrantes: Branda, Costa, Garbarz y Migliaro, con los legajos del TPIF. Francisco confirmó la lista el 9/12. El grupo no tiene número, así que en su lugar va el nombre del sistema | — |
| Bibliografía | El informe no nombra a la cátedra, por pedido de Francisco, ni cita la consigna. Las citas a las clases se reemplazaron por la fuente publicada de cada concepto: Bass y otros (ADD), Kazman y otros (ATAM), Kruchten y Brown (4+1 y C4), Brewer (CAP), Nygard (*circuit breaker*) y Hodgson (*feature flags*). Hay que poder defenderlas | 9 |
| Funcionalidad | Diez funciones ordenadas, de operar cada cruce sin conflictos a administrar usuarios. El grupo nunca las ordenó | 2 |
| Atributos | Una justificación de negocio por atributo. El orden es el de la decisión 2 | 3.1 |
| Hora del centro | La esquina contrasta su hora por NTP con el servidor de cada sitio (decisión 13), y esa consulta se suma a lo que deja pasar el firewall de la decisión 6, que no la preveía | 4.5 y 6.3 |
| Mensaje `evento` | Suma el pedido de prioridad rechazado: sin él, SEG-4 no tiene cómo alertar al centro | 4.5 |
| Firma del paquete de la esquina | Es una compuerta manual del pipeline, porque la clave está fuera de línea (12.5 y 12.8) | 4.10 |
| Servicio de operación | Es el *backend* de la consola: configuración, altas y revocación de equipos, corredores forzados y estado en vivo | 4.6 |
| Interfaces externas | HTTPS con TLS mutuo para el despacho, HTTPS para el proveedor de navegación y RTSP para las cámaras | 4.3 y 6.3 |
| Componentes internos | Los de la aplicación de control, el servicio de prioridad (con un componente de seguimiento que lee el *stream* de eventos), la validación cruzada y el adaptador | Figuras 6, 8, 13 y 14 |
| Modos de la esquina | Estados y transiciones. En modo local, la esquina toma el ciclo y el desfase de un plan local por franja horaria, anclados a la hora satelital | 5.1 |
| Validación cruzada | Las cuatro reglas del comparador, y un *circuit breaker* en el adaptador de navegación | 5.4 |
| INT-5 | Reconocer a la autoridad de otra jurisdicción es distribuir su clave a las esquinas, como una actualización más | 5.2 |
| Modelo de datos | Las entidades del diagrama | 4.8 |
| Vista física | Harbor y el servidor Git, fuera de Kubernetes; un *switch* en el gabinete; la cantidad de servidores por sitio; Linux, sin nombrar la distribución (pendiente 4 de la 12.4) | 6 |
| Testigo | La sala de operadores figura como candidata y como supuesto, no como hecho (pendiente 2 de la decisión 11) | 5.6 y 7.1 |
| Supuestos, riesgos, no riesgos y *trade-offs* | La selección y la justificación de negocio de cada uno: 14, 14, 10 y 13 | 7 |
| Diagramas | Son 20 y no los 21 de la decisión 14. La sección 4 abre con la arquitectura candidata en el formato que el grupo usó en los parciales (un solo dibujo con actores, cajas apiladas, bases P y S, protocolos y marcas de seguridad), hecho en Excalidraw; su fuente es `arquitectura.excalidraw`. Salió el diagrama del entorno de pruebas, el modelo de mensajes es una tabla, la validación cruzada junta componentes y flujo, y el despliegue del centro se partió en dos. Los que se presentan como UML (estados, secuencias y despliegue) están en PlantUML; los de C4 y el de entidades, en Mermaid. Cierra el pendiente 3 de esa decisión | 4 y 4.1 |

## Datos sobre el tamaño de la ciudad

| Dato | Valor | Origen | Estado |
|---|---|---|---|
| Cruces semaforizados de CABA | Unos 4.000 en el *dataset* oficial; casi 3.900 en 2026 según la prensa; 3.836 en 2018 | [FI] de la [investigación](investigacion-scats-y-scoot.md#datos-de-caba): *dataset* «Cruces Semaforizados» del Gobierno de la Ciudad, actualizado el 25/11/2026. [L]: Alertas Tránsito, 15/1/2026, que cita al Gobierno de la Ciudad. [K]: Revista Vial, 23/8/2018 | El *dataset* se leyó completo el 9/12: unos 4.000 registros, sin conteo exacto, e incluye los titilantes. Su año de inauguración más reciente es 2018, así que puede estar desactualizado. Citar el *dataset* como fuente oficial junto con la cifra de 2026. «Unos 4.000», como dice el árbol, es compatible con las dos |
| Intersecciones totales de CABA | Unas 15.000 | Respuesta de Gemini que trajo Franco | Sin fuente |
| Cruces centralizados de CABA | Cerca del 80 %, en 2018 | [K] de la [investigación](investigacion-scats-y-scoot.md#datos-de-caba) | No hay fuente oficial del porcentaje: el 9/12 no se encontró ninguna, y el *dataset* no tiene un campo de centralización [FI]. Es un dato de prensa de 2018, posiblemente desactualizado. La nota de 2026 dice que todos los cruces se monitorean en tiempo real, sin dar porcentaje |

**Inferencia:** las cifras de cruces semaforizados y de intersecciones totales son compatibles. La primera cuenta las esquinas con semáforo, que son las que el sistema controla. La segunda cuenta todas las esquinas, y sirve como tamaño del grafo de calles para calcular el recorrido de una ambulancia (PER-2).

## Preguntas que faltan

Ninguna. Con la decisión 14 quedaron cerradas todas las preguntas; lo que falta son los pendientes de cada decisión. El 9/12 el grupo confirmó todas las decisiones que esperaban su confirmación.

## Pendientes de verificación

- ~~Fuentes públicas para los datos de CABA.~~ Resuelto el 9/12 para la cantidad de cruces, con el *dataset* oficial ([FI] de la [investigación](investigacion-scats-y-scoot.md#datos-de-caba)). El porcentaje centralizado no tiene fuente oficial.
- Las fuentes de la investigación marcadas con «(resumen)». El 9/12 se abrieron casi todas; quedan cuatro que no se pudieron leer completas: [AM], [CD], [CN] y la parte de la ITE de [FB].
- Los umbrales numéricos del árbol, que son supuestos del grupo.
- Si los semáforos de CABA ya son LED, que es la condición para el respaldo de batería ([AJ] de la [investigación](investigacion-scats-y-scoot.md#hora-y-energía)). La única fuente es prensa de 2017, que dice que el 100 % ya lo era [FL]. Queda como supuesto.
- ~~Qué medio usa hoy cada cruce de CABA.~~ Resuelto en parte el 9/12 con el pliego de la Licitación Pública 10241-0044-LPU26: conviven cobre de sistemas antiguos, fibra con troncal y última milla, y 4G o 5G donde no llega la fibra ([FK] de la [investigación](investigacion-scats-y-scoot.md#la-red-de-tránsito-de-caba)). El pliego no dice qué proporción usa cada medio ni menciona anillos: la doble salida por zona de la decisión 6 queda como exigencia del diseño, no como algo que ya existe.
- La oferta de APN privado de los operadores distintos de Claro. El 9/12, Movistar ofrecía redes privadas móviles sin nombrar el APN privado, y la página de Personal no se pudo leer ([FN] de la [investigación](investigacion-scats-y-scoot.md#tecnologías-de-red)).
- Que ninguna resolución de ENACOM atribuya 5,850 a 5,925 GHz a transporte inteligente, y con qué autorización opera en esa banda la prueba de Kapsch. Habría que leer el Cuadro de Atribución de Bandas de Frecuencias vigente ([AE] y [AV] de la [investigación](investigacion-scats-y-scoot.md#prioridad-de-emergencia)). Desde la revisión de la decisión 8, de esto depende la radio principal. El 9/12 no se encontró ninguna resolución, y el cuadro no se pudo abrir ([FA] de la [investigación](investigacion-scats-y-scoot.md#variante-de-radio-v2x)).
- El alcance real de una radio V2X de 5,9 GHz entre edificios de CABA, y el de 900 MHz o 2,4 GHz para el plan alternativo.
- ~~Las normas de los mensajes y de la firma de V2X.~~ Resuelto el 9/12: SAE J2735 y J2945/B, ETSI TS 103 301, e IEEE 1609.2 con su perfil ETSI TS 103 097 ([EY] de la [investigación](investigacion-scats-y-scoot.md#variante-de-radio-v2x)).
