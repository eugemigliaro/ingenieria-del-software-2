# Evidencia empírica en ingeniería de software

> **Alcance:** clase 8, «clase final», de la comisión del jefe de cátedra, `JC08`. Se basa en la charla de Greg Wilson *What We Actually Know About Software Development, and Why We Believe It's True* (2010). [JC08, p. 1] La serie de esa comisión (`JC00`–`JC08`) prevalece sobre la otra serie ante diferencias, por decisión del usuario del 8/12/2026. Esta clase no tiene equivalente en la serie de la comisión del usuario (clases 1–12). Los metadatos del PDF son de 2015, así que la presentación es anterior al ciclo 2026.

## El problema

La clase compara dos preguntas: ¿la quimioterapia es efectiva contra el cáncer? ¿Scrum reduce el desvío de un proyecto respecto de metodologías como cascada? [JC08, p. 2]; [JC08, p. 3] **Inferencia:** la primera tiene una respuesta respaldada por estudios controlados; la segunda, en general, se responde con opiniones.

## Qué aprendió la medicina

- **El tabaco y el cáncer de pulmón.** A principios de 1900 el cáncer de pulmón era tan raro que cada caso se publicaba en revistas médicas. En los años 20 su incidencia aumentó drásticamente, sin causa conocida. En 1950 empezó el primer estudio con grupos de control, con 15.000 participantes, que terminó en 2001. El resultado fue concluyente sobre la diferencia entre fumadores y no fumadores. [JC08, p. 4]
- **La resistencia inicial.** Ante el informe, el titular de la British Medical Association respondió que lo que pasa «en promedio» no ayuda frente a un paciente concreto. [JC08, p. 5]
- **El nuevo estándar.** En 1992, Sackett acuñó el término *evidence-based medicine*, y los ensayos aleatorizados doble ciego pasaron a ser el estándar. Hoy no se puede usar una técnica o un medicamento nuevo sin pasar por esas pruebas. La clase menciona como referencia la Cochrane Collaboration. [JC08, p. 6]

**Inferencia:** la objeción de la BMA reaparece en software como «cada proyecto es distinto». La clase propone el camino inverso: medir antes de afirmar.

## El estado de la ingeniería de software

Martin Fowler, autor de *Refactoring* y referente muy respetado, afirmó en *IEEE Software* (julio/agosto de 2009) que los lenguajes de dominio específico (DSL) traen dos beneficios: más productividad y mejor comunicación con los expertos del dominio. [JC08, p. 7]; [JC08, p. 8] La crítica de la clase es que hizo dos afirmaciones en una revista académica sin citar una sola fuente, porque no hay datos que las sostengan. Aclara que no se trata de estar en desacuerdo: incluso uno de los mejores no hace lo que se le exige a quien fabrica un shampoo. [JC08, p. 8] En el mismo artículo, Fowler atribuye la falta de consenso a que poca gente sabe desarrollar DSL. La clase responde que el debate se traba por la falta de datos objetivos para validar o refutar hipótesis. [JC08, p. 9]

Desde mediados de los 90 creció el énfasis en estudios empíricos, y cada vez más papers sobre herramientas y prácticas incluyen algún estudio de campo. [JC08, p. 10]

## Nueve resultados

| # | Estudio | Resultado | Evidencia |
|---|---|---|---|
| 1 | Aranda y Easterbrook, 2005 | **Anclaje.** Tres grupos estimaron un cambio a partir de la misma especificación de dos páginas. Solo cambiaba una frase del cliente: sin cifra (control), «unos 2 meses» (A) o «unos 20 meses» (B). Las estimaciones fueron 5,1 meses en A, 7,8 en el control y 15,4 en B. El anclaje pesó más que la experiencia de quien estimaba, el método o cualquier otro factor | [JC08, p. 11] |
| 2 | Lutz Prechelt | La productividad y la confiabilidad dependen de la longitud del texto del programa, cualquiera sea el lenguaje. Un programador escribe más o menos la misma cantidad de líneas funcionales en assembler que en Ruby, Java, C o Haskell | [JC08, p. 12] |
| 3 | Boehm et al., 1975 | La mayoría de los errores se introduce durante el análisis de requerimientos y el diseño. Cuanto más tarde se corrigen, más cuesta, y el costo crece exponencialmente. Muchos estudios posteriores lo validaron | [JC08, p. 13] |
| 4 | Woodfield, 1979 | Cada 25 % de aumento en la complejidad del problema duplica la complejidad de la solución. La relación no es lineal por la interacción entre componentes. Leído al revés: eliminar un 25 % de los requerimientos reduce dramáticamente la complejidad | [JC08, p. 14] |
| 5 | van Genuchten, 1991 | Las dos mayores causas de fracaso de proyectos son una estimación pobre y requerimientos inestables. Estudios posteriores lo confirmaron | [JC08, p. 15] |
| 6 | Thomas et al., 1997 | Si hay que modificar más del 20–25 % de un componente, conviene reescribirlo de cero. El estudio fue sobre software aeronáutico, con controles de calidad muy estrictos; la clase deja abierto si aplica a algo como Facebook | [JC08, p. 16] |
| 7 | Fagan, 1976; Cohen, 2006 (Cisco) | Una lectura rigurosa del código elimina entre el 60 y el 90 % de los errores antes de la primera ejecución. En costo/beneficio rinde más que testear a mano o escribir tests unitarios. Cohen agrega que el mayor valor lo da el primer revisor, durante la primera hora de revisión | [JC08, p. 17] |
| 8 | Ley de Conway; Herbsleb et al., 1999 | «Un sistema refleja la estructura de la organización que lo construyó». Empezó como chiste: cuatro equipos haciendo un compilador dan un compilador de cuatro pasadas. Herbsleb et al. mostraron que es cierto. Un estudio de 2009 sobre todos los datos de desarrollo de Windows Vista concluyó que la distancia física no predice fallas post-release, pero la distancia en el organigrama sí | [JC08, p. 18] |
| 9 | El Emam et al., 2001 | Las métricas de código, como líneas por método, acoplamiento o entradas y salidas, crecen con el tamaño del sistema y correlacionan directamente con él. Contar líneas con `wc -l` predice igual de bien y es mucho más fácil | [JC08, p. 19] |

La clase cierra con una viñeta de un orador interrumpido por un cartel que dice «[Citation needed]», bajo el título «Seamos más rigurosos». [JC08, p. 20] La bibliografía es *Making Software: What Really Works, and Why We Believe It*, editado por Andy Oram y Greg Wilson (O'Reilly). [JC08, p. 21]

## Implicancias para la arquitectura y el proceso

- **Anclaje → estimación.** Una cifra dicha por el cliente sesga a todo el equipo. Planning Poker hace que cada integrante estime en secreto y revele su valor a la vez que los demás. [CL05-P, p. 13] **Inferencia:** esa mecánica también protege contra el anclaje entre los miembros del equipo, no solo frente al cliente. Ver [estimación](estimacion-de-proyectos.md#planning-poker-y-story-points).
- **Boehm → incertidumbre y calidad.** El cono de incertidumbre muestra que, al principio del proyecto, el error de estimación puede ir de 0,25x a 4x. [JC01, p. 13] **Inferencia:** el resultado de Boehm es la otra cara del cono. Los errores de requerimientos y diseño nacen temprano y cuestan exponencialmente más si se descubren tarde. Por eso conviene invertir en análisis y en la evaluación temprana de la arquitectura, y por eso existe el costo de no calidad. Ver [calidad](calidad-de-software.md#costo-de-calidad-no-calidad-y-deuda-técnica) y [evaluación de arquitecturas](evaluacion-de-arquitecturas.md).
- **Woodfield → recortar requerimientos.** **Inferencia:** al ordenar la funcionalidad por importancia, como piden ADD y el final, quitar lo prescindible es la palanca más barata contra la complejidad. Es el mismo argumento del MVP. Ver [productos digitales](productos-digitales.md#lean-startup).
- **van Genuchten → supuestos explícitos.** **Inferencia:** si la estimación pobre y los requerimientos inestables hacen fracasar proyectos, documentar los supuestos y los riesgos asumidos es una defensa directa. Ver [atributos de calidad](arquitectura-y-atributos-de-calidad.md).
- **Thomas → reescribir o modificar.** **Inferencia:** da un umbral para la deuda técnica. Cuando el cambio supera un cuarto del componente, reescribirlo puede ser más barato. La clase 7 de la misma comisión sostiene que los agentes abaratan los refactors iterativos, lo que puede mover ese umbral. [JC07, p. 22]
- **Fagan y Cohen → revisiones.** La clase de calidad pone como ejemplo de revisión la revisión por pares: code review y pull request. [CL06-P, p. 20] **Inferencia:** los datos justifican revisiones cortas e intensas. La clase de agentes pide ejercitar la revisión del código propio, ajeno y del agente. [JC07, p. 29] Ver [calidad](calidad-de-software.md#gestión-planificación-qa-y-qc).
- **Conway → integración y microservicios.** **Inferencia:** la estructura de equipos condiciona la arquitectura. Los microservicios aprovechan eso al alinear servicios y equipos pequeños y autónomos. [CL11-INT, p. 18] Ver [arquitecturas de integración](arquitecturas-de-integracion.md#microservicios).
- **El Emam → métricas de calidad.** **Inferencia:** antes de usar una métrica de código para predecir defectos, hay que controlar el efecto del tamaño. Si no, la métrica solo mide cuánto código hay. Ver [cultura y métricas](calidad-de-software.md#cultura-y-métricas). [CL06-A, p. 4]

## Conexiones

- La clase de [ingeniería de software con agentes](ingenieria-de-software-con-agentes.md) aplica la misma actitud crítica a los agentes: dudar de lo que proponen y validar contra criterios explícitos. [JC07, p. 16]; [JC07, p. 18] **Inferencia.**
- La crítica a las afirmaciones sin fuente se aplica al [final](../final-informe-de-arquitectura.md): la consigna pide justificar con referencias donde sea apropiado. [FINAL-2026-12-1, p. 1] **Inferencia.**
