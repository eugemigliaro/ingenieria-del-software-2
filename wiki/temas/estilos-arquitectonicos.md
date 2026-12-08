# Estilos arquitectónicos

> **Alcance:** esta clase es posterior al recorte del primer parcial y no aparece en él. Ver [alcance del primer parcial](../parcial-1-alcance.md). Sí entra en el segundo parcial: ver [alcance del segundo parcial](../parcial-2-alcance.md). Fuentes: segunda mitad de la clase 8 (`CL08-P`, pp. 23–59) y, de la comisión del jefe de cátedra, la segunda parte de la clase 2 (`JC02`, pp. 11–37). Ante diferencias prevalece la serie `JC`: es la comisión del jefe de cátedra, que corrige los trabajos prácticos y el final (decisión del usuario del 8/12/2026). El jefe de cátedra presenta cada estilo con una tabla de ventajas y desventajas, que esta página incorpora.

## De describir a diseñar

El modelo 4+1 describe la arquitectura mediante cuatro vistas técnicas y escenarios que las validan; para diseñarla se recurre a estilos. [CL08-P, p. 23] Un **estilo arquitectónico** es un conjunto de decisiones de diseño, aplicables en un contexto particular, que restringen el diseño en pos de un beneficio particular. Seguir un estilo aporta consistencia y previsibilidad, y un mismo sistema puede combinar varios estilos si se aplican en contextos distintos. [CL08-P, p. 24] Kruchten llega a la misma idea desde las vistas: cada vista puede adoptar su propio estilo, por lo que varios estilos conviven en un sistema. [B01, p. 3]

El jefe de cátedra llega a los estilos desde el paso 1 de [Attribute Driven Design](arquitectura-y-atributos-de-calidad.md#los-pasos-de-add): conceptualizar el «tipo» de sistema que hay que construir. Formalmente, esos tipos son los estilos arquitectónicos: patrones de alto nivel que describen la organización general de un sistema en pos de ciertos atributos de calidad. Seguir un estilo da consistencia y previsibilidad, y varios estilos pueden combinarse en un mismo sistema si se aplican a contextos distintos. [JC02, p. 11]

Las dos series agrupan los estilos en los mismos cuatro dominios: dataflow, sistemas distribuidos, sistemas interactivos y sistemas basados en eventos. [CL08-P, p. 25]; [CL08-P, p. 34]; [CL08-P, p. 48]; [CL08-P, p. 52]; [JC02, p. 12]; [JC02, p. 22]; [JC02, p. 30]; [JC02, p. 34]

## Dataflow

Dominio que define cómo fluyen los datos por el sistema y cómo son procesados o transformados. Incluye batch secuencial, pipes & filters y capas jerárquicas. [CL08-P, p. 25]

| Estilo | Problema | Cómo | Cuándo usarlo | Trade-off | Ejemplo |
|---|---|---|---|---|---|
| Batch secuencial | Procesar grandes volúmenes de datos offline | Etapas una detrás de otra; cada fase consume la salida completa de la anterior | ETL, procesamiento nocturno, pipelines donde no importa la latencia | Simple pero lento: alta latencia | Compiladores: análisis léxico → sintáctico → semántico → optimización → generación de código |
| Pipes & filters | Procesar datos en flujo continuo | Filtros independientes conectados | Streaming, necesidad de paralelismo; Apache Camel, Spring Integration | Más flexible, pero más complejo de coordinar | Edición de imagen o video con filtros encadenados que muestran resultados parciales |
| Capas jerárquicas | Organizar la complejidad | Cada capa abstrae a la inferior | Sistemas grandes, arquitecturas enterprise, separación de responsabilidades | Claridad vs. posible impacto en performance | Protocolos de red OSI o TCP/IP |

La tabla sintetiza [CL08-P, p. 26], [CL08-P, p. 27] y [CL08-P, p. 28].

**Batch secuencial según el jefe de cátedra.** Los pasos son programas independientes; cada uno se completa antes de empezar el siguiente, y los datos pasan de un programa a otro como un todo, en general mediante archivos. [JC02, p. 13] La pregunta de diseño es qué hacer cuando falla el procesamiento de un registro. Hay tres opciones: [JC02, p. 14]

1. revertir todo y abortar el proceso;
2. guardar el punto de procesamiento, abortar y retomar más tarde;
3. saltear el registro para reprocesarlo después y seguir con el resto.

- **Ventajas:** procesos independientes y fáciles de testear; permite reprocesar sin perder información. [JC02, p. 14]
- **Desventaja:** no permite procesamiento en tiempo real. [JC02, p. 14]

**Pipes & filters según el jefe de cátedra.** Procesa los datos como un flujo continuo. Los filtros transforman sin retener estado, y no hace falta terminar un paso para empezar el siguiente; los pipes mueven datos entre filtros y flexibilizan las conexiones. [JC02, p. 15] Si un proceso aborta, hay que reiniciar el pipeline entero: al no tener estado, se pierde información. [JC02, p. 16]

- **Ventajas:** procesamiento en tiempo real; procesos simples, independientes y de un solo hilo forman un pipeline que el sistema operativo paraleliza automáticamente. [JC02, p. 16]
- **Desventaja:** baja tolerancia a errores en el procesamiento. [JC02, p. 16]

**Inferencia:** batch y pipes & filters son simétricos. Batch resigna el tiempo real a cambio de poder reprocesar; pipes & filters gana tiempo real a costa de la tolerancia a errores.

**Capas según el jefe de cátedra.** Cada capa provee servicios a la superior y es cliente de la inferior. No todos los sistemas pueden armarse en capas. La mayor dificultad es encontrar el nivel de abstracción adecuado, y el síntoma de no lograrlo son las capas que solo delegan en la inferior. Las capas pueden ser lógicas o físicas. [JC02, p. 17]

**Capas: ventajas y desventajas.** Dividen un sistema complejo mediante abstracción; las mejoras en una capa impactan en todo el sistema, y las capas suponen reusabilidad y fácil intercambio. Por otro lado, no todos los sistemas pueden estructurarse así, muchas capas pueden deteriorar la performance y los cambios suelen tener que replicarse en todas las capas. [CL08-P, p. 29]; [JC02, p. 18] El material muestra variantes de dos capas (cliente/servidor), tres capas (presentación, negocio y datos) y cuatro capas (cliente, web/servicios, lógica de negocio y base de datos). [CL08-P, p. 30]; [CL08-P, p. 31]; [CL08-P, p. 32] El jefe de cátedra las presenta como **capas físicas**: cliente y servidor; clientes, servidor de negocio y servidor de base de datos; y cliente, servidor web, servidor de aplicaciones y base de datos. [JC02, p. 19]; [JC02, p. 20]; [JC02, p. 21] Kruchten recomienda el estilo en capas para la vista de desarrollo, con la regla de que un subsistema solo depende de su misma capa o de capas inferiores. [B01, p. 8]

**Cómo elegir** según la palabra clave del problema: [CL08-P, p. 33]

- **«Volumen»** → batch: facturación y sistemas bancarios, liquidaciones, cierres diarios, cálculo de intereses y motores de recomendación offline.
- **«Flujo»** → pipes & filters: en Apache Kafka, los filtros son servicios de procesamiento de streams que validan, transforman, enriquecen o filtran mensajes, y los pipes son los topics, que transportan el flujo de forma desacoplada y persistente.
- **«Organización»** → capas: hardware → kernel → servicios → aplicaciones; aplicaciones web con Django o Spring; la pila de Android.

## Sistemas distribuidos

Dominio que define cómo se descubren los miembros de la red y cómo se comunican. Incluye broker, publish–subscribe, forwarder–receiver y client–dispatcher–server. [CL08-P, p. 34] Todos buscan lo mismo: desacoplar, escalar y distribuir. [CL08-P, p. 47]

| Estilo | Idea | Problema que resuelve | Ejemplos |
|---|---|---|---|
| Broker | Un intermediario central coordina la comunicación entre clientes y servidores, que usan proxies para hablar con él | Desacoplar y enrutar; la distribución es transparente para quien implementa | WhatsApp, Telegram, Slack, Discord; Uber, Rappi, PedidosYa; correo con SMTP/IMAP |
| Publish–subscribe | Un publisher notifica a muchos subscribers suscriptos; productores y consumidores no se conocen | Desacoplamiento total y escalabilidad | Seguir cuentas en redes sociales; MQTT en IoT; repartidores suscriptos a pedidos de su zona |
| Forwarder–receiver | Cada peer delega el envío en un forwarder, que serializa, y la recepción en un receiver, que deserializa | Transparencia en sistemas distribuidos con comunicación directa entre pares | — |
| Client–dispatcher–server | Un dispatcher decide a qué servidor ir y balancea carga | Distribución y disponibilidad; transparencia de ubicación | JNDI, Skype; Nginx, HAProxy, AWS ELB; Oracle RAC, MongoDB con sharding |

La tabla sintetiza [CL08-P, p. 35], [CL08-P, p. 36], [CL08-P, p. 37], [CL08-P, p. 38], [CL08-P, p. 39], [CL08-P, p. 41], [CL08-P, p. 42], [CL08-P, p. 43], [CL08-P, p. 44], [CL08-P, p. 45] y [CL08-P, p. 46].

Algunos detalles de los diagramas ayudan a distinguirlos:

- En **broker**, el diagrama ubica proxy-cliente, broker y proxy-servidor entre cliente y servidor, más un componente puente. [CL08-P, p. 35]
- **Publish–subscribe** mantiene la sincronización entre componentes cooperativos y es análogo al patrón de diseño Observer; el publisher envía el mensaje a un topic y el topic lo distribuye a cada suscriptor. [CL08-P, p. 38]; [CL08-P, p. 40]
- **Forwarder–receiver** encapsula la comunicación: los peers no saben cómo viaja la información. Cada peer tiene su propio forwarder (marshal, deliver, sendMsg) y su propio receiver (receive, unmarshal, receiveMsg) a ambos lados del límite entre procesos. [CL08-P, p. 42]; [CL08-P, p. 43]
- En **client–dispatcher–server**, el servidor se registra en el dispatcher y este establece la conexión; luego el cliente pide el servicio al servidor y recibe el resultado. [CL08-P, p. 44]

El jefe de cátedra agrega ventajas y desventajas para cada estilo:

| Estilo | Ventajas | Desventajas |
|---|---|---|
| Broker | Facilita el descubrimiento de servicios; los servicios pueden no estar expuestos directamente a la red | El broker es un punto único de falla (SPOF) con estado |
| Publish–subscribe | Publishers y subscribers no se conocen: solo conocen los topics; se pueden agregar y quitar suscriptores en forma transparente | Requiere consideraciones especiales sobre la pérdida de eventos |
| Forwarder–receiver | Simplifica el uso y consumo de servicios remotos, que se consumen como métodos locales; CORBA y Java RMI son implementaciones | Esconde la complejidad, pero no la elimina |
| Client–dispatcher–server | Transparencia de ubicación: permite conectarse aunque el servidor no tenga una dirección fija | — |

La tabla sintetiza [JC02, p. 23], [JC02, p. 24], [JC02, p. 25], [JC02, p. 26], [JC02, p. 27], [JC02, p. 28] y [JC02, p. 29]. Para client–dispatcher–server, el jefe de cátedra da como ejemplos las apps de mensajería y videoconferencia, y BitTorrent. [JC02, p. 29]

**Inferencia a partir de los diagramas:** en broker el intermediario sigue en el camino de cada mensaje; en client–dispatcher–server, el dispatcher localiza el servidor y establece la conexión, pero no transporta cada pedido. En publish–subscribe, el emisor ni siquiera sabe quién recibirá el evento.

## Sistemas interactivos y MVC

La mayoría del software interactúa con el usuario; el objetivo de estos estilos es separar la funcionalidad principal de las vistas de presentación. Los principales son MVC, PAC, MVP y VIPER; la clase desarrolla solo MVC. [CL08-P, p. 48]

MVC se originó a principios de los años 80 en Smalltalk y divide la aplicación en tres tipos de componentes: el **modelo** contiene la funcionalidad principal y la información; la **vista** muestra información al usuario; el **controlador** maneja las entradas del usuario. [CL08-P, p. 49] En el diagrama, la vista envía eventos de entrada al controlador, el controlador modifica el modelo y también la vista, y el modelo actualiza la vista. [CL08-P, p. 50]

- **Ventajas:** múltiples vistas del mismo modelo, vistas sincronizadas y una base potencial para construir un framework. [CL08-P, p. 51]
- **Desventajas:** un número de actualizaciones potencialmente alto y alto acoplamiento entre los tres componentes. [CL08-P, p. 51]

El jefe de cátedra define el objetivo del dominio como separar la lógica de negocio de las vistas de presentación. [JC02, p. 30] En su versión, el modelo guarda el estado de la aplicación y las reglas de negocio, y el controlador recibe los inputs del usuario y orquesta la actualización. [JC02, p. 31] El diagrama es el mismo. [JC02, p. 32] Como ventajas da las vistas múltiples del mismo modelo y la independencia entre vistas y datos. Como desventaja, el efecto cascada (*trickle effect*) entre componentes cuando cambia el modelo de datos. [JC02, p. 33]

## Sistemas basados en eventos

El sistema se subdivide en componentes individuales que se comunican entre sí. Conceptualmente hay tres tipos: **productores de eventos**, **canal** y **consumidores de eventos**. El canal puede ser una conexión directa sobre HTTP, TCP/IP u otro protocolo, un bus o PubSub, entre otras formas. [CL08-P, p. 52]

| Tipo de procesamiento | Definición | Ejemplos del material |
|---|---|---|
| Single Event Processing | Procesa eventos de a uno, en forma aislada | Sensor IoT que dispara una alarma; cajero automático que valida saldo y entrega dinero |
| Event Stream Processing | Procesa un flujo continuo de eventos aplicando transformaciones, agregaciones o filtros en línea | Google Analytics en tiempo real; timeline de Twitter; tracking de Uber; Apache Kafka |
| Complex Event Processing | Detecta patrones complejos a partir de múltiples eventos simples correlacionados en tiempo y espacio | Detección de fraude bancario; bloqueo tras varios intentos de login fallidos |
| Online Event Processing | Procesa eventos en tiempo real, casi sin latencia, para reaccionar de inmediato | Carrito de Amazon; trading en milisegundos |

La tabla resume [CL08-P, p. 53] y [CL08-P, p. 54]. El repaso del segundo parcial reproduce las mismas definiciones con un solo ejemplo por tipo, más fácil de recordar: [CL12-REP, p. 7]

| Tipo | Ejemplo del repaso |
|---|---|
| Single Event Processing | Un sensor IoT de temperatura manda un evento y el sistema dispara una alarma si pasa de 30 °C |
| Event Stream Processing | Analizar todos los clics de un sitio web para obtener métricas |
| Complex Event Processing | Detectar fraude combinando muchos retiros pequeños con un acceso desde una IP inusual |
| Online Event Processing | Registrar en tiempo real el clic de un usuario en un e-commerce y actualizar su carrito |

**Inferencia:** la diferencia clave entre stream y complex es que el primero transforma o agrega un flujo, mientras que el segundo correlaciona eventos distintos para detectar un patrón que ninguno revela por separado.

El procesamiento de eventos aparece hoy en microservicios, sistemas de tiempo real, plataformas de streaming —play, pausa y skip como eventos— e IoT, con ejemplos como Netflix, Amazon, Uber y Spotify. [CL08-P, p. 55]

- **Ventaja:** los subsistemas son altamente independientes y pueden desarrollarse, escalarse y ponerse en producción por separado. [CL08-P, p. 56]; [JC02, p. 35]
- **Desventajas:** reproducir situaciones particulares o determinar la causa raíz de un problema puede ser complejo. Además, rastrear una operación de punta a punta o garantizar un tiempo de procesamiento **requiere construir capacidades dedicadas**. [JC02, p. 35] La diapositiva de la clase 8 deja esta última oración incompleta; la del jefe de cátedra la completa. [CL08-P, p. 56]

El jefe de cátedra presenta este dominio como la forma de crear sistemas distribuidos con bajo acoplamiento, con los mismos tres tipos de componentes, las mismas formas de canal y los mismos cuatro tipos de procesamiento, aunque sin ejemplos. [JC02, p. 34]

## Otros estilos y cierre

Existen muchos otros estilos: repositorios y blackboards, máquinas virtuales e intérpretes, sistemas basados en reglas, patrones de servidores web y patrones de concurrencia. [CL08-P, p. 57]; [JC02, p. 36] La bibliografía recomendada es el paper del 4+1 de Kruchten y *Patterns of Enterprise Application Architecture* de Martin Fowler (Addison-Wesley, 2002). [CL08-P, p. 59] El jefe de cátedra cita solo el libro de Fowler. [JC02, p. 37]

El cierre de la clase resume: **arquitectura de software = vistas + estilos**. Las vistas dicen cómo *describir* el sistema: son perspectivas distintas y cada una responde a una pregunta. Los estilos dicen cómo *diseñarlo*: son decisiones de alto nivel que restringen y guían el diseño. Sobre un mismo sistema, preguntas distintas llevan a vistas distintas, y decisiones distintas llevan a diseños distintos. [CL08-P, p. 58]

## Estilos y atributos de calidad

**Síntesis entre clases:** cada estilo favorece algunos atributos de calidad de la [clase 7](arquitectura-y-atributos-de-calidad.md) y penaliza otros.

| Estilo | Favorece | Cuesta | Evidencia |
|---|---|---|---|
| Batch secuencial | Simplicidad, testeabilidad, reprocesamiento sin pérdida | Latencia: no hay tiempo real | [CL08-P, p. 26]; [JC02, p. 14] |
| Pipes & filters | Flexibilidad, paralelismo, tiempo real | Coordinación; baja tolerancia a errores | [CL08-P, p. 27]; [JC02, p. 16] |
| Capas | Reusabilidad, intercambio, separación de responsabilidades | Performance; cambios replicados entre capas | [CL08-P, p. 29]; [JC02, p. 18] |
| Broker | Descubrimiento de servicios; servicios no expuestos a la red | Punto único de falla con estado | [JC02, p. 24] |
| Publish–subscribe | Desacoplamiento y escalabilidad | Pérdida de eventos | [CL08-P, p. 39]; [JC02, p. 26] |
| Forwarder–receiver | Simplicidad para consumir servicios remotos | Oculta la complejidad sin eliminarla | [JC02, p. 28] |
| Client–dispatcher–server | Distribución, disponibilidad, transparencia de ubicación | — | [CL08-P, p. 45]; [JC02, p. 29] |
| MVC | Vistas múltiples y sincronizadas; independencia entre vistas y datos | Muchas actualizaciones, acoplamiento, efecto cascada | [CL08-P, p. 51]; [JC02, p. 33] |
| Basado en eventos | Independencia de desarrollo, escalado y despliegue | Trazabilidad y diagnóstico; capacidades dedicadas para seguimiento y tiempos | [CL08-P, p. 56]; [JC02, p. 35] |

**Inferencia:** el casillero vacío no significa que el estilo no tenga costo, sino que ninguna de las dos series lo explicita. Por ejemplo, el dispatcher también es un componente central cuya disponibilidad conviene evaluar (conocimiento general).

## Conexiones

- Cómo documentar la arquitectura resultante: [modelo 4+1](documentacion-de-arquitectura-y-modelo-4-mas-1.md).
- Por qué elegir un estilo u otro: drivers y trade-offs en [atributos de calidad](arquitectura-y-atributos-de-calidad.md).
- Cómo comprobar que el estilo elegido cumple: [evaluación de arquitecturas](evaluacion-de-arquitecturas.md). La actividad de la clase 9 pide combinar un pipeline dataflow, un estilo distribuido y un manejo de eventos. [CL09-P, p. 2]
- La degradación arquitectónica mencionada en [calidad de software](calidad-de-software.md) es, en parte, la erosión de estas decisiones de estilo. **Inferencia.**
- El caso CAAS combina particionado, capas, cliente-servidor y broadcast, y en el [caso de estudio ATAM](evaluacion-de-arquitecturas.md#atam-en-la-práctica-caso-de-estudio-de-hariharan) cada enfoque se vincula con los atributos que favorece. [B03, p. 41]
- Las [arquitecturas de integración](arquitecturas-de-integracion.md) reutilizan estos estilos a escala empresarial: el integration hub y el ESB actúan como un broker central, y los microservicios prefieren publish–subscribe y eventos para comunicarse. [CL11-INT, p. 3]; [B07, p. 22] **Inferencia.**
