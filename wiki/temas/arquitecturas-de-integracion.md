# Arquitecturas de integración

> **Alcance:** esta clase es posterior al recorte del primer parcial y no aparece en él. Ver [alcance del primer parcial](../parcial-1-alcance.md). Sí entra en el segundo parcial: ver [alcance del segundo parcial](../parcial-2-alcance.md). Fuente principal: presentación de arquitecturas de integración, `CL11-INT`. Casi todas sus diapositivas son solo imagen, así que se revisaron renderizadas. Lecturas complementarias de la misma clase, las tres de Kim J. Clark, arquitecto de integración de IBM: la serie *The benefits of agile integration*, partes 1 y 2 (`B05` y `B06`, 2018), y la presentación *Microservices: how they relate to ESB, APIs and messaging* (`B07`).
>
> **Fuente prioritaria:** la clase 6 de la comisión del jefe de cátedra, `JC06`, cubre el mismo tema con más patrones de microservicios. Ante una diferencia con `CL11-INT` o con Clark, prima `JC06`: es la comisión del jefe de cátedra, que corrige los TP y el final (decisión del usuario del 8/12/2026). Varias de sus diapositivas son solo imagen y se revisaron renderizadas.
>
> **Advertencia (inferencia):** las tres lecturas son de un proveedor de productos de integración y mencionan productos de IBM. Sirven para entender los patrones, no como evaluación neutral de herramientas. Ante una diferencia con la presentación, prima la clase; ver [Dudas y conflictos](../dudas-y-conflictos.md).

## El problema

Una empresa tiene muchos sistemas independientes —ERP, CRM, facturación, BI, sistemas legados— que necesitan intercambiar datos y funciones. La clase recorre cómo cambió la forma de conectarlos, de las integraciones punto a punto a los microservicios. [CL11-INT, p. 2]; [CL11-INT, p. 10]; [CL11-INT, p. 25]

Clark agrega una aclaración de vocabulario: los **sistemas de registro** (*systems of record*) ejecutan las transacciones críticas del negocio y suelen ser antiguos. Los **sistemas de interacción** (*systems of engagement*) son los nuevos canales hacia los consumidores, donde la innovación es rápida. [B05, p. 9] Gran parte de la integración consiste en exponer los primeros a los segundos. **Inferencia.**

## Estrategias de integración

`JC06` abre la clase con una matriz de estrategias. Las columnas indican el modo de intercambio: por lotes, por eventos o conectado. Las filas indican el alcance: local, empresa o público/socios. [JC06, p. 2]

| Alcance | Por lotes | Por eventos | Conectado |
|---|---|---|---|
| Público / socios | Transferencia batch B2B | Gestión de eventos externos | Exposición externa de APIs |
| Empresa | Hub and spoke por lotes | Hub and spoke por eventos | Exposición empresarial de servicios o APIs |
| Local | Transferencia batch directa | Punto a punto por eventos | Acceso directo en tiempo real |

**Inferencia:** la matriz sirve para ubicar cada integración de un caso antes de elegir la tecnología. Una carga nocturna entre dos sistemas propios es batch local; publicar una API para socios es exposición externa.

## Evolución de las arquitecturas de integración

| Época | Arquitectura | Qué aporta | Qué cuesta | Evidencia |
|---|---|---|---|---|
| Principios de los 90 | **Punto a punto:** cada aplicación tiene código de integración específico contra cada otra | Simple | Desorden | [CL11-INT, p. 2] |
| Fines de los 90 | **Integration hub (middleware):** un intermediario con adaptadores entre todos los sistemas | Evita la maraña punto a punto; desacopla las aplicaciones | — | [CL11-INT, p. 3] |
| Principios de los 2000 | **ESB:** un gateway de exposición de servicios sobre el hub | Reutilización, bajo acoplamiento y gestión centralizada de servicios | — | [CL11-INT, p. 4] |
| Cerca de 2010 | **SOA como capa interna + APIs REST hacia afuera** | Apertura a la web y a los móviles; integraciones más chicas y rápidas | — | [CL11-INT, p. 5] |
| Después de 2010 | **APIs como interfaces de negocio** | La empresa se vuelve una plataforma abierta: se pasa de conectar sistemas a conectar ecosistemas | — | [CL11-INT, p. 6] |

Los casilleros vacíos no implican que no haya costos: la clase los trata más adelante, en las conclusiones de SOA. [CL11-INT, p. 12]

`JC06` recorre las mismas etapas con los mismos diagramas, pero cambia dos ubicaciones:

- **ESB a fines de los 90.** Dibuja el ESB como un bus al que se conectan BI, Billing, CRM, ERP, SCM y Legacy, con BPM, BAM, gobierno y registro alrededor. Lo pone en la misma época que el integration hub. [JC06, p. 5]; [JC06, p. 6]
- **Exposición de servicios a principios del 2000.** Para esa época muestra el *Service Exposure Gateway* sobre el integration hub, sin llamarlo ESB. [JC06, p. 10]

Ante esta diferencia con `CL11-INT`, se sigue a `JC06`; ver [la sección sobre el ESB](#esb-enterprise-service-bus).

### Exposición creciente de funcionalidades de negocio

Para `JC06`, los mecanismos de integración no son una moda, sino la evolución de cómo se exponen las funcionalidades de negocio. [JC06, p. 14]; [JC06, p. 15] Un gráfico de Google Trends, de 2004 en adelante, muestra que el interés por EAI y por SOA cae mientras sube el de microservicios. [JC06, p. 14]

La escalera de la p. 15 asocia cada escalón a una etapa: [JC06, p. 15]

| Escalón | Etapa |
|---|---|
| APIs de bajo nivel (plataforma o paquete) | — |
| Integración de aplicaciones | ESB |
| Exposición de servicios en la empresa | SOA |
| Exposición de servicios o APIs a consumidores externos conocidos | API + SOA |
| Exposición pública de APIs | API + microservicios |
| ¿Futuro? | — |

Al subir la escalera aumentan la propiedad del negocio sobre las interfaces y el desacoplamiento, y se amplía la audiencia. [JC06, p. 15]

### Punto a punto

Cada sistema tiene interfaces específicas contra cada otro sistema. La ventaja es la simplicidad; la desventaja, el desorden. [CL11-INT, p. 2] Con muchos sistemas —BI, ERP, CRM, Billing, SCM y Legacy en el ejemplo— aparecen dependencias entre sistemas, alto acoplamiento, dificultad de mantenimiento y responsabilidades poco claras. **Cada sistema nuevo obliga a tocar medio mapa.** [CL11-INT, p. 10] `JC06` lista los mismos cuatro problemas. Su diagrama muestra cuatro aplicaciones, cada una con su propio código de integración, conectadas todas con todas. [JC06, p. 3]; [JC06, p. 4]

Según Clark, antes del 2000 la integración era casi exclusivamente asíncrona, mediante archivos y mensajes. Escribir código para cada integración punto a punto era caro y producía una red compleja de interacciones. [B05, p. 2]

**Inferencia:** con *n* sistemas conectados todos con todos hay hasta *n*(*n*−1)/2 integraciones; con un intermediario, alcanza con *n* conexiones.

### Integration hub

Para evitar la maraña de integraciones punto a punto se introduce un **intermediario que «rutea»**: hace transformación de datos, mediación de protocolos, orquestación simple y desacoplamiento entre aplicaciones. Es el **middleware**, que se conecta con las aplicaciones mediante **adaptadores** sobre colas, HTTP/SOAP, RMI, JDBC y otros protocolos. [CL11-INT, p. 3]

El diagrama separa dos grupos de capacidades del hub: [CL11-INT, p. 3]

- **Integración canónica:** traducción de datos, ruteo y distribución, y composición.
- **Adaptación:** manejo de datos, *framework* de interacción, gestión de conexiones, API de bajo nivel, conversión de protocolos y comunicación de transporte.

`JC06` repite el mismo diagrama para fines de los 90. [JC06, p. 5]

Clark llama a este patrón **hub-and-spoke**: un hub con conectores reutilizables entre todos los sistemas, que simplifica la conectividad y permite reutilizar parte del trabajo. Insiste en que es **anterior al ESB y distinto de él**, aunque se implemente con el mismo producto: es asíncrono y basado en eventos, y todavía no expone servicios. [B05, p. 2]

### ESB (Enterprise Service Bus)

A principios del 2000, la clase muestra el ESB como la combinación de un **Service Exposure Gateway** y el **Integration Hub**, entre los consumidores y los sistemas operacionales —Cobol, aplicaciones legadas, ERP, CRM—. [CL11-INT, p. 4]

- **Lo nuevo:** gestiona la exposición de servicios internos y aplica políticas de seguridad, visibilidad y virtualización. Las capacidades de exposición del diagrama son virtualización, visibilidad, gestión de tráfico y seguridad. [CL11-INT, p. 4]
- Un **service registry** se usa en tiempo de diseño y en tiempo de ejecución. [CL11-INT, p. 4]
- **Tendencia EAI:** elimina silos de datos, automatiza workflows y unifica datos. [CL11-INT, p. 4]

Clark reconstruye el origen del término. Con HTTP, XML y SOAP surgió la promesa de que cualquier sistema pudiera descubrir a otro y hablarle mediante llamadas sincrónicas, y así nació SOA. Pero los sistemas de registro tenían protocolos y formatos antiguos, y algo tenía que mediar. [B05, p. 3] El término ESB se acuñó para ese **patrón de exposición sincrónica** vía web services: un «bus» centralizado que expone «servicios» a toda la «empresa». [B05, p. 4] Como al principio un solo componente —el *integration runtime*— implementaba los dos patrones, el hub y la exposición, ese componente pasó a llamarse ESB sin distinción. [B05, p. 4] Ver la discrepancia de vocabulario en [Dudas y conflictos](../dudas-y-conflictos.md).

**Versión de `JC06`, que prima:** el ESB es el bus central de la integración de aplicaciones. Todos los sistemas se conectan a él, y BPM, BAM, gobierno y registro lo rodean. [JC06, p. 6] Desde el ESB se dirige la orquestación de servicios. [JC06, p. 11] En la escalera de exposición, el ESB corresponde a la integración de aplicaciones, y SOA, al escalón siguiente: la exposición de servicios a toda la empresa. [JC06, p. 15] El gateway de exposición sobre el hub aparece a principios del 2000, sin el rótulo ESB. Lo usan consumidores internos, y un registro de servicios lo asiste en diseño y en ejecución. [JC06, p. 10] **Inferencia:** coincide con la definición de `CL11-INT` —canal central de comunicación entre servicios— [CL11-INT, p. 11], pero no con su diagrama de la p. 4, que llama ESB al gateway sobre el hub.

### APIs, apertura al exterior y economía de APIs

**Cerca de 2010.** Con la madurez de la Web 2.0, AJAX, JSON y las primeras APIs REST, los servicios SOA quedan como **capa de integración interna**. Hacia afuera se agrega una exposición de grano fino, con APIs RESTful por aplicación, en una DMZ. [CL11-INT, p. 5] El cambio implica: [CL11-INT, p. 5]

- apertura hacia el exterior, a la web y los móviles;
- integraciones más chicas y rápidas, sin tanta infraestructura;
- mayor granularidad: ya no se exponen «servicios empresariales enormes», sino funcionalidades específicas.

**Después de 2010.** Las APIs dejan de ser conectores y se vuelven **interfaces de negocio**. La empresa se convierte en una plataforma abierta, capaz de escalar gracias a integraciones externas. El diagrama distingue pocos consumidores internos bien conocidos, decenas de aplicaciones externas y cientos de «experimentadores» externos. El diferencial: la API es una interfaz pública y otros construyen valor alrededor de ella; no es solo un integrador interno. [CL11-INT, p. 6]

`JC06` usa los mismos dos diagramas. [JC06, p. 12]; [JC06, p. 13]

- **Cerca de 2010:** el navegador habla HTML/HTTP y JSON/HTTP vía Ajax con un servidor HTTP en la DMZ. Detrás hay un servidor de aplicaciones, que llama por SOAP/HTTP a la exposición interna de servicios, y esta, al integration hub. El diagrama contrapone dos granularidades: APIs RESTful de grano fino y alcance de aplicación, y *web services* de grano grueso y alcance empresarial. [JC06, p. 12]
- **Después de 2010:** la exposición externa en la DMZ se apoya en la exposición empresarial, y el diagrama ya no dibuja el hub. [JC06, p. 13]

Clark explica cómo se llegó ahí:

- Las interfaces SOAP resultaron complejas, y los servicios RESTful con JSON/HTTP se volvieron el mecanismo popular de exposición. [B05, p. 6]
- Exponer no alcanza: el servicio tiene que poder descubrirse y aprenderse a usar, y el proveedor necesita controlar el tráfico y la seguridad. Esas capacidades se separaron en un **gateway de exposición** y evolucionaron hacia la **gestión de APIs** (*API management*): limitación de tráfico, cifrado, seguridad, portales para autosuscribirse y analíticas de uso. [B05, p. 6]; [B05, p. 7]
- Muchos sistemas modernos ya ofrecen una interfaz HTTP y solo necesitan exposición controlada. El *integration runtime* queda para lo complejo: protocolos o formatos poco usuales, composición de varios pedidos o transaccionalidad. [B05, p. 7]
- Las APIs salieron de la empresa, primero con el patrón **back-end-for-front-end** (BFF): APIs hechas a medida de una aplicación móvil o de una SPA. Después, para que cualquier socio pudiera escribir aplicaciones. [B05, p. 8]
- Las APIs externas apuntan menos a la reutilización y más a nichos de negocio nuevos; de ahí la **economía de APIs**. [B05, p. 9]

## SOA (Service Oriented Architecture)

### Definición

Según la clase, SOA: [CL11-INT, p. 8]

- es un **estilo arquitectónico**;
- implementa las funcionalidades de negocio como **servicios independientes**;
- exige **interfaces bien definidas** y contratos públicos;
- permite que los servicios sean **descubiertos**, invocados y reutilizados por otros sistemas, dentro o fuera de la organización.

> SOA organiza una o varias aplicaciones como un **ecosistema de servicios autónomos** que colaboran entre sí mediante **mensajes estandarizados**. [CL11-INT, p. 8]

El **service registry** funciona como un catálogo donde buscar qué hace cada servicio, cómo se llama y cómo invocarlo. [CL11-INT, p. 8]

### Principios de diseño

| Principio | Significado |
|---|---|
| Contratos estandarizados | Los servicios de un mismo inventario siguen los mismos principios de diseño de contratos |
| Bajo acoplamiento | Del servicio respecto de su entorno, y a su vez bajo acoplamiento impuesto a sus consumidores |
| Abstracción | Los contratos contienen solo lo esencial; no hay más información que la publicada en ellos |
| Reutilización | Contenedores de lógica agnóstica, fácilmente reutilizable en distintos contextos |
| Autonomía | Alto control sobre el entorno de ejecución subyacente |
| Ausencia de estado | El servicio no conserva información entre una invocación y la siguiente |
| Capacidad de ser descubiertos | Metadatos que permiten descubrirlos e interpretarlos |
| Capacidad de ser combinados | Se componen para formar lógicas más complejas |

La tabla resume [CL11-INT, p. 9]. **Conocimiento general:** coinciden con los ocho principios de orientación a servicios de Thomas Erl.

La **ausencia de estado** habilita tres beneficios: escalabilidad horizontal, porque el servicio puede ejecutarse en varios nodos; confiabilidad y tolerancia a fallos, porque si un nodo cae otro puede continuar; y desacoplamiento. [CL11-INT, p. 9]

### Arquitectura con integración SOA

El diagrama del caso **Telecom–IBM, «Súper Integración»**, conecta BI, Billing, CRM, ERP, SCM y Legacy a un **Enterprise Service Bus**, y sobre él ubica a los consumidores: *service consumers*, un portal y aplicaciones compuestas. [CL11-INT, p. 11] Sus componentes:

| Componente | Función |
|---|---|
| ESB | Middleware que actúa como canal central de comunicación entre servicios; permite que sistemas y servicios se hablen sin conectarse directamente |
| BPM (*Business Process Management*) | Orquesta y coordina los servicios para ejecutar procesos de negocio de punta a punta |
| Governance y Registry | Seguridad, políticas de acceso, control de versiones, monitoreo y auditoría, gestión de tráfico y cumplimiento de contratos |
| Business Activity Monitoring | Aparece en el diagrama, sin descripción en la diapositiva; `JC06` lo define (ver abajo) |

La tabla resume [CL11-INT, p. 11]. `JC06` usa el mismo diagrama para el ESB de fines de los 90. [JC06, p. 6]

### BPM y BAM

- **BPM (*Business Process Management*):** define y gestiona los procesos de la organización con una herramienta y, idealmente, un lenguaje de representación: BPMN (*Business Process Modeling Notation*) o BPEL (*Business Process Execution Language*). Los procesos son flujos de pasos humanos o automáticos que se pueden mejorar para aumentar su eficacia. [JC06, p. 7]
- **BAM (*Business Activity Monitoring*):** controla en tiempo real el cumplimiento de los procesos de negocio. Muestra qué pasa en el negocio en ese momento y permite actuar antes de que haya problemas, con umbrales y notificaciones. [JC06, p. 7]

El ejemplo de la clase es un proceso de préstamo en WS-BPEL. Obtiene la información del cliente, chequea el fraude con una tarea humana, pide la calificación crediticia a un sistema PeopleSoft existente, decide la aprobación y ofrece servicios adicionales. Esa última decisión la toman reglas de negocio: si se aprueba, se ofrece una tarjeta gold; si no, asesoramiento crediticio. Una máquina de estados del negocio sigue la carta enviada y el inicio de los pagos. [JC06, p. 8] **Inferencia:** el BPM orquesta servicios existentes, y las reglas de negocio quedan separadas del flujo para poder cambiarlas rápido.

### Gobierno de SOA

Consumidores y proveedores de servicios ejecutan procesos distintos y los desarrollan y gestionan departamentos distintos. Para que SOA funcione, varias aplicaciones deben compartir servicios comunes y reutilizables, y eso exige mucha coordinación. [JC06, p. 9] El gobierno incluye: [JC06, p. 9]

- definición del servicio: alcance, interfaz y límites;
- ciclo de vida de su implementación;
- control de versiones, incluida la compatibilidad;
- migración: desaprobación y caducidad;
- registro de servicios y sus dependencias;
- modelo de gestión: modelos de datos canónicos;
- supervisión: determinación de problemas;
- propiedad del servicio dentro de la organización;
- pruebas, para evitar pruebas duplicadas;
- seguridad, con los rangos de protección aceptables.

### Granularidad y composición de servicios

Los servicios de **grano fino** son la base de negocio sobre la que se desarrolla funcionalidad. Los de **grano grueso** son más complejos y se construyen a partir de servicios de grano fino, quizás con algún agregado. Así se arman funcionalidades muy complejas con servicios básicos, sumando validaciones, transaccionalidad y contingencias. [JC06, p. 11]

Hay dos estrategias de composición: [JC06, p. 11]

- **Orquestación:** la dirige el ESB.
- **Coreografía:** la coordinan los servicios entre sí.

**Inferencia:** la orquestación centraliza el flujo y lo hace visible, pero suma dependencia del ESB. La coreografía evita el centro, a costa de que el flujo completo no esté en ningún lugar, como en los [sistemas basados en eventos](estilos-arquitectonicos.md#sistemas-basados-en-eventos).

### Conclusiones de la clase

- SOA sigue siendo el modelo más usado en las empresas para integrar sus aplicaciones corporativas.
- Resuelve los problemas clásicos de integración en forma satisfactoria.
- Necesita un **governance centralizado**: es apta para ciertas organizaciones y contextos, no para todos.
- Tiene limitaciones en escalabilidad, tolerancia a fallos, desarrollo rápido y deployments frecuentes.

Integra las aplicaciones de manera más ordenada y centralizada, pero puede volverse pesada: requiere gobierno, control de contratos, versionado y monitoreo. [CL11-INT, p. 12] `JC06` repite tres de estas conclusiones: es el modelo más usado en las empresas, resuelve bien los problemas clásicos y tiene limitaciones en escalabilidad, tolerancia a fallos, desarrollo rápido y deployments frecuentes. [JC06, p. 16]

### Qué falló en el ESB centralizado

Clark explica por qué el patrón ganó mala fama. Casi siempre se implementó **una sola infraestructura para toda la empresa**, con decenas o cientos de integraciones en el mismo clúster. Al principio había buenas razones: se compartían costos de hardware y software, se aprovisionaba una vez y había un solo equipo especializado. [B05, p. 4]; [B05, p. 5] Además, era difícil financiar un programa transversal que solo se justificaba si los servicios se reutilizaban. [B05, p. 5] Los problemas: [B05, p. 5]; [B05, p. 6]

- Un cambio en una interfaz podía desestabilizar otras no relacionadas, y obligaba a extensas pruebas de regresión.
- Los runtimes eran tan grandes que no se querían reiniciar; se parchaban en vivo, y eso hacía difícil replicar ambientes y generaba resistencia a los cambios.
- La alta disponibilidad y la recuperación ante desastres eran caras, y escalar requería planificación previa.
- Actualizar el middleware era riesgoso, así que los servidores quedaban varias versiones atrás.
- Los especialistas conocían la herramienta de integración, pero no las aplicaciones que exponían.
- Se formaban equipos «SOA» separados, que recibían trabajo en cascada y agregaban una dependencia a cada proyecto.
- El descubrimiento de servicios era inmaduro, y la documentación quedaba desactualizada o directamente no existía.

El resultado fue que el equipo SOA se volvió un **cuello de botella** en lugar de un habilitador. [B05, p. 6]

**Inferencia:** esto explica una aparente tensión de la clase. Los principios de SOA prometen escalabilidad horizontal y tolerancia a fallos [CL11-INT, p. 9], pero las conclusiones le atribuyen limitaciones en esos mismos atributos [CL11-INT, p. 12]. Los servicios sin estado escalan; lo que no escala es la **infraestructura centralizada del ESB**, cara de replicar y de escalar. [B05, p. 5]

## Microservicios

### Qué busca cada enfoque

Las organizaciones más modernas suelen tener más software propio, y su mecanismo de integración preferido son los microservicios. [JC06, p. 17] Los dos enfoques persiguen objetivos distintos: [JC06, p. 17]

- **SOA** resuelve primero un problema de integración y, después, de gobierno.
- **Los microservicios** buscan, ante todo, que la organización pueda crecer e ir más rápido.

### El desafío: moverse rápido sin romper nada

El desafío actual es entregar cambios rápido sin destruir producción. Para eso hacen falta CI/CD, tests automáticos, despliegues automatizados y *feature flags*. [CL11-INT, p. 14] La clase muestra cuatro métricas de desempeño de la entrega de software, con cuatro niveles: [CL11-INT, p. 14]

| Métrica | Elite | High | Medium | Low |
|---|---|---|---|---|
| Frecuencia de despliegue | A demanda, varios por día | Entre una vez por semana y una por mes | Entre una vez por mes y una cada seis meses | Menos de una vez cada seis meses |
| *Lead time* de cambios (de commit a producción) | Menos de una hora | Entre un día y una semana | Entre un mes y seis meses | Más de seis meses |
| Tiempo de restauración del servicio | Menos de una hora | Menos de un día | Entre un día y una semana | Más de seis meses |
| Tasa de fallas por cambio | 0–15 % | 16–30 % | 16–30 % | 16–30 % |

**Conocimiento general:** son las cuatro métricas DORA. Los valores coinciden con el informe *Accelerate State of DevOps* de 2021; la diapositiva no cita la fuente.

### Microservicios como habilitador de velocidad: DORA 2017

`JC06` usa otra fuente, y la cita: la tabla de desempeño de TI por grupo del *2017 State of DevOps Report*, de Puppet y DORA. Tiene tres grupos y tres métricas: [JC06, p. 18]

| Métrica | Alto | Medio | Bajo |
|---|---|---|---|
| Frecuencia de despliegue | A demanda, varios por día | Entre una vez por semana y una por mes | Entre una vez por semana y una por mes* |
| *Lead time* de cambios | Menos de una hora | Entre una semana y un mes | Entre una semana y un mes* |
| Tiempo medio de recuperación (MTTR) | Menos de una hora | Menos de un día | Entre un día y una semana |

La cátedra superpone en rojo «46x», «440x», «24x» y «Netflix: 16 minutes», sin explicarlos. [JC06, p. 18] **Inferencia:** los multiplicadores comparan al grupo alto con el bajo, y el dato de Netflix ilustra un *lead time* de minutos. Ante una pregunta, priorizar esta tabla, que es la de la comisión del jefe de cátedra, y mencionar que `CL11-INT` muestra una versión posterior, con cuatro niveles y la tasa de fallas por cambio.

### Qué se necesita

La clase arma un triángulo con tres vértices: **procesos** (DevOps y continuous delivery/deployment, rotulado «Prácticas»), **organización** (equipos pequeños y autónomos, rotulado «Agilidad») y **arquitectura**, con un signo de pregunta. Junto a la arquitectura aparece la nota «No es suficiente». [CL11-INT, p. 15] **Inferencia:** prácticas y agilidad no alcanzan si la arquitectura no acompaña; la diapositiva siguiente presenta el monolito como enfoque tradicional.

### Enfoque tradicional: el monolito

La aplicación se despliega como un **único `.jar`**. El ejemplo es FTGO, una aplicación de pedidos de comida con módulos de gestión de restaurantes, pedidos, entregas, pagos, notificaciones y facturación. La usan repartidores, consumidores y restaurantes mediante una API REST y una UI web, y se conecta a Twilio, Amazon SES, Stripe y MySQL mediante adaptadores. [CL11-INT, p. 16] **Conocimiento general:** FTGO es el ejemplo del libro *Microservices Patterns*, de Chris Richardson; los diagramas de las pp. 16–17 y 21–23 siguen ese libro.

**Con el tiempo, el monolito se vuelve una limitación.** Una organización de desarrollo grande trabaja sobre una sola base de código, lo que genera sobrecarga de comunicación y coordinación. Además, el camino del commit a producción es arduo: los cambios esperan en cola hasta que se prueban manualmente. [CL11-INT, p. 17] Consecuencias: [CL11-INT, p. 17]

- código complejo;
- lento pasaje de commit a deploy;
- dificultades para escalar;
- problemas de tolerancia a fallos;
- cautividad en un stack tecnológico potencialmente obsoleto.

`JC06` lo llama **monolito con arquitectura hexagonal** y lista los mismos cinco problemas. [JC06, p. 19]; [JC06, p. 20] En su diagrama, la lógica de negocio ocupa el hexágono interior: gestión de restaurantes, pedidos, entregas, pagos, notificaciones y facturación. Los puertos están en su borde. Los **adaptadores de entrada** son la API REST, que invocan las apps móviles de repartidores y consumidores, y la UI web, que usan los restaurantes. Los **adaptadores de salida** invocan Twilio, Amazon SES y Stripe, servicios en la nube, y MySQL. [JC06, p. 19]

**Inferencia:** la arquitectura hexagonal ordena bien el código, porque el negocio no depende de las tecnologías de los bordes. Pero no resuelve los problemas de la lista: todo se sigue desplegando y escalando junto. **Conocimiento general:** el patrón de puertos y adaptadores lo propuso Alistair Cockburn.

### Microservicios: la propuesta

Con microservicios, el triángulo se completa: la **arquitectura de microservicios** permite equipos pequeños y autónomos, y procesos DevOps de entrega continua. Los tres juntos habilitan la **entrega rápida y confiable de software**. [CL11-INT, p. 18]; [JC06, p. 21]

Clark define la arquitectura de microservicios como **un conjunto de principios** que guían la división de componentes grandes en otros más pequeños y autocontenidos. Persigue más agilidad, escalabilidad más elástica y resiliencia diferenciada. [B07, p. 2]

- **Principios fundamentales:** maximizar el aislamiento y el desacoplamiento entre componentes, **incluidos sus datos**; hacerlos lo más *stateless* posible y evitar afinidades. [B07, p. 2]
- **Requisitos de soporte:** pipelines DevOps totalmente automatizados y buena cobertura de tests automatizados. [B07, p. 2]

| Beneficio | Cómo se manifiesta |
|---|---|
| Agilidad | Ciclos de iteración más rápidos; contexto acotado (*bounded context*) |
| Escalabilidad | Escalado elástico; orquestación de cargas de trabajo |
| Resiliencia | Menos dependencias; *fail fast* |

La tabla resume [B07, p. 3]. Los componentes pequeños se pueden cambiar y escalar de forma independiente, y gestionarse sin contemplaciones —«*cattle not pets*»— para lograr la resiliencia de un servicio 24/7. [B05, p. 10]

Clark sugiere preguntarse si realmente se hacen microservicios o solo se adoptan algunos de sus principios. Cita como referencias las nueve características de Martin Fowler y James Lewis y los doce factores de las *twelve-factor apps*. [B07, p. 4]

- **Fowler y Lewis:** componentización; organización en torno a capacidades de negocio; productos, no proyectos; *smart endpoints and dumb pipes*; gobierno descentralizado; gestión de datos descentralizada; automatización de infraestructura; diseño para la falla; diseño evolutivo. [B07, p. 4]
- **Doce factores:** una sola base de código versionada con muchos despliegues; dependencias declaradas y aisladas; configuración en el entorno; servicios de respaldo como recursos adjuntos; separación estricta de build, release y run; procesos sin estado; exportar servicios por *port binding*; escalar con el modelo de procesos; arranque rápido y apagado ordenado; paridad entre desarrollo y producción; logs como flujos de eventos; tareas administrativas como procesos aislados. [B07, p. 16]

Como SOA, XP, ágil o DevOps, los microservicios suelen venderse como «todo o nada», y conviene preguntarse si se puede adoptar el paquete completo. [B07, p. 4]

### Desventajas y cuándo no usarlos

**No todo son ventajas.** Según la clase: [CL11-INT, p. 19]

- No es fácil definir correctamente los servicios.
- Con varias bases de datos, ¿cómo se coordina la transaccionalidad?
- Los microservicios forman un sistema distribuido, con complejidades propias de desarrollo, testeo y deployment.
- El deployment de features que impactan en varios servicios debe coordinarse con cuidado.

Hay que decidir con prudencia cuándo usarlos, porque implementarlos es complejo. [CL11-INT, p. 19] `JC06` presenta exactamente las mismas cuatro desventajas y la misma advertencia. [JC06, p. 22] No incluye la diapositiva «Microservicios ≠ magia» de `CL11-INT`, que se resume a continuación.

**Microservicios ≠ magia.** Agregan complejidad distribuida, problemas de datos, trazabilidad, latencia y coordinación. **No conviene usarlos si:** [CL11-INT, p. 20]

- el dominio es simple;
- el equipo es chico;
- no hay madurez DevOps;
- no se necesita escalar partes por separado.

Clark agrega desafíos: [B07, p. 3]

- **Madurez:** cambio radical de métodos, habilidades, infraestructura y operaciones, y automatización suficiente.
- **Mantenimiento:** sostener en el tiempo las habilidades necesarias.
- **Latencia y serialización:** cada salto de red y cada serialización agregan latencia y CPU.
- **Datos compartidos:** no todos los datos se dividen en funciones independientes.
- **Dependencias en tiempo real:** las llamadas sincrónicas entre microservicios tienden a encadenarse y exigen mensajería o patrones de disponibilidad, como el *circuit breaker*.
- **Gestionabilidad:** monitorear y diagnosticar una red distribuida.
- **Persistencia:** concurrencia pesimista u optimista, objetos compartidos, relacional o NoSQL, ACID, BASE, CQRS o event sourcing.

Elegir el tamaño de los componentes es solo una parte: también hay que decidir cuánto desacoplarlos, y el desacoplamiento total no siempre es buen diseño. **Una aplicación de microservicios es tan ágil y escalable como bueno sea su diseño y madura su metodología.** [B05, p. 11]

### Patrones de microservicios

Un **lenguaje de patrones** ayuda a resolver problemas típicos de arquitectura, diseño, desarrollo y operación de microservicios. Se organiza en tres niveles: [CL11-INT, p. 21]

| Nivel | Patrones |
|---|---|
| De aplicación | Decomposition, database architecture, querying, maintaining data consistency, testing |
| De infraestructura de aplicación | Cross-cutting concerns, security, transactional messaging, communication style, reliability, observability |
| De infraestructura | Deployment, discovery, external API |

Transactional messaging, communication style, reliability, discovery y external API forman el grupo de **patrones de comunicación**. La clase resalta tres patrones, que desarrolla en las diapositivas siguientes: decomposition, deployment y external API. [CL11-INT, p. 21]

`JC06` muestra el mismo mapa completo, con el título «Nuevos patrones para nuevos problemas». [JC06, p. 23] Además de los grupos anteriores, se leen en él:

- **testing:** tests de contrato guiados por el consumidor, tests de contrato del lado del consumidor y tests de componente del servicio;
- **UI:** composición de fragmentos de página del lado del servidor y composición de la UI del lado del cliente;
- **observabilidad:** auditoría, métricas de aplicación, trazas distribuidas, API de *health check*, seguimiento de excepciones, agregación de logs y registro de deployments y cambios;
- **aspectos transversales:** *microservice chassis* y configuración externalizada;
- **seguridad:** *access token*.

`JC06` desarrolla más patrones que `CL11-INT`: los de datos, los de comunicación y todos los de despliegue.

El mapa de patrones de aplicación muestra qué alternativas hay en cada problema y cómo se encadenan: [JC06, p. 24]

| Problema | Alternativas o patrones |
|---|---|
| Descomposición | Por capacidad de negocio o por subdominio |
| Arquitectura de la base | Base compartida o base por servicio |
| Consultas | Composición de APIs o CQRS |
| Consistencia de datos | Saga, aggregate, evento de dominio y event sourcing |

Elegir una base por servicio lleva a necesitar composición de APIs, CQRS y sagas. Sagas y CQRS se apoyan en eventos de dominio, que se relacionan con los aggregates y con el event sourcing. [JC06, p. 24]

#### Descomposición por subdominio

El dominio FTGO se divide en subdominios: toma de pedidos, entregas, cocina y contabilidad. Cada uno **se mapea a un servicio** con su propio modelo de dominio. [CL11-INT, p. 22]; [JC06, p. 25] Es la idea de **Domain-Driven Design**: no se separa por capas técnicas, sino por capacidades del negocio. En una banca digital, por ejemplo: accounts, transfers, loans, cards, fraud-detection y notifications. [CL11-INT, p. 22]

`JC06` toma como ejemplo de dominio la industria financiera, con el modelo de BIAN (bian.org). [JC06, p. 26]; [JC06, p. 27] La primera lámina divide la banca en unas veinte áreas, entre ellas ventas y relación con el cliente, KYC y apertura de cuentas, préstamos, hipotecas, cuentas corrientes, transferencias, pagos, gestión de efectivo, gestión de patrimonio, regulación y cumplimiento, y recursos humanos. [JC06, p. 26] La segunda detalla el mapa completo de dominios de servicio, agrupados en datos de referencia, ventas y servicio, operaciones y ejecución, riesgo y cumplimiento, y soporte del negocio. [JC06, p. 27] **Inferencia:** muestra que existen mapas de dominio estándar de la industria que sirven de punto de partida para decidir los límites de los servicios.

#### Aggregates

Las APIs se definen según dominios y subdominios. El **patrón aggregate** organiza el modelo de dominio como una colección de aggregates. Cada uno es un grafo de objetos que puede tratarse como una unidad. [JC06, p. 28] La diapositiva le marca tres problemas: [JC06, p. 28]

- *impedance mismatch*, el choque entre objetos y tablas que se ve en [persistencia](persistencia.md);
- no queda historia del aggregate;
- la auditoría y el logging son tediosos.

#### Event sourcing

Persiste cada aggregate como una **secuencia de eventos de dominio** que representan sus cambios de estado. Así se puede «volver al pasado» y recrear la historia, y cada sistema es completamente independiente. A cambio, el desarrollo cuesta más. [JC06, p. 29] **Inferencia:** responde a los dos últimos problemas del aggregate, porque la historia y la auditoría salen de los propios eventos.

#### Base compartida o base por servicio

Compartir la base de datos entre servicios facilita la transaccionalidad, pero introduce problemas de *noisy neighbours*. Usar bases separadas exige soluciones distintas. [JC06, p. 30] En el diagrama, el servicio de pedidos y el de clientes tienen cada uno su API y su tabla privada. El pedido guarda el `CUSTOMER_ID` del cliente, pero no accede a su tabla. [JC06, p. 30] **Conocimiento general:** *noisy neighbour* es un inquilino que, al consumir recursos compartidos, degrada el rendimiento de los demás.

#### Sagas

En el contexto de una base por servicio, cada transacción de negocio que implementan varios servicios se resuelve con una **saga**: una secuencia de transacciones locales. Cada transacción local actualiza su base y publica un evento que dispara la siguiente. Si una falla, la saga ejecuta **transacciones de compensación** que deshacen lo hecho. [JC06, p. 31] La lámina, firmada por Chris Richardson, la presenta como reemplazo del *two-phase commit*: una transacción distribuida entre pedidos y clientes pasa a ser una cadena de transacciones locales unidas por eventos. [JC06, p. 31]

La transacción de negocio se divide según los datos que gestiona cada servicio, y el orden de los pasos importa. Si un paso falla, se ejecutan transacciones de reversa sobre cada paso ya ejecutado. [JC06, p. 32] El ejemplo FTGO tiene seis pasos: crear el pedido, verificar al consumidor, crear el ticket en cocina, autorizar la tarjeta, aprobar el ticket y aprobar el pedido. [JC06, p. 32] El esquema genérico: si T1 a Tn ya se confirmaron y falla Tn+1, se ejecutan las compensaciones Cn a C1 en orden inverso. [JC06, p. 32]

**Inferencia:** una saga no da aislamiento como una transacción ACID. Entre pasos, otros pueden ver estados intermedios. Por eso conviene ubicar al final los pasos que no se pueden compensar, como el envío de un mail.

#### CQRS

**CQRS (*Command Query Responsibility Segregation*)** define una «base de vista»: una réplica de solo lectura que atiende las consultas. Se mantiene actualizada suscribiéndose a los eventos de dominio que publican los servicios dueños de los datos. [JC06, p. 33] En el ejemplo, un servicio de historial de pedidos recibe eventos de pedidos, tickets, entregas y contabilidad. Los guarda en su propia base y expone `findOrderHistory()` y `findOrder()`. [JC06, p. 33] **Inferencia:** resuelve las consultas que cruzan los datos de varios servicios sin consultarlos a todos en cada pedido, a cambio de consistencia eventual en la vista.

#### API gateway

El **API gateway** concentra el acceso externo, enruta los requests a los servicios internos y aplica autenticación, logging y otras funciones transversales. [CL11-INT, p. 23] En el diagrama, el navegador, las apps de iPhone y Android y las aplicaciones de terceros envían requests de API a través del firewall hacia el gateway, que los reenvía a los servicios internos: pedidos, consumidores y entregas. Las páginas web, en cambio, las sirve una aplicación web. [CL11-INT, p. 23]

`JC06` detalla sus funciones: ruteo de requests, composición de APIs, traducción de protocolos y APIs específicas para cada cliente. Suma funciones de borde: autenticación, autorización, *rate limiting*, caché, recolección de métricas y logging de requests. [JC06, p. 35] En el mapa de patrones de comunicación, API gateway y *backend for frontend* aparecen como alternativas para la API externa. [JC06, p. 34]

#### Backend for frontend

El **backend for frontend** (BFF) da una API específica a cada cliente. Compone APIs y les da forma según tres necesidades: localización, evitar el *overfetching* y manejar versiones y compatibilidad. [JC06, p. 36] **Inferencia:** una app móvil y una web reciben cada una lo que necesitan, sin que un gateway único deba servir a todas con la misma API.

#### Circuit breaker

En un sistema distribuido hay que lidiar con problemas de red, con *timeouts* y reintentos. Ante fallas masivas, esos reintentos generan un efecto de bola de nieve: la carga crece en forma exponencial y el servicio no puede recuperarse. El **circuit breaker** corta ese ciclo y le da aire al sistema. Se implementa en la aplicación o en el *service mesh*. [JC06, p. 37] **Conocimiento general:** después de cierta cantidad de fallas, el breaker «se abre» y responde con error de inmediato, sin llamar al servicio. Pasado un tiempo, deja pasar algunas llamadas de prueba para ver si se recuperó.

Para Clark, cada componente no debería cargar con la exposición fuera de la aplicación. Esa exposición se delega en una capacidad aparte, con al menos un gateway, un portal para desarrolladores y una gestión de APIs: [B07, p. 10]

| Pieza | Funciones |
|---|---|
| API Gateway | Desacoplamiento y ruteo, gestión de tráfico, seguridad, traducción |
| Developer Portal | Descubrimiento de APIs, autosuscripción y autoadministración, analíticas de uso por cuenta |
| API Manager | Diseño de planes y productos, gestión de acceso, administración de políticas, analíticas de uso por plan |

Los gateways **definen y hacen cumplir las fronteras** entre aplicaciones, y eso hace manejables los entornos complejos. Lo mismo vale para las interfaces basadas en mensajería. [B07, p. 9]

#### Deployment: cómo evolucionó la infraestructura

| Año | Hito | Unidad de despliegue |
|---|---|---|
| 1990s | — | Aplicación sobre máquina física, en un formato específico del lenguaje: lo tradicional |
| 2006 | Lanzamiento de AWS EC2 | Servicio en una máquina virtual, que encapsula el stack tecnológico de la aplicación |
| 2013 | Primera versión de Docker | Servicio en un contenedor: similar a una VM, pero liviano |
| 2014 | Presentación de AWS Lambda | *Serverless*: desaparece el concepto de máquina, virtual o contenedor; es el modelo serverless de Amazon |

La tabla resume [CL11-INT, p. 24]. El eje va de lo pesado, permanente y manual a lo liviano, efímero y automatizado. [CL11-INT, p. 24]

`JC06` describe los mismos cuatro modelos: formato específico del lenguaje, servicio en una VM que encapsula su stack, servicio en un contenedor, más liviano que una VM, y *serverless*, donde desaparece la máquina. [JC06, p. 39] Les dedica una lámina a cada uno: máquinas físicas, VM, contenedores, contenedores con Kubernetes y serverless. [JC06, p. 40]; [JC06, p. 41]; [JC06, p. 42]; [JC06, p. 43]; [JC06, p. 44] Su mapa de patrones de despliegue incluye varios servicios por host o uno solo, servicio por VM o por contenedor, despliegue serverless, plataforma de despliegue de servicios, *sidecar* y *service mesh*. [JC06, p. 38]

- **Kubernetes** simplifica la gestión de los contenedores con tres funciones. La gestión de recursos presenta el clúster como una sola máquina virtual. El *scheduling* decide dónde corre cada contenedor según sus necesidades y reglas. La gestión de servicios asegura que siempre corra la cantidad deseada de instancias. [JC06, p. 43]
- **Serverless**, por ejemplo AWS Lambda: solo se desarrollan los servicios dentro del framework, y el framework administra los recursos. **Pros:** no hay que administrar recursos, escala y se paga por uso. **Contras:** limitaciones de performance, no sirve para procesos de larga duración, trazabilidad y *lock-in* con el proveedor. [JC06, p. 44]

### Comunicación entre microservicios

El objetivo es el **desacoplamiento para ganar robustez**: [B07, p. 22]

- **Mensajería donde sea posible:** mensajería liviana, como AMQP o Kafka; publish/subscribe; consistencia eventual.
- **Llamadas directas donde haga falta:** protocolos livianos, como JSON/HTTP; balanceo y escalado mediante descubrimiento de servicios; *circuit breaker*; caché.

Clark distingue dos niveles de comunicación: [B07, p. 11]

| | Entre microservicios de una aplicación | Entre aplicaciones |
|---|---|---|
| Protocolos | Livianos: HTTP, mensajería de aplicación | Empresariales: gateways de API gestionados, mensajería empresarial |
| Descubrimiento | Registro de componentes en tiempo de ejecución | Portales para desarrolladores en tiempo de diseño |
| Balanceo | Del lado del cliente, con *circuit breaker* | En el gateway, con *throttling* |

Ambos niveles pueden usar JSON/HTTP RESTful, pero su implementación puede ser radicalmente distinta. [B07, p. 11]

El mapa de patrones de comunicación de `JC06` agrupa así las opciones: [JC06, p. 34]

| Grupo | Patrones |
|---|---|
| Mensajería transaccional | *Transactional outbox*, publicado por *polling* o por lectura del log de transacciones |
| Estilo de comunicación | Mensajería, invocación remota de procedimientos o protocolos específicos del dominio |
| Confiabilidad | Circuit breaker |
| Descubrimiento | Del lado del cliente o del servidor, sobre un registro de servicios; con autorregistro o registro por un tercero |
| API externa | API gateway o backend for frontend |

### Conclusión de la clase

Los microservicios permiten una entrega rápida y confiable de software **en los contextos adecuados**: solo si hay DevOps, equipos autónomos y buena arquitectura. [CL11-INT, p. 25]

## SOA y microservicios: ¿sucesión o escalas distintas?

**Encuadre de `JC06`, que prima:** la secuencia ESB → SOA → API + SOA → API + microservicios es la evolución de cómo se exponen las funcionalidades de negocio. [JC06, p. 15] Pero SOA no quedó atrás: sigue siendo el modelo más usado en las empresas para integrar sus aplicaciones corporativas. [JC06, p. 16] Los dos enfoques persiguen objetivos distintos: SOA, integración y gobierno; los microservicios, crecer e ir más rápido. Las organizaciones modernas, con más software propio, prefieren los microservicios. [JC06, p. 17]

`CL11-INT` presenta los microservicios después de SOA: SOA tiene limitaciones en escalabilidad, desarrollo rápido y deployments frecuentes [CL11-INT, p. 12], y los microservicios responden al desafío de moverse rápido sin romper nada. [CL11-INT, p. 14]; [CL11-INT, p. 18]

Clark advierte que compararlos directamente es engañoso, porque aplican a **alcances distintos**: [B05, p. 11]; [B05, p. 12]

- **SOA tiene alcance empresarial.** Es una iniciativa para crear servicios y APIs reutilizables, disponibles en forma sincrónica, de modo que las aplicaciones nuevas se construyan más rápido. Mira cómo se integran las aplicaciones entre sí.
- **Los microservicios tienen alcance de aplicación.** Son una opción para escribir una aplicación individual de forma más ágil, escalable y resiliente. Miran cómo se construye su interior.

Algunos principios son **incompatibles si se aplican al mismo alcance**:

| Aspecto | SOA, entre aplicaciones | Microservicios, dentro de una aplicación |
|---|---|---|
| Reutilización | Es el objetivo principal | Se desalienta, porque crea dependencias en tiempo de ejecución; se prefiere reutilizar copiando |
| Llamadas sincrónicas | Predominan, por ejemplo con APIs RESTful | Crean dependencias en tiempo real, con pérdida de resiliencia y latencia; se prefiere la mensajería |
| Datos | Cada aplicación accede a la fuente primaria y evita la sincronización | Se acepta la duplicación, por ejemplo con event sourcing; igual hace falta una fuente de verdad acordada para cada tipo de dato |
| Balanceo de carga | En el gateway | Del lado del cliente, porque los componentes se asumen volátiles |

La tabla resume [B05, p. 11]; [B05, p. 12]; [B07, p. 6]; [B07, p. 11].

La discusión también depende de qué se entienda por SOA: [B07, p. 7]

- **SOA como integración:** cómo exponer servicios desde sistemas legados complejos. En ese caso es un problema de conectividad, a otra escala que los microservicios.
- **SOA como componentes:** refactorizar el panorama de TI en componentes alineados con el negocio. En ese caso los microservicios pueden verse como «SOA más granular» o «SOA bien hecha».

Por eso las opiniones se dividen: en una **gran empresa madura**, los microservicios son un estilo de aplicación más, y exponer servicios es un desafío de integración y de datos. En una **startup nueva**, casi todo el panorama puede ser de microservicios, y el panorama *es* una arquitectura orientada a (micro)servicios. [B07, p. 8]

Clark cierra con un aviso sobre comparaciones confusas. «Microservicios vs. SOA» compara componentes con una arquitectura; lo comparable es arquitectura de microservicios con SOA. «Microservicios vs. APIs» compara un componente con una interfaz. Y «servicio» significa cosas distintas para distintas personas, así que hay que precisar el término. [B07, p. 13]

**Inferencia para responder en evaluaciones:** seguir el encuadre de `JC06`. Los dos enfoques son etapas de la exposición de funcionalidades de negocio, con objetivos distintos, y SOA sigue vigente en las empresas. Los microservicios responden a sus limitaciones para entregar rápido. Según Clark, además, operan a escalas distintas y pueden convivir: microservicios dentro de cada aplicación y exposición estandarizada entre aplicaciones.

## Arquitectura de integración ágil

Clark propone aplicar a la integración los mismos principios de los microservicios. Llama a esto **arquitectura de integración ágil**, antes conocida como integración liviana. [B05, p. 12]; [B06, p. 3] Describe tres enfoques: [B06, p. 8]

| Enfoque | Idea | Beneficio | Evidencia |
|---|---|---|---|
| Despliegue de integración de grano fino | Partir el ESB centralizado en componentes chicos, cada uno con unas pocas integraciones, en contenedores orquestados, por ejemplo, con Kubernetes | Cambiar, versionar y escalar cada integración sin desestabilizar a las demás | [B06, p. 2]; [B06, p. 3]; [B07, p. 19] |
| Propiedad descentralizada de la integración | Los equipos de aplicación crean y mantienen sus integraciones y administran la exposición de sus APIs | Menos equipos involucrados; quien integra conoce las estructuras de datos de su aplicación | [B06, p. 3]; [B06, p. 4]; [B06, p. 5]; [B07, p. 20] |
| Infraestructura de integración *cloud-native* | Usar un *integration runtime* liviano como un componente más dentro de una aplicación de microservicios | Resolver composición, mapeo de datos o ingesta de eventos con conectores y configuración en lugar de mucho código | [B06, p. 6]; [B06, p. 7]; [B07, p. 21] |

Detalles y advertencias:

- **Runtimes modernos:** no dependen de bases de datos ni colas; se instalan copiándolos al sistema de archivos; se configuran con archivos de propiedades y CLI; arrancan en segundos y los administra un orquestador. [B06, p. 3]
- **Costos:** más piezas móviles y la curva de aprendizaje de contenedores y orquestación. [B06, p. 3]
- **La descentralización es un cambio organizacional, no técnico.** No sirve para todos: puede faltar experiencia en los equipos de aplicaciones antiguas, y algunas organizaciones preferirán seguir con un equipo central. [B06, p. 5]
- Descentralizar la propiedad no implica descentralizar la infraestructura: los equipos pueden administrar sus APIs sobre un gateway compartido, *multi-tenant*. [B06, p. 5]; [B07, p. 20]
- **Riesgo de la autonomía: la divergencia.** Si cada equipo diseña sus APIs con su propio estilo, se complica reutilizarlas. En SOA se intentó imponer estándares rígidos; con REST es más común converger en convenciones. [B06, p. 5]
- **No se recrea un ESB dentro de la aplicación.** Un *integration runtime* no es un ESB: el ESB es un patrón centralizado de alcance empresarial, y el runtime es solo una herramienta que puede participar en distintos patrones. [B06, p. 7]; [B06, p. 8]
- Los tres enfoques son **decisiones arquitectónicas independientes** y pueden adoptarse en cualquier orden. Si cada equipo tiene su propio bus, se habla de un *application service bus* o *domain service bus*. Lo habitual son arquitecturas híbridas: un ESB estable para lo que no conviene refactorizar y runtimes livianos para lo nuevo. [B06, p. 8]; [B06, p. 9]

**¿Volvimos al punto a punto?** No. El problema original era que los protocolos eran muchos y variados y que cada integración exigía código complejo en el consumidor y en el proveedor. Hoy los proveedores ofrecen APIs RESTful, las herramientas de integración resuelven mapeo, ruteo, resiliencia y seguridad por configuración, y la gestión de APIs permite descubrirlas, suscribirse, medir el uso, exponerlas afuera e incluso monetizarlas. [B06, p. 9]; [B06, p. 10]

Sobre el término ESB, Clark sostiene que el **único componente obligatorio del patrón es el gateway de exposición**. Administrar la exposición de una API debería poder hacerlo el equipo de la aplicación, sin un equipo de especialistas. El hub de integración se reserva para lo que lo necesita: conectividad profunda, composición compleja, mapeo detallado, transaccionalidad o transportes asíncronos. Si solo hay que exponer y rutear una API sincrónica, alcanza con un gateway. [B07, p. 18] Como el uso del término está «suficientemente roto», propone abandonarlo. [B07, p. 19]

La **arquitectura de referencia de integración híbrida** resume el panorama en capas: canales externos —móvil, socios, economía de APIs, IoT y SaaS—; un gateway de APIs y eventos; sistemas de interacción con conectividad «digital» —composición de APIs, eventos y sincronización de datos—; otro gateway; y conectividad «de bajo nivel» hacia los sistemas de registro de las operaciones centrales. Un eje de afinidad con la nube va de *on-premise* a XaaS. [B07, p. 17]

## Atributos de calidad y trade-offs

**Síntesis entre fuentes:**

| Enfoque | Favorece | Cuesta | Evidencia |
|---|---|---|---|
| Punto a punto | Simplicidad inicial | Acoplamiento, mantenibilidad; cada sistema nuevo toca medio mapa | [CL11-INT, p. 2]; [CL11-INT, p. 10] |
| Hub / ESB / SOA | Reutilización, bajo acoplamiento, gestión centralizada, interoperabilidad con legados | Peso del gobierno; escalabilidad y tolerancia a fallos de la infraestructura central; velocidad de entrega | [CL11-INT, p. 4]; [CL11-INT, p. 12]; [B05, p. 5] |
| Microservicios | Velocidad de entrega, escalado independiente, resiliencia | Complejidad distribuida, datos, trazabilidad, latencia, coordinación | [CL11-INT, p. 18]; [CL11-INT, p. 20]; [B07, p. 3] |
| Integración ágil | Agilidad, escalado y resiliencia de cada integración | Más piezas móviles; riesgo de divergencia entre equipos | [B06, p. 2]; [B06, p. 3]; [B06, p. 5] |
| Base compartida entre servicios | Transaccionalidad | *Noisy neighbours* | [JC06, p. 30] |
| Base por servicio con sagas | Independencia de cada servicio | Transacciones de compensación; el orden de los pasos importa | [JC06, p. 30]; [JC06, p. 31]; [JC06, p. 32] |
| Event sourcing | Historia completa; sistemas independientes | Mayor costo de desarrollo | [JC06, p. 29] |
| Serverless | Sin administrar recursos; escalable; pago por uso | Performance, procesos largos, trazabilidad, *lock-in* | [JC06, p. 44] |

**Inferencia:** la **interoperabilidad**, definida en la clase 9 como integración con otros sistemas [CL09-P, p. 22], es el atributo que motiva toda la unidad. Cada arquitectura la resuelve con otro equilibrio entre acoplamiento, gobierno y velocidad de cambio.

## Bibliografía

`JC06` recomienda *Microservices Patterns*, de Chris Richardson, y el sitio microservices.io. [JC06, p. 45] De ese libro salen el ejemplo FTGO y los mapas de patrones de las dos presentaciones. **Inferencia.**

## Conexiones

- **[Final: informe de arquitectura](../final-informe-de-arquitectura.md).** El final reprueba las soluciones con servicios gestionados por un proveedor de nube. [FINAL-2026-12-1, p. 1] Por eso un despliegue serverless no sirve para el final, y la propia clase le marca *lock-in* con el proveedor. [JC06, p. 44] Contenedores con Kubernetes administrado por el equipo sobre IaaS sí cumplen. [JC06, p. 43] **Inferencia.**
- **[Estilos arquitectónicos](estilos-arquitectonicos.md).** El integration hub y el ESB funcionan como un *broker*: un intermediario central que desacopla y enruta. La mensajería entre microservicios usa publish–subscribe, y el event sourcing es una forma de [sistema basado en eventos](estilos-arquitectonicos.md#sistemas-basados-en-eventos). La descomposición por subdominio se opone a la división en capas técnicas. [CL08-P, p. 35]; [CL08-P, p. 38]; [CL11-INT, p. 22]; [B07, p. 22] **Inferencia.**
- **[Persistencia](persistencia.md).** Cada microservicio tiene sus propios datos, y eso plantea cómo coordinar transacciones entre varias bases. Clark menciona ACID, BASE, CQRS y event sourcing como opciones. [CL11-INT, p. 19]; [B07, p. 2]; [B07, p. 3] `JC06` desarrolla sagas, CQRS y event sourcing como patrones, y menciona el *impedance mismatch* como problema del aggregate. [JC06, p. 28]; [JC06, p. 29]; [JC06, p. 31]; [JC06, p. 33]
- **Orquestación y coreografía.** La orquestación desde el ESB se parece al broker, un centro que dirige. La coreografía se parece a un sistema basado en eventos, donde cada servicio reacciona a lo que publican los demás. [JC06, p. 11]; [CL08-P, p. 35]; [CL08-P, p. 52] **Inferencia.**
- **[Atributos de calidad](arquitectura-y-atributos-de-calidad.md).** La interoperabilidad es un atributo run-time propio en la clase 7. [CL07-P, p. 21]
- **[Evaluación de arquitecturas](evaluacion-de-arquitecturas.md).** Las métricas DORA miden el proceso de entrega; los SLI y SLO, el servicio en producción. Las dos clases de métricas sirven para formular escenarios medibles. **Inferencia.**
- **[Metodologías](metodologias-clasicas-y-agiles.md) y [calidad](calidad-de-software.md).** DevOps, integración y entrega continuas, tests automatizados y equipos pequeños y autónomos son condición para que los microservicios funcionen. [CL11-INT, p. 18]; [CL11-INT, p. 25]; [B07, p. 2]
- **[Caso HealthCare.gov](caso-healthcare-gov.md).** El Data Services Hub enruta consultas entre los mercados federal y estatales y las agencias que verifican la información, como un hub de integración. [B04, p. 10]; [B04, p. 21] **Inferencia:** su rol central lo vuelve un punto crítico de disponibilidad y performance.
- **[Consignas de práctica](../consignas-de-practica.md).** Los casos 2 y 3 del Cross Challenge integran agregadores de viajes y aseguradoras externos. [CROSS-2026-05, p. 1]; [CROSS-2026-05, p. 2]
