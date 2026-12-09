# Sistema 8: SCATS y SCOOT como referencia

Notas de investigación para el informe final del sistema 8, control centralizado de semáforos y tráfico urbano. [FINAL-2026-12-1, p. 3] Resumen cómo funcionan los dos sistemas de control adaptativo más difundidos y qué ideas se pueden tomar para la arquitectura. Complementa el [árbol de utilidad](arbol-de-utilidad.md).

## Alcance y calidad de las fuentes

Todo el contenido es **conocimiento externo**, obtenido de la web el 6/12/2026, salvo la sección [Red de campo](#red-de-campo), del 7/12. Ninguna fuente es material de la cátedra ni está en `material/catalogo.tsv`. Las fuentes se identifican con una letra y se listan al final.

- Tres documentos primarios no se pudieron leer: el informe original de TRL sobre SCOOT (LR1014) es un escaneo sin texto, la síntesis NCHRP 403 bloquea la lectura automática y un trabajo sobre SCATS en Dublín ya no está publicado.
- Lo que sigue sale de Wikipedia, páginas de los fabricantes, una clase universitaria y guías de municipios británicos. Varios datos se tomaron de resúmenes de búsqueda y no del texto completo; están marcados con «(resumen)».
- **Antes de citar cualquiera de estos datos en el informe, hay que abrir la fuente y verificarlo.**

## Comparación

| | SCATS | SCOOT |
|---|---|---|
| Origen | Sídney, mediados de los años setenta; pertenece al estado de Nueva Gales del Sur [A]; [B] | Reino Unido, 1979; desarrollado por TRL [D] |
| Arquitectura | Jerárquica: controlador local, computadora regional y gestor central [A] | Centralizada: los detectores informan a un controlador central, que calcula los tiempos y los devuelve a la esquina [E] |
| Qué hace la esquina | Control táctico: asigna el verde y extiende, corta o saltea fases según sus detectores [A] | Aplica los tiempos que recibe del centro [E] |
| Qué hace el nivel superior | Control estratégico: fija ciclo, reparto y desfase objetivo para cada subsistema [A] | Optimiza reparto, desfase y ciclo con un modelo del tránsito [E] |
| Tamaño de una zona | Hasta 250 intersecciones por computadora regional (resumen) [J] | Hasta 60 intersecciones por celda [E] |
| Detectores | En cada carril de la esquina; sobre todo bucles inductivos [A] | Aguas arriba, al inicio de cada acceso (resumen) [D] |
| Lógica | Reactiva: usa el grado de saturación y ajusta en incrementos chicos, casi ciclo a ciclo [A] | Predictiva: mantiene perfiles cíclicos de flujo, actualizados cada 4 s, y estima colas [E] |
| Despliegue | Más de 60.000 intersecciones en 200 ciudades y 30 países, según el propietario [B]; Wikipedia da 63.000, 216 y 33 [A] | Más de 350 ciudades, según el propietario [F] |

Las cifras de despliegue y de beneficios vienen de los propios dueños de cada sistema y no tienen verificación independiente en lo leído.

## Modos de operación y respaldo

Ninguno de los dos sistemas trata la pérdida de conexión como una excepción: es un modo de operación más, con una prioridad definida.

### SCATS

| Modo | Qué hace |
|---|---|
| Masterlink | Operación adaptativa completa, con la computadora regional. Las fuentes leídas lo nombran, pero no lo describen [A]; [C] |
| Flexilink | El respaldo habitual. La esquina usa planes y horarios guardados en el controlador local y mantiene la coordinación con las vecinas mediante el reloj; la actuación por detectores sigue funcionando (resumen) [C] |
| Isolated | La esquina opera solo con sus detectores, según la secuencia y las duraciones máximas configuradas localmente; no hay coordinación (resumen) [C] |
| Amarillo intermitente | Último modo; también se puede elegir desde el centro (resumen) [C] |

Ante un corte de telecomunicaciones, el controlador de la esquina pasa a modo autónomo y sigue funcionando. [A] El respaldo puede configurarse como Flexilink o como Isolated. (resumen) [C]

### SCOOT

Las guías británicas exigen que cada esquina bajo SCOOT tenga cargados planes de enlace sin cable (*cableless linking facility*, CLF) para cuando se pierde el control central. (resumen) [G] Otras combinaciones de respaldo son un control actuado local (MOVA o VA). (resumen) [G]

La especificación británica de controladores ordena los modos por prioridad: el control central está por encima de CLF, y CLF por encima de la actuación local o el tiempo fijo. La esquina aplica el modo de mayor prioridad que esté pedido y disponible. (resumen) [I]

### Sincronización de relojes

En los dos sistemas, la coordinación sin conexión depende de relojes locales:

- En el Reino Unido, los relojes de los controladores se sincronizan con la frecuencia de 50 Hz de la red eléctrica, con un controlador como referencia. (resumen) [H]
- En SCATS, el reloj local se basa en la frecuencia de la red o en un cristal, y la computadora regional lo revisa y corrige periódicamente mientras hay conexión. (resumen) [C]

## Ritmo de los ajustes en SCOOT

| Optimizador | Cuándo corre | Tamaño del ajuste |
|---|---|---|
| Reparto | En cada cambio de etapa | 1 a 4 s |
| Desfase | Una vez por ciclo, por nodo | 4 s |
| Ciclo | Por región, cada 5 min o cada 2,5 min | 4, 8 o 16 s |

[E] El objetivo es minimizar un índice de desempeño que combina demoras, largo de colas y detenciones. [E] El optimizador de ciclo apunta a un 90 % de saturación en el nodo crítico. [E]

## Prioridad

- **SCATS** distingue tres niveles. El alto usa la facilidad *hurry call*: la fase que necesita el vehículo se llama de inmediato y se saltean otras si hace falta; sirve para tranvías y vehículos de emergencia. El medio trabaja con una ventana flexible y es el habitual para colectivos. [A]
- **SCOOT** ofrece rutas de onda verde para emergencias y prioridad al transporte público y a los peatones. [E]; [F]

## Debilidades conocidas

- **SCOOT:** dificultad con semáforos muy cercanos entre sí, por su configuración de detección; y está pensado para reaccionar a variaciones lentas de la demanda, no a fluctuaciones cortas y aleatorias. [E]
- **SCATS:** registra que un peatón pulsó el botón, pero no cuenta a los que llegan después ni evalúa la demora peatonal. [A]
- **Los dos son propietarios.** SCATS pertenece a un estado australiano y SCOOT a TRL. [A]; [F]
- Londres está reemplazando SCOOT por un sistema nuevo, FUSION, con 4.350 sitios previstos para 2030/31. [D]

## Datos de CABA

El 9/12 se buscaron fuentes oficiales: la cantidad de cruces tiene un *dataset* del Gobierno de la Ciudad, que se leyó completo. El resto sale de prensa.

| Dato | Valor | Fuente |
|---|---|---|
| Cruces semaforizados | Unos 4.000 registros en el *dataset* oficial «Cruces Semaforizados», actualizado el 25/11/2026, que incluye los titilantes; su año de inauguración más reciente es 2018, así que puede estar desactualizado. La prensa da entre 3.836 (2018) y casi 3.900 (2026) | [FI]; [K]; [L] |
| Semáforos | 23.609 vehiculares y 16.848 peatonales, en unas 4.000 intersecciones, en 2022 | [FJ], contenido patrocinado por el Gobierno de la Ciudad |
| Cruces centralizados | Cerca del 80 %, monitoreados en tiempo real desde el Centro de Gestión de la Movilidad, en 2018. No hay fuente oficial del porcentaje, y el *dataset* no tiene un campo de centralización | [K]; [FI] |
| Control adaptativo existente | En algunas avenidas de alto caudal, según notas de prensa | Sin enlace verificado |
| Uso de IA | Un proyecto con Google que sugiere ajustes de tiempos a los ingenieros | [M] |

## Qué se puede tomar para el informe

Todo este apartado es **inferencia** a partir de lo anterior. Son insumos para discutir, no decisiones del grupo.

1. **Escalera de modos.** TOL-1 y TOL-2 del árbol describen lo mismo que Flexilink e Isolated en SCATS, o CLF y VA en el Reino Unido. Conviene redactar el punto crítico como una lista de modos ordenados por prioridad, en la que bajar un escalón nunca requiere al centro.
2. **Fuente de hora.** La sincronización por frecuencia de red deja de servir durante un corte de energía, que es el escenario TOL-6. Es un argumento para poner una fuente de hora propia en cada gabinete, por ejemplo un receptor GPS.
3. **Cambios chicos y frecuentes.** Los sistemas reales no reemplazan un plan por otro: corrigen de a pocos segundos por ciclo. PER-3, que pide un plan nuevo en menos de 30 s, podría reescribirse en esos términos.
4. **Niveles de prioridad.** PER-1 se parece al *hurry call* y PER-2 a las rutas de onda verde. MAN-2, sumar al Metrobus, equivale a agregar un nivel medio.
5. **Cuadras cortas.** La debilidad de SCOOT con semáforos cercanos pesa en una ciudad con cuadras de unos 100 m. Hay que tenerla en cuenta al elegir dónde van los detectores.
6. **Diseño abierto.** Que los dos sistemas sean propietarios y que Londres esté migrando sirve para justificar un diseño propio, en línea con la restricción de la consigna contra el *vendor lock-in*. [FINAL-2026-12-1, p. 1]
7. **Línea de base de la renovación.** Si cerca del 80 % de los cruces ya está centralizado, «renovar» parte de una red existente y de un 20 % de esquinas sin conexión con el centro. Afecta a INT-4.
8. **Cifra de cruces.** El árbol supone «del orden de 4.000»; las fuentes dan entre 3.836 y 3.900. La cuenta de CON-1, unas 11 esquinas por día, no cambia.

### Niveles de control

El grupo discutía entre dos niveles físicos con zonas lógicas y tres niveles físicos con un nodo por zona. El 7/12 eligió los dos niveles; ver la [decisión 5](decisiones.md#decisión-5-niveles-de-control). La investigación aportó dos cosas:

- **Las zonas existen en los sistemas reales.** SCATS divide la ciudad en regiones de hasta 250 intersecciones. Con unos 3.900 cruces serían unas 16, un número cercano al de las 15 comunas.
- **La zona no es lo que da la tolerancia a fallos.** Cuando se corta la conexión, la esquina no pasa a depender de la computadora regional, sino de su propio modo de respaldo. El nivel regional sirve para partir el problema de optimización.

No se pudo confirmar en las fuentes si las computadoras regionales de SCATS están repartidas por la ciudad o juntas en un centro de datos.

## Red de campo

Verificación del 7/12 para la pregunta 6 del [registro de decisiones](decisiones.md#preguntas-que-faltan). Salvo donde dice «(resumen)», cada dato se leyó en la fuente.

### La red de tránsito de CABA

- **La Ciudad tiene fibra óptica propia.** En 2018 anunció que ampliaba su red de 200 a 635 km y de 10 a 100 Gbps, con una inversión de 230 millones de pesos, para conectar escuelas, hospitales, sedes comunales y unas 2.500 cámaras de seguridad. La nota no menciona semáforos ni dice si la red tiene forma de anillo. [N]
- **Además, tiene una red de comunicaciones específica para tránsito.** En 2026 licitó sus «obras, mantenimiento y actualización»: tendidos de fibra óptica, cableado estructurado, enlaces inalámbricos, equipamiento activo y pasivo, y la adecuación de módems y routers con tecnología 4G o 5G. El contrato dura 60 meses, se divide en dos áreas y suma unos $20.928 millones; es la Licitación Pública 10241-0044-LPU26, autorizada por la Resolución 211/2026 del Ministerio de Movilidad e Infraestructura. [O] La nota no dice qué medio usa cada cruce.
- **El pliego de la licitación dice qué medios hay.** Conviven tres: pares de cobre de «sistemas antiguos», que unen cada controlador con los vecinos o con la computadora de tránsito; fibra, con una red troncal y una de última milla con equipos de tipo GPON; y 4G o 5G en las zonas sin fibra, con routers con SIM, plan M2M, VPN y varios APN. No dice qué proporción usa cada medio, no menciona anillos ni redundancia de la fibra, y no nombra marcas ni protocolos de los controladores. Las fallas llegan desde la Central de Tránsito Urbano y se gestionan en SAP; la reparación es de 48 h hábiles para fibra o cobre y de 24 h hábiles para los enlaces inalámbricos. [FK]
- **Hoy la pérdida de conexión deja al centro a ciegas.** El manual de la sala de operaciones del Centro de Monitoreo y Gestión de la Movilidad dice que la falla típica es la de comunicación: el centro pierde la conexión con el equipo de la calle y no sabe si el semáforo está apagado o funcionando, así que lo valida con cámaras o agentes. [P, p. 17]
- **Solo algunos cruces tienen UPS.** Ante un corte de luz, el manual no manda agentes a los «semáforos críticos con UPS». [P, p. 14] Si más del 20 % de los semáforos figura sin conexión, se trata como un posible corte de luz. [P, p. 38]

### Tecnologías de red

| Tema | Qué se verificó | Fuente |
|---|---|---|
| Protección de anillo | ERPS es la recomendación ITU-T G.8032. Busca proteger y recuperar el tráfico Ethernet de un anillo en menos de 50 ms. Un anillo necesita al menos tres nodos; la versión 2 admite varios anillos encadenados. La cifra de 50 ms sale de Wikipedia: la sección de desempeño de la recomendación no se pudo leer | [Q]; [R] |
| NTCIP 1202 | Define los datos que un centro intercambia con un controlador actuado, en formato SNMP. La versión 3 es de 2019; la 4 pasa a SNMPv3 y abandona SNMPv1, y estaba en votación. La desarrollan ITE, AASHTO y NEMA, de Estados Unidos | [S] |
| OCIT-O | Interfaz entre el centro y los controladores de semáforos que se usa en la Unión Europea. Es un protocolo propietario y publicado de la OCIT Developer Group, una asociación de fabricantes de semáforos con sede en Alemania. No es un estándar formal hecho con reglas abiertas, y ARC-IT señala que no da seguridad | [T] |
| UTMC | Programa británico que estandariza datos compartidos entre sistemas de tránsito. Wikipedia no le atribuye una interfaz con los controladores | [U] |
| APN privado | Claro Argentina lo ofrece como una «red privada construida sobre la red de Claro» para comunicación entre máquinas [V], y lo nombra en otros casos de éxito [FM]. Movistar ofrece conectividad IoT gestionada y redes privadas móviles LTE y 5G, pero su página no habla de APN privado [FN]. La oferta de Personal no se pudo verificar | [V]; [FM]; [FN] |
| Ancho de banda de una cámara | Para 1080p entre 15 y 30 cuadros por segundo: 1,5 a 2,5 Mbps con H.264 y 1 a 2 Mbps con H.265 | [W] |

### Qué se puede tomar para el informe

Todo este apartado es **inferencia**.

1. **La red de campo no hay que construirla, sino exigirle condiciones.** CABA ya tiene fibra, enlaces inalámbricos y módems celulares para tránsito [O]. El diseño fija qué tiene que cumplir esa red, que se renueva por su propio contrato: doble salida por zona, segmentación y un respaldo celular por gabinete.
2. **Ninguno de los estándares sirve como protocolo abierto para la región.** NTCIP es estadounidense, OCIT-O está atado a un consorcio y UTMC no cubre el controlador. Eso respalda definir un formato de mensajes propio, publicado y versionado.
3. **El caso del manual es un argumento para el informe.** Hoy, cuando se corta la comunicación, el centro no sabe qué hace la esquina [P, p. 17]. Con el respaldo celular y el registro local de CON-4, el centro sigue viendo el estado de la esquina o lo recupera al reconectarse.
4. **TOL-6 pide más que lo que hay hoy.** El árbol pide batería en todas las esquinas, y hoy solo los cruces críticos tienen UPS [P, p. 14]. Hay que decidir si TOL-6 aplica a todas o solo a las críticas.
5. **La cuenta de tráfico baja, pero la conclusión se mantiene.** Con unos 2 Mbps por cámara [W], cuatro cámaras por esquina, que es un supuesto, y unos 3.900 cruces, el video crudo sumaría unos 30 Gbps hacia el centro. Sin video, la ciudad entera no llega a 200 Mbps.

## Cámaras

Verificación del 7/12 para la pregunta 7 del [registro de decisiones](decisiones.md#preguntas-que-faltan). Salvo donde dice «(resumen)», cada dato se leyó en la fuente.

### Cámaras frente a bucles

- **Un estudio para el Departamento de Transporte de Oregón y la FHWA**, de 2017, comparó detectores que no van en el pavimento con bucles ubicados en la misma zona, con buen tiempo. Recomienda usar esas fuentes con cautela para alimentar el control adaptativo, porque funcionan distinto de los bucles. También encontró que, a lo largo de su vida útil, cuestan mucho más que los bucles. [Z, p. i]
- **El mismo estudio encontró fallas en más de la mitad de los bucles relevados**, y recomienda monitorear de forma continua la salud de los detectores, cualquiera sea la tecnología. [Z, p. i]
- **El análisis de video en la esquina ya funciona en investigación aplicada.** Un proyecto de la Universidad de Washington para el Departamento de Transporte de Washington, de 2026, clasifica vehículos con cámaras y cómputo junto a la calle, con hasta un 97,9 % de acierto, de día, de noche y con lluvia. [AB] Clasifica vehículos: no mide el acierto para actuar un semáforo.
- **Los problemas conocidos del video** son la noche, en la que a veces solo detecta los faros, y los vehículos grandes que tapan a otros. Vienen de evaluaciones estatales de Estados Unidos de 2001 a 2016. (resumen)

### Procesar en la esquina

Un trabajo de la Universidad de Florida con la ciudad de Gainesville propone procesar el video en cada intersección y enviar al nivel central solo trayectorias. [AA, p. 1] Le atribuye dos ventajas:

- Alcanza con guardar unos pocos minutos de video, así que no se almacena información que identifique personas.
- Lo que viaja al nivel central entra en enlaces de poco ancho de banda, cableados o inalámbricos.

### Video en CABA hoy

- El Centro de Gestión y Monitoreo de la Movilidad recibe imágenes de cámaras en «más de 2.400 puntos de la Ciudad». [AC] Sus operadores las usan para confirmar las fallas de los semáforos. [P, p. 17]
- No se encontró ninguna fuente que diga que el centro cuenta vehículos con esas cámaras. Una nota de 2018 atribuye la medición del flujo a sensores. (resumen)

### Normativa

- **Ley 2602 de la Ciudad, texto consolidado** [X]. Regula las videocámaras que el Poder Ejecutivo usa para grabar en lugares públicos.
  - Admite su uso para «la utilización pacífica de las vías y espacios públicos» y para la planificación urbana, bajo un principio de «intervención mínima», que obliga a ponderar la finalidad contra la intimidad de las personas. (art. 2)
  - Prohíbe captar sonido, salvo en los dispositivos de emergencia. (art. 4)
  - Restringe el acceso a las grabaciones a los funcionarios designados y prohíbe cederlas o copiarlas. (art. 8)
  - Ordena destruirlas a los 60 días corridos, salvo que estén vinculadas a una infracción, una investigación o un procedimiento abierto. (art. 9)
  - Exige un registro de todas las cámaras (art. 11), carteles que las anuncien y publicar sus ubicaciones en la web de la Ciudad. (art. 12)
- **Disposición 10/2015 de la Dirección Nacional de Protección de Datos Personales** [Y]. Considera que una imagen es un dato personal cuando permite identificar a una persona. Exige que la captación no sea desproporcionada, que las imágenes no se usen para otra finalidad y que se borren al vencer su plazo de utilidad. Su alcance declarado es el tratamiento de imágenes con fines de seguridad.

### Qué se puede tomar para el informe

Todo este apartado es **inferencia**.

1. **Los bucles siguen siendo la detección principal.** Las cámaras complementan lo que el bucle no ve: la longitud de la cola, los giros, los peatones y los incidentes. Además, sirven para contrastar los bucles. Eso ayuda a SEG-8 y a TOL-4, y responde a la recomendación de monitorear la salud de los detectores [Z, p. i].
2. **Analizar en la esquina es lo que pide la ley.** Si solo salen de la esquina conteos y eventos, el sistema aplica la «intervención mínima» de la Ley 2602 [X, art. 2] sin tener que argumentarlo.
3. **Grabar todo en el centro es desproporcionado.** Con unos 30 Gbps de video y la retención máxima de 60 días [X, art. 9], el centro guardaría unos 20 PB, para una finalidad que el control de tránsito no necesita.
4. **La ley aplica aunque no se grabe.** El registro de cámaras, los carteles y la publicación de las ubicaciones [X, arts. 11 y 12] conviene cumplirlos igual, porque el sistema capta imágenes en la vía pública.

## Prioridad de emergencia

Verificación del 7/12 para la pregunta 8 del [registro de decisiones](decisiones.md#preguntas-que-faltan). Salvo donde dice «(resumen)», cada dato se leyó en la fuente.

### Cómo piden paso los sistemas comerciales

- **Tecnologías.** Hay emisores ópticos, infrarrojos o estroboscópicos, y sistemas con GPS. Los de GPS transmiten por radio de 900 MHz o de 2,4 GHz, o por módem celular. También hay sensores que reconocen la sirena. [AD]
- **Niveles.** Los emisores ópticos pulsan a 10 Hz para la prioridad baja y a 14 Hz para la alta. Así el equipo distingue un camión de bomberos de un colectivo y atiende primero al de bomberos. [AD]
- **Radio con GPS.** El vehículo calcula su posición, velocidad y rumbo, agrega un código de agencia, clase y vehículo, y lo transmite. La esquina estima en cuánto tiempo llega por cada acceso, que se mapea de antemano. (resumen, de patentes de Opticom)
- **Desempate.** Entre pedidos del mismo nivel se atiende al primero que llega. Si dos vehículos se acercan por accesos distintos, gana el primero que entra en rango. (resumen, de patentes de Opticom)
- **Alcance.** Para el emisor infrarrojo, una patente da más de 2.500 pies, unos 760 m. Para la radio con GPS, un manual de instalación pide ver los accesos sin obstáculos hasta esa misma distancia. (resumen)
- **CABA.** No se encontró ninguna fuente que diga que la Ciudad da hoy prioridad semafórica a las ambulancias del SAME. (resumen)

### Espectro

- **En Argentina, la banda de 5,850 a 5,925 GHz no aparece atribuida a transporte inteligente.** No se encontró ninguna resolución de ENACOM que lo haga. (resumen) Las bandas de uso compartido, que no requieren licencia, incluyen 915 a 928 MHz y 2.400 a 2.483,5 MHz, y llegan hasta 5.850 MHz. [AE]
- **En Estados Unidos, la FCC dejó el tramo superior de esa banda, de 5,895 a 5,925 GHz, para C-V2X.** [AF, párr. 2] Les dio a los equipos DSRC dos años para dejar de operar, contados desde la publicación de la orden de noviembre de 2024. [AF, párr. 60] No impuso un estándar técnico. [AF, párr. 14]

### V2X en Buenos Aires

Agregado el 8/12. Las dos notas se leyeron completas.

- **Hay una prueba de V2X en la calle.** Kapsch TrafficCom anunció el 17/9/2026 una prueba de concepto en la Ciudad. Los dispositivos de vía usan 5,9 GHz, y las unidades de a bordo, 5,9 GHz, LTE y Bluetooth. Una plataforma central monitorea, configura y controla las unidades de vía. [AV]
- **Qué se prueba.** Alertas por obras o cierres de carriles, vehículos detenidos y condiciones peligrosas. El plan incluye casos de prioridad semafórica basados en franjas horarias o en condiciones definidas desde la plataforma central, y una etapa futura con datos de flotas y de transporte público. [AV]
- **Qué no dice.** Ninguna de las dos notas dice qué variante de radio usa la prueba, en qué calles se hace, cuántos equipos participan ni con qué autorización se usa la banda. [AV]; [AW] Kapsch la presenta como la primera en un entorno urbano real de América Latina; esa afirmación es de la empresa y no tiene verificación independiente. [AW]
- **Contexto.** El 28/10/2026, el ministro de Movilidad e Infraestructura porteño recibió a un responsable de ASFINAG, la empresa estatal austríaca de autopistas, que opera sistemas de este tipo. No se anunció ningún convenio, contrato ni inversión. [AW]
- **Europa.** Según la nota, la Unión Europea desarrolló especificaciones comunes para que estos servicios sean interoperables y no dependan de un único fabricante. [AW]

### Seguridad de los mensajes

En el esquema habitual de V2X, cada vehículo tiene un certificado de largo plazo y certificados de corta duración, firma cada mensaje y el receptor verifica la firma antes de usarlo. Las credenciales de un vehículo que se porta mal se revocan con una lista de revocación. [AH] Una firma válida prueba quién envió el mensaje, no que su contenido sea cierto: un atacante con credenciales válidas puede enviar información falsa autenticada. [AH] Los certificados de corta duración son seudónimos que existen para proteger la privacidad de los conductores. [AH]

### Peatones durante la prioridad

El manual federal de dispositivos de control de tránsito de Estados Unidos (MUTCD, 11.ª edición) fija dos reglas. [AG, pp. 709-711]

- **Prioridad de emergencia (*preemption*):** el amarillo y el todo rojo que le sigue nunca se acortan ni se omiten. Al entrar en la prioridad sí se permite acortar u omitir el «camine» y el despeje peatonal.
- **Prioridad de transporte público (*priority*):** el despeje peatonal nunca se acorta.

### Qué se puede tomar para el informe

Todo este apartado es **inferencia**.

1. **La postura del 7/12 no puede depender de 5,9 GHz.** Usar esa banda exigiría una atribución que ENACOM no hizo. Lo disponible sin licencia son las mismas bandas que usan los sistemas comerciales con GPS: 900 MHz y 2,4 GHz [AD]; [AE]. **Revisado el 8/12:** la prueba de Kapsch muestra que la banda se usa, al menos, de forma experimental [AV]. La [decisión 8](decisiones.md#decisión-8-prioridad-de-emergencias) pasó a V2X en 5,9 GHz, dejó la banda libre como plan alternativo y registró la falta de atribución como riesgo.
2. **La seguridad tiene que estar en el mensaje, no en la radio.** Si el pedido va firmado de punta a punta, se puede cambiar de radio, por ejemplo a C-V2X si algún día se atribuye la banda, sin rediseñar la verificación.
3. **Los vehículos de emergencia no necesitan seudónimos.** Son vehículos públicos en servicio, así que alcanza con un certificado corto por vehículo. Es más simple que el esquema de V2X para autos particulares [AH].
4. **El código fijo de los sistemas comerciales no alcanza para SEG-4.** Un código de agencia, clase y vehículo, sin firma ni hora, se puede grabar y repetir.
5. **SEG-3 es más estricto que la norma estadounidense,** y eso tiene un costo. Respetar el despeje peatonal alarga la transición, y con ella la distancia a la que la esquina tiene que detectar al vehículo.
6. **La prueba de Kapsch no demuestra el caso de PER-1.** Su prioridad semafórica se define desde la plataforma central [AV]. PER-1 necesita que la esquina resuelva sola, con el centro caído.

## Hora y energía

Verificación del 7/12 para la pregunta 9 del [registro de decisiones](decisiones.md#preguntas-que-faltan). Salvo donde dice «(resumen)», cada dato se leyó en la fuente.

### Hora de cada esquina

- **Relojes GPS en controladores.** Un programa del Área de la Bahía de San Francisco (PASS) instaló 50 relojes GPS en cuatro proyectos de dos condados, para que los controladores sincronizaran sus relojes y aplicaran los planes al mismo tiempo. (resumen) [AM] Otras fuentes de hora conocidas son la frecuencia de la red eléctrica y la corrección periódica desde el nivel regional, en SCATS. [H]; [C]
- **El reloj por satélite tiene amenazas propias.** El Departamento de Seguridad Nacional de Estados Unidos recomienda cuatro prácticas para los usos críticos de esa hora. [AI, pp. 13-14]
  - Tener una capacidad de *holdover*: un reloj local que sostenga la hora mientras falta la señal.
  - Combinar fuentes distintas, para sobrevivir a la falla de cualquiera de ellas y detectar manipulaciones.
  - Usar señales modernas y varias frecuencias, que resisten mejor la interferencia y la falsificación (*spoofing*).
  - Usar antenas que bloqueen lo que llega desde el horizonte, porque la interferencia y la falsificación suelen emitirse desde el suelo.
- **Deriva de un reloj local. Conocimiento general:** un cristal de cuarzo común tiene una tolerancia del orden de ±20 ppm, unos 1,7 s por día. Un oscilador compensado en temperatura (TCXO) ronda ±1 ppm, menos de 0,1 s por día.

### Energía

- **Respaldo de batería en semáforos.** Según el manual de semáforos de Texas, una intersección con lámparas LED consume de 400 a 600 W y cuatro baterías de 12 V la sostienen de cuatro a seis horas. Para tener respaldo, la intersección tiene que ser LED. [AJ]
- **Semáforos LED en CABA.** En 2017, la Ciudad informó que el 100 % de sus semáforos era LED. [FL] Es prensa de 2017: no se encontró una fuente oficial vigente.
- **Arranque después de un corte.** Si una esquina vuelve de un corte y recibe un pedido de prioridad, el MUTCD recomienda evitar indicaciones que confundan. Una de las opciones es completar la secuencia normal de arranque antes de atender el pedido. [AG, p. 709]
- **Cortes de luz en CABA.**
  - Una auditoría del ENRE midió que, entre septiembre de 2024 y febrero de 2025, cada usuario de Edesur estuvo en promedio 7,37 h sin luz, contra una meta de 3,81 h. Las comunas 9, 7, 4 y 8 son las de más horas de corte. [AK]
  - El 15/1/2026, una falla en una subestación dejó sin luz a unos 923.000 usuarios del AMBA, entre ellos barrios del norte de la Ciudad. [AL]
- **Hoy solo los cruces críticos tienen UPS** [P, p. 14], y que más del 20 % de los semáforos quede sin conexión se trata como un posible corte de luz [P, p. 38].

### Qué se puede tomar para el informe

Todo este apartado es **inferencia**.

1. **Con un reloj GPS, TOL-2 deja de depender del centro.** El GPS da la hora sin el centro y sin la red eléctrica. Las 24 h de TOL-2 pasan a medir otra cosa: cuánto aguanta el reloj local si falta la señal satelital.
2. **La frecuencia de la red no sirve.** Desaparece justo en el corte de luz de TOL-6.
3. **La hora del centro sirve como segunda fuente.** Mientras hay conexión, la diferencia entre la hora satelital y la del centro delata una falsificación. Es la combinación de fuentes que recomienda el DHS [AI, p. 13].
4. **La decisión 8 también depende de la hora.** La esquina descarta los pedidos de más de un segundo comparando su hora con la del vehículo, que también sale del GPS.
5. **En CABA los cortes son frecuentes y masivos.** Un corte por zona apaga decenas o cientos de esquinas a la vez, y hoy solo las críticas tienen respaldo.

## Algoritmo adaptativo

Verificación del 7/12 para la pregunta 10 del [registro de decisiones](decisiones.md#preguntas-que-faltan). Salvo donde dice «(resumen)», cada dato se leyó en la fuente.

### Alternativas abiertas a SCATS y SCOOT

- **Max-pressure.** Es un controlador descentralizado. En cada intersección usa solo información local, y en teoría maximiza el caudal de la red mientras la demanda esté dentro de ciertos límites. No necesita conocer la demanda media ni la futura, pero sí la proporción de giros y el flujo de saturación de cada movimiento. [AO] Lo propuso Varaiya en 2013. (resumen)
- **SURTRAC.** Desarrollado en la Universidad Carnegie Mellon, funciona totalmente descentralizado. Cada intersección calcula su propio programa a partir de los vehículos que le llegan, y la coordinación surge de enviar a las vecinas de aguas abajo los flujos que les va a mandar. En un piloto de nueve intersecciones en Pittsburgh, mejoró todas las métricas medidas entre un 20 % y un 40 % frente a planes coordinados y actuados optimizados fuera de línea. [AP] Es un piloto chico, medido con recorridos de prueba antes y después.
- **Método de Webster. Conocimiento general:** es la fórmula clásica para el ciclo óptimo de una intersección aislada. Reparte el verde en proporción a la demanda crítica de cada fase, y pierde precisión cerca de la saturación.

### Qué recomienda la FHWA

Los documentos modelo de la FHWA para sistemas centrales de semáforos definen un sistema adaptativo como uno que modifica algunos o todos sus parámetros de tiempos. También proponen dos requisitos: que el sistema le devuelva el control a la operación local, que sigue su propio horario, y que funcione de forma no adaptativa si falla el equipamiento adaptativo. [AN]

### Cómo se prueba un algoritmo

- **SUMO** es un simulador microscópico de tránsito. Admite semáforos de tiempos fijos, actuados por intervalos entre vehículos o por demora acumulada, y con la lógica de fases NEMA. Desde un programa externo, mediante su interfaz TraCI, se puede fijar la fase, cambiar la duración restante o cargar un plan completo. [AQ] Es *open source*, con licencia EPL 2.0. (resumen)
- **La materia.** Los *feature flags* permiten lanzamientos graduales, y CI/CD reduce el *lead time* de despliegue. [CL04-A, p. 5]; [CL11-INT, p. 14]

### Qué se puede tomar para el informe

Todo este apartado es **inferencia**.

1. **La estructura de dos niveles ya está decidida.** La esquina hace el control táctico: actuado, prioridad y seguridad. El centro, el estratégico: ciclo, reparto y desfase por zona. Es lo que hacen SCATS y SCOOT, y lo que pide la FHWA como respaldo.
2. **Lo descentralizado choca con la decisión 6.** Max-pressure y SURTRAC necesitan datos de las vecinas, y las esquinas no se hablan entre sí. Esos datos tendrían que pasar por el centro, o habría que reabrir la segmentación.
3. **El algoritmo se puede cambiar si queda detrás de una interfaz.** Si el centro solo publica parámetros por zona, un algoritmo propio puede reemplazarse más adelante por otro, como max-pressure, sin tocar la ingesta ni los controladores (MAN-1).
4. **SUMO cubre la táctica de prueba de MAN-1.** Es la que el árbol dejó en «Lo que quedó fuera», como testeabilidad.

## Alojamiento del centro

Verificación del 7/12 para la pregunta 11 del [registro de decisiones](decisiones.md#preguntas-que-faltan). Salvo donde dice «(resumen)», cada dato se leyó en la fuente.

### Centro de datos de la Ciudad

La Agencia de Sistemas de Información (ASI) de la Ciudad opera un centro de datos en Av. Independencia. Su auditoría interna de 2025 lo revisó y encontró cuatro debilidades. [AR, p. 1]

- Un inventario físico y virtual incompleto, con diferencias frente a lo que se vio en la inspección.
- Inconsistencias en la información sobre máquinas virtuales.
- Sistemas operativos obsoletos en esas máquinas.
- Un registro de acceso al centro de datos llevado en una carpeta con hojas sin foliar.

No se encontró ninguna certificación de nivel (*Tier*) para ese centro. (resumen)

### Colocation en Buenos Aires

- Hay unos 18 centros de datos activos en Buenos Aires, en su mayoría diseñados según el nivel Tier III, pero con certificación propia, no del Uptime Institute. (resumen)
- El de ARSAT en Benavídez, provincia de Buenos Aires, tiene certificación Tier III del Uptime Institute. El de IPLAN en Parque Patricios declara un diseño Tier III. (resumen)

### Nube pública

- **AWS tiene en Buenos Aires una zona local (*Local Zone*), no una región.** Su región madre es us-east-1, en Virginia, y una zona de esa región atiende parte de su plano de control, como las llamadas a la API. [AS]
- **Google Cloud y Azure no tienen región en Argentina.** Claro y Oracle anunciaron en octubre de 2026 una nube local. (resumen)

### Distribuidoras eléctricas

- Edenor atiende un tercio de la Ciudad, el norte. Edesur atiende dos tercios, «todo el sur y el oeste». [AT]
- El 7/3/2025, un incendio en una planta de Edenor en Colegiales dejó sin luz a Chacarita, Colegiales y Palermo durante dos a tres horas. Los semáforos de Corrientes al 1400 se apagaron, y ahí chocaron una moto y un auto. [AU]

### Energía y caídas de los centros de datos

Verificación del 9/12, para la revisión de la decisión 11. Cada dato se leyó en la fuente.

- **Tier III se puede mantener sin detener la operación, pero no tolera fallas.** Según el Uptime Institute, Tier III es «*concurrently maintainable*», con componentes redundantes: cualquier parte se puede apagar sin afectar la operación. La tolerancia a fallas recién aparece en Tier IV, que la agrega a la topología de Tier III. Tier I ya exige un grupo electrógeno para los cortes, y Tier II suma grupos electrógenos y módulos UPS redundantes. Las definiciones se centran en la infraestructura del centro de datos. [GB]
- **Combustible.** El estándar exige un mínimo de 12 h de combustible en el lugar, a carga N, para todos los niveles. La capacidad cuenta sin los componentes redundantes: dos tanques de 24 h son solo 24 h de combustible que se puede mantener sin detener la operación. El artículo es de 2014. [GB]
- **La energía sigue siendo la primera causa de las caídas graves.** El análisis anual del Uptime Institute de 2025 dice que los problemas de energía siguen siendo la causa más común de las caídas serias y graves. El de 2026 lo repite, y agrega que dominan las fallas de los UPS, de los conmutadores de transferencia y de los grupos electrógenos. Los informes completos son pagos; se leyeron solo los hallazgos principales. [GC]
- **Un incendio apagó un predio entero.** El 10/3/2021, un incendio en el edificio SBG2 de OVHcloud, en Estrasburgo, destruyó sus 14.046 servidores en operación y dañó parte de SBG1. Se cortó la energía de todo el predio, con sus cuatro centros de datos. Las fuentes no dan la causa. [GD]
- **El apagón del 16/6/2019 alcanzó a las dos distribuidoras.** Empezó a las 7:07 y afectó a casi todo el sistema eléctrico del país. En el AMBA quedaron sin luz usuarios de Edenor y de Edesur. La demanda se terminó de restablecer cerca de las 22, unas 15 h después; el AMBA se normalizó entre el mediodía y la tarde. [GE]

### Qué se puede tomar para el informe

Todo este apartado es **inferencia**.

1. **Un sitio en cada distribuidora.** Los cortes masivos de CABA suelen afectar a una sola distribuidora [AL]; [AU]. Si cada sitio del centro está en la zona de una distribuidora distinta, un mismo corte no los apaga a los dos. **Revisión del 9/12:** un centro de datos Tier III tiene su propio grupo electrógeno [GB], así que un corte de la distribuidora no lo apaga, y el apagón de 2019 alcanzó a las dos [GE]. Este punto queda como criterio secundario, y los dos sitios se justifican por las fallas que se llevan un edificio entero; ver la [decisión 11](decisiones.md#decisión-11-alojamiento-del-centro).
2. **La zona local de AWS no sirve para un sistema crítico.** Depende de una región en Estados Unidos para su plano de control [AS], y la red de campo no tiene salida a Internet (decisión 6). Las regiones completas más cercanas están en otros países.
3. **El centro de datos de la ASI existe, pero su propia auditoría marca debilidades** de inventario, de actualización y de control de acceso [AR, p. 1]. Usarlo exigiría corregirlas primero.
4. **Con colocation, la restricción de la consigna se cumple sin discusión.** No hay nube: la Ciudad alquila espacio, energía y refrigeración, y es dueña de los servidores y de todo el software. Es lo que hizo la resolución de ejemplo [RES-FINAL-2026-07-2E].
5. **El caso de Chacarita es un argumento para TOL-6.** Una esquina sin batería se apagó y hubo un choque [AU].

## Tecnologías

Verificación del 8/12 para la pregunta 12 del [registro de decisiones](decisiones.md#decisión-12-tecnologías). Salvo donde dice «(resumen)», cada dato se leyó en la fuente.

### Broker MQTT

- **RabbitMQ: protocolo.** Soporta MQTT 3.1, 3.1.1 y 5.0 con un plugin incluido en la distribución. Cubre QoS 0 y 1, TLS, sesiones persistentes, vencimiento de mensajes y mensajes de última voluntad. [AX]
- **RabbitMQ: licencia.** El servidor y sus plugins principales tienen licencia MPL 2.0. [AY]
- **RabbitMQ: colas.** El plugin crea una cola por suscriptor, clásica por defecto. Se puede configurar para que cree colas de quórum, que necesitan al menos tres réplicas. La documentación las recomienda para unos cientos de clientes de larga vida que necesitan no perder datos, y las desaconseja con mucha rotación de conexiones o con cientos de miles de suscriptores. [AX]
- **RabbitMQ: otros protocolos.** Un cliente MQTT puede publicar hacia una cola clásica, una de quórum o un *stream*, si están enlazados al *exchange* de tópicos. Un consumidor AMQP lee de esa cola. Un cliente MQTT no puede consumir de un *stream*. [AX]
- **RabbitMQ: certificados.** Autentica con el certificado X.509 del cliente, sin contraseña, y puede exigir que el identificador de cliente coincida con el del certificado. [AX]
- **RabbitMQ: límites.** No soporta QoS 2, suscripciones compartidas ni reautenticación. Los mensajes retenidos se guardan en un solo nodo: no se replican ni se consultan en los demás, y no se entregan a suscripciones con comodines. Los tópicos con puntos no funcionan bien, porque la barra de MQTT se traduce al punto de AMQP. [AX]
- **RabbitMQ: sesiones.** Por defecto, una sesión vence, como máximo, un día después de la desconexión. [AX]
- **EMQX.** Desde la versión 5.9.0 se distribuye con la licencia BSL 1.1, que es de código disponible y no *open source*. Permite usar gratis un solo nodo en producción. Conectar varios nodos en un cluster exige una licencia comercial. Las versiones anteriores siguen bajo Apache 2.0. Cada versión pasa a Apache 2.0 cuatro años después de publicada. [AZ]
- **Mosquitto.** La versión *open source* es de un solo nodo y no tiene clustering ni conmutación automática. Roger Light, líder del proyecto, escribió en agosto de 2025 que no hay planes de sumar clustering al núcleo, y la lista de desarrollo repitió esa postura en noviembre. El clustering, con conmutación por caída del líder, está en la edición Pro, paga, de Cedalo, la empresa para la que trabaja Light. [BA]; [BB]
- **VerneMQ.** Soporta MQTT 5.0. Los binarios y las imágenes oficiales tienen una licencia propia, que exige una cuota anual para uso comercial; el código fuente tiene licencia Apache 2.0. Su cluster no tiene nodos maestros, aunque el registro de cada cliente se sincroniza con un líder elegido para ese identificador. Durante una partición, por defecto deja de atender conexiones, publicaciones y suscripciones, y se configura cuáles se permiten. [BC]; [BD]

### Bus interno

- **Kafka en dos sitios.** Un cluster repartido entre centros de datos necesita al menos tres ubicaciones, porque el quórum de metadatos exige mayoría estricta. En la disposición de dos sitios y medio, los nodos con datos están en dos sitios, y el tercero aloja solo un controlador KRaft que vota y no maneja datos. [BE]
- **Qué garantiza esa disposición.** Permite escrituras sincronizadas en los dos sitios y tolera la caída de uno para las lecturas. Su desventaja: si se exige esa durabilidad, las escrituras no se admiten después de que cae un sitio con nodos de datos. [BE]
- **Configuración.** Hay que repartir las réplicas entre los sitios, con la opción que indica en qué sitio está cada nodo; que los productores esperen la confirmación de todas las réplicas en sincronía; y fijar el mínimo de réplicas en sincronía de cada tópico. [BE]
- **Latencia.** La fuente recomienda, como máximo, 50 ms entre sitios. [BE]
- **Confirmación del QoS 1 en RabbitMQ.** El broker confirma una publicación cuando la aceptaron todas las colas destino; en una cola de quórum, cuando la aceptó una mayoría de réplicas. Un mensaje que no llega a ninguna cola se confirma igual. [EI] El código del plugin MQTT manda el PUBACK recién cuando confirma la última cola destino. [EJ] La documentación del plugin no lo dice, y por defecto crea colas clásicas, sin réplicas. [EK]
- **Permisos por tópico en RabbitMQ.** Se pueden fijar permisos de escritura y lectura por tópico con las variables `username`, `vhost` y `client_id`; si no se definen, todo queda permitido. [EL] El plugin MQTT los verifica al publicar y al suscribirse, convirtiendo `/` en `.`. [EJ] Con `ssl_cert_login`, el usuario sale del certificado del cliente, y `ssl_cert_client_id_from` ata también el identificador de cliente. [EK]
- **Réplicas de Kafka.** `acks=all` y `unclean.leader.election.enable=false` son los valores por defecto; `min.insync.replicas` vale 1 y hay que subirlo. Con `broker.rack`, cada partición se reparte entre racks. Un mensaje confirmado no se pierde mientras quede una réplica en sincronía. [EM]
- **KRaft.** Desde la versión 4.0, Kafka no usa ZooKeeper: los controladores forman su propio quórum de metadatos. [BH]
- **Grupos de consumidores.** El consumidor confirma hasta dónde leyó cada partición, y puede retomar desde ahí después de un reinicio. Si cae un consumidor, sus particiones pasan a otro del mismo grupo. [EH]
- **Proxy MQTT de Confluent.** Permite que clientes MQTT 3.1.1 publiquen directo en Kafka. Está marcado como obsoleto desde Confluent Platform 7.9 y se va a retirar, y Confluent recomienda usar un broker MQTT con conectores. [BF] Figura entre los componentes de la licencia Enterprise de Confluent Platform 8.4. [BG]
- **Kafka en la materia.** La clase lo da como tecnología típica del procesamiento de flujos de eventos. [CL08-P, p. 54]

Verificación del 9/12, para la revisión de la [12.2](decisiones.md#122-bus-interno-del-centro), que pasó a RabbitMQ solo:

- **RabbitMQ: *streams*.** Un *stream* es un log replicado y persistente: los mensajes no se borran al leerlos, sino por retención, según el tamaño total, la antigüedad o las dos cosas. Un lector puede empezar desde el principio, el final, un offset o una hora. Los clientes AMQP 0.9.1 los leen como colas, con argumentos propios. No soportan prioridades, colas de mensajes muertos ni QoS global. [FP]
- **RabbitMQ: *streams* sin compactación.** La documentación solo describe la retención por tamaño y por antigüedad; no hay una opción que conserve el último mensaje de cada clave. La deduplicación de publicaciones es otra cosa: usa el nombre del productor y un identificador de publicación. [FP]
- **RabbitMQ: réplicas de un *stream*.** Tiene un líder y réplicas, y es un sistema de quórum: con tres réplicas tolera la caída de una sin perder disponibilidad. La confirmación al productor sale recién cuando una mayoría de réplicas tiene el mensaje. Los *streams* no fuerzan la escritura a disco, así que un apagado brusco puede perder datos en la réplica de ese nodo; la documentación da a las colas de quórum como más seguras. [FP]
- **RabbitMQ: *super streams*.** Un *super stream* es un *stream* lógico particionado en *streams* comunes, uno por partición. La partición la elige el cliente que publica, con una clave que saca del mensaje: por *hash* o por correspondencia directa con la clave. La documentación advierte que suman complejidad y no son la opción por defecto. [FP]; [FQ]
- **RabbitMQ: consumidor activo único.** Está desde la versión 3.11. Entre las instancias de un lector con el mismo nombre, solo una recibe mensajes, y si se detiene o cae, otra toma su lugar. En un *super stream* hay un consumidor activo por partición. El lector guarda en el broker hasta dónde leyó, en forma automática o manual, y retoma desde ahí. [FP]; [FQ] Está documentado en el cliente Java del protocolo de *streams* [FQ] y en Spring AMQP, que publica en *super streams* y los consume con consumidores activos únicos [FR]. No se encontró si funciona con clientes AMQP 0.9.1.
- **RabbitMQ: procesamiento de flujos.** Las páginas leídas no describen ventanas, agregaciones ni joins. [FP]
- **Kafka Streams: ventanas y joins.** El DSL tiene ventanas de salto, fijas, deslizantes y de sesión, y joins entre flujos, que siempre son por ventana; un ejemplo usa ventanas fijas de un minuto. Los joins exigen que las entradas estén particionadas igual. [FT] (resumen, salvo los nombres de las ventanas)
- **Kafka: compactación.** Un tópico compactado conserva al menos el último valor de cada clave, y es lo que respalda una KTable. [FT] (resumen)

### Base transaccional

- **Licencias de la base transaccional.** PostGIS va bajo GPL versión 2 o posterior, con algunas partes bajo MIT o BSD y la documentación bajo CC BY-SA 3.0. Patroni va bajo MIT, y etcd bajo Apache 2.0. [DX]
- **Réplica sincrónica por sitio en Patroni.** `synchronous_mode` puede ser `off`, `on` o `quorum`; el de quórum existe desde la 4.0.0 y escribe `synchronous_standby_names` como `ANY N (…)`. `synchronous_node_count` fija cuántas réplicas sincrónicas hay, y Patroni lo baja solo si no hay nodos suficientes. Las etiquetas `nosync` y `sync_priority` son fijas por nodo, y `sync_priority` no funciona con el quórum. No hay ninguna opción para agrupar nodos por sitio. [BJ]; [DY]
- **Patroni en varios centros de datos.** Para tolerar sola la caída de un sitio, la documentación pide un cluster de etcd, ZooKeeper o Consul de al menos tres nodos, uno por zona, y en cantidad impar. Pide además al menos dos nodos de PostgreSQL en centros de datos distintos y activar el modo sincrónico. [BI]
- **Solo dos sitios.** Con dos centros de datos, la misma página propone dos clusters de etcd independientes y un cluster de reserva de Patroni en el segundo. El relevo es manual, porque el segundo sitio no puede saber el estado del primero, y promover la reserva con el origen todavía activo provoca *split-brain*. [BI]
- **Modo sincrónico.** Si no hay una réplica adecuada, el primario sigue aceptando escrituras, pero no garantiza que se repliquen. El modo estricto impide desactivar la replicación sincrónica: el primario deja en espera todas las escrituras hasta que vuelve una réplica. Aun en modo estricto se pueden perder transacciones en un caso límite: si se cancela una transacción que esperaba a la réplica, sus cambios quedan visibles antes de replicarse. En el modo no estricto, si la réplica cae sin aviso, las confirmaciones esperan hasta el siguiente ciclo de Patroni, como mucho `ttl` segundos. [BJ]
- **CockroachDB.** Desde la versión 24.3, disponible el 18/11/2024, Cockroach Labs retiró la edición Core y dejó una sola oferta, CockroachDB Enterprise, con un nivel gratuito para individuos, estudiantes y empresas de menos de 10 millones de dólares de ingresos anuales; el anuncio es del 15/8/2024. [BK] El código se distribuye bajo la «CockroachDB Software License». [DS] Sigue disponible, pero no es *open source*, porque la gratuidad depende de los ingresos de quien lo usa. **Inferencia.**
- **YugabyteDB.** El repositorio combina dos licencias. La base de datos entera, con todas sus funciones, se distribuye bajo Apache 2.0; los binarios con `-managed` en el nombre, que sirven para dar un servicio gestionado, van bajo Polyform Free Trial. [BL]
- **Árbitro de Galera.** `garbd` vota en el quórum y no guarda datos en disco. Sí recibe el mismo tráfico de replicación que los nodos con datos, así que su conexión hay que protegerla igual. Además, una red lenta hacia el árbitro frena las escrituras de todo el cluster. [BM]
- **En la materia.** Primario–secundario es el modelo más soportado, y los secundarios eligen un nuevo primario si el primero falla [JC05, p. 16]. Primario–primario sirve para escalar escrituras [JC05, p. 18], suele tener requisitos adicionales y su costo de sincronización crece con el cuadrado de los nodos [JC05, p. 19]. Ejecutar lógica dentro de la base es una práctica en desuso [JC05, p. 8].

### Base de telemetría

- **TimescaleDB.** Tiene dos ediciones. La Apache 2 es *open source*. La Community está bajo la licencia propia de la empresa (TSL), y es la única que trae los agregados continuos y el almacenamiento columnar (Hypercore). Usarla por cuenta propia es gratis; la licencia impide venderla como servicio. [BN] El almacenamiento columnar es lo que comprime los datos. **Conocimiento general, sin verificar.** La página no dice si la TSL es *open source*; que no lo es surge de la restricción de uso. **Inferencia.**
- **InfluxDB 3.** La edición Core es de un solo nodo, y la alta disponibilidad, con varios nodos, está en la edición Enterprise, que es comercial. [BO] El repositorio se distribuye bajo MIT o Apache 2.0, a elección del usuario. [DT]
- **Licencia de ClickHouse.** Es *open source* desde 2016, con licencia Apache 2.0: el código se abrió el 15/6/2016. [BR]
- **Replicación de ClickHouse.** Por defecto, una inserción espera la confirmación de una sola réplica; si esa réplica desaparece antes de propagar los datos, se pierden. Una opción hace esperar a más réplicas. Los bloques idénticos (mismo tamaño, mismas filas, en el mismo orden) se escriben una sola vez, sin importar a qué réplica llegue el reintento. La replicación es asincrónica y multiprimaria, y la documentación dice que duplicar datos entre centros de datos es su propósito principal. [BP]
- **Motor de tablas Kafka.** El consumo lo impulsa una vista materializada, que lee del tópico en segundo plano. La documentación advierte que las filas ya consumidas se pueden perder si se descarta la caché del sistema operativo antes de escribirlas a disco, y recomienda activar `fsync_after_insert` y `fsync_part_directory` en la tabla de destino; eso achica la ventana de pérdida, pero no la elimina. [BQ] La guía de integración dice que entrega al menos una vez, así que puede haber repetidos, por ejemplo al rebalancear Kafka. [DZ]
- **Kafka con Protocol Buffers en ClickHouse.** El motor acepta todos los formatos de ClickHouse, y la documentación trae un ejemplo con `kafka_format = 'ProtobufSingle'`, que es el que corresponde cuando cada mensaje de Kafka es un solo Protobuf. Hace falta el esquema: un archivo `.proto` en el directorio de esquemas del servidor, indicado como `'archivo.proto:Mensaje'`. Para mensajes mal formados, `kafka_handle_error_mode` admite una cola de descarte. [BQ]; [EG]
- **Motor de tablas RabbitMQ de ClickHouse.** Declara sus propias colas, durables, o lee de colas existentes. Cada mensaje se lee una sola vez, y confirma al broker después de pasar cada lote a las vistas materializadas. La página no menciona los *streams* ni la lectura desde un offset. Tiene la misma advertencia que el motor Kafka sobre la caché del sistema operativo, y recomienda `fsync_after_insert`. [FS]
- **ClickHouse Keeper.** Coordina la replicación y usa Raft. Con tres nodos sigue funcionando si cae uno, y la guía tiene un ejemplo con un tercer nodo que solo desempata, sin datos. [BS] La documentación recomienda servidores dedicados en producción. [EA] Poner cada nodo en un dominio de falla distinto no está en la documentación oficial: se deduce del quórum por mayoría, porque con dos sitios el que tiene dos nodos se lleva el quórum. **Inferencia.**
- **En la materia.** Las bases de uso analítico guardan grandes volúmenes históricos, solo reciben agregados de filas y precalculan agregaciones [JC05, p. 10]. Las bases columnares guardan los datos por columna: aceleran las búsquedas y las proyecciones sobre pocas columnas, y dificultan las escrituras y las consultas de muchas columnas [JC05, p. 32].

### Almacenamiento de objetos

- **MinIO.** En febrero de 2025 quitó de la edición comunitaria las funciones de administración de la consola web; quedó la navegación de objetos, y para recuperarlas hay que pasar a la edición paga. [BT] El 15/10/2025 dejó de publicar binarios e imágenes y quedó solo el código fuente; el 3/12/2025 pasó a modo de mantenimiento, y el 25/4/2026 se archivó el repositorio `minio/minio`. El código sigue bajo AGPL 3.0, sin parches de seguridad. [BU]; [EB] Los repositorios del operador y del cliente se archivaron en otras fechas. [EB]
- **Ceph en dos sitios.** El modo extendido exige que los discos de datos estén en exactamente dos sitios. Describe dos monitores por sitio y uno de desempate en un tercero, que no guarda datos y al que los discos no se conectan; puede tener más latencia que la que hay entre los sitios. Si cae un sitio entero, el otro sigue atendiendo en modo degradado. Si se corta el enlace y los dos siguen en pie, el monitor de desempate elige el mejor conectado, y el otro deja de atender. La documentación de Tentacle, la versión estable, recomienda el modo extendido solo con discos de estado sólido, porque con discos mecánicos la recuperación tarda mucho; la versión en desarrollo admite discos mecánicos si cada sitio tiene doble redundancia. En Tentacle, cada *pool* guarda cuatro copias, dos por sitio, y un grupo de ubicación no se activa con copias de un solo sitio, para no confirmar escrituras sin redundancia; si cae un sitio, el mínimo de copias baja a una hasta que se recupera. La versión en desarrollo dice que, con los dos sitios arriba, cada escritura se guarda en los dos antes de confirmarse. [BV] (verificado el 9/12)
- **Licencia de Ceph.** LGPL 2.1 o LGPL 3, a elección, con excepciones por archivo; la documentación va bajo CC BY-SA 3.0. [EC]
- **Bloqueo de objetos en Ceph.** La puerta de objetos implementa el bloqueo de objetos de S3: protege un objeto contra el borrado y la sobrescritura, con un modo (*governance*) que pueden levantar los usuarios con el permiso `s3:BypassGovernanceRetention` y otro (*compliance*) que no levanta nadie, ni el administrador. El bloqueo exige versionado. La retención legal no tiene plazo y dura hasta que se la quita. Si un objeto tiene a la vez una regla de ciclo de vida y un bloqueo, gana el bloqueo. [BW]
- **Vencimiento y bloqueo juntos.** En un *bucket* versionado, la regla `Expiration` solo agrega un marcador de borrado; el borrado definitivo lo hace `NoncurrentVersionExpiration`. Una versión bloqueada no se borra por vencimiento. [EE] En Ceph, la referencia de la API dice que el bloqueo se habilita al crear el *bucket* [EF], y el blog dice que desde Tentacle se puede habilitar después [BW]: las dos fuentes no coinciden.
- **Cifrado en el servidor de Ceph.** La puerta de objetos soporta SSE-C, con claves del cliente; SSE-KMS, con Barbican, Vault o KMIP; y SSE-S3, solo con Vault. Tiene cifrado por defecto por *bucket*. [EF] OpenBao no aparece en la documentación de Ceph; que funcione por ser compatible con la API de Vault es **Inferencia**.
- **API de S3 en Ceph.** La tabla de funciones marca como soportados el ciclo de vida de los *buckets*, las políticas de acceso, el versionado y las URL prefirmadas, y tiene una sección de cifrado del lado del servidor. [BX]
- **Garage.** Está diseñado para varios centros de datos, con cada fragmento replicado en tres zonas. Su página de compatibilidad con S3 dice que no soporta versionado ni bloqueo de objetos ni replicación de *buckets*; el vencimiento simple sí. La página es de 2022 y puede estar desactualizada. [BY]
- **SeaweedFS.** Tiene licencia Apache 2.0 y replicación asincrónica entre clusters, activo-activo o activo-pasivo. Su README lista versionado, bloqueo de objetos con retención y retención legal, y reglas de ciclo de vida. La edición paga suma recuperación de datos, autorreparación y opciones de códigos de borrado. [BZ]
- **Replicación dentro de un cluster de SeaweedFS.** Además de la copia entre clusters, cada volumen se replica según un código de tres dígitos: `100` pone una copia en otro centro de datos. Esa replicación es sincrónica: la escritura no termina hasta que la confirman todas las copias, y si una falla, falla la escritura. No hay reparación automática: un volumen al que le falta una copia queda de solo lectura hasta que se corre `volume.fix.replication`. La tabla de la API de S3 marca como soportados el versionado, el bloqueo de objetos, la retención legal y el ciclo de vida, salvo las transiciones. [FU] (verificado el 9/12)

### Plataforma de despliegue

Verificación del 9/12. Salvo donde dice «(resumen)», cada dato se leyó en la fuente.

- **RKE2.** Es una distribución de Kubernetes conforme, de Rancher. [CF] Su guía de endurecimiento dice que está pensada para estar endurecida por defecto y pasar la mayoría de los controles del estándar CIS sin cambios; algunos requieren pasos manuales, como que el directorio de datos de etcd sea del usuario `etcd`, que el operador tiene que crear. El perfil `cis` activa el modo endurecido. etcd corre como un *pod* estático con su propio usuario. [CA]
- **Licencia de RKE2.** El archivo de licencia del repositorio es la Apache License 2.0. [CF]
- **Nomad.** El 10/8/2023 HashiCorp anunció que sus productos pasaban de la licencia MPL 2.0 a la Business Source License 1.1, que la empresa describe como de código disponible. El archivo de licencia de Nomad la aplica desde la versión 1.7.0, y cada versión pasa a MPL 2.0 a los cuatro años. [CB] Que la BSL no es *open source* es **conocimiento general**: la OSI no la aprobó.
- **Varios servidores de PostgreSQL en una conexión.** El cliente de PostgreSQL (libpq) prueba en orden las direcciones de una lista hasta que una responde. Con `target_session_attrs=read-write`, descarta las que no aceptan escrituras, así que solo se conecta al primario. [CC] Hay una salvedad, discutida en marzo de 2026 en la lista pgsql-hackers: si un nombre resuelve a varias direcciones y la primera que responde no acepta escrituras, libpq no prueba las demás de ese nombre y pasa al siguiente. Si lo que falla es la conexión, sí las prueba todas. El cambio que lo corregiría seguía en revisión para PostgreSQL 20. [DU] Por eso conviene listar un nombre por servidor.
- **etcd entre sitios.** Red Hat recomienda que el sitio árbitro de un plano de control repartido esté a menos de 10 ms de ida y vuelta, discos dedicados de baja latencia para etcd y no compartirlos con otras cargas pesadas. (resumen) [CD] La misma página de OKD, la distribución comunitaria de la que sale OpenShift, lo confirma. [DV] Según la documentación de etcd, tres miembros es el menor tamaño que tolera una falla, conviene una cantidad impar y cada miembro más empeora las escrituras, porque hay que replicar en más máquinas. [DW]
- **Argo CD.** El proyecto Argo se graduó en la CNCF el 6/12/2022; según un usuario citado en el anuncio, despliega miles de aplicaciones en cientos de clusters. Argo CD es una herramienta declarativa de entrega continua para Kubernetes con el enfoque GitOps: usa los repositorios Git como fuente de verdad del estado deseado. Su licencia es Apache 2.0. [CE]
- **En la materia.** Los patrones de infraestructura de microservicios van de la máquina física a la virtual, el contenedor y *serverless* [JC06, p. 39]. Kubernetes simplifica la gestión de los contenedores: administra los recursos como si fueran una sola máquina, decide dónde ejecuta cada contenedor y asegura que corra siempre la cantidad deseada de instancias [JC06, p. 43].

### Esquina

Verificación del 9/12. Salvo donde dice «(resumen)», cada dato se leyó en la fuente.

- **Controlador ATC.** La norma ATC 5201 pone el cómputo en una placa chica, la «placa motor», con procesador, memoria y Linux, que se enchufa en un módulo que da la energía y las entradas y salidas. La versión publicada es la v06A, y hay una revisión v06B en curso. [CG] Econolite (ATC 2070LX) y Swarco (ATC FLeX II) venden controladores que cumplen la norma, con Linux en la placa motor. [CI]
- **Interfaz de programación ATC 5401.** Se ubica entre las aplicaciones y el sistema operativo del controlador. Con ella, una aplicación corre en cualquier controlador ATC, sin importar el fabricante, y puede ser de un proveedor distinto del que hizo el equipo. Permite que varias aplicaciones corran a la vez y compartan el panel y las entradas y salidas; ya lo hacía la versión 1. Define funciones en lenguaje C. La suite de validación, la API Validation Suite, es un proyecto aparte de la norma para comprobar que una implementación la cumple. La versión 1, numerada v02.06b, se aprobó el 21/9/2007, y la vigente es la v02B, de febrero de 2023. [CH]
- **RAUC.** Gestiona las actualizaciones de sistemas embebidos con Linux. Después de arrancar una versión nueva y comprobar que funciona, se la marca como buena (`rauc status mark-good`), y eso le avisa al cargador de arranque, que, por ejemplo, reinicia el contador de intentos. Qué pasa si se agotan los intentos depende de cómo se configure el cargador: por ejemplo, arranca el otro *slot*. Soporta U-Boot, GRUB, Barebox y EFI. Su licencia es LGPL 2.1. [CJ]
- **Cola de Mosquitto mientras el puente está desconectado.** Guarda los mensajes de un puente caído, pero la cola tiene un máximo de mensajes, que por defecto es 1000 desde la versión 2.0, y antes era 100; el máximo en bytes descarta en silencio lo que lo supera. Por defecto la cola vive en memoria; con `persistence true` el broker la vuelca a un archivo, `mosquitto.db`. La cola persistente en disco de Cedalo, que no depende de la memoria, es una función paga de su edición Pro. [CK]
- **Ultralytics YOLO.** Se distribuye con licencia AGPL 3.0 o con una licencia Enterprise paga. Según Ultralytics, los modelos entrenados con su código quedan por defecto bajo la AGPL. [CL] Que eso siga valiendo al exportarlos a ONNX u OpenVINO es **Inferencia**, porque la página no lo aclara.
- **Licencias del resto del gabinete.** ONNX Runtime va bajo MIT, OpenVINO bajo Apache 2.0, y Mosquitto bajo licencia doble, EPL 2.0 o EDL 1.0, que es una BSD de tres cláusulas. [EN]
- **Señal de vida hacia el monitor de conflictos.** En los gabinetes Caltrans 332, el controlador hace cambiar de estado una salida que llega a la entrada de *watchdog* del monitor. Si la línea no cambia durante 1,5 ± 0,1 s, el monitor pasa a estado de falla, que solo se borra con un reset, y el gabinete pasa a intermitente; el color del intermitente se programa por canal, rojo o amarillo. [EO] En ATC, la interfaz ATC 5401 se queda con esa salida y solo la hace cambiar cuando todas las aplicaciones registradas lo pidieron, así que una aplicación colgada detiene la señal. [CH] Un borrador de la ATC 5201 v06B agrega que los monitores antiguos esperan actividad en esa salida a los 2 s de encender, y que si el controlador falla la actividad cesa en 10 s como máximo. [EP] Los tiempos del monitor de NEMA TS 2 y del de la ATC 5301 no se verificaron: sus textos son pagos o piden iniciar sesión.

### Lenguajes del centro

Verificación del 9/12. Salvo donde dice «(resumen)», cada dato se leyó en la fuente.

- **Kafka Streams.** Es una biblioteca cliente de Java para construir aplicaciones y microservicios que leen y escriben en Kafka. Sus aplicaciones corren como programas Java comunes, sin un cluster de procesamiento aparte. La envoltura para Scala está marcada como obsoleta desde Kafka 4.3 y se retira en la 5.0. [CP]
- **Spring Boot 4.** La versión 4.0 necesita Java 17 o posterior. La página de requisitos de la 4.0.10 la declara compatible hasta Java 27, así que Java 25 está dentro del rango. La guía de migración a la 4.0 recomienda usar la última versión de Java con soporte extendido (LTS). [CM]
- **Java 25 y el JDK de Oracle.** Java 25 es la versión LTS desde el 16/9/2025. Las actualizaciones del JDK 21 de Oracle publicadas a partir de la actualización crítica de octubre de 2026 pasan a la licencia OTN, que no cubre el uso comercial en producción sin una suscripción de Oracle. Las del JDK 25 siguen con la licencia gratuita NFTC hasta septiembre de 2028. (resumen) [CN]
- **Eclipse Temurin.** Sus binarios de OpenJDK son gratuitos para siempre, con licencia GPL 2.0 con la excepción de *classpath*, y cada versión pasa la suite de calidad AQAvit antes de considerarse lista para producción. [CO]
- **Protocol Buffers en Rust.** prost genera código Rust a partir de archivos proto2 y proto3. Su README lo declara con mantenimiento pasivo: no se agregan funciones nuevas, pero se aceptan correcciones. Sigue publicando versiones (la 0.14.6, del 12/11/2026) y tiene licencia Apache 2.0. [CQ]
- **Compatibilidad de Protocol Buffers.** Un número de campo nunca se reutiliza. Al borrar un campo hay que reservar su número, y conviene reservar también el nombre, para que JSON y el formato de texto sigan funcionando; el compilador rechaza un número reservado. Agregar campos y valores de un enum es seguro. Algunos cambios de tipo son compatibles en binario, como entre int32, uint32, int64, uint64 y bool, pero la guía de buenas prácticas dice que casi nunca hay que cambiar el tipo de un campo y que nunca hay que agregar un campo `required`. Un binario viejo ignora los campos nuevos y, en proto3, los conserva al reenviar el mensaje. [ES]
- **MapLibre GL JS.** Es un *fork* *open source* de Mapbox GL JS, que nació cuando Mapbox pasó a una licencia que no es *open source*, en diciembre de 2020. Tiene licencia BSD de tres cláusulas. [CR]
- **En la materia.** La clase da a Django y Spring Framework como ejemplos de aplicaciones web típicas organizadas en capas. En la misma página, describe Kafka como *pipes and filters*: los servicios que procesan flujos leen un mensaje, lo validan, transforman, enriquecen o filtran, y escriben el resultado; los tópicos son los *pipes* [CL08-P, p. 33]. La resolución de ejemplo usó Java con Spring Batch [RES-FINAL-2026-07-2E].

### Video a pedido

Verificación del 9/12. Salvo donde dice «(resumen)», cada dato se leyó en la fuente.

La [12.7](decisiones.md#127-clip-a-pedido) descartó el video en vivo el 9/12 y lo reemplazó por un clip a pedido. Estos datos quedan como respaldo de la alternativa analizada.

- **MediaMTX.** Es un servidor de video que recibe y entrega por varios protocolos, entre ellos SRT y WebRTC, y convierte los flujos de un protocolo a otro automáticamente. Los clientes WebRTC publican con WHIP y leen con WHEP. Puede delegar la autorización en una dirección HTTP (`authMethod: http`, `authHTTPAddress`): le envía un POST con el usuario, la clave o el token, la IP, la acción (publicar, leer, entre otras), la ruta del flujo, el protocolo y la consulta, y acepta solo si la respuesta empieza con 20. Tiene licencia MIT. [CS]
- **SRT.** Haivision lo liberó como *open source* en 2017, y la biblioteca de referencia tiene licencia MPL 2.0. [CT]; [CU] Cifra con AES de 128 a 256 bits, en modo contador [CV]; la biblioteca actual ofrece también AES-GCM [ER]. Recupera los paquetes perdidos por retransmisión (ARQ), pero solo durante la ventana de latencia que configura la aplicación [CV], que por defecto es de 120 ms en modo en vivo [ER]. Está pensado para redes impredecibles, como Internet. Se presentó a la IETF como borrador individual en 2020 (draft-sharabayko-mops-srt, reemplazado por draft-sharabayko-srt, vencido en 2022). [CV]; [CT]
- **Modos de conexión.** La documentación de la biblioteca SRT describe dos arreglos: llamador y oyente (*caller-listener*), donde un lado espera a que el otro inicie, y encuentro (*rendezvous*), donde los dos intentan conectarse a la vez. Con el *handshake* v5 la conexión es bidireccional: quién inicia no determina quién envía el video. [EQ] El FAQ de la SRT Alliance no trata los modos. [CU]

### Observabilidad, identidad y secretos

Verificación del 9/12. Salvo donde dice «(resumen)», cada dato se leyó en la fuente.

- **OpenBao.** Salió del último commit de Vault anterior al cambio de licencia, unos commits después de la 1.14.8, la última versión publicada con MPL 2.0. HashiCorp pasó sus productos, Vault incluido, a la Business Source License 1.1 el 10/8/2023. OpenBao sigue con licencia MPL 2.0 y busca la compatibilidad con la API de Vault «cuando es posible». Nació en LF Edge, de la Linux Foundation, en diciembre de 2023, y el 17/6/2025 pasó a la OpenSSF como proyecto *sandbox*. [CW]
- **Grafana, Loki y Tempo.** En abril de 2021 Grafana Labs anunció que pasaban de Apache 2.0 a AGPL 3.0. En Grafana el cambio entró en la 8.0, según sus notas de versión; lo de Tempo 0.7 sale solo del foro de la comunidad. Eligió la AGPL, una licencia aprobada por la OSI, y no la SSPL, porque la SSPL no lo está, según la entrevista a su CEO. Los complementos, los agentes y algunas bibliotecas siguieron con Apache 2.0. [CX]
- **Keycloak.** Entró a la CNCF el 10/4/2023, en nivel de incubación. Tiene licencia Apache 2.0, soporta OpenID Connect, OAuth 2.0 y SAML, segundo factor y federación con servidores LDAP o Active Directory. [CY]
- **cert-manager.** Se graduó en la CNCF el 12/11/2024, como solución para X.509 en Kubernetes. Tiene licencia Apache 2.0 y un emisor Vault integrado, que pide la dirección del servidor, la ruta al *endpoint* `sign` del motor PKI y autenticación por AppRole, token o cuenta de servicio de Kubernetes. La documentación de HashiCorp describe otra integración, la de su Vault Secrets Operator, que exige Vault Enterprise. [CZ] La guía del motor PKI de OpenBao propone, para renovar los certificados de servicios, usar «cert-manager in Kubernetes or OpenShift, backed by the OpenBao CA», y su charla de FOSDEM 2025 nombra la integración con cert-manager. [GG]
- **OpenTelemetry.** Se graduó en la CNCF el 21/5/2026. Es un proyecto *open source* y neutral respecto de los proveedores, que estandariza la recolección, el procesamiento y la exportación de métricas, registros y trazas, y funciona junto a Prometheus. [DA]
- **Prometheus.** Fue el segundo proyecto que se graduó en la CNCF, el 9/8/2018, después de Kubernetes. Tiene licencia Apache 2.0. [DB]
- **Enrolamiento con OpenBao.** En la documentación 2.7.x, el motor PKI soporta ACME (RFC 8555) para certificados de servidor, con los desafíos http-01, dns-01 y tls-alpn-01, y con *External Account Binding* configurable. No se encontró EST, SCEP ni CMP en sus páginas, aunque una parte de la referencia de la API no se pudo leer. Publica CRL, CRL delta y OCSP, y tiene limpieza automática. El método de autenticación `cert` acepta certificados de cliente TLS firmados por una autoridad configurada, y puede consultar OCSP. No se encontró autenticación con TPM. [FD]
- **Apertura automática de OpenBao.** Sin configuración, OpenBao usa claves Shamir repartidas. La apertura automática con un HSM por PKCS#11 se agregó en la 2.2.0, el 5/3/2025. Desde la 2.7.0, del 23/9/2026, ese mecanismo y los de los KMS de las nubes dejaron de venir integrados y pasaron a *plugins* externos de la colección openbao-plugins, y se discontinuó la distribución HSM. Vienen integrados el *seal* Transit, que usa el motor Transit de otro OpenBao, y una clave estática, cuya seguridad la documentación pide evaluar con cuidado. La apertura por PKCS#11 no existía en Vault 1.14 abierto, así que no es compatible con su *seal*. [ET]

### Variante de radio V2X

Verificación del 9/12. Salvo donde dice «(resumen)», cada dato se leyó en la fuente. Completa lo que ya decía la sección [Espectro](#espectro) sobre la FCC [AF].

- **Unidad de vía de modo dual.** La RIS-9260 de Kapsch admite hasta tres canales de radio de 5,9 GHz, dos 802.11p y uno C-V2X (LTE-V2X Rel. 14), que se activan por configuración. Según Kapsch, pueden funcionar a la vez. Soporta ETSI ITS-G5, IEEE WAVE y SAE J2735. En 2020 Kapsch la presentó a la certificación de doble uso de OmniAir, pero el sello que muestra la hoja vale solo para DSRC. [DC]
- **Otros fabricantes de unidades duales.** Commsignia anunció en 2020, en un comunicado propio, una unidad de vía que opera DSRC y C-V2X a la vez. [EV] La MK6 de Cohda trae radios DSRC y C-V2X, y la página habla de su capacidad de usar las dos tecnologías a la vez, sin atribuirla expresamente a la unidad de vía. [EW] La de Yunex aparece como dual solo en la página de un revendedor. (resumen) Ninguna, salvo la de Kapsch, lista expresamente la pila ITS-G5.
- **Despliegue dual.** Más de 100 RIS-9260 funcionan en las 90 millas del corredor I-70 de Colorado, que Kapsch presenta como el primer despliegue del mundo con unidades de vía duales DSRC y C-V2X: usa la pila estadounidense, no ITS-G5. La fuente es el propio fabricante. [DD]
- **Brasil.** Anatel reservó 60 MHz en la banda de 5,9 GHz para aplicaciones vehiculares, y el país sigue la tendencia mundial y apuesta a C-V2X. [DE] Un informe de la UIT de 2023 lista para Brasil la banda de 5.855 a 5.925 MHz (70 MHz, en siete canales de 10 MHz) para comunicaciones entre vehículos y con la infraestructura. La regulación se aprobó en 2020 y se basa en la norma europea ETSI EN 302 571, que no impone una tecnología, y los tres canales superiores quedan para seguridad vial. [DF] Las cifras de las dos fuentes no coinciden, y no se encontró el acto de Anatel que lo aclararía.
- **Unión Europea.** En abril de 2019 el Parlamento Europeo aprobó el acto delegado de C-ITS, que se apoyaba en ITS-G5, pero en julio de 2019 el Consejo lo objetó y el acto cayó. Volkswagen y Renault apoyaban ITS-G5; BMW y Daimler estaban en el grupo pro-C-V2X, y Ford planeaba modelos C-V2X. [DG] La Decisión de Ejecución (UE) 2020/1426 armoniza 5.875–5.935 MHz para ITS de seguridad sin exigir una tecnología, y reconoce dos tecnologías competidoras, ITS-G5 y LTE-V2X. La Decisión (UE) 2026/1800, del 24/7/2026, permite canales de 20 MHz y mantiene un enfoque tecnológicamente neutro. [EX]
- **Las dos variantes no se entienden entre sí,** aunque comparten la banda, según la GSMA, que hacía *lobby* por C-V2X. [DG] La Decisión 2020/1426 menciona que ETSI estudiaba métodos de coexistencia entre las dos. [EX]
- **Normas de los mensajes y la firma.** En Estados Unidos, SAE J2735 define el conjunto de mensajes V2X, y SAE J2945/B, de noviembre de 2025, fija los requisitos para la prioridad semafórica con sus mensajes SRM y SSM. En Europa, ETSI TS 103 301 V2.3.1, de 2026, define SREM y SSEM para el servicio de control semafórico. La firma sigue IEEE 1609.2, cuya versión vigente es la de 2025; ETSI TS 103 097 V2.2.1, de 2026, es un perfil de esa norma. [EY]
- **Prueba de Kapsch en Buenos Aires.** Kapsch la presenta como la primera prueba de concepto V2X en un entorno urbano real de Latinoamérica, con prioridad semafórica para colectivos y alertas de incidentes. No dice la variante de radio, la banda, el modelo de unidad de vía ni la autorización. [EZ]
- **Interfaz de la unidad de vía.** La especificación de unidades de vía del USDOT, versión 4.1 de 2016, escrita para DSRC, obliga a reenviar los mensajes recibidos con un PSID dado a un equipo de la red, con dirección IP, puerto y protocolo configurables [FB, p. 15]; [FB, p. 27]. Para difundir, la unidad recibe mensajes por *Immediate Forward*, por UDP en el puerto 1516; cada uno trae sus instrucciones de transmisión, entre ellas si se firma, y la unidad gestiona los certificados para firmarlos [FB, p. 15]; [FB, p. 40]. Se gestiona por SNMPv3 [FB, p. 15]. No obliga a verificar la firma de lo que recibe por radio antes de reenviarlo: solo a avisar por SNMPv3 cuando una verificación falla [FB, p. 44]. El estándar de unidades de vía que prepara la ITE la sucede, y NTCIP 1218 define sus objetos SNMP (resumen).
- **Bibliotecas de Rust.** rasn-its, del proyecto librasn, trae las estructuras ASN.1 de IEEE 1609.2-2022 y de ETSI TS 103 097; la versión 0.30.0 es del 2/11/2026. Son solo estructuras de datos: no verifica firmas ni cadenas de certificados. No se encontró ningún *crate* con los mensajes de SAE J2735. [FC] Tiene licencia MIT o Apache 2.0, a elección, igual que rasn, y el repositorio trae los dos textos (verificado el 9/12). [FV]
- **Curvas de IEEE 1609.2.** Según las estructuras de rasn-its para la versión 2022, una firma puede ser ECDSA sobre NIST P-256, brainpoolP256r1, NIST P-384 o brainpoolP384r1, o SM2. No hay ningún algoritmo poscuántico. [FV] La versión vigente es la de 2025 [EY], y no se verificó si agrega alguno.
- **Certificados explícitos e implícitos.** Un campo del certificado de IEEE 1609.2 indica de qué tipo es. El explícito trae la clave pública y la firma de la autoridad; el implícito trae solo un punto de reconstrucción, sin firma. El SCMS de Estados Unidos usa implícitos por defecto, y los sistemas de Europa y de China, explícitos. La fuente es un artículo de Chunghwa Telecom Laboratories, no la norma. [FW] Con un certificado implícito, el receptor reconstruye la clave del vehículo como `Q_U = H_n(Cert_U)·P_U + Q_CA`, con la clave pública de la autoridad, y en la misma curva que esta [FX, p. 10]. Es decir, hace falta aritmética de curvas elípticas, no solo una función que verifique firmas. SAE J2945/B es paga y no se pudo leer, así que no se sabe si exige alguno de los dos tipos.
- **Bibliotecas de ECDSA en Rust.** Las de RustCrypto (ecdsa, p256 y p384) tienen licencia Apache 2.0 o MIT, y sus README advierten que nunca se auditaron en forma independiente. Desde el 5/12/2026, el de p256 suma un aviso: el proyecto evalúa informes públicos sobre la seguridad de P-256 y, como precaución, desaconseja elegirla para aplicaciones nuevas. [FY] aws-lc-rs, de AWS, tiene licencia Apache 2.0 o ISC y verifica ECDSA sobre P-256 y P-384. Su variante FIPS usa el módulo AWS-LC-FIPS 3.0.x, que completó las pruebas de validación FIPS en un laboratorio acreditado y se presentó al NIST para su certificación. [FZ] Es una biblioteca abierta que se compila dentro del programa, no un servicio de AWS. **Inferencia.**
- **Avisos de diciembre de 2026.** Anthropic y OpenAI informaron el 5/12 que sus investigadores encontraron, por separado, debilidades en parte de la criptografía que protege Internet. Dicen que están en la matemática de fondo, que no son una amenaza inmediata y que no afectan a los estándares poscuánticos del NIST, pero no nombran los algoritmos. Let's Encrypt recomendó el 3/12 que los clientes que piden certificados ECDSA pidan P-384 por defecto, y Cloudflare adelantó a 2027 su paso completo a criptografía poscuántica. [GA] El comunicado de la NSA del 2/12 dice que las empresas de IA de frontera informaron al gobierno descubrimientos que afectan a parte de los sistemas criptográficos en uso, sin nombrar ninguna curva. Pide acelerar el paso a criptografía poscuántica, exigir CNSA 2.0 en las compras y asegurar la agilidad criptográfica. También advierte que las firmas de *firmware* y las raíces de confianza en hardware pueden ser difíciles de cambiar durante la vida del equipo. El PDF del aviso no se leyó. Ninguna fuente primaria leída dice que P-256 esté rota. [GA]
- **5,9 GHz en la Argentina.** No se encontró una resolución de ENACOM que atribuya 5.850–5.925 MHz a ITS. La Resolución 756/2023 declara de uso compartido la banda de 5.925 a 7.125 MHz, justo arriba, sin mencionar ITS. [FA] No se pudo abrir el cuadro de atribución de bandas (CABFRA) vigente, así que falta confirmarlo ahí.

### Metodologías y procesos

Verificación del 9/12. Las clases se leyeron en el texto extraído.

- **Criterios de selección de la clase.** Los proyectos chicos pueden beneficiarse de las metodologías ágiles, y los grandes y complejos pueden requerir enfoques más estructurados. También pesan la experiencia del equipo y la claridad y estabilidad de los requisitos. [CL02-P, p. 3]
- **Pipeline de release automático.** La clase del jefe de cátedra pide codificar los procesos críticos en lugar de describirlos, y da como ejemplo un pipeline de release: *canary*, *rolling release* al 5 %, esperar 10 minutos, *rolling release* al 20 %. [JC07, p. 17]
- **Entregar rápido sin romper producción.** La clase lo plantea como el desafío actual, con CI/CD, pruebas automáticas, despliegues y *feature flags*. [CL11-INT, p. 14] Los *feature flags* permiten lanzamientos graduales, y CI/CD reduce el *lead time* de despliegue. [CL04-A, p. 5]
- **Niveles de prueba.** Unitarias, de integración, de sistema, prueba de humo y de aceptación. [CL06-P, p. 21]
- **El final de ejemplo no tiene una sección de metodologías ni de procesos.** Su índice va de los atributos de calidad a la arquitectura, los puntos críticos, la vista física y los riesgos, sin hablar de cómo se desarrolla ni se despliega. [RES-FINAL-2026-07-2E]

Las herramientas del paquete sugerido se verificaron el 9/12 leyendo su archivo de licencia y su documentación.

- **GitLab.** El archivo de licencia del repositorio no es una sola licencia: todo lo que no está en las carpetas exceptuadas es MIT Expat; `ee/` y `domains/<nombre>/ee/` van bajo la licencia Enterprise de `ee/LICENSE`, y `doc/` bajo CC BY-SA 4.0. La documentación dice que la edición Community tiene licencia MIT y que la Enterprise tiene una licencia propia con más restricciones. [DH]
- **buf.** Licencia Apache 2.0. `buf breaking` compara el esquema actual con una versión anterior, que puede ser una rama de Git, un módulo, un archivo o una imagen, y reporta los cambios que romperían a clientes, servidores o al código generado. Las categorías de reglas, de la más estricta a la más laxa, son `FILE`, que es la predeterminada, `PACKAGE`, `WIRE_JSON` y `WIRE`. [DI]
- **Testcontainers para Java.** Licencia MIT. Tiene módulos para RabbitMQ, PostgreSQL y Kafka. Para la imagen `apache/kafka` se usa la clase `org.testcontainers.kafka.KafkaContainer`; la de `org.testcontainers.containers` está obsoleta, y `ConfluentKafkaContainer` es para las imágenes de Confluent. [DJ]
- **Trivy.** Licencia Apache 2.0. Genera inventarios de dependencias (SBOM) en CycloneDX y SPDX, a partir de imágenes, sistemas de archivos y raíces. Al pedir CycloneDX, el escaneo de vulnerabilidades se desactiva salvo que se agregue `--scanners vuln`. La página no dice en forma directa que escanee imágenes por vulnerabilidades, aunque su ejemplo lo hace. [DK]
- **cosign.** Licencia Apache 2.0. Puede firmar con una clave guardada en un token o HSM por PKCS#11, pero ese soporte no viene en la versión estándar: hay que compilarlo con una etiqueta de compilación (`pkcs11key`). [DL]
- **Harbor.** Licencia Apache 2.0, graduado en la CNCF el 15/6/2020. Un administrador de proyecto puede exigir firmas de cosign o de Notation, y entonces Harbor solo deja bajar imágenes verificadas. Replica en modo *push* o *pull* con otros registros, reintenta las tareas fallidas y no soporta replicar entre versiones distintas de Harbor. [DM]
- **Argo CD.** Licencia Apache 2.0. Argo se graduó en la CNCF el 6/12/2022. [DN]
- **Kyverno.** Licencia Apache 2.0. En la versión 1.18, una regla de verificación de imágenes acepta como atestiguante una clave pública de cosign, y por defecto exige que cada imagen esté verificada. [DO] La versión vigente, la 1.20, ya no ejecuta ese tipo de política (`ClusterPolicy` con `verifyImages`): para bloquear un *pod* con una imagen sin firma válida se usa una `ImageValidatingPolicy` con `validationActions: [Deny]`, un atestiguante de cosign y una validación CEL; con `[Audit]` solo informa. [EU] El controlador de políticas de Sigstore, que cumple la misma función, también es Apache 2.0. [DO]
- **SUMO.** Licencia Eclipse Public License 2.0. TraCI es su interfaz de control por TCP; tiene cliente de Python, incluido en SUMO y en PyPI, y libtraci con enlaces para C++ y Java. libsumo integra SUMO en el mismo proceso y es mucho más rápido. [DP]
- **Alertmanager.** Licencia Apache 2.0. [DQ]
- **Revisión obligatoria en GitLab, Forgejo y Gitea.** En la edición gratuita de GitLab, las aprobaciones son optativas y no impiden aceptar un cambio; exigir una cantidad mínima de aprobaciones y el archivo CODEOWNERS, que fija quién aprueba cada carpeta, son de las ediciones Premium y Ultimate, también instaladas por el cliente. En la edición gratuita solo se puede fijar qué rol acepta cambios en una rama protegida, por proyecto. [FG] Forgejo, con licencia GPL 3.0 o posterior y versión 17.0.2 del 18/11/2026, protege ramas exigiendo una cantidad de aprobaciones; no se encontró CODEOWNERS. [FH] Gitea tiene licencia MIT. Su protección de ramas exige una cantidad mínima de aprobaciones, puede limitar quién aprueba a ciertos usuarios o equipos, exige que pase el CI y puede obligar también a los administradores; las reglas van por rama, con patrones de nombre, y no por carpeta. Con el archivo CODEOWNERS pide la revisión a los dueños de cada carpeta y, si se activa en la rama protegida, bloquea el *merge* hasta que apruebe al menos uno. Trae CI propio desde la versión 1.19, Gitea Actions, que la documentación da por apto para producción y casi compatible con GitHub Actions. Hay una edición Enterprise con suscripción, pero lo que lista como propio es otra cosa: la herencia de reglas a nivel organización, SAML, el registro de auditoría, el segundo factor obligatorio y el escaneo de dependencias. Las páginas no dicen desde qué versión existe CODEOWNERS. [GF]
- **pgBackRest.** Licencia MIT. La versión 2.60.1 es del 16/11/2026, con versiones casi mensuales. Guarda en almacenamiento compatible con S3, Azure o GCS, en un sistema de archivos o en SFTP, y admite varios repositorios en orden de prioridad. Archiva el WAL con `archive-push`, también en modo asincrónico, y permite recuperar a un momento dado. Puede tomar la copia desde una réplica (`backup-standby`) y cifra siempre del lado del cliente, con AES-256. No se encontró una mención a Patroni en las páginas leídas, y la guía se leyó en parte por resumen. [FE]
- **SMS desde Alertmanager.** Alertmanager no tiene un receptor de SMS propio: el único que envía SMS es `sns_configs`, de AWS. Los demás canales son correo, *webhook* y servicios de mensajería. La página de integraciones lista puentes por *webhook* para SMS, como sachet y el de SMSEagle. Jasmin, una pasarela SMPP, tiene licencia Apache 2.0 y versiones en 2026. No se pudo confirmar la licencia ni la última versión de Gammu, que envía SMS por un módem. [FF]

### Documentación

Verificación del 9/12. Las clases se leyeron en el texto extraído, y las páginas 17 a 20 de CL08-P, que son imágenes, en el PDF.

- **Enfoque híbrido.** La clase del jefe de cátedra propone C4 para la vista estática, vistas de procesos para las complejidades en tiempo de ejecución y escenarios para validar los atributos. [JC03, p. 19]
- **Tailoring.** El modelo se adecua a cada caso: se pueden suprimir o combinar vistas y usar distintos diagramas, pero hay que evitar contradicciones entre ellas. [JC03, p. 13]; [CL08-P, p. 17] Kruchten dice lo mismo: no toda arquitectura necesita las cinco vistas, y se pueden usar otras notaciones. [B01, p. 3]; [B01, p. 14]
- **Diagramas por vista.** Lógica: clases o DER, y también componentes. Procesos: secuencia, actividades o comunicación. Desarrollo: componentes o paquetes, con la organización en repositorios. Física: despliegue de UML. [JC03, p. 9]; [CL08-P, p. 14]; [CL08-P, p. 15] El ejemplo de Netflix dibuja la vista de procesos de un escenario en UML, con componentes y flechas sincrónicas y asincrónicas. [CL08-P, p. 20]
- **Diagramas de estados.** La actividad de la clase 8 ubica un diagrama de estados del control de un vehículo en la vista de procesos. [CL08-P, p. 22] Kruchten los pone en la vista lógica, para el comportamiento interno de un objeto [B01, p. 4], y Robal y otros también. [B02, p. 6]
- **Correspondencia entre vistas.** Kruchten tiene una sección sobre cómo se corresponden los elementos de una vista con los de otra. [B01, p. 11] La actividad de la clase 8 consiste en asignar las figuras de un caso real a las vistas. [CL08-P, p. 22]
- **Varias vistas físicas.** Se espera usar varias configuraciones físicas: unas para desarrollo y pruebas, otras para el despliegue. [B01, p. 9]; [B02, p. 8]
- **Índice de Kruchten.** Una sección por vista, más escenarios, tamaño y performance, y calidad. [CL08-P, p. 18]
- **El final de ejemplo usa solo C4.** Contexto, contenedores, componentes de los dos contenedores críticos y código, más escenarios y la vista física, sin decir a qué vista 4+1 corresponde cada diagrama. [RES-FINAL-2026-07-2E]
- **C4 fuera de clase.** El sitio de C4 suma tres diagramas de apoyo a los cuatro niveles: panorama de sistemas, dinámico y despliegue. El de despliegue se basa en el de UML, y el dinámico en el de comunicación, aunque admite el formato de secuencia. El nivel de código es opcional y se recomienda solo para los componentes más importantes o complejos. [DR] La clase solo vio los cuatro niveles [JC03, p. 14], así que el informe usa UML para la física y los procesos.

## Pendiente

- Abrir y verificar cada fuente antes de citarla, sobre todo las marcadas con «(resumen)». El 9/12 se abrieron casi todas; quedan cuatro que no se pudieron leer completas: [AM], [CD], [CN] y la parte de la ITE de [FB].
- Conseguir una copia legible de LR1014 y de NCHRP 403, que son las referencias primarias.
- ~~Buscar la fuente oficial del Gobierno de la Ciudad para la cantidad de cruces y el porcentaje centralizado.~~ Resuelto el 9/12 para la cantidad de cruces, con el *dataset* oficial [FI]. El porcentaje centralizado no tiene fuente oficial: queda el dato de prensa de 2018 [K] (ver [Datos de CABA](#datos-de-caba)).
- Decidir si las fuentes que se usen en el informe se incorporan a `material/externo/` y al catálogo.

## Fuentes

Consultadas el 6/12/2026.

- **[A]** Wikipedia, «Sydney Coordinated Adaptive Traffic System»: <https://en.wikipedia.org/wiki/Sydney_Coordinated_Adaptive_Traffic_System>
- **[B]** Transport for NSW, sitio de SCATS: <https://www.scats.nsw.gov.au/>
- **[C]** Aldridge Traffic Controllers, «The New Generation SCATS 6: Functional Description»: <https://www.aldridgetrafficcontrollers.com.au/ArticleDocuments/230/Introduction_To_New_Generation_Scats_6_5.pdf.aspx>
- **[D]** Wikipedia, «Split Cycle Offset Optimisation Technique»: <https://en.wikipedia.org/wiki/Split_Cycle_Offset_Optimisation_Technique>
- **[E]** NPTEL, módulo 7, «Traffic Signal Design», clase sobre SCOOT: <https://archive.nptel.ac.in/content/storage2/courses/105101008/577_ATC_A/point6/point.html>
- **[F]** TRL Software, página de SCOOT: <https://trlsoftware.com/products/traffic-control/scoot/>
- **[G]** Essex Highways, «ITS Design and Installation Guidance for Developers», v9: <https://www.essexhighways.org/uploads/downloads/development-management/eh-its-design-and-installation-guidance-for-developers-v9.pdf>
- **[H]** Traffic Signal Design, «Urban Traffic Control (UTC)»: <https://www.traffic-signal-design.com/urban-traffic-control.htm>
- **[I]** TOPAS 2500B, «Specification for Traffic Signal Controller»: <https://topasgroup.org.uk/media/TOPAS-2500B.pdf>
- **[J]** «Automated Road Traffic Congestion Detection and Alarm Systems», arXiv 1606.01010: <https://arxiv.org/pdf/1606.01010>
- **[K]** Revista Vial, «Centro de Monitoreo. La Ciudad de Buenos Aires en tiempo real»: <https://revistavial.com/centro-de-monitoreo-la-ciudad-de-buenos-aires-en-tiempo-real/>
- **[L]** Alertas Tránsito, «Más seguridad vial en CABA», enero de 2026: <https://www.alertastransito.com/2026/01/mas-Seguridad-Vial-en-CABA-Semaforos-y-reductores-de-velocidad-para-reducir-accidentes.html>
- **[M]** La Voz, «Los semáforos de CABA, más inteligentes: Google utilizará IA para agilizar el tránsito»: <https://grupoclarin-la-voz-prod.cdn.arcpublishing.com/ciudadanos/los-semaforos-de-caba-mas-inteligentes-google-utilizara-ia-para-agilizar-el-transito>

Consultadas el 7/12/2026:

- **[N]** Gobierno de la Ciudad de Buenos Aires, «La Ciudad tendrá su propia red de fibra óptica para mejorar los servicios», 14/2/2018: <https://buenosaires.gob.ar/noticias/la-ciudad-tendra-su-propia-red-de-fibra-optica-para-mejorar-los-servicios>
- **[O]** Andrés Sanguinetti, «La Ciudad abre un negocio millonario para modernizar la red que controla el tránsito», iProfesional, 7/7/2026: <https://www.iprofesional.com/negocios/459391-la-ciudad-abre-un-negocio-millonaria-para-modernizar-la-red-que-controla-el-transito>
- **[P]** Gobierno de la Ciudad de Buenos Aires, «Manual de sala de operaciones. Centro de Monitoreo y Gestión de la Movilidad Urbana», CGM-002, vigente desde 08-2022, publicado como anexo IF-2023-10762993-GCABA-SSGMO; las páginas son las del PDF: <https://documentosboletinoficial.buenosaires.gob.ar/publico/PE-RES-MJGGC-SSGMO-641-23-ANX.pdf>
- **[Q]** Wikipedia, «Ethernet Ring Protection Switching»: <https://en.wikipedia.org/wiki/Ethernet_Ring_Protection_Switching>
- **[R]** ITU-T, Recomendación G.8032/Y.1344 (03/2020), índice: <https://www.itu.int/dms_pubrec/itu-t/rec/g/T-REC-G.8032-202003-I!!TOC-HTM-E.htm>
- **[S]** ITE, «NTCIP 1202 v04 Actuated Signal Control (ASC)»: <https://ite.org/technical-resources/topics/standards/ntcip-1202-v04-actuated-signal-control-asc>
- **[T]** ARC-IT, «EU: OCIT-O Signal Control», actualizada el 15/10/2026: <https://www.arc-it.net/html/comm/solution18450.html>, y OCIT, página principal: <https://www.ocit.org/>
- **[U]** Wikipedia, «Urban Traffic Management and Control»: <https://en.wikipedia.org/wiki/Urban_Traffic_Management_and_Control>
- **[V]** Claro Argentina, caso de éxito Silstech: <https://landing.claro.com.ar/p/casos-de-exito/caso-silstech.pdf>
- **[W]** Video Experts Group, «Recommended bitrate settings»: <https://help.videoexpertsgroup.com/kb/recommended-bitrate-settings>

- **[X]** Ciudad de Buenos Aires, Ley 2602 (Ley Q - N° 2.602), texto consolidado del Digesto: <https://digesto.buenosaires.gob.ar/documento/download/Ley%20Ciudad-2602__2df60de6c1be8eaa593eb8991634fdb48b1d5b86.pdf>
- **[Y]** Dirección Nacional de Protección de Datos Personales, Disposición 10/2015: <https://www.argentina.gob.ar/normativa/nacional/243335/texto>
- **[Z]** E. J. Smaglik y otros, «Improving Adaptive/Responsive Signal Control Performance: Implications of Non-Invasive Detection and Legacy Timing Practices», SPR 781, Departamento de Transporte de Oregón y FHWA, febrero de 2017: <https://www.oregon.gov/odot/Programs/ResearchDocuments/SPR781_Adaptive_Responsive_Signal.pdf>
- **[AA]** S. Ranka y otros, «A Vision of Smart Traffic Infrastructure for Traditional, Connected, and Autonomous Vehicles», MetroCAD 2020: <https://par.nsf.gov/servlets/purl/10332878>
- **[AB]** TRAC, Universidad de Washington, «Cost-Effective Traffic and Roadway Data Collection Using an Edge-Based Comprehensive Sensing System», WA-RD 961.1, 2026: <https://depts.washington.edu/trac/?p=9943>
- **[AC]** Gobierno de la Ciudad de Buenos Aires, «Centro de Gestión y Monitoreo de la Movilidad de la Ciudad»: <https://buenosaires.gob.ar/infraestructura/centro-de-gestion-y-monitoreo-de-la-movilidad-de-la-ciudad>

- **[AD]** Wikipedia, «Traffic signal preemption»: <https://en.wikipedia.org/wiki/Traffic_signal_preemption>
- **[AE]** ENACOM, Resolución 1132/2023, que en sus considerandos repite las bandas de uso compartido de la Resolución 581/2018 del ex Ministerio de Modernización: <https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-1132-2023-388440/texto>
- **[AF]** FCC, «Use of the 5.850-5.925 GHz Band», Second Report and Order, FCC 24-123, ET Docket 19-138, 21/11/2024: <https://docs.fcc.gov/public/attachments/FCC-24-123A1.pdf>
- **[AG]** FHWA, «Manual on Uniform Traffic Control Devices», 11.ª edición, parte 4, diciembre de 2023, secciones 4F.19 y 4F.20: <https://mutcd.fhwa.dot.gov/pdfs/11th_Edition/part4.pdf>
- **[AH]** M. Khodaei, H. Jin y P. Papadimitratos, «SECMACE: Scalable and Robust Identity and Credential Management Infrastructure in Vehicular Communication Systems», arXiv 1707.05518: <https://arxiv.org/abs/1707.05518>

- **[AI]** DHS Science and Technology Directorate, «Best Practices for Resilient PNT Supporting Critical Infrastructure», septiembre de 2024: <https://dhs.gov/sites/default/files/2025-02/25_0220_st_pnt_best_practices_ci.pdf>
- **[AJ]** TxDOT, «Traffic Signals Manual», sección 5, «Uninterruptible Power Supply/Battery Back-up (UPS/BBU) System»: <https://www.txdot.gov/manuals/trf/tff/traffic_signal_projects/ups_bbs-i1014036.html>
- **[AK]** Antonio Rossi, «Cortes de luz: qué zonas de Capital Federal y el conurbano sufrirán más este verano», iProfesional, 20/10/2025, sobre la auditoría semestral 57 del ENRE: <https://www.iprofesional.com/negocios/439934-cortes-de-luz-que-zonas-de-capital-federal-y-el-conurbano-sufriran-mas-este-verano>
- **[AL]** Chequeado, «Cortes de luz: más de 3 millones de usuarios de AMBA afectados por una falla en una subestación de Edenor», 15/1/2026: <https://chequeado.com/el-explicador/cortes-de-luz-mas-de-3-millones-de-usuarios-de-amba-afectados-por-una-falla-en-una-subestacion-de-edenor/>
- **[AM]** USDOT, ITS Knowledge Resources, registro 2017-SC00383, sobre relojes GPS en semáforos del programa PASS: <https://www.itskrs.its.dot.gov/2017-sc00383> (rechazó la lectura; se usó el resumen de búsqueda), y MTC, «Program for Arterial System Synchronization (PASS) FY 13/14 Cycle - Fact Sheets», 14/12/2015: <https://www.mtc.ca.gov/media/35811>

- **[AN]** FHWA, «Model Systems Engineering Documents for Central Traffic Signal Systems», FHWA-HOP-19-019, apéndice A: <https://ops.fhwa.dot.gov/publications/fhwahop19019/appa.htm>
- **[AO]** A. Kouvelas, J. Lioris, S. A. Fayazi y P. Varaiya, «Max-pressure Controller for Stabilizing the Queues in Signalized Arterial Networks», presentado al TRB Annual Meeting 2014: <https://connected-corridors.berkeley.edu/sites/default/files/Max-Pressure%20Controller%20for%20Stabilizing%20Queues%20in%20Signalized%20Arterial%20Networks.pdf>
- **[AP]** S. F. Smith, G. J. Barlow, X.-F. Xie y Z. B. Rubinstein, «SURTRAC: Scalable Urban Traffic Control», TRB 2013 Annual Meeting: <https://publications.ri.cmu.edu/storage/publications/pub_files/2013/1/13-0315.pdf>
- **[AQ]** Documentación de Eclipse SUMO, «Traffic Lights»: <https://sumo.dlr.de/docs/Simulation/Traffic_Lights.html>

- **[AR]** Agencia de Sistemas de Información de la Ciudad, Unidad de Auditoría Interna, «Informe Ejecutivo: Infraestructura en el Data Center de Independencia», proyecto 012/25, IF-2025-51704255-GCABA-UAIASINF: <https://buenosaires.gob.ar/sites/default/files/2026-09/IFEXR%2020%20%28IF-2025-51704255-GCABA-UAIASINF%29%20DATA%20CENTER.pdf>
- **[AS]** AWS, «Available Local Zones»: <https://docs.aws.amazon.com/local-zones/latest/ug/available-local-zones.html>
- **[AT]** Diego Cabot, «Cortes y polémica: por qué Edesur se convirtió en la oveja negra de las eléctricas», La Nación, 19/2/2023: <https://www.lanacion.com.ar/economia/cortes-y-polemica-por-que-edesur-se-convirtio-en-la-oveja-negra-de-las-electricas-nid18022023/>
- **[AU]** La Nación, «Cortes de luz en Chacarita, Palermo y Colegiales: semáforos apagados, un choque y críticas por los aumentos», 7/3/2025: <https://www.lanacion.com.ar/sociedad/cortes-de-luz-en-chacarita-palermo-y-colegiales-semaforos-apagados-un-choque-y-criticas-por-los-nid07032025/>

Consultadas el 8/12/2026:

- **[AV]** Kapsch TrafficCom, «Kapsch lleva la tecnología V2X a las calles de Buenos Aires en una prueba pionera», nota de prensa, 17/9/2026: <https://www.kapsch.net/es/prensa/notas/ktc-20260917-es>
- **[AW]** Tageblatt, «Buenos Aires: cómo es el modelo austríaco de tránsito inteligente que analizan implementar en la Ciudad», 3/11/2026: <https://tageblatt.com.ar/buenos-aires-modelo-austriaco-transito-inteligente-analizan-implementar/>
- **[AX]** RabbitMQ, «MQTT Plugin», documentación de la versión 4.4: <https://www.rabbitmq.com/docs/mqtt>
- **[AY]** RabbitMQ, archivo `LICENSE` del repositorio `rabbitmq-server`: <https://raw.githubusercontent.com/rabbitmq/rabbitmq-server/main/LICENSE>
- **[AZ]** EMQ, «EMQX Licensing FAQ»: <https://www.emqx.com/en/content/license-faq>
- **[BA]** Lista `mosquitto-dev` de Eclipse, mensaje sobre clustering: <https://www.eclipse.org/lists/mosquitto-dev/msg03041.html>; issue #3356 del repositorio: <https://github.com/eclipse-mosquitto/mosquitto/issues/3356>
- **[BB]** Cedalo, comparación entre Mosquitto *open source* y Pro: <https://www.cedalo.com/documents/mosquitto-os-pro-feature-comparison.pdf>
- **[BC]** VerneMQ, página de versiones en GitHub: <https://www.github.com/vernemq/vernemq/releases>; README y `LICENSE.txt` del repositorio, y <https://vernemq.com/intro/>
- **[BD]** VerneMQ, documentación sobre particiones de red: <https://docs.vernemq.com/master/vernemq-clustering/netsplits>
- **[BE]** Cloudera, «Kafka stretch clusters», documentación de Cloudera Runtime: <https://docs.cloudera.com/runtime/latest/kafka-overview/topics/kafka-overview-stretch-overview.html>
- **[BF]** Confluent, «MQTT Proxy for Confluent Platform», documentación de la versión 8.3: <https://docs.confluent.io/platform/8.3/kafka-mqtt/intro.html>
- **[BG]** Confluent, «Manage Confluent Platform Licenses»: <https://docs.confluent.io/platform/current/installation/license.html>
- **[BH]** Apache Kafka, documentación de KRaft y de consumidores: <https://kafka.apache.org/44/operations/kraft/>; anuncio de la 4.0: <https://kafka.apache.org/blog/2025/03/18/apache-kafka-4.0.0-release-announcement/>
- **[BI]** Patroni, «HA multi datacenter», documentación de la versión 4.1.5: <https://patroni.readthedocs.io/en/latest/ha_multi_dc.html>
- **[BJ]** Patroni, «Replication modes», documentación de la versión 4.1.5: <https://patroni.readthedocs.io/en/latest/replication_modes.html>
- **[BK]** Cockroach Labs, anuncio del cambio de licencia: <https://www.cockroachlabs.com/blog/enterprise-license-announcement/>, 15/8/2024
- **[BL]** YugabyteDB, «Legal information»: <https://docs.yugabyte.com/stable/legal/>
- **[BM]** MariaDB, «Galera Arbitrator Daemon (garbd)»: <https://mariadb.com/docs/galera-cluster/galera-management/configuration/galera-arbitrator-daemon-garbd>
- **[BN]** Tiger Data, «TimescaleDB editions»: <https://www.tigerdata.com/docs/about/latest/timescaledb-editions>
- **[BO]** InfluxData, «Which InfluxDB 3 should I use?»: <https://docs.influxdata.com/influxdb3/which-influxdb-3/>
- **[BP]** ClickHouse, documentación de los motores de tablas replicadas: <https://clickhouse.com/docs/engines/table-engines/mergetree-family/replication>
- **[BQ]** ClickHouse, documentación del motor de tablas Kafka: <https://clickhouse.com/docs/engines/table-engines/integrations/kafka>
- **[BR]** ClickHouse, «What a difference 10 years of open source makes»: <https://clickhouse.com/blog/what-a-difference-10-years-of-open-source-makes>
- **[BS]** ClickHouse, guía de ClickHouse Keeper: <https://clickhouse.com/docs/guides/sre/keeper/clickhouse-keeper>
- **[BT]** Blocks and Files, «MinIO users complain after admin UI removed from Community Edition», 19/6/2025: <https://blocksandfiles.com/2025/06/19/minio-removes-management-features-from-basic-community-edition-object-storage-code/>
- **[BU]** TT Lab Blog, «How MinIO Community Edition Ended», 17/7/2026: <https://ttlab.hopto.org/blog/2026-07-17-minio-archived-garage-seaweedfs-ceph-rgw?lang=en>
- **[BV]** Ceph, «Stretch Clusters», documentación: <https://docs.ceph.com/en/latest/rados/operations/stretch-mode/>, versión en desarrollo, y <https://docs.ceph.com/en/tentacle/rados/operations/stretch-mode/>, versión estable Tentacle
- **[BW]** Ceph, «Ceph Object Storage Deep Dive Series Part 3: Version and Object Lock»: <https://ceph.io/en/news/blog/2025/rgw-deep-dive-3/>
- **[BX]** Ceph, «Ceph Object Gateway S3 API», documentación: <https://docs.ceph.com/en/latest/radosgw/s3/>
- **[BY]** Garage, «S3 compatibility status»: <https://garagehq.deuxfleurs.fr/documentation/reference-manual/s3-compatibility/>, y página principal: <https://garagehq.deuxfleurs.fr/>
- **[BZ]** SeaweedFS, README del repositorio: <https://github.com/seaweedfs/seaweedfs>

Consultadas el 9/12/2026:

- **[CA]** RKE2, «CIS Hardening Guide»: <https://docs.rke2.io/security/hardening_guide>
- **[CB]** HashiCorp, archivo `LICENSE` de Nomad 1.7.5: <https://raw.githubusercontent.com/hashicorp/nomad/v1.7.5/LICENSE>, y «HashiCorp adopts Business Source License», 10/8/2023: <https://www.hashicorp.com/en/blog/hashicorp-adopts-business-source-license>
- **[CC]** PostgreSQL, «Connection Strings», sección de varios servidores, documentación de libpq: <https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-MULTIPLE-HOSTS>, versión 19
- **[CD]** Red Hat, «Recommended etcd practices», documentación de OpenShift Container Platform 4.20: <https://docs.redhat.com/en/documentation/openshift_container_platform/4.20/html/etcd/etcd-practices> (da error 403 a la lectura directa; se usó el resumen de búsqueda, y la página equivalente de OKD [DV])
- **[CE]** CNCF, «The Cloud Native Computing Foundation announces Argo has graduated», 6/12/2022: <https://cncf.io/announcements/2022/12/06/the-cloud-native-computing-foundation-announces-argo-has-graduated>; documentación de Argo CD: <https://argo-cd.readthedocs.io/en/stable/>, y archivo `LICENSE`: <https://raw.githubusercontent.com/argoproj/argo-cd/master/LICENSE>
- **[CF]** Rancher, repositorio `rke2`: <https://github.com/rancher/rke2>, y archivo `LICENSE`: <https://raw.githubusercontent.com/rancher/rke2/master/LICENSE>
- **[CG]** ITE, «ATC Controller», página de la norma ATC 5201: <https://ite.org/technical-resources/standards/atc-controller>
- **[CH]** ITE, páginas de la norma ATC 5401, de sus versiones 1 y 2 y de la suite de validación: <https://ite.org/technical-resources/standards/atc-api>, <https://www.ite.org/technical-resources/standards/atc-api/version-1>, <https://www.ite.org/technical-resources/standards/atc-api/version-2>, <https://www.ite.org/technical-resources/standards/atc-api/validation-suite/>, y texto de la ATC 5401 v02B.45, 16/2/2023: <https://www.ite.org/ITEORG/assets/File/ATC5401v02B45_230430.pdf>
- **[CI]** Econolite, hoja de datos del ATC 2070LX, 2024: <https://econolite.com/wp-content/uploads/2024/10/ATC2070LX_datasheet_2024_digital.pdf>, y SWARCO McCain, hoja de datos del ATC FLeX II, actualizada el 2/12/2026: <https://www.mccain-inc.com/hubfs/Collateral/Cut%20Sheets/Controllers/ATC%20eX%20Controllers/ATC%20FLeX%20II%20Controller_.pdf>
- **[CJ]** RAUC, documentación «Using RAUC», «Integration» y «Basic RAUC Concepts»: <https://rauc.readthedocs.io/en/stable/using.html>, <https://rauc.readthedocs.io/en/stable/integration.html>, <https://rauc.readthedocs.io/en/stable/basic.html>; archivo `COPYING`: <https://raw.githubusercontent.com/rauc/rauc/master/COPYING>, y Bootlin, presentación sobre RAUC, 2021: <https://bootlin.com/pub/conferences/2021/lee/bouhara-rauc/bouhara-rauc.pdf>
- **[CK]** Cedalo, «Mosquitto persistent queue», documentación de la Pro Edition 2.9: <https://docs.cedalo.com/mosquitto/2.9/broker/Mosquitto%20Manual/mosquitto-persistent-queue>; Mosquitto, página de manual de `mosquitto.conf`: <https://mosquitto.org/man/mosquitto-conf-5.html>, y guía de migración a la 2.0: <https://mosquitto.org/documentation/migrating-to-2-0/>
- **[CL]** Ultralytics, «Licensing»: <https://www.ultralytics.com/licensing>
- **[CM]** Spring, «System Requirements», documentación de Spring Boot 4.0: <https://docs.spring.io/spring-boot/4.0/system-requirements.html>, y guía de migración a Spring Boot 4.0: <https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide>
- **[CN]** Oracle, «JDK 21 approaches end of permissive license»: <https://blogs.oracle.com/java/post/jdk-21-approaches-end-of-permissive-license>, y «Oracle Java SE Support Roadmap»: <https://oracle.com/java/technologies/java-se-support-roadmap.html> (los sitios de Oracle y OpenJDK rechazaron la lectura; se usó el resumen de búsqueda)
- **[CO]** Adoptium, «Frequently Asked Questions»: <https://adoptium.net/docs/faq/>
- **[CP]** Apache Kafka, «Kafka Streams: Introduction», documentación de la versión 4.4: <https://kafka.apache.org/44/streams/_print/>, y Confluent, «Kafka Streams API for Confluent Platform»: <https://docs.confluent.io/platform/current/streams/introduction.html>
- **[CQ]** prost, documentación en docs.rs: <https://docs.rs/crate/prost/latest>, repositorio: <https://github.com/tokio-rs/prost>, y crates.io: <https://crates.io/api/v1/crates/prost>
- **[CR]** MapLibre GL JS, README de la versión 6.16: <https://unpkg.com/maplibre-gl@6.16.0/README.md>
- **[CS]** MediaMTX, repositorio y archivo `LICENSE`: <https://github.com/bluenviron/mediamtx>, <https://github.com/bluenviron/mediamtx/blob/main/LICENSE>; README de la versión 1.12.3: <https://raw.githubusercontent.com/bluenviron/mediamtx/v1.12.3/README.md>, y documentación de autenticación y de WebRTC: <https://mediamtx.org/docs/usage/authentication>, <https://mediamtx.org/docs/read/webrtc>, <https://mediamtx.org/docs/publish/webrtc-clients>
- **[CT]** Haivision, «Introduction to SRT», documentación de SRT 1.5.4: <https://doc.haivision.com/SRT/1.5.4/Haivision/introduction-to-srt>
- **[CU]** SRT Alliance, «Frequently Asked Questions»: <https://srtalliance.org/faq/>
- **[CV]** M. P. Sharabayko y otros, «The SRT Protocol», borrador de la IETF draft-sharabayko-srt-01, 7/9/2021, y su historial: <https://datatracker.ietf.org/doc/html/draft-sharabayko-srt>, <https://datatracker.ietf.org/doc/draft-sharabayko-srt/history/>
- **[CW]** The Register, 8/12/2023: <https://www.theregister.com/2023/12/08/hashicorp_openbao_fork/>; OpenBao, preguntas frecuentes en el código del sitio: <https://raw.githubusercontent.com/openbao/openbao/main/website/src/components/FAQSection/index.tsx>, e issue 282: <https://github.com/openbao/openbao/issues/282>; «OpenBao joins the OpenSSF», 17/6/2025: <https://openbao.org/blog/openbao-joins-the-openssf/>, y HashiCorp, «HashiCorp adopts Business Source License», 10/8/2023: <https://www.hashicorp.com/en/blog/hashicorp-adopts-business-source-license>
- **[CX]** Grafana Labs, «Grafana, Loki, and Tempo will be relicensed to AGPLv3», 21/4/2021: <https://grafana.com/blog/2021/04/20/grafana-loki-tempo-relicensing-to-agplv3>; «Q&A with our CEO on relicensing»: <https://grafana.com/blog/2021/04/20/qa-with-our-ceo-on-relicensing/>, y notas de versión de Grafana 8.0.0-beta1: <https://archive.grafana.com/docs/grafana/v8.1/release-notes/release-notes-8-0-0-beta1/>
- **[CY]** CNCF, «Keycloak joins CNCF as an incubating project», 11/4/2023: <https://cncf.io/blog/2023/04/11/keycloak-joins-cncf-as-an-incubating-project>, y página del proyecto: <https://www.cncf.io/projects/keycloak>; Keycloak, página principal: <https://www.keycloak.org/>, y archivo `LICENSE.txt`: <https://raw.githubusercontent.com/keycloak/keycloak/main/LICENSE.txt>
- **[CZ]** cert-manager, anuncio de la graduación, 12/11/2024: <https://cert-manager.io/announcements/2024/11/12/cert-manager-graduation>, documentación del emisor Vault: <https://cert-manager.io/docs/configuration/vault/>, y archivo `LICENSE`: <https://raw.githubusercontent.com/cert-manager/cert-manager/master/LICENSE>; HashiCorp, «Issue certificates with cert-manager»: <https://developer.hashicorp.com/vault/docs/deploy/kubernetes/vso/cert-manager>
- **[DA]** CNCF, anuncio de la graduación de OpenTelemetry, 21/5/2026: <https://www.cncf.io/announcements/2026/05/21/cloud-native-computing-foundation-announces-opentelemetrys-graduation/>, y OpenTelemetry, «Prometheus and OpenTelemetry - Better Together»: <https://opentelemetry.io/blog/2024/prom-and-otel/>
- **[DB]** CNCF, «Prometheus graduates», 9/8/2018: <https://www.cncf.io/announcements/2018/08/09/prometheus-graduates/>, y archivo `LICENSE` de Prometheus: <https://raw.githubusercontent.com/prometheus/prometheus/main/LICENSE>
- **[DC]** Kapsch TrafficCom, hoja de datos de la RIS-9260, 2021: <https://kapsch.net/_Resources/Persistent/a799942d75a3e79bc51460b0c1a066701a00da63/KTC-CVS_RIS-9260_DataSheet.pdf>, y comunicado del 13/8/2020: <https://kapsch.net/en/press/releases/ktc-20200813-pr-en>
- **[DD]** Kapsch TrafficCom, «DOT I-70 Mountain Corridor», proyecto de referencia: <https://www.kapsch.net/en/newsroom/reference-projects/dot-i-70-mountain-corridor>
- **[DE]** Teletime, «V2X no Brasil: segurança, padronização e desafios da conectividade veicular», 27/11/2025: <https://teletime.com.br/27/11/2025/v2x-no-brasil-seguranca-padronizacao-e-desafios-da-conectividade-veicular/>
- **[DF]** UIT-R, Informe M.2444-1, 09/2023: <https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-M.2444-1-2023-PDF-E.pdf>
- **[DG]** GSMA, «EU Member States reject connected cars legislation after telecoms lobby», 24/7/2019: <https://www.gsma.com/about-us/regions/europe/news/eu-member-states-reject-connected-cars-legislation-after-telecoms-lobby/>; RCR Wireless, 23/4/2019: <https://www.rcrwireless.com/20190423/5g/wi-fi-edges-europes-fight-over-driving-tech>, y 5GAA, «5GAA welcomes Council objection against C-ITS delegated act», 12/7/2019: <https://5gaa.org/5gaa-welcomes-council-objection-against-c-its-delegated-act/>
- **[DH]** GitLab, archivo `LICENSE` del repositorio: <https://gitlab.com/gitlab-org/gitlab/-/raw/master/LICENSE>, y «GitLab Licensing and Compatibility»: <https://docs.gitlab.com/development/licensing/>
- **[DI]** Buf, «Detecting breaking changes»: <https://buf.build/docs/breaking/>, y archivo `LICENSE`: <https://raw.githubusercontent.com/bufbuild/buf/main/LICENSE>
- **[DJ]** Testcontainers para Java, módulos de RabbitMQ: <https://java.testcontainers.org/modules/rabbitmq/>, PostgreSQL: <https://java.testcontainers.org/modules/databases/postgres/> y Kafka: <https://java.testcontainers.org/modules/kafka/>, y archivo `LICENSE`: <https://raw.githubusercontent.com/testcontainers/testcontainers-java/main/LICENSE>
- **[DK]** Trivy, «SBOM»: <https://trivy.dev/latest/docs/supply-chain/sbom/>, y archivo `LICENSE`: <https://raw.githubusercontent.com/aquasecurity/trivy/main/LICENSE>
- **[DL]** Sigstore, «Signing with Hardware Tokens / PKCS #11»: <https://docs.sigstore.dev/cosign/signing/pkcs11/>, y archivo `LICENSE` de cosign: <https://raw.githubusercontent.com/sigstore/cosign/main/LICENSE>
- **[DM]** Harbor, «Implementing Content Trust»: <https://goharbor.io/docs/main/working-with-projects/project-configuration/implementing-content-trust/>, «Configuring Replication»: <https://goharbor.io/docs/main/administration/configuring-replication/>, archivo `LICENSE`: <https://raw.githubusercontent.com/goharbor/harbor/main/LICENSE>, y CNCF, página del proyecto: <https://www.cncf.io/projects/harbor/>
- **[DN]** Argo CD, archivo `LICENSE`: <https://raw.githubusercontent.com/argoproj/argo-cd/master/LICENSE>, y CNCF, página del proyecto Argo: <https://www.cncf.io/projects/argo/>
- **[DO]** Kyverno, «Verify Images», documentación de la versión 1.18: <https://release-1-18-0.kyverno.io/docs/policy-types/cluster-policy/verify-images/overview/>; archivo `LICENSE` de Kyverno: <https://raw.githubusercontent.com/kyverno/kyverno/main/LICENSE>, y del controlador de políticas de Sigstore: <https://raw.githubusercontent.com/sigstore/policy-controller/main/LICENSE>
- **[DP]** SUMO, «TraCI»: <https://sumo.dlr.de/docs/TraCI/index.html>, y archivo `LICENSE`: <https://raw.githubusercontent.com/eclipse-sumo/sumo/main/LICENSE>
- **[DQ]** Prometheus, archivo `LICENSE` de Alertmanager: <https://raw.githubusercontent.com/prometheus/alertmanager/main/LICENSE>
- **[DR]** C4 model, «Diagrams»: <https://c4model.com/diagrams>, con las páginas de los diagramas de despliegue, dinámico, de componentes y de código: <https://c4model.com/diagrams/deployment>, <https://c4model.com/diagrams/dynamic>, <https://c4model.com/diagrams/component>, <https://c4model.com/diagrams/code>
- **[DS]** CockroachDB, archivo `LICENSE` del repositorio: <https://github.com/cockroachdb/cockroach/blob/master/LICENSE>
- **[DT]** InfluxData, repositorio `influxdb`, README y archivos `LICENSE-APACHE` y `LICENSE-MIT`: <https://github.com/influxdata/influxdb>
- **[DU]** Lista pgsql-hackers, mensajes de Evgeny Kuzin y de Tom Lane del 5/3/2026: <https://www.postgresql.org/message-id/AM9PR09MB49008B02CDF003054D5D4E00977DA@AM9PR09MB4900.eurprd09.prod.outlook.com> y <https://www.postgresql.org/message-id/1776808.1772722555%40sss.pgh.pa.us>; estado del parche: <https://commitfest.postgresql.org/patch/6729/>
- **[DV]** OKD, «Recommended etcd practices», documentación de la versión 4.20: <https://docs.okd.io/4.20/etcd/etcd-practices.html>
- **[DW]** etcd, «Frequently Asked Questions», versión 3.6: <https://etcd.io/docs/v3.6/faq/>
- **[DX]** Archivos de licencia de PostGIS: <https://raw.githubusercontent.com/postgis/postgis/master/LICENSE.TXT>; de Patroni: <https://raw.githubusercontent.com/patroni/patroni/master/LICENSE>; y de etcd: <https://raw.githubusercontent.com/etcd-io/etcd/main/LICENSE>
- **[DY]** Patroni, «Dynamic Configuration Settings», «YAML Configuration Settings» y notas de versión: <https://patroni.readthedocs.io/en/latest/dynamic_configuration.html>, <https://patroni.readthedocs.io/en/latest/yaml_configuration.html>, <https://patroni.readthedocs.io/en/latest/releases.html>
- **[DZ]** ClickHouse, «Using the Kafka table engine», guía de integración: <https://clickhouse.com/docs/integrations/kafka/kafka-table-engine>
- **[EA]** ClickHouse, ejemplo de despliegue con dos fragmentos y dos réplicas: <https://clickhouse.com/docs/guides/oss/deployment-and-scaling/examples/2-shards-2-replicas.md>
- **[EB]** MinIO, repositorios `minio/minio`, `minio/mc` y `minio/operator`, con el README y su historial de cambios: <https://github.com/minio/minio>, <https://api.github.com/repos/minio/minio/commits?path=README.md>, <https://github.com/minio/mc>, <https://github.com/minio/operator>
- **[EC]** Ceph, archivo `COPYING`: <https://raw.githubusercontent.com/ceph/ceph/main/COPYING>
- **[EE]** AWS, documentación de S3 sobre el bloqueo de objetos y las reglas de ciclo de vida: <https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html>, <https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-managing.html>, <https://docs.aws.amazon.com/AmazonS3/latest/userguide/intro-lifecycle-rules.html>
- **[EF]** Ceph, referencia de las operaciones sobre *buckets* y documentación de cifrado y de Vault de la puerta de objetos: <https://docs.ceph.com/en/latest/radosgw/s3/bucketops/>, <https://docs.ceph.com/en/latest/radosgw/encryption/>, <https://docs.ceph.com/en/latest/radosgw/vault/>
- **[EG]** ClickHouse, formatos `Protobuf` y `ProtobufSingle`: <https://clickhouse.com/docs/reference/formats/Protobuf/Protobuf>, <https://clickhouse.com/docs/reference/formats/Protobuf/ProtobufSingle>
- **[EH]** Apache Kafka, Javadoc de `KafkaConsumer`, versión 4.4: <https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html>
- **[EI]** RabbitMQ, «Consumer Acknowledgements and Publisher Confirms», versión 4.4: <https://www.rabbitmq.com/docs/confirms>
- **[EJ]** RabbitMQ, código del plugin MQTT, rama `main`: <https://raw.githubusercontent.com/rabbitmq/rabbitmq-server/main/deps/rabbitmq_mqtt/src/rabbit_mqtt_processor.erl> y <https://raw.githubusercontent.com/rabbitmq/rabbitmq-server/main/deps/rabbitmq_mqtt/src/rabbit_mqtt_confirms.erl>
- **[EK]** RabbitMQ, «MQTT Plugin», versión 4.4: <https://www.rabbitmq.com/docs/mqtt>
- **[EL]** RabbitMQ, «Authentication, Authorisation, Access Control», sección de autorización por tópico: <https://www.rabbitmq.com/docs/access-control>, y `rabbitmqctl`: <https://www.rabbitmq.com/docs/man/rabbitmqctl.8>
- **[EM]** Apache Kafka, documentación 4.4: configuración de tópicos, del broker y del productor, y diseño: <https://kafka.apache.org/44/configuration/topic-configs/>, <https://kafka.apache.org/44/configuration/broker-configs/>, <https://kafka.apache.org/44/configuration/producer-configs/>, <https://kafka.apache.org/44/operations/basic-kafka-operations/>, <https://kafka.apache.org/44/design/design/>
- **[EN]** Archivos de licencia de ONNX Runtime: <https://raw.githubusercontent.com/microsoft/onnxruntime/main/LICENSE>; de OpenVINO: <https://raw.githubusercontent.com/openvinotoolkit/openvino/master/LICENSE>; y de Mosquitto: <https://raw.githubusercontent.com/eclipse-mosquitto/mosquitto/master/LICENSE.txt>
- **[EO]** Caltrans, «Transportation Electrical Equipment Specifications» (TEES), 5/11/2020, cap. 3, secc. 5 y 6, y cap. 9: <https://dot.ca.gov/-/media/dot-media/programs/traffic-operations/documents/tees/tees2020.pdf>
- **[EP]** ITE, ATC 5201 v06B.01, borrador del grupo de trabajo, 10/11/2022, secc. 6.2.1.3: <https://ite.org/ITEORG/assets/File/ATC5201_Std_v06B01_20221110_WGD.pdf>
- **[EQ]** Haivision, biblioteca SRT, «SRT Handshake»: <https://raw.githubusercontent.com/Haivision/srt/master/docs/features/handshake.md>
- **[ER]** Haivision, biblioteca SRT, «SRT API Socket Options»: <https://raw.githubusercontent.com/Haivision/srt/master/docs/API/API-socket-options.md>
- **[ES]** Protocol Buffers, «Language Guide (proto 3)», secciones de actualización de mensajes, borrado de campos y números reservados: <https://protobuf.dev/programming-guides/proto3/>, y «Proto Best Practices»: <https://protobuf.dev/best-practices/dos-donts/>
- **[ET]** OpenBao, documentación 2.7.x de los *seals*: <https://openbao.org/docs/configuration/seal/>, <https://openbao.org/docs/configuration/seal/pkcs11/>, <https://openbao.org/docs/configuration/seal/transit/>, <https://openbao.org/docs/configuration/seal/static/>, y notas de versión de la 2.2.0 y la 2.7.0: <https://openbao.org/community/release-notes/2-2-0/>, <https://openbao.org/community/release-notes/2-7-0/>
- **[EU]** Kyverno, «ImageValidatingPolicy» y «Upgrading», documentación de la versión 1.20: <https://kyverno.io/docs/policy-types/image-validating-policy/>, <https://kyverno.io/docs/installation/upgrading/>, y blog: <https://kyverno.io/blog/>
- **[EV]** Commsignia, «Commsignia introduces new dual-radio roadside unit», comunicado en PRWeb, 6/1/2020: <https://www.prweb.com/releases/commsignia-introduces-new-dual-radio-roadside-unit-866462080.html>
- **[EW]** Cohda Wireless, «MK6»: <https://www.cohdawireless.com/solutions/mk6/>
- **[EX]** Decisión de Ejecución (UE) 2020/1426 de la Comisión, 7/10/2020, DO L 328 del 9/10/2020, copia de la CEPT: <https://docdb.cept.org/download/166>, y Decisión de Ejecución (UE) 2026/1800 de la Comisión, 24/7/2026: <https://www.boe.es/doue/2026/1800/L00001-00004.pdf>
- **[EY]** Normas de V2X. SAE J2735_202211: <https://saemobilus.sae.org/standards/j2735_202211-v2x-communications-message-set-dictionary>; SAE J2945/B_202511: <https://saemobilus.sae.org/standards/j2945b_202511-minimum-requirements-support-traffic-signal-priority-preemption>; ETSI TS 103 301 V2.3.1: <https://www.etsi.org/deliver/etsi_ts/103300_103399/103301/02.03.01_60/ts_103301v020301p.pdf>; IEEE 1609.2: <https://standards.ieee.org/ieee/1609.2/10258/>; ETSI TS 103 097 V2.2.1: <https://www.etsi.org/deliver/etsi_ts/103000_103099/103097/02.02.01_60/ts_103097v020201p.pdf>
- **[EZ]** Kapsch TrafficCom, «Integrated Mobility Management System», proyecto de referencia: <https://www.kapsch.net/en/newsroom/reference-projects/integrated-mobility-management-system>
- **[FA]** ENACOM, Resolución 756/2023, Boletín Oficial del 24/5/2023
- **[FB]** USDOT, *DSRC Roadside Unit (RSU) Specifications*, versión 4.1, 31/10/2016: <https://www.fdot.gov/docs/default-source/content-docs/traffic/doc_library/pdf/USDOT-RSU-Specification-4-1_Final_R1.pdf>. Para la ITE y NTCIP 1218, (resumen): <https://www.ite.org/technical-resources/standards/rsu-standardization/>
- **[FC]** rasn-its en docs.rs, versión 0.30.0: <https://docs.rs/crate/rasn-its/latest/source/README.md> y <https://docs.rs/crate/rasn-its/0.28.13/source/src/ieee1609dot2/README.md>. Búsqueda de «j2735» en docs.rs y en crates.io, sin resultados, el 9/12/2026
- **[FD]** OpenBao, documentación 2.7.x del motor PKI, de su API y del método `cert`: <https://openbao.org/docs/secrets/pki/>, <https://openbao.org/docs/api/secret/pki/>, <https://openbao.org/docs/secrets/pki/troubleshooting-acme/>, <https://openbao.org/docs/auth/cert/>
- **[FE]** pgBackRest: <https://pgbackrest.org/>, <https://pgbackrest.org/user-guide.html>, <https://pgbackrest.org/configuration.html>, <https://github.com/pgbackrest/pgbackrest/blob/main/LICENSE>, <https://github.com/pgbackrest/pgbackrest/releases>
- **[FF]** Configuración de Alertmanager: <https://prometheus.io/docs/alerting/latest/configuration/>; integraciones de Prometheus: <https://prometheus.io/docs/operating/integrations/>; Jasmin: <https://github.com/jookies/jasmin>; Gammu: <https://docs.gammu.org/smsd/>
- **[FG]** GitLab, documentación de Code Owners, aprobaciones, reglas de aprobación y ramas protegidas: <https://docs.gitlab.com/user/project/codeowners/>, <https://docs.gitlab.com/user/project/merge_requests/approvals/>, <https://docs.gitlab.com/user/project/merge_requests/approvals/rules/>, <https://docs.gitlab.com/user/project/repository/branches/protected/>
- **[FH]** Forgejo, ramas protegidas, preguntas frecuentes y versiones: <https://forgejo.org/docs/latest/user/protection/>, <https://forgejo.org/faq/>, <https://forgejo.org/releases/>
- **[FI]** Gobierno de la Ciudad de Buenos Aires, *dataset* «Cruces Semaforizados», BA Data, actualizado el 25/11/2026: <https://data.buenosaires.gob.ar/dataset/cruces-semaforizados>; archivo CSV: <https://cdn.buenosaires.gob.ar/datosabiertos/datasets/transporte-y-obras-publicas/cruces-semaforizados/cruces-semaforizados.csv>
- **[FJ]** La Nación, «Semáforos en CABA: ¿sabés cómo funcionan?», 30/10/2022, contenido patrocinado por el Gobierno de la Ciudad: <https://www.lanacion.com.ar/autos/semaforos-en-caba-sabes-como-funcionan-nid30102022/>
- **[FK]** Gobierno de la Ciudad, Resolución 211/MMIGC/26, Boletín Oficial N.º 7402, 3/7/2026: <https://documentosboletinoficial.buenosaires.gob.ar/publico/20260703.pdf>; Pliego de Condiciones Particulares: <https://documentosboletinoficial.buenosaires.gob.ar/publico/PE-RES-MMIGC-MMIGC-211-26-ANX.pdf>; Pliego de Especificaciones Técnicas: <https://documentosboletinoficial.buenosaires.gob.ar/publico/PE-RES-MMIGC-MMIGC-211-26-ANX-1.pdf>; Pliego de Condiciones Técnicas para el Mantenimiento: <https://documentosboletinoficial.buenosaires.gob.ar/publico/PE-RES-MMIGC-MMIGC-211-26-ANX-2.pdf>
- **[FL]** Ecoticias, «La Ciudad de Buenos Aires continúa con el recambio de luminarias LED», 9/11/2017: <https://www.ecoticias.com/eco-america/176780_la-ciudad-de-buenos-aires-continua-con-el-recambio-de-luminarias-led>
- **[FM]** Claro Argentina, casos de éxito de Ellie Care y de SILSTECH: <https://www.claro.com.ar/empresas/servicios/casos_de_exito/ellie_care_iot>, <https://landing.claro.com.ar/p/casos-de-exito/caso-silstech.pdf>
- **[FN]** Movistar Empresas Argentina, «IoT»: <https://www.movistarempresas.com.ar/corporativos/iot>
- **[FO]** Auditoría General de la Ciudad de Buenos Aires, Proyecto N.º 10.23.04, «Registro Informatizado de Bienes y Servicios», informe final, septiembre de 2024: <https://www.agcba.gov.ar/docs/inf-20240917_REGISTRO-INFORMATIZADO-DE-BIENES-Y-SERVICIOS.pdf>
- **[FP]** RabbitMQ, «Streams and Super Streams» y «Stream Plugin», documentación de la versión 4.4: <https://www.rabbitmq.com/docs/streams>, <https://www.rabbitmq.com/docs/stream>; «RabbitMQ 3.11 Feature Preview: Super Streams» y «Single Active Consumer for Streams», blog, julio de 2022: <https://www.rabbitmq.com/blog/2022/07/13/rabbitmq-3-11-feature-preview-super-streams>, <https://www.rabbitmq.com/blog/2022/07/05/rabbitmq-3-11-feature-preview-single-active-consumer-for-streams>
- **[FQ]** RabbitMQ, cliente Java de *streams*, documentación de la versión 1.13.2: <https://rabbitmq.github.io/rabbitmq-stream-java-client/stable/htmlsingle/>. Las secciones de creación de *super streams* y de filtrado se vieron solo por resumen
- **[FR]** Spring AMQP, «Using the RabbitMQ Stream Plugin», versión 4.2.0: <https://docs.spring.io/spring-amqp/reference/stream.html>
- **[FS]** ClickHouse, documentación del motor de tablas RabbitMQ: <https://clickhouse.com/docs/engines/table-engines/integrations/rabbitmq>
- **[FT]** Apache Kafka, «Streams DSL» y «Design», documentación de la versión 4.1: <https://kafka.apache.org/41/streams/developer-guide/dsl-api/>, <https://kafka.apache.org/41/design/design/>
- **[FU]** SeaweedFS, wiki del repositorio, «Replication» y «Amazon S3 API»: <https://github.com/seaweedfs/seaweedfs/wiki/Replication>, <https://github.com/seaweedfs/seaweedfs/wiki/Amazon-S3-API>
- **[FV]** rasn y rasn-its en crates.io, versión 0.30.0: <https://crates.io/api/v1/crates/rasn-its>, <https://crates.io/api/v1/crates/rasn>; licencias del repositorio: <https://github.com/librasn/rasn/blob/main/LICENCE-MIT>, <https://github.com/librasn/rasn/blob/main/LICENCE-APACHE>; tipos de IEEE 1609.2-2022: <https://github.com/librasn/rasn/blob/main/standards/its/src/ieee1609dot2/base_types.rs>
- **[FW]** Abel C. H. Chen, «Comparison of Credential Management Systems Based on the Standards of IEEE, ETSI, and YD/T 3957-2021», arXiv:2603.03376, 2026, secc. II y VII: <https://arxiv.org/abs/2603.03376>
- **[FX]** Certicom Research, *SEC 4: Elliptic Curve Qu-Vanstone Implicit Certificate Scheme (ECQV)*, versión 1.0, 24/1/2013, secc. 3.5: <https://www.secg.org/sec4-1.0.pdf>
- **[FY]** RustCrypto, README de p256, p384 y ecdsa: <https://github.com/RustCrypto/elliptic-curves/blob/master/p256/README.md>, <https://github.com/RustCrypto/elliptic-curves/blob/master/p384/README.md>, <https://github.com/RustCrypto/signatures/blob/master/ecdsa/README.md>; aviso de diciembre de 2026, *commit* del 5/12/2026: <https://github.com/RustCrypto/elliptic-curves/commit/fd484475>
- **[FZ]** aws-lc-rs, versión 1.19.0: README: <https://github.com/aws/aws-lc-rs/blob/main/README.md>, README de aws-lc-fips-sys: <https://github.com/aws/aws-lc-rs/blob/main/aws-lc-fips-sys/README.md>, algoritmos de verificación: <https://github.com/aws/aws-lc-rs/blob/main/aws-lc-rs/src/signature.rs>, y crates.io: <https://crates.io/api/v1/crates/aws-lc-rs>
- **[GA]** Anthropic y OpenAI, declaración conjunta, 5/12/2026: <https://www.anthropic.com/news/joint-statement-cryptography>; Let's Encrypt, 3/12/2026: <https://letsencrypt.org/2026/12/03/crypto-algorithms>; Cloudflare, «Project Quantum Leap», 3/12/2026: <https://blog.cloudflare.com/project-quantum-leap/>. NSA, comunicado «NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems», 2/12/2026, leído en el navegador: <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/>. El aviso en PDF, «Immediate Actions to Push Toward Post-Quantum», no se leyó: <https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF>
- **[GB]** Uptime Institute, «Tier Classification System»: <https://uptimeinstitute.com/tiers>; Kevin Heslin, Uptime Institute Journal, 18/6/2014, sobre el diseño del sistema de combustible: <https://journal.uptimeinstitute.com/fuel-system-design-reliability/>. El texto del estándar «Tier Standard: Topology» no se pudo leer: la página solo muestra el resumen.
- **[GC]** Uptime Institute Intelligence, «Annual outage analysis 2025», 2/5/2025: <https://intelligence.uptimeinstitute.com/resource/annual-outage-analysis-2025>; «Annual outage analysis 2026», 11/5/2026: <https://intelligence.uptimeinstitute.com/resource/annual-outage-analysis-2026>. Solo los hallazgos principales; los informes completos son pagos.
- **[GD]** OVHcloud, «Información actualizada sobre la situación en Estrasburgo», actualización del 23/4/2021: <https://corporate.ovhcloud.com/es/newsroom/news/informations-site-strasbourg/>; Data Center Knowledge, «Fire Has Destroyed OVH's Strasbourg Data Center (SBG2)», 10/3/2021: <https://www.datacenterknowledge.com/uptime/fire-has-destroyed-ovh-s-strasbourg-data-center-sbg2->; The Register, 10/3/2021: <https://www.theregister.com/2021/03/10/ovh_strasbourg_fire/>
- **[GE]** La Nación, «Cortes de luz: ya se restableció el 89% del servicio en todo el país», 16/6/2019: <https://www.lanacion.com.ar/economia/corte-luz-cuantas-usuarios-se-vieron-afectados-nid2258557>; iProfesional, «Se restableció el 100% de la luz luego del sorpresivo colapso y una crisis que duró 15 horas», 16/6/2019: <https://www.iprofesional.com/actualidad/294104-cambiemos-campana-corrupcion-Se-restablecio-el-100-de-la-luz-del-colapso-y-una-crisis-de-15-horas>
- **[GF]** Gitea, documentación de la versión 28: ramas protegidas, <https://docs.gitea.com/usage/access-control/protected-branches>; CODEOWNERS, <https://docs.gitea.com/usage/code-owners>; Gitea Actions, <https://docs.gitea.com/usage/actions/overview>; archivo `LICENSE`, <https://raw.githubusercontent.com/go-gitea/gitea/main/LICENSE>; y página de Gitea Enterprise, <https://about.gitea.com/products/gitea-enterprise/>
- **[GG]** OpenBao, «PKI secrets engine - considerations», sección sobre la renovación automática: <https://openbao.org/docs/secrets/pki/considerations/>; y «OpenBao at FOSDEM 25», 12/2/2025: <https://github.com/openbao/openbao/blob/main/website/content/blog/2025-02-12-cipherboy-fosdem-25-talk.md>

No se pudieron leer: TRL, informe LR1014 (<https://www.trl.co.uk/uploads/trl/documents/LR1014.pdf>, escaneo sin texto), y NCHRP Synthesis 403, «Adaptive Traffic Control Systems: Domestic and Foreign State of Practice» (National Academies Press, bloquea la lectura automática).
