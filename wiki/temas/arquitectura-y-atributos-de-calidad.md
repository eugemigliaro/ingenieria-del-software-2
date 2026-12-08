# Arquitectura y atributos de calidad

> **Alcance:** esta clase es posterior al recorte del primer parcial y no aparece en él. Ver [alcance del primer parcial](../parcial-1-alcance.md). Sí entra en el segundo parcial: ver [alcance del segundo parcial](../parcial-2-alcance.md). Fuentes: presentación de la clase 7 `CL07-P` y, de la comisión del jefe de cátedra, la clase 1 `JC01` y la primera parte de la clase 2 `JC02` (pp. 1–10). Ante diferencias prevalece la serie `JC`: es la comisión del jefe de cátedra, que corrige los trabajos prácticos y el final (decisión del usuario del 8/12/2026).

## Qué se entiende por arquitectura

Según IEEE 1471/ISO 42010, la arquitectura de software es la organización fundamental de un sistema, expresada en sus componentes, las relaciones entre ellos y con el entorno, y los principios y lineamientos que gobiernan su diseño y evolución. [CL07-P, p. 3]

La comisión del jefe de cátedra usa la definición de Kruchten, Booch, Bittner y Reitman. Para ellos, la arquitectura es el conjunto de decisiones significativas sobre la organización de un sistema: los elementos estructurales elegidos y sus interfaces, el comportamiento como colaboración entre esos elementos y el estilo arquitectónico que guía esa organización. [JC01, p. 5] Antes de definirla, la clase plantea las preguntas que recorren la materia: cómo se define el diseño de un sistema, quién lo define, qué lo hace correcto, si hay más de un diseño correcto y cómo se valida que uno es mejor que otro. [JC01, p. 4]; [JC00, p. 4] Parte de la Ingeniería de Software como la rama que aplica la ciencia de la computación y la matemática para lograr soluciones **costo-efectivas** a los problemas de desarrollo de software. [JC01, p. 2]

| Elemento | Significado en la definición | Ejemplos del material |
|---|---|---|
| Organización fundamental | Estructura de alto nivel del sistema | — |
| Componentes | Piezas del sistema | Módulos, servicios, capas, bases de datos |
| Relaciones | Formas de interacción | Interfaces, protocolos, dependencias |
| Entorno | Otros sistemas con los que se comunica | Sistemas propios o de terceros |
| Principios | Decisiones que orientan construcción y mantenimiento | Microservicios, separación en capas, stack tecnológico |

La tabla sintetiza [CL07-P, p. 3]. La definición no se limita a un diagrama de cajas: incluye los principios que justifican la estructura y que deben sostenerse mientras el sistema evoluciona.

## El arquitecto de soluciones

El rol del arquitecto varía según la empresa y el dominio de negocio. La clase distingue tres: el arquitecto de soluciones (rol de negocio), el de integración (rol específico) y el de software (rol operativo). La materia trata el primero en todo su recorrido y el segundo en SOA. [JC01, p. 6]

| Conocimiento | Por qué lo necesita |
|---|---|
| Liderazgo | Debe ser el modelo a seguir |
| Negocio | No debe perder de vista que el proyecto soluciona un problema |
| Técnico | Desde la programación hasta el hardware |
| Comunicación | Debe convencer a jefes, equipo y cliente |
| Negociación | Siempre hay compromisos |
| Visión | Las decisiones son hacia el futuro |

[JC01, p. 7]

**Punto de partida.** Siempre hay una necesidad de un cliente, interno o externo. El cliente tiene una idea de la solución: sabe a grandes rasgos qué quiere, la va a reconocer cuando la vea (*IWKWYSI, I will know when I see it*) e ignora la complejidad real de la tarea. Tiene un presupuesto, y cuanto menor, mejor. Y tiene restricciones: la fecha de puesta en producción, las tecnológicas y las regulatorias. [JC01, p. 8]

**Qué, cómo y cuándo.** Poner un proyecto en producción requiere planificar tres cosas: [JC01, p. 9]

- el *qué*: alcance, factibilidad y riesgos;
- el *cómo*: diseño del sistema, recursos de hardware y software, y equipo;
- el *cuándo*: plan de trabajo, estimación y planificación, que además permiten conocer el costo.

## Requerimientos, incertidumbre y supuestos

El *qué* se expresa en requerimientos de software: de usuario y de sistema, funcionales y no funcionales. [JC01, p. 10] Los funcionales se traducen en casos de uso y son la mayoría. Definen la parte «fácil» del sistema: son fáciles de articular, de validar y de implementar en forma iterativa. [JC01, p. 11] Pero son difíciles de relevar. Cuesta garantizar que estén todos y con el detalle suficiente, y el propio cliente puede no saber exactamente qué quiere. La incertidumbre es inherente a todo proyecto de software y solo desaparece cuando el proyecto termina. Ante ella, la herramienta son los **supuestos**: deben ser posibles y probables, y quedar siempre documentados. [JC01, p. 12]

El **cono de incertidumbre** muestra que cuanto más temprano en el proyecto, mayor es el error. En la definición inicial del producto, el costo real (esfuerzo y tamaño) puede quedar entre 0,25x y 4x de lo estimado, y el cronograma entre 0,6x y 1,6x. El rango se angosta en cada hito: definición aprobada, especificación de requerimientos, diseño del producto y diseño detallado. Con el producto completo, llega a 1x. [JC01, p. 13]

**Inferencia:** por eso el [informe del final](../final-informe-de-arquitectura.md) pide una sección de supuestos. Son la manera documentada de tomar decisiones antes de que la incertidumbre se resuelva.

## Architecture Business Cycle

Los requerimientos no determinan del todo la arquitectura. Esta resulta de influencias técnicas, sociales, culturales y de negocio, y a su vez influye sobre esos mismos aspectos en arquitecturas futuras. [CL07-P, p. 2] El diagrama del Architecture Business Cycle (ABC) muestra que stakeholders y organización desarrolladora producen requerimientos de calidad; junto con el entorno técnico y la experiencia del arquitecto, esas influencias llegan al arquitecto, que define una arquitectura, y de ella surge el sistema. [CL07-P, p. 4] La clase 1 del jefe de cátedra presenta el mismo ciclo con el mismo diagrama. Lo introduce así: los requerimientos y las restricciones no son los únicos insumos que definen la arquitectura. [JC01, p. 21]; [JC01, p. 22]

| Influencia | Cómo actúa sobre la arquitectura |
|---|---|
| Stakeholders | Tienen expectativas y restricciones diversas, a veces contradictorias; el arquitecto debe detectarlas y buscar el mejor compromiso posible. [CL07-P, p. 5]; [JC01, p. 23] |
| Organización desarrolladora | El negocio inmediato busca aprovechar inversiones en sistemas existentes y atender las necesidades actuales; el negocio a largo plazo invierte en infraestructura para el futuro y habilita negocios futuros; la estructura organizacional aporta conocimientos previos, metodologías y herramientas. [CL07-P, p. 6]; [JC01, p. 23]; [JC01, p. 24] |
| Experiencia del arquitecto | Tiende a reutilizar estilos y patrones que tuvieron éxito, a aplicar conocimientos recién adquiridos y a decidir según su formación. [CL07-P, p. 7]; [JC01, p. 24] |
| Ambiente tecnológico | La tecnología disponible, los estándares de la industria y las técnicas de ingeniería de software condicionan las decisiones. [CL07-P, p. 8]; [JC01, p. 25] |

Apalancarse en estas influencias y trabajar sobre cosas conocidas ayuda a reducir riesgos. [JC01, p. 25]

**El ciclo se cierra:** una vez creada la arquitectura y desarrollado el sistema, ambos afectan la estructura y los objetivos de la organización, los requerimientos de los clientes y la experiencia de los arquitectos en sistemas posteriores, y generan tecnología que se aprovecha en proyectos futuros. [CL07-P, p. 9]; [CL07-P, p. 10]; [JC01, p. 26]; [JC01, p. 27]

**La paradoja del ABC.** Si la gestión del riesgo lleva a no apartarse de las soluciones conocidas, y no apartarse refuerza los motivos para seguir sin hacerlo, ¿cómo innova una organización? ¿Cómo adquiere herramientas nuevas o se moderniza? La clase responde que es un problema de gestión de riesgo. [JC01, p. 28]

**Inferencia:** el ABC explica por qué dos equipos con los mismos requerimientos pueden llegar a arquitecturas distintas: cambian la organización, la experiencia y el entorno técnico, no solo la especificación.

## La arquitectura dentro del proceso

El material ordena la creación de software alrededor de la arquitectura: caso de negocio, entendimiento de requerimientos, creación o selección de la arquitectura, representación y comunicación, análisis y evaluación, implementación basada en la arquitectura y validación del sistema contra ella. [CL07-P, p. 12]

Los requerimientos se distinguen en dos ejes: de usuario o de sistema, y funcionales o no funcionales. [CL07-P, p. 13]; [JC01, p. 10] Los atributos de calidad se ubican del lado no funcional: son aspectos que, en general, no afectan directamente la funcionalidad, pero definen la calidad y las características que el sistema debe soportar. [CL07-P, p. 15]

El desarrollo iterativo permite entender el problema de forma incremental mediante refinamientos sucesivos, facilita la retroalimentación del usuario, fija metas específicas para el equipo y mide el progreso según avanzan las implementaciones. [CL07-P, p. 23]

## Modelo de calidad ISO

La comisión del jefe de cátedra introduce la calidad con una pregunta: ¿es correcto un sistema que cubre todos los casos de uso? No alcanza con *qué* hace el sistema; importa *cómo* lo hace, es decir, la calidad con que resuelve los requerimientos. Usa la definición de IEEE: la capacidad de un producto de software de satisfacer necesidades declaradas e implícitas cuando se usa en condiciones especificadas. La calidad tiene múltiples dimensiones, que son los atributos de calidad, y según la clase el estándar ISO 25000 define una posible jerarquía de ellos. [JC01, p. 14]

Las dos series muestran el mismo diagrama radial. La clase 7 lo rotula «ISO 25000 - Calidad en el Software»; la clase 1 del jefe de cátedra no le pone rótulo de norma. Presenta la calidad interna/externa en seis características, cada una con subcaracterísticas: [CL07-P, p. 14]; [JC01, p. 15]

| Característica | Subcaracterísticas |
|---|---|
| Funcionalidad | Idoneidad, precisión, interoperabilidad, seguridad, cumplimiento de la funcionalidad |
| Fiabilidad | Madurez, tolerancia a fallos, capacidad de recuperación, cumplimiento de la fiabilidad |
| Usabilidad | Inteligibilidad, facilidad de aprendizaje, operabilidad, atractividad, cumplimiento de la usabilidad |
| Eficiencia | Comportamiento en el tiempo, utilización de recursos, cumplimiento de la eficiencia |
| Mantenibilidad | Analizabilidad, cambiabilidad, estabilidad, capacidad de ser probado, cumplimiento de la mantenibilidad |
| Portabilidad | Adaptabilidad, facilidad de instalación, coexistencia, intercambiabilidad, cumplimiento de la portabilidad |

**Advertencia:** los apuntes de la clase 6 atribuyen a ISO/IEC 25010 ocho características, que suman seguridad y compatibilidad. [CL06-A, p. 1] En el diagrama de las dos series de arquitectura, la seguridad aparece solo como subcaracterística de funcionalidad y no figura compatibilidad. [JC01, p. 15] **Conocimiento general:** las seis características del diagrama coinciden con ISO/IEC 9126, la norma que precedió a la familia ISO/IEC 25000. La incompatibilidad está registrada en [Dudas y conflictos](../dudas-y-conflictos.md).

## Atributos de calidad

La clase define seis atributos en castellano: [CL07-P, p. 17]

- **Disponibilidad:** porcentaje de tiempo en el que el sistema está funcionando.
- **Modificabilidad:** costo de modificar o agregar funcionalidades.
- **Performance:** grado en que el sistema realiza una funcionalidad específica dentro de una restricción de tiempo.
- **Seguridad:** capacidad del sistema para prevenir usos no autorizados.
- **Verificabilidad:** facilidad con que el sistema puede probarse de forma completa.
- **Usabilidad:** eficacia de la interfaz humana del software.

Después agrupa los atributos en cuatro categorías. La clase 1 del jefe de cátedra usa la misma tabla. [CL07-P, p. 18]; [CL07-P, p. 19]; [CL07-P, p. 20]; [CL07-P, p. 21]; [JC01, p. 17]; [JC01, p. 18]; [JC01, p. 19]

| Categoría | Atributo | Idea central |
|---|---|---|
| Run-time | Disponibilidad | Proporción del tiempo en que el sistema funciona |
| Run-time | Tolerancia a fallos | Seguir respondiendo ante fallas de componentes, aunque sea de forma degradada |
| Run-time | Interoperabilidad | Operar comunicándose e intercambiando información con sistemas externos de terceros |
| Run-time | Gestionabilidad | Facilidad de administración mediante instrumentación para monitoreo, depuración y ajuste de performance |
| Run-time | Customizabilidad | Posibilidad de que el usuario cambie apariencia o comportamiento hasta cierto grado |
| Run-time | Performance | Capacidad de respuesta para ejecutar una acción en un intervalo de tiempo |
| Run-time | Precisión | Obtener resultados numéricos con el nivel de detalle suficiente |
| Run-time | Confiabilidad | Permanecer operativo a lo largo del tiempo |
| Run-time | Escalabilidad | Absorber aumentos de carga sin perder performance, o poder ampliarse fácilmente |
| Run-time | Auditabilidad | Revisar registros y actividades para comprobar seguridad e integridad de datos |
| Run-time | Seguridad | Prevenir acciones maliciosas o accidentales fuera del uso previsto, y la divulgación o pérdida de información |
| Diseño | Integridad conceptual | Consistencia y coherencia del diseño global |
| Diseño | Mantenibilidad | Facilidad con que el sistema admite cambios |
| Diseño | Portabilidad | Usar el mismo sistema en distintos entornos |
| Diseño | Reusabilidad | Que componentes y subsistemas sirvan en otras aplicaciones y escenarios |
| Sistema | Soportabilidad | Brindar información útil para identificar y resolver problemas cuando falla |
| Sistema | Testeabilidad | Facilidad para crear criterios de prueba y ejecutarlos para verificar si se cumplen |
| Usuario | Accesibilidad | Que el sistema sea usable por la mayor cantidad posible de personas |
| Usuario | Usabilidad | Que la aplicación sea intuitiva y brinde una buena experiencia general |

Las definiciones de las páginas 18–20 están en inglés; la tabla las sintetiza en castellano.

**Distinción útil:** la disponibilidad mide *cuánto tiempo* el sistema está operativo; la tolerancia a fallos, *cómo se comporta* cuando falla un componente; la confiabilidad, *si se mantiene operativo* a lo largo del tiempo. [CL07-P, p. 18]; [CL07-P, p. 19]

### Inferirlos y cuantificarlos

Todos los atributos son deseables, pero solo algunos son críticos para el éxito del sistema. Se infieren de los requerimientos no funcionales y muchas veces no son explícitos: surgen de la operación del negocio, del marco regulatorio y del entorno competitivo y las expectativas del usuario. [JC01, p. 16]

Dejar afuera un atributo no significa que el sistema carezca de él. Significa que no se hará un esfuerzo especial para garantizarlo, más allá de seguir buenas prácticas de desarrollo. Como la ingeniería de software busca soluciones costo-efectivas, no alcanza con identificar los atributos críticos: hay que **cuantificarlos**. [JC01, p. 20] Ejemplos de la clase:

- **Disponibilidad:** ¿24x7 u 8x5? ¿99,9 %, 99,95 % o 99,99 %?
- **Performance:** responder búsquedas en menos de 1 s, o procesar al menos 10.000 pagos por minuto.

[JC01, p. 20]

## Attribute Driven Design, restricciones y drivers

En Attribute Driven Design (ADD), los requerimientos —alimentados por escenarios generales— entran al proceso junto con restricciones, requerimientos funcionales y requerimientos de calidad, cada uno en forma abstracta y concreta. El resultado es una arquitectura conceptual. [CL07-P, p. 16]; [JC02, p. 3] **Inferencia:** el nombre indica que las decisiones de diseño se guían por los atributos de calidad y no solamente por la funcionalidad.

La comisión del jefe de cátedra lo convierte en un procedimiento concreto. El arquitecto toma los requerimientos funcionales y los atributos de calidad inferidos y cuantificados, y produce una **arquitectura candidata**. ADD es iterativo: construye y valida la arquitectura al mismo tiempo. [JC02, p. 2]

### Los pasos de ADD

| Paso | Qué se hace |
|---|---|
| 0. Priorizar | Ordenar los atributos ya identificados y cuantificados. Todos son críticos, pero una falla en uno no es igual de catastrófica que en otro: ¿es preferible no estar disponible o perder datos de usuarios? La respuesta depende del sistema. [JC02, p. 4] |
| 1. Conceptualizar | Definir el «tipo» de sistema y sus límites: ¿es web, desktop o mobile? ¿Tiene interfaz? ¿Quiénes son los usuarios? ¿Con qué sistemas externos interactúa? El primer diagrama conceptual incluye solo los elementos externos y la versión más minimalista del tipo de sistema que cumpla los requerimientos funcionales. [JC02, p. 6] Esos «tipos» son los [estilos arquitectónicos](estilos-arquitectonicos.md). [JC02, p. 11] |
| 2. Pensar un escenario | Tomar el primer atributo según el orden y pensar un escenario: una situación teórica, pero posible, que estresa ese atributo. Los escenarios representan riesgos y son los **drivers** de la arquitectura, porque obligan a iterarla. [JC02, p. 7] |
| 3. Evaluar | Ver si la arquitectura candidata sobrevive al escenario. Si no sobrevive, cambiarla, validar que siga cumpliendo los requerimientos funcionales y volver a aplicar este paso a todos los escenarios anteriores, en orden. En cualquier caso, volver al paso 2 con un escenario nuevo o, si no quedan escenarios relevantes, con el siguiente atributo. [JC02, p. 8] |

Cuando la arquitectura cambia para sobrevivir a un escenario, el riesgo que el escenario representa se convierte en un **no riesgo**. La tarea del arquitecto es convertir la mayor cantidad posible de riesgos en no riesgos, en forma costo-efectiva. Puede decidir no resolver un riesgo y **asumirlo**, sobre todo cuando la probabilidad de que ocurra no justifica el costo de resolverlo. Aun así, debe prever un plan de mitigación. [JC02, p. 9]

Al terminar, ADD entrega: [JC02, p. 10]

- una arquitectura candidata;
- una lista de escenarios que muestran que la arquitectura cumple los atributos de calidad (no riesgos);
- una lista de riesgos asumidos;
- una lista de trade-offs asumidos;
- una lista de supuestos asumidos.

**Inferencia:** esa lista es casi el esqueleto del [informe del final](../final-informe-de-arquitectura.md): atributos ordenados (paso 0), arquitectura candidata (pasos 1 a 3) y supuestos, riesgos, no riesgos y trade-offs (las salidas). El diagrama del paso 1 equivale al nivel de contexto de C4: el sistema como caja negra con sus usuarios y sistemas externos. [JC03, p. 15] Ver [modelo C4](documentacion-de-arquitectura-y-modelo-4-mas-1.md#modelo-c4).

### Restricciones y drivers en la clase 7

Las restricciones se dividen en dos grupos: [CL07-P, p. 22]

- **De negocio:** time to market, costo y ROI, tiempo del sistema en producción, mercado destino, plan de rollout e integración con sistemas legados.
- **De arquitectura:** integridad conceptual, correctitud y completitud, constructibilidad y robustez.

Los **drivers** de arquitectura son los escenarios funcionales y de atributos de calidad críticos y significativos que permiten modelar, comunicar y evaluar la arquitectura. [CL07-P, p. 24]

## Recomendaciones

Una diapositiva de tips propone comenzar con requerimientos funcionales, un acuerdo articulado, buena documentación, circulación entre los stakeholders, análisis de medidas cuantitativas aplicables y apertura a una implementación incremental. [CL07-P, p. 25] Otra recomienda módulos de características bien definidos, interfaces bien definidas por módulo, atributos de calidad logrados mediante tácticas conocidas, independencia de la especificación comercial de cada versión, separación entre módulos que producen datos y los que los consumen, diseño preparado para cambios en los procesos y un patrón simple de interacción. [CL07-P, p. 26]

## Todo es trade-off

La comisión del jefe de cátedra lo explica desde ADD. El orden de los atributos importa porque guía las decisiones. Los atributos no son ortogonales: una decisión que favorece a uno puede perjudicar a otro. Ese compromiso es un **trade-off de arquitectura**, y es inevitable. El orden permite decidir a favor o en contra de cada opción según qué atributos se priorizan. Además, las decisiones pueden afectar otras restricciones, como el *time-to-market* y el costo. [JC02, p. 5]

La clase 7 cierra con compromisos entre atributos: [CL07-P, p. 28]

| Tensión | Ejemplo del material | Pregunta de decisión |
|---|---|---|
| Seguridad vs. usabilidad | La autenticación de dos factores protege más, pero complica el ingreso | ¿Máxima seguridad o rapidez en una app bancaria? |
| Performance vs. mantenibilidad | El código optimizado al extremo cuesta entenderlo y mantenerlo | ¿Conviene exprimir la performance si después nadie puede tocar el código? |
| Disponibilidad vs. costo | «24/7 sin caídas» exige redundancia e infraestructura cara | ¿Vale la pena duplicar servidores para ganar 0,1 % de uptime? |
| Portabilidad vs. eficiencia | Correr en cualquier sistema operativo puede sacrificar optimizaciones | ¿Mejor que corra en todos lados aunque sea algo más lento? |
| Escalabilidad vs. complejidad | Diseñar para millones de usuarios desde el día uno puede ser innecesariamente caro | ¿Diseñar para el futuro hipotético o resolver el presente y refactorizar? |

Las actividades de clase piden detectar problemas asociados a la «sensación de mala calidad» en una aplicación conocida, clasificarlos en las categorías de atributos y argumentar por qué un atributo —tolerancia a fallos, mantenibilidad, testeabilidad o accesibilidad— sería el más crítico. [CL07-P, p. 11]; [CL07-P, p. 21]; [CL07-P, p. 27] **Inferencia:** el ejercicio muestra que ningún atributo es críticamente superior en abstracto; su prioridad depende de los drivers del sistema concreto.

## Conexiones

- Los atributos de calidad llevan al diseño la visión de producto de la [calidad de software](calidad-de-software.md), y la deuda técnica aparece cuando la mantenibilidad se sacrifica sin plan.
- La arquitectura se describe mediante vistas, como las del [modelo 4+1](documentacion-de-arquitectura-y-modelo-4-mas-1.md), y se diseña con [estilos arquitectónicos](estilos-arquitectonicos.md) que favorecen unos atributos a costa de otros.
- La [evaluación de arquitecturas](evaluacion-de-arquitecturas.md) comprueba estos atributos: ATAM los baja a escenarios en un árbol de utilidad y detecta riesgos, puntos sensibles y trade-offs. La clase 9 repasa los atributos con una agrupación algo distinta. [CL09-P, p. 22]; [CL09-P, p. 26]
- **Inferencia:** los trade-offs de disponibilidad o escalabilidad tienen costo directo, por lo que conviene hacerlos explícitos durante la [estimación](estimacion-de-proyectos.md).
- La elección del mecanismo de [persistencia](persistencia.md) involucra los mismos atributos —performance, tolerancia a fallos, escalabilidad— y sus trade-offs. [CL11-P, p. 3] **Inferencia.**
- La interoperabilidad, atributo run-time de esta clase, motiva las [arquitecturas de integración](arquitecturas-de-integracion.md). Cada una equilibra de otra forma acoplamiento, gobierno y velocidad de cambio. [CL07-P, p. 21] **Inferencia.**
- El Product Builder de la [ingeniería de software con agentes](ingenieria-de-software-con-agentes.md) necesita las mismas habilidades que el arquitecto de soluciones, según la propia clase. [JC07, p. 28]
- El cono de incertidumbre tiene respaldo empírico: la mayoría de los errores se introduce en el análisis de requerimientos y el diseño, y corregirlos más tarde cuesta exponencialmente más. [JC08, p. 13] Ver [evidencia empírica](evidencia-empirica-en-ingenieria-de-software.md). **Inferencia.**
