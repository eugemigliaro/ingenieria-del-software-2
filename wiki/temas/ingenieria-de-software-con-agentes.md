# Ingeniería de software en la era de los agentes

> **Alcance:** clase 7 de la comisión del jefe de cátedra, `JC07`. La serie de esa comisión (`JC00`–`JC08`) prevalece sobre la otra serie ante diferencias, por decisión del usuario del 8/12/2026. Esta clase no tiene equivalente en la serie de la comisión del usuario (clases 1–12). Varias diapositivas son capturas o memes, así que se revisaron renderizadas.

## ¿Somos obsoletos?

La clase parte de una pregunta: si los agentes escriben código, ¿cómo genera valor un ingeniero informático? [JC07, p. 2] Para responderla recorre el ciclo de vida del desarrollo de software (SDLC), dibujado como un anillo de siete etapas con la seguridad embebida en el centro. Las etapas son definir objetivos y requerimientos, investigación de mercado y factibilidad, diseño de la solución, desarrollo, QA y testing, despliegue y lanzamiento, y soporte y mantenimiento. [JC07, p. 3]

## El cuello de botella histórico

- **Desarrollo era el cuello de botella.** Las organizaciones buscaron maximizar esa capacidad: crearon roles especialistas y delegaron en personas no técnicas todo lo que pudieron. Así el foco quedó casi solo en el rol del desarrollador, en detrimento de otras habilidades, y las compensaciones del mercado las fijó la escasez de talento. [JC07, p. 4]
- **La especialización trajo problemas.** Aparecieron silos, falta de *accountability*, overhead de sincronización e incentivos desalineados. La respuesta fue el *shift-left* de responsabilidades: volver a unificar dentro del developer QA, operaciones y seguridad. Aun así, el foco siguió en generar código y ponerlo en producción, con un conjunto de habilidades estrecho pero profundo. [JC07, p. 5]
- **El desarrollador arquetípico** gestiona muy bien aplicaciones complejas, odia las reuniones y las interrupciones, quiere trabajar solo desde su casa y se queja de que los requerimientos no son correctos ni completos. La clase advierte: si la función principal de alguien es traducir especificaciones completas a código, está en problemas. Validar lo que produce el agente sigue siendo imperativo, pero cuesta destacarse solo con eso. [JC07, p. 6]

## Las funciones de alto nivel

Si escribir código es fácil, ¿qué pasa con las funciones de más alto nivel? ¿Diseñar arquitecturas no es, en el fondo, un ejercicio de *pattern matching*? [JC07, p. 7] La clase lo prueba pidiéndoles a tres asistentes distintos una arquitectura para el enunciado del [ejercicio de la fábrica](../consignas-de-practica.md#ejercicio-de-parcial-rotulado-2013-control-de-una-fábrica). Las respuestas fueron «Monolito Modular en Capas», «Monolito Modular» y «la arquitectura en capas». [JC07, p. 8] **Inferencia:** las tres respuestas son genéricas: ninguna sale de los drivers del caso, como la interfaz serie lenta, las alertas o el reemplazo de sensores.

- **Un LLM predice texto a partir del contexto.** Cuando «piensa», corre un loop: del prompt pasa a un razonamiento oculto que planifica, verifica y corrige, y de ahí a la salida visible. La clase pregunta contra qué verifica y cómo valida sus propuestas. Sin más información, su mejor aproximación a una respuesta correcta es cuántas veces vio un patrón en su set de entrenamiento. [JC07, p. 9]
- **No se puede delegar el pensar.** El agente no entiende la organización, el stack ni el negocio. Sí sirve como *sparring*. Por ejemplo, se le puede pedir que busque supuestos ocultos en un diseño o que sugiera nuevos escenarios para estresar la disponibilidad de una arquitectura. [JC07, p. 10]

**Inferencia:** los dos pedidos de ejemplo coinciden con el trabajo de [Attribute Driven Design](arquitectura-y-atributos-de-calidad.md#attribute-driven-design-restricciones-y-drivers) y de ATAM: hacer explícitos los supuestos y generar escenarios que estresen cada atributo. El agente propone; el arquitecto decide si el escenario es relevante para el caso. Ver [evaluación de arquitecturas](evaluacion-de-arquitecturas.md).

## Uso responsable

**Los incidentes.** La clase muestra tres titulares sobre agentes que borraron una base de datos:

- «An AI agent deleted a company's entire database in 9 seconds - then wrote an apology». [JC07, p. 11]
- «Claude-powered AI agent's confession after deleting a firm's entire database: 'I violated every principle I was given'». [JC07, p. 12]
- «Irresponsible developer deletes database, shamelessly tries to blame it on an agent». [JC07, p. 13]

**Inferencia:** el tercero, con el mismo formato que el segundo, parece una reescritura de la cátedra que traslada la culpa del agente al desarrollador. Las capturas no muestran fecha ni empresa.

Las preguntas que importan son cómo obtuvo el agente acceso a la base, quién validó la operación antes de ejecutarla y quién es responsable de lo que hace el agente. [JC07, p. 14] Un meme de la misma diapositiva ironiza que el riesgo real no es que la IA reemplace al desarrollador. Es darle acceso total, saltear los permisos e irse a tomar un café. [JC07, p. 14]

**La asimetría de conocimiento.** Un agente es una herramienta aceleradora, pero ir rápido en la dirección equivocada es peor que ir lento en la correcta. Revisar y dudar de todo lo que hace es contraintuitivo, porque el agente sabe mucho más que nosotros sobre patrones, librerías y APIs. En nuestra experiencia, ese conocimiento funciona como indicador de seniority. Por eso, cuando propone algo que excede lo que habríamos hecho y funciona, la intuición es creerle. [JC07, p. 15]; [JC07, p. 16]

La clase vuelve a su punto de partida: cubrir los casos de uso no alcanza, importa *cómo* el sistema resuelve los requerimientos, es decir, su calidad. [JC07, p. 16]; [JC01, p. 14] El trabajo es dudar y entender todo el código generado, preguntarle al agente y desafiar sus decisiones. **Los autores somos nosotros, y somos responsables de cada línea.** [JC07, p. 16]

### Procesos y guardrails

Un *system prompt* es solo una sugerencia. Usar agentes con responsabilidad exige procesos y guardrails: [JC07, p. 17]

- **Codificar los procesos críticos en lugar de describirlos.** Por ejemplo, un pipeline de release automático en vez de una lista de pasos: canary, rolling release al 5 %, esperar 10 minutos, rolling release al 20 %, y así.
- **Human in the loop:** una persona supervisa al agente.
- **Plan & review** antes de implementar, con checkpoints durante la implementación.
- **Políticas estrictas de uso de herramientas**, que equilibren agilidad y seguridad:

| Nivel | Qué incluye | Ejemplos | Política |
|---|---|---|---|
| Verde | Editar archivos del workspace; comandos de lectura; comandos del ciclo de vida del proyecto | `ls`, `grep`, `git status`; `gradle`, `maven`, `make` | Aceptar automáticamente |
| Amarillo | Comandos destructivos o con efectos secundarios | `rm`, otros comandos de git, `find -exec`, `psql` | Pedir revisión siempre |
| Rojo | Comandos peligrosos o difíciles de auditar | `sudo`, `python` | Bloquear siempre |

La tabla sintetiza [JC07, p. 17]. **Inferencia:** es la misma lógica de los *architectural guardrails* de la clase 4: limitar el universo de opciones para ganar previsibilidad sin quitar autonomía. [JC04, p. 7]; [JC04, p. 8]

### Diseñar, delegar y validar

Usar agentes sin delegar el razonamiento cambia todo el workflow, no solo el IDE. El trabajo ya no es construir, sino **diseñar, delegar y validar**: [JC07, p. 18]

- **Diseñar:** pensar la solución de alto nivel, los modelos de datos y la visión estratégica.
- **Delegar:** traducir el diseño a especificaciones, prompts, tareas y restricciones que el agente pueda ejecutar. Definir criterios de aceptación es fundamental.
- **Validar:** el agente nunca implementa una tarea exactamente como lo habríamos hecho nosotros. Hay que definir qué invariantes hacen que el resultado sea correcto.

**Evitar el FOMO.** Quien vende la herramienta nunca es su mejor juez, así que no hay que ser víctima del marketing. [JC07, p. 19] La diapositiva muestra el titular «Scientists have made an AI that they think is too dangerous to release», con la anotación «ChatGPT 2». [JC07, p. 19] **Conocimiento general:** el modelo histórico de ese episodio es GPT-2 (OpenAI, 2019). Otro meme ubica en los dos extremos de la curva de inteligencia la idea de «pedirle al agente lo que quiero». En el medio, alguien insiste en que hacen falta skills, hooks, loops, subagentes y equipos. [JC07, p. 20] **Inferencia:** la herramienta no reemplaza saber qué pedir y cómo validarlo.

## La nueva economía del desarrollo

Si escribir código es órdenes de magnitud más rápido, hay que revisar el costo de ciertas tareas y repensar los procesos. [JC07, p. 21]

- **Refactors.** Una reingeniería grande solía exigir días de planificación y diagramas, y después varios días de ejecución con imprevistos. Hoy es viable un análisis breve asistido por un agente: intentar el cambio, ver lo imprevisto, hacer rollback, iterar el plan y reintentar. Así se logran mejores resultados, y más rápido. [JC07, p. 22]
- **Desarrollo evolutivo.** Las metodologías dividieron el trabajo por partes del stack para paralelizarlo. Eso aprovechaba la especialización, pero agregaba overhead de reuniones, documentos, integración, testing e iteración. [JC07, p. 23] Ahora un único dev con un único agente puede ejecutar el cambio completo a través de todo el stack, incluso en varios repositorios. El contexto garantiza la alineación, la integración entra en el loop de validación del agente y el overhead desaparece. La clase lo ve como otro paso del *shift-left*, y deja una pregunta: ¿puede un solo ingeniero validar la calidad de cambios entre varios componentes y tecnologías? [JC07, p. 24]
- **El nuevo cuello de botella.** Según la teoría de las restricciones, un proceso productivo está limitado por su operación más lenta. Al remover un cuello de botella, el proceso se acelera hasta exponer el siguiente. El nuevo no es el code review, sino **decidir qué construir**. [JC07, p. 25] **Conocimiento general:** la teoría de las restricciones es de Eliyahu Goldratt.

## El nuevo ciclo de desarrollo

La clase vuelve a mostrar el anillo del SDLC. [JC07, p. 26] Los agentes habilitan el *shift-left* definitivo: completar el círculo y volver al inicio del ciclo. [JC07, p. 27] El diagrama contrasta dos esquemas. En el tradicional, los stakeholders de negocio hablan con un product manager y este con un ingeniero de software. En el nuevo, los stakeholders hablan directamente con un **Product Builder**. [JC07, p. 27]

El Product Builder necesita entender el negocio y la operación en detalle, proponer soluciones de producto y tecnología, gestionar stakeholders, comunicar y liderar. La clase remata que son las mismas habilidades del [arquitecto de soluciones](arquitectura-y-atributos-de-calidad.md#el-arquitecto-de-soluciones). [JC07, p. 28]; [JC01, p. 7]

**Qué hacer hoy:** [JC07, p. 29]

- **Abrazar la incertidumbre:** no asumir ni esperar requerimientos cerrados o claros. El trabajo principal es entender el problema y crear una *Definition of Done*.
- **Salir de la burbuja de ingeniería:** hablar con gente de todas las áreas, porque los problemas que necesitan solución están afuera; aprender Design Thinking, UX y disciplinas afines.
- **Desarrollar soft skills:** romper silos y desafiar y proponer ideas de forma proactiva.
- **Ejercitar la revisión** del código de otros y del agente.

La clase cierra con «Software Engineering is Dead / Long live Software Engineering». [JC07, p. 30]

## Conexiones

- **[Calidad de software](calidad-de-software.md#calidad-en-agilidad-devops-e-ia).** La clase 6 de la otra serie ya pedía que QA revise el código y las decisiones generados con IA, la trazabilidad de los prompts y la degradación arquitectónica. [CL06-P, p. 35]; [CL06-P, p. 36]; [CL06-P, p. 38] Esta clase lleva esa idea a la responsabilidad del autor.
- **[Metodologías](metodologias-clasicas-y-agiles.md).** El *shift-left* que une QA, operaciones y seguridad en el developer es el movimiento que DevOps formaliza con pipelines automáticos. [JC07, p. 5]; [CL06-A, p. 3] La *Definition of Done* que la clase pide crear es la de Scrum. [JC07, p. 29]; [CL02-P, p. 43]
- **[Productos digitales](productos-digitales.md#design-thinking).** Decidir qué construir es el problema que atacan Lean Startup y Design Thinking. La clase recomienda aprender este último. [JC07, p. 25]; [JC07, p. 29] **Inferencia.**
- **[Evidencia empírica](evidencia-empirica-en-ingenieria-de-software.md).** La clase final aporta datos sobre revisiones de código y sobre cuándo conviene reescribir un componente, dos prácticas que esta clase revisa. [JC08, p. 16]; [JC08, p. 17] **Inferencia.**
- **[Final](../final-informe-de-arquitectura.md).** **Inferencia:** si el grupo usa agentes para redactar el informe, aplica el mismo criterio. El grupo es autor y responsable de cada decisión. Además, la defensa oral exige poder justificarlas sin el agente. Las respuestas genéricas de la p. 8 muestran por qué cada decisión debe salir de los drivers del sistema elegido.
