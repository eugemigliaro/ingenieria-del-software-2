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

Todos salen de resúmenes de búsqueda; ninguna nota se leyó completa.

| Dato | Valor | Fuente |
|---|---|---|
| Cruces semaforizados | Entre 3.836 y unos 3.900 | [K]; [L] |
| Semáforos | 23.609 vehiculares y 16.848 peatonales | Nota de prensa sin enlace verificado |
| Cruces centralizados | Cerca del 80 %, monitoreados en tiempo real desde el Centro de Gestión de la Movilidad | [K] |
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
- **Hoy la pérdida de conexión deja al centro a ciegas.** El manual de la sala de operaciones del Centro de Monitoreo y Gestión de la Movilidad dice que la falla típica es la de comunicación: el centro pierde la conexión con el equipo de la calle y no sabe si el semáforo está apagado o funcionando, así que lo valida con cámaras o agentes. [P, p. 17]
- **Solo algunos cruces tienen UPS.** Ante un corte de luz, el manual no manda agentes a los «semáforos críticos con UPS». [P, p. 14] Si más del 20 % de los semáforos figura sin conexión, se trata como un posible corte de luz. [P, p. 38]

### Tecnologías de red

| Tema | Qué se verificó | Fuente |
|---|---|---|
| Protección de anillo | ERPS es la recomendación ITU-T G.8032. Busca proteger y recuperar el tráfico Ethernet de un anillo en menos de 50 ms. Un anillo necesita al menos tres nodos; la versión 2 admite varios anillos encadenados. La cifra de 50 ms sale de Wikipedia: la sección de desempeño de la recomendación no se pudo leer | [Q]; [R] |
| NTCIP 1202 | Define los datos que un centro intercambia con un controlador actuado, en formato SNMP. La versión 3 es de 2019; la 4 pasa a SNMPv3 y abandona SNMPv1, y estaba en votación. La desarrollan ITE, AASHTO y NEMA, de Estados Unidos | [S] |
| OCIT-O | Interfaz entre el centro y los equipos de campo, usada sobre todo en Alemania, Austria y Suiza. La mantiene un consorcio de fabricantes y no siguió un proceso abierto de estandarización (resumen) | [T] |
| UTMC | Programa británico que estandariza datos compartidos entre sistemas de tránsito. Wikipedia no le atribuye una interfaz con los controladores | [U] |
| APN privado | Claro Argentina lo ofrece como una «red privada construida sobre la red de Claro» para comunicación entre máquinas, en un caso de 2024. No se verificó la oferta de los demás operadores | [V] |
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

- **Relojes GPS en controladores.** Un programa del Área de la Bahía de San Francisco instaló relojes GPS en 50 semáforos, para que los controladores sincronizaran sus relojes y cambiaran de plan al mismo tiempo. (resumen) [AM] Otras fuentes de hora conocidas son la frecuencia de la red eléctrica y la corrección periódica desde el nivel regional, en SCATS. [H]; [C]
- **El reloj por satélite tiene amenazas propias.** El Departamento de Seguridad Nacional de Estados Unidos recomienda cuatro prácticas para los usos críticos de esa hora. [AI, pp. 13-14]
  - Tener una capacidad de *holdover*: un reloj local que sostenga la hora mientras falta la señal.
  - Combinar fuentes distintas, para sobrevivir a la falla de cualquiera de ellas y detectar manipulaciones.
  - Usar señales modernas y varias frecuencias, que resisten mejor la interferencia y la falsificación (*spoofing*).
  - Usar antenas que bloqueen lo que llega desde el horizonte, porque la interferencia y la falsificación suelen emitirse desde el suelo.
- **Deriva de un reloj local. Conocimiento general:** un cristal de cuarzo común tiene una tolerancia del orden de ±20 ppm, unos 1,7 s por día. Un oscilador compensado en temperatura (TCXO) ronda ±1 ppm, menos de 0,1 s por día.

### Energía

- **Respaldo de batería en semáforos.** Según el manual de semáforos de Texas, una intersección con lámparas LED consume de 400 a 600 W y cuatro baterías de 12 V la sostienen de cuatro a seis horas. Para tener respaldo, la intersección tiene que ser LED. [AJ]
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

### Qué se puede tomar para el informe

Todo este apartado es **inferencia**.

1. **Un sitio en cada distribuidora.** Los cortes masivos de CABA suelen afectar a una sola distribuidora [AL]; [AU]. Si cada sitio del centro está en la zona de una distribuidora distinta, un mismo corte no los apaga a los dos.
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
- **Mosquitto.** La versión *open source* es de un solo nodo y no tiene clustering ni conmutación automática. Un mantenedor dijo en la lista de desarrollo que no había planes de sumarlo. El clustering está en la edición Pro, paga, de Cedalo. (resumen) [BA]; [BB]
- **VerneMQ.** Soporta MQTT 5.0. Los binarios y las imágenes oficiales tienen una licencia propia, que exige una cuota anual para uso comercial; el código tendría licencia Apache 2.0, sin confirmar. Su cluster no tiene líder, y durante una partición se configura qué operaciones se permiten. (resumen) [BC]; [BD]

### Bus interno

- **Kafka en dos sitios.** Un cluster repartido entre centros de datos necesita al menos tres ubicaciones, porque el quórum de metadatos exige mayoría estricta. En la disposición de dos sitios y medio, los nodos con datos están en dos sitios, y el tercero aloja solo un controlador KRaft que vota y no maneja datos. [BE]
- **Qué garantiza esa disposición.** Permite escrituras sincronizadas en los dos sitios y tolera la caída de uno para las lecturas. Su desventaja: si se exige esa durabilidad, las escrituras no se admiten después de que cae un sitio con nodos de datos. [BE]
- **Configuración.** Hay que repartir las réplicas entre los sitios, con la opción que indica en qué sitio está cada nodo; que los productores esperen la confirmación de todas las réplicas en sincronía; y fijar el mínimo de réplicas en sincronía de cada tópico. [BE]
- **Latencia.** La fuente recomienda, como máximo, 50 ms entre sitios. [BE]
- **KRaft.** Desde la versión 4.0, Kafka no usa ZooKeeper: los controladores forman su propio quórum de metadatos. (resumen) [BH]
- **Grupos de consumidores.** El consumidor confirma hasta dónde leyó cada partición, y puede retomar desde ahí después de un reinicio. (resumen) [BH]
- **Proxy MQTT de Confluent.** Permite que clientes MQTT 3.1.1 publiquen directo en Kafka. Está marcado como obsoleto desde Confluent Platform 7.9 y se va a retirar, y Confluent recomienda usar un broker MQTT con conectores. [BF] Figura entre los componentes de la licencia comercial de Confluent. (resumen) [BG]
- **Kafka en la materia.** La clase lo da como tecnología típica del procesamiento de flujos de eventos. [CL08-P, p. 54]

### Base transaccional

- **Patroni en varios centros de datos.** Para tolerar sola la caída de un sitio, la documentación pide un cluster de etcd, ZooKeeper o Consul de al menos tres nodos, uno por zona, y en cantidad impar. Pide además al menos dos nodos de PostgreSQL en centros de datos distintos y activar el modo sincrónico. (resumen) [BI]
- **Solo dos sitios.** La misma página desaconseja estirar un cluster entre dos sitios: recomienda un cluster de reserva en el segundo, con relevo manual, porque el segundo sitio no puede saber el estado del primero. (resumen) [BI]
- **Modo sincrónico.** Si no hay una réplica adecuada, el primario sigue aceptando escrituras, pero no garantiza que se repliquen. El modo estricto impide desactivar la replicación sincrónica: el primario bloquea todas las escrituras hasta que vuelve una réplica. Aun en modo estricto se pueden perder transacciones en un caso límite. (resumen) [BJ]
- **CockroachDB.** El 18/11/2024, con la versión 24.3, Cockroach Labs retiró la edición Core y dejó una sola licencia, la «CockroachDB Software License». Es gratuita para individuos y para empresas de menos de 10 millones de dólares de ingresos anuales. El código queda disponible, pero no es *open source*. (resumen) [BK]
- **YugabyteDB.** El repositorio combina dos licencias. La base se distribuye bajo Apache 2.0; los binarios con `-managed` en el nombre, que sirven para dar un servicio gestionado, van bajo Polyform Free Trial. (resumen) [BL]
- **Árbitro de Galera.** `garbd` vota en el quórum y no guarda datos ni atiende clientes. Sí recibe el mismo tráfico de replicación que los nodos con datos, así que su conexión hay que protegerla igual. (resumen) [BM]
- **En la materia.** Primario–secundario es el modelo más soportado, y los secundarios eligen un nuevo primario si el primero falla [JC05, p. 16]. Primario–primario sirve para escalar escrituras [JC05, p. 18], suele tener requisitos adicionales y su costo de sincronización crece con el cuadrado de los nodos [JC05, p. 19]. Ejecutar lógica dentro de la base es una práctica en desuso [JC05, p. 8].

### Base de telemetría

- **TimescaleDB.** Tiene dos ediciones. La Apache 2 es *open source*. La Community está bajo la licencia propia de la empresa (TSL), y es la que trae la compresión nativa y los agregados continuos. Usarla por cuenta propia es gratis; la licencia impide ofrecerla como servicio. (resumen) [BN]
- **InfluxDB 3.** La edición Core tiene licencia MIT o Apache 2.0, pero es de un solo nodo. La alta disponibilidad, con varios nodos, está en la edición Enterprise, que es comercial. (resumen) [BO]
- **Licencia de ClickHouse.** Es *open source* desde 2016, con licencia Apache 2.0. (resumen) [BR]
- **Replicación de ClickHouse.** Por defecto, una inserción espera la confirmación de una sola réplica; si esa réplica desaparece antes de propagar los datos, se pierden. Una opción hace esperar a más réplicas. Los bloques repetidos se descartan por su identificador, sin importar a qué réplica llegue el reintento. La documentación dice que duplicar datos entre centros de datos es el propósito principal de la replicación. (resumen) [BP]
- **Motor de tablas Kafka.** Entrega al menos una vez, así que puede haber repetidos. El consumo lo impulsa una vista materializada, que lee del tópico en segundo plano. La documentación advierte que las filas leídas se pueden perder si el servidor cae antes de escribirlas a disco, y recomienda forzar la escritura en la tabla de destino. (resumen) [BQ]
- **ClickHouse Keeper.** Coordina la replicación y usa Raft. Con tres nodos sigue funcionando si cae uno. Se recomienda instalarlo en servidores dedicados, y poner cada nodo en un dominio de falla distinto: con solo dos dominios, ninguna ubicación garantiza el quórum. (resumen) [BS]
- **En la materia.** Las bases de uso analítico guardan grandes volúmenes históricos, solo reciben agregados de filas y precalculan agregaciones [JC05, p. 10]. Las bases columnares guardan los datos por columna: aceleran las búsquedas y las proyecciones sobre pocas columnas, y dificultan las escrituras y las consultas de muchas columnas [JC05, p. 32].

### Almacenamiento de objetos

- **MinIO.** En 2025 quitó la consola de administración de la edición comunitaria; para recuperarla hay que pasar a la edición paga. (resumen) [BT] Después dejó de publicar binarios e imágenes, en diciembre de 2025 pasó a modo de mantenimiento y en 2026 el repositorio se archivó. Las fuentes no coinciden en la fecha del archivado. El código sigue bajo AGPL 3.0, sin parches de seguridad. (resumen) [BU]
- **Ceph en dos sitios.** El modo extendido exige que los discos de datos estén en exactamente dos sitios. Describe dos monitores por sitio y uno de desempate en un tercero, que no guarda datos y al que los discos no se conectan; puede tener más latencia que la que hay entre los sitios. Si cae un sitio entero, el otro sigue atendiendo en modo degradado. Si se corta el enlace y los dos siguen en pie, el monitor de desempate elige el mejor conectado, y el otro deja de atender. Recomienda discos de estado sólido, porque la recuperación con discos mecánicos puede tardar mucho. (resumen) [BV]
- **Bloqueo de objetos en Ceph.** La puerta de objetos implementa el bloqueo de objetos de S3: protege un objeto contra el borrado y la sobrescritura, con un modo que usuarios con permiso especial pueden levantar y otro que no. (resumen) [BW]
- **API de S3 en Ceph.** La tabla de funciones marca como soportados el ciclo de vida de los *buckets*, las políticas de acceso, el versionado y las URL prefirmadas, y tiene una sección de cifrado del lado del servidor. (resumen) [BX]
- **Garage.** Está diseñado para nodos en lugares físicos distintos. Su documentación dice que no soporta versionado, y que las operaciones de ciclo de vida dependen de él. Varios resultados son de 2021 y 2022. (resumen) [BY]
- **SeaweedFS.** Tiene licencia Apache 2.0 y replicación asincrónica entre clusters, en uno o dos sentidos. Listados de terceros le atribuyen bloqueo de objetos y reglas de ciclo de vida; no se encontró una página oficial que lo confirme. Tiene una edición paga cuyo alcance no se pudo precisar. (resumen) [BZ]

### Plataforma de despliegue

Verificación del 9/12, toda por resumen de búsqueda.

- **RKE2.** Es una distribución de Kubernetes conforme, de Rancher (SUSE). Su guía de endurecimiento dice que está pensada para estar endurecida por defecto y pasar la mayoría de los controles del estándar CIS sin cambios; algunos, como los permisos del directorio de datos de etcd, requieren pasos manuales. Un perfil de configuración activa el modo endurecido. etcd corre como un *pod* estático con su propio usuario. (resumen) [CA]
- **Licencia de RKE2.** Los índices de paquetes de Go y de proyectos de GitHub la dan como Apache 2.0. No se leyó el archivo de licencia del repositorio. (resumen) [CF]
- **Nomad.** El 10/8/2023 HashiCorp anunció que sus productos, Nomad incluido, pasaban de la licencia MPL 2.0 a la Business Source License 1.1, que es de código disponible y no *open source*. El archivo de licencia de Nomad la aplica desde la versión 1.7.0. (resumen) [CB]
- **Varios servidores de PostgreSQL en una conexión.** El cliente de PostgreSQL (libpq) prueba en orden las direcciones de una lista hasta que una responde. Con `target_session_attrs=read-write`, descarta las que no aceptan escrituras, así que solo se conecta al primario. Una discusión de 2026 en la lista de desarrollo señala que, si un mismo nombre resuelve a varias direcciones, hoy no las prueba todas: conviene listar un nombre por servidor. (resumen) [CC]
- **etcd entre sitios.** Red Hat recomienda que el sitio árbitro de un plano de control repartido esté a menos de 10 ms de ida y vuelta, discos dedicados de baja latencia para etcd y no compartirlos con otras cargas pesadas. Tres miembros son el mínimo para alta disponibilidad, y cada miembro más suma latencia a las escrituras. (resumen) [CD]
- **Argo CD.** El proyecto Argo se graduó en la CNCF el 6/12/2022. Argo CD despliega aplicaciones en Kubernetes con el enfoque GitOps: el repositorio Git es la fuente única de verdad, y escala a cientos de clusters. La licencia no apareció en lo consultado. (resumen) [CE]
- **En la materia.** Los patrones de infraestructura de microservicios van de la máquina física a la virtual, el contenedor y *serverless* [JC06, p. 39]. Kubernetes simplifica la gestión de los contenedores: administra los recursos como si fueran una sola máquina, decide dónde ejecuta cada contenedor y asegura que corra siempre la cantidad deseada de instancias [JC06, p. 43].

### Esquina

Verificación del 9/12, toda por resumen de búsqueda.

- **Controlador ATC.** La norma ATC 5201 pone el cómputo en una placa chica, la «placa motor», con procesador, memoria y Linux, que se enchufa en un módulo que da la energía y las entradas y salidas. La versión publicada es la v06A, y hay una revisión v06B en curso. (resumen) [CG] Econolite y Swarco venden controladores que cumplen la norma, con Linux en la placa motor. (resumen) [CI]
- **Interfaz de programación ATC 5401.** Se ubica entre las aplicaciones y el sistema operativo del controlador. Con ella, una aplicación corre en cualquier controlador ATC, sin importar el fabricante, y puede ser de un proveedor distinto del que hizo el equipo. Desde la versión 2 admite varias aplicaciones a la vez, que comparten el panel y las entradas y salidas. Define funciones en lenguaje C, y tiene una suite de validación para comprobar que una implementación cumple la norma. La versión 1 se aprobó en 2007. (resumen) [CH]
- **RAUC.** Gestiona las actualizaciones de sistemas Linux embebidos. Después de arrancar una versión nueva y comprobar que funciona, la marca como buena y reinicia el contador de intentos del cargador de arranque; si no se marca, el cargador vuelve a la anterior. Soporta U-Boot, GRUB, Barebox y UEFI. Una presentación de 2021 le da licencia LGPL 2.1. (resumen) [CJ]
- **Cola de Mosquitto mientras el puente está desconectado.** Guarda los mensajes de un puente caído, pero la cola está limitada por la memoria y por un máximo de mensajes, que por defecto es 100; lo que pasa ese máximo se descarta. La persistencia en disco de la cola aparece en la documentación de Cedalo, la empresa detrás de Mosquitto, ligada a un complemento y a una licencia. (resumen) [CK]
- **Ultralytics YOLO.** Se distribuye con licencia AGPL 3.0 o con una licencia comercial paga. La AGPL alcanza también a los modelos entrenados con su código, aunque se exporten a ONNX u OpenVINO. (resumen) [CL]

### Lenguajes del centro

Verificación del 9/12, toda por resumen de búsqueda.

- **Kafka Streams.** Es una biblioteca cliente de Java para construir aplicaciones y microservicios que leen y escriben en Kafka. Sus aplicaciones corren como programas Java comunes, sin un cluster de procesamiento aparte. Hay una envoltura opcional para Scala. (resumen) [CP]
- **Spring Boot 4.** La versión 4.0 necesita Java 17 o posterior y es compatible hasta Java 25. Spring recomienda usar en producción la última versión de Java con soporte extendido (LTS). (resumen) [CM]
- **Java 25 y el JDK de Oracle.** Java 25 es la versión LTS desde el 16/9/2025. Las actualizaciones del JDK 21 de Oracle publicadas después de septiembre de 2026 pasan a la licencia OTN, que exige una suscripción paga para uso comercial en producción. Las del JDK 25 siguen con la licencia gratuita NFTC hasta septiembre de 2028. (resumen) [CN]
- **Eclipse Temurin.** Sus binarios de OpenJDK son gratuitos para siempre, con licencia GPL 2.0 con la excepción de *classpath*, y cada versión pasa una suite de calidad antes de considerarse lista para producción. (resumen) [CO]
- **Protocol Buffers en Rust.** prost genera código Rust a partir de archivos proto2 y proto3. Un listado lo describe con mantenimiento pasivo. (resumen) [CQ]
- **MapLibre GL JS.** Es un *fork* comunitario de Mapbox GL JS, que nació cuando Mapbox pasó a una licencia que no es *open source*, en diciembre de 2020. Tiene licencia BSD de tres cláusulas. (resumen) [CR]
- **En la materia.** La clase da a Django y Spring Framework como ejemplos de aplicaciones web típicas organizadas en capas. En la misma página, describe Kafka como *pipes and filters*: los servicios que procesan flujos leen un mensaje, lo validan, transforman, enriquecen o filtran, y escriben el resultado; los tópicos son los *pipes* [CL08-P, p. 33]. La resolución de ejemplo usó Java con Spring Batch [RES-FINAL-2026-07-2E].

### Video a pedido

Verificación del 9/12, toda por resumen de búsqueda.

- **MediaMTX.** Es un servidor de video que recibe y entrega por varios protocolos, entre ellos SRT y WebRTC. Los clientes WebRTC publican con WHIP y leen con WHEP. Puede delegar la autorización en una dirección HTTP: le envía el protocolo, el identificador del flujo, la consulta y si la acción es leer o publicar, y acepta solo si la respuesta es 20x. Listados de paquetes y espejos del repositorio le dan licencia MIT; no se leyó el archivo de licencia oficial. (resumen) [CS]
- **SRT.** Haivision lo liberó como *open source* en 2017, y la biblioteca de referencia tiene licencia MPL 2.0 (resumen) [CT]; [CU]. Cifra con AES de 128 a 256 bits, en modo contador. Recupera los paquetes perdidos por retransmisión (ARQ), pero solo durante la ventana de latencia que configura la aplicación, que por defecto es de 120 ms. Se presentó a la IETF como borrador en 2020 (resumen) [CV]
- **Modos de conexión.** La SRT Alliance dice que cualquier extremo puede ser emisor, receptor o encuentro (*rendezvous*). No se confirmó en lo consultado la terminología de llamador y oyente. (resumen) [CU]

### Observabilidad, identidad y secretos

Verificación del 9/12, toda por resumen de búsqueda.

- **OpenBao.** Salió de Vault 1.14, la última versión con licencia MPL 2.0, después de que HashiCorp pasara Vault a la Business Source License en agosto de 2023. Sigue con licencia MPL 2.0 y mantiene la compatibilidad con la API de Vault en muchos usos. Lo gobierna la Linux Foundation, dentro de la OpenSSF desde 2025; las fuentes no coinciden en el mes. (resumen) [CW]
- **Grafana, Loki y Tempo.** El 20/4/2021 Grafana Labs anunció que pasaban de Apache 2.0 a AGPL 3.0, desde Grafana 8 y Tempo 0.7. Eligió la AGPL, y no la SSPL, porque la SSPL no es una licencia *open source* aprobada. Los complementos, los agentes y algunas bibliotecas siguieron con Apache 2.0. (resumen) [CX]
- **Keycloak.** Entró a la CNCF el 10/4/2023, en nivel de incubación. Tiene licencia Apache 2.0, soporta OpenID Connect, OAuth 2.0 y SAML 2.0, autenticación de varios factores y federación con LDAP y Active Directory. (resumen) [CY]
- **cert-manager.** Se graduó en la CNCF el 12/11/2024. Automatiza la emisión y la renovación de certificados X.509 para las cargas de Kubernetes, y admite emisores externos como Vault. La documentación de HashiCorp describe otra integración, la de su Vault Secrets Operator, que exige Vault Enterprise; no se confirmó que el emisor propio de cert-manager funcione con OpenBao. (resumen) [CZ]
- **OpenTelemetry.** Se graduó en la CNCF el 21/5/2026. Es un proyecto *open source* y neutral respecto de los proveedores, que estandariza la recolección, el procesamiento y la exportación de métricas, registros y trazas, y funciona junto a Prometheus. (resumen) [DA]
- **Prometheus.** Fue el segundo proyecto graduado de la CNCF, en 2018, después de Kubernetes. No se confirmó su licencia en lo consultado. (resumen) [DB]

### Variante de radio V2X

Verificación del 9/12, toda por resumen de búsqueda. Completa lo que ya decía la sección [Espectro](#espectro) sobre la FCC [AF].

- **Unidad de vía de modo dual.** La RIS-9260 de Kapsch admite hasta tres radios de 5,9 GHz, dos 802.11p y una C-V2X (LTE-V2X), que se activan por configuración y pueden funcionar a la vez. Soporta los estándares ETSI ITS-G5, IEEE WAVE y SAE J2735. En 2020 Kapsch la presentó a la certificación de doble uso de OmniAir. (resumen) [DC]
- **Despliegue dual.** Más de 100 RIS-9260 funcionan en las 90 millas del corredor I-70 de Colorado, que Kapsch presenta como el primer despliegue del mundo con unidades de vía duales DSRC y C-V2X. La fuente es el propio fabricante. (resumen) [DD]
- **Brasil.** Anatel reservó 60 MHz en la banda de 5,9 GHz para aplicaciones vehiculares, y el país sigue la tendencia mundial y apuesta a C-V2X. (resumen) [DE] Un informe de la UIT de 2023 lista para Brasil la banda de 5.855 a 5.925 MHz, 70 MHz, para comunicaciones entre vehículos y con la infraestructura, con despliegues a partir de una norma técnica revisada. Las cifras de las dos fuentes no coinciden. (resumen) [DF]
- **Unión Europea.** En 2019 el Parlamento y los embajadores del Consejo rechazaron el acto delegado de C-ITS, que se apoyaba en ITS-G5. Volkswagen y Renault apoyaban ITS-G5; BMW, Daimler y Ford, C-V2X. La banda europea de 5,9 GHz quedó atribuida al transporte sin especificar la tecnología, por neutralidad tecnológica. No se encontró una decisión de 2025 o 2026. (resumen) [DG]
- **Las dos variantes no se entienden entre sí,** aunque comparten la banda. (resumen) [DG]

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
- **Kyverno.** Licencia Apache 2.0. Una regla de verificación de imágenes acepta como atestiguante una clave pública de cosign, y por defecto exige que cada imagen esté verificada. La página leída no muestra cómo se configura el bloqueo, y la documentación marca el tipo de política usado como obsoleto, con tipos nuevos para la validación de imágenes. El controlador de políticas de Sigstore, que cumple la misma función, también es Apache 2.0. [DO]
- **SUMO.** Licencia Eclipse Public License 2.0. TraCI es su interfaz de control por TCP; tiene cliente de Python, incluido en SUMO y en PyPI, y libtraci con enlaces para C++ y Java. libsumo integra SUMO en el mismo proceso y es mucho más rápido. [DP]
- **Alertmanager.** Licencia Apache 2.0. [DQ]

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

- Abrir y verificar cada fuente antes de citarla, sobre todo las marcadas con «(resumen)».
- Conseguir una copia legible de LR1014 y de NCHRP 403, que son las referencias primarias.
- Buscar la fuente oficial del Gobierno de la Ciudad para la cantidad de cruces y el porcentaje centralizado.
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
- **[T]** ARC-IT, «EU: OCIT-O Signal Control»: <https://arc-it.net/arc-it/html/comm/solution18450.html> (rechazó la lectura; se usó el resumen de búsqueda)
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
- **[AM]** USDOT, ITS Knowledge Resources, registro 2017-SC00383, sobre relojes GPS en semáforos del programa PASS: <https://www.itskrs.its.dot.gov/2017-sc00383> (rechazó la lectura; se usó el resumen de búsqueda)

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
- **[BA]** Lista `mosquitto-dev` de Eclipse, mensaje sobre clustering: <https://www.eclipse.org/lists/mosquitto-dev/msg03041.html> (se usó el resumen de búsqueda)
- **[BB]** Cedalo, comparación entre Mosquitto *open source* y Pro: <https://www.cedalo.com/documents/mosquitto-os-pro-feature-comparison.pdf> (se usó el resumen de búsqueda)
- **[BC]** VerneMQ, página de versiones en GitHub: <https://www.github.com/vernemq/vernemq/releases> (se usó el resumen de búsqueda)
- **[BD]** VerneMQ, documentación sobre particiones de red: <https://docs.vernemq.com/master/vernemq-clustering/netsplits> (se usó el resumen de búsqueda)
- **[BE]** Cloudera, «Kafka stretch clusters», documentación de Cloudera Runtime: <https://docs.cloudera.com/runtime/latest/kafka-overview/topics/kafka-overview-stretch-overview.html>
- **[BF]** Confluent, «MQTT Proxy for Confluent Platform», documentación de la versión 8.3: <https://docs.confluent.io/platform/8.3/kafka-mqtt/intro.html>
- **[BG]** Confluent, «Manage Confluent Platform Licenses»: <https://docs.confluent.io/platform/current/installation/license.html> (se usó el resumen de búsqueda)
- **[BH]** Apache Kafka, documentación de KRaft y de consumidores: <https://kafka.apache.org/44/operations/kraft/> (se usó el resumen de búsqueda)
- **[BI]** Patroni, «HA multi datacenter», documentación de la versión 4.1.5: <https://patroni.readthedocs.io/en/latest/ha_multi_dc.html> (se usó el resumen de búsqueda)
- **[BJ]** Patroni, «Replication modes», documentación de la versión 4.1.5: <https://patroni.readthedocs.io/en/latest/replication_modes.html> (se usó el resumen de búsqueda)
- **[BK]** Cockroach Labs, anuncio del cambio de licencia: <https://www.cockroachlabs.com/blog/enterprise-license-announcement/> (se usó el resumen de búsqueda)
- **[BL]** YugabyteDB, «Legal information»: <https://docs.yugabyte.com/stable/legal/> (se usó el resumen de búsqueda)
- **[BM]** MariaDB, «Galera Arbitrator Daemon (garbd)»: <https://mariadb.com/docs/galera-cluster/galera-management/configuration/galera-arbitrator-daemon-garbd> (se usó el resumen de búsqueda)
- **[BN]** Tiger Data, «TimescaleDB editions»: <https://www.tigerdata.com/docs/about/latest/timescaledb-editions> (se usó el resumen de búsqueda)
- **[BO]** InfluxData, «Which InfluxDB 3 should I use?»: <https://docs.influxdata.com/influxdb3/which-influxdb-3/> (se usó el resumen de búsqueda)
- **[BP]** ClickHouse, documentación de los motores de tablas replicadas: <https://clickhouse.com/docs/engines/table-engines/mergetree-family/replication> (se usó el resumen de búsqueda)
- **[BQ]** ClickHouse, documentación del motor de tablas Kafka: <https://clickhouse.com/docs/engines/table-engines/integrations/kafka> (se usó el resumen de búsqueda)
- **[BR]** ClickHouse, «What a difference 10 years of open source makes»: <https://clickhouse.com/blog/what-a-difference-10-years-of-open-source-makes> (se usó el resumen de búsqueda)
- **[BS]** ClickHouse, guía de ClickHouse Keeper: <https://clickhouse.com/docs/guides/sre/keeper/clickhouse-keeper> (se usó el resumen de búsqueda)
- **[BT]** Blocks and Files, «MinIO users complain after admin UI removed from Community Edition», 19/6/2025: <https://blocksandfiles.com/2025/06/19/minio-removes-management-features-from-basic-community-edition-object-storage-code/> (se usó el resumen de búsqueda)
- **[BU]** TT Lab Blog, «How MinIO Community Edition Ended», 17/7/2026: <https://ttlab.hopto.org/blog/2026-07-17-minio-archived-garage-seaweedfs-ceph-rgw?lang=en> (se usó el resumen de búsqueda; es un blog, hay que confirmarlo en el repositorio de MinIO)
- **[BV]** Ceph, «Stretch Clusters», documentación: <https://docs.ceph.com/en/latest/rados/operations/stretch-mode/> (se usó el resumen de búsqueda)
- **[BW]** Ceph, «Ceph Object Storage Deep Dive Series Part 3: Version and Object Lock»: <https://ceph.io/en/news/blog/2025/rgw-deep-dive-3/> (se usó el resumen de búsqueda)
- **[BX]** Ceph, «Ceph Object Gateway S3 API», documentación: <https://docs.ceph.com/en/latest/radosgw/s3/> (se usó el resumen de búsqueda)
- **[BY]** Garage, «S3 compatibility status»: <https://garagehq.deuxfleurs.fr/documentation/reference-manual/s3-compatibility/> (se usó el resumen de búsqueda)
- **[BZ]** SeaweedFS, README del repositorio: <https://github.com/seaweedfs/seaweedfs> (se usó el resumen de búsqueda)

Consultadas el 9/12/2026:

- **[CA]** RKE2, «CIS Hardening Guide»: <https://docs.rke2.io/security/hardening_guide> (se usó el resumen de búsqueda)
- **[CB]** HashiCorp, archivo `LICENSE` de Nomad 1.7.5: <https://raw.githubusercontent.com/hashicorp/nomad/v1.7.5/LICENSE>, y «HashiCorp Licensing FAQ»: <https://hashicorp.com/license-faq> (se usó el resumen de búsqueda)
- **[CC]** PostgreSQL, «Connection Strings», sección de varios servidores, documentación de libpq: <https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-MULTIPLE-HOSTS> (se usó el resumen de búsqueda, que citaba fuentes secundarias y la lista pgsql-hackers)
- **[CD]** Red Hat, «Recommended etcd practices», documentación de OpenShift Container Platform 4.20: <https://docs.redhat.com/en/documentation/openshift_container_platform/4.20/html/etcd/etcd-practices> (se usó el resumen de búsqueda)
- **[CE]** CNCF, «The Cloud Native Computing Foundation announces Argo has graduated», 6/12/2022: <https://cncf.io/announcements/2022/12/06/the-cloud-native-computing-foundation-announces-argo-has-graduated> (se usó el resumen de búsqueda)
- **[CF]** Rancher, repositorio `rke2`: <https://github.com/rancher/rke2> (se usó el resumen de búsqueda; la licencia sale de índices de terceros)
- **[CG]** ITE, «ATC Controller», página de la norma ATC 5201: <https://ite.org/technical-resources/standards/atc-controller> (se usó el resumen de búsqueda)
- **[CH]** ITE, «ATC API», página de la norma ATC 5401: <https://ite.org/technical-resources/standards/atc-api>, y USDOT, ficha de la norma: <https://www.standards.its.dot.gov/Factsheets/Factsheet/14> (se usó el resumen de búsqueda)
- **[CI]** Econolite, hoja de datos del ATC 2070LX, 2024: <https://econolite.com/wp-content/uploads/2024/10/ATC2070LX_datasheet_2024_digital.pdf>, y Swarco, «ATC FLeX Controller»: <https://swarco.com/products/traffic-light-controllers/atc-ex-controllers/atc-flexr-controller> (se usó el resumen de búsqueda)
- **[CJ]** RAUC, «Using RAUC», documentación: <https://rauc.readthedocs.io/en/stable/using.html>, y Bootlin, presentación sobre RAUC, 2021: <https://bootlin.com/pub/conferences/2021/lee/bouhara-rauc/bouhara-rauc.pdf> (se usó el resumen de búsqueda)
- **[CK]** Cedalo, «Mosquitto persistent queue», documentación de la versión 2.9: <https://docs.cedalo.com/mosquitto/2.9/broker/Mosquitto%20Manual/mosquitto-persistent-queue>, y lista `mosquitto-dev` de Eclipse: <https://www.eclipse.org/lists/mosquitto-dev/msg01424.html> (se usó el resumen de búsqueda)
- **[CL]** Ultralytics, «Licensing»: <https://www.ultralytics.com/licensing> (se usó el resumen de búsqueda)
- **[CM]** Spring, «System Requirements», documentación de Spring Boot 4.0: <https://docs.spring.io/spring-boot/4.0/system-requirements.html> (se usó el resumen de búsqueda)
- **[CN]** Oracle, «JDK 21 approaches end of permissive license»: <https://blogs.oracle.com/java/post/jdk-21-approaches-end-of-permissive-license>, y «Oracle Java SE Support Roadmap»: <https://oracle.com/java/technologies/java-se-support-roadmap.html> (se usó el resumen de búsqueda)
- **[CO]** Adoptium, «Frequently Asked Questions»: <https://adoptium.net/docs/faq/> (se usó el resumen de búsqueda)
- **[CP]** Apache Kafka, «Kafka Streams: Introduction», documentación de la versión 4.4: <https://kafka.apache.org/44/streams/_print/>, y Confluent, «Kafka Streams API for Confluent Platform»: <https://docs.confluent.io/platform/current/streams/introduction.html> (se usó el resumen de búsqueda)
- **[CQ]** prost, documentación en docs.rs: <https://docs.rs/crate/prost/latest> (se usó el resumen de búsqueda)
- **[CR]** MapLibre GL JS, README de la versión 6.16: <https://unpkg.com/maplibre-gl@6.16.0/README.md> (se usó el resumen de búsqueda)
- **[CS]** MediaMTX, repositorio: <https://github.com/bluenviron/mediamtx>, y README de la versión 1.12.3: <https://raw.githubusercontent.com/bluenviron/mediamtx/v1.12.3/README.md> (se usó el resumen de búsqueda)
- **[CT]** Haivision, «Introduction to SRT»: <https://doc.haivision.com/additional-resources/introduction-to-srt> (se usó el resumen de búsqueda)
- **[CU]** SRT Alliance, «Frequently Asked Questions»: <https://srtalliance.org/faq/> (se usó el resumen de búsqueda)
- **[CV]** M. P. Sharabayko y otros, «The SRT Protocol», borrador de la IETF: <https://datatracker.ietf.org/doc/html/draft-sharabayko-srt> (se usó el resumen de búsqueda)
- **[CW]** The New Stack, «Meet OpenBao, an Open Source Fork of HashiCorp Vault»: <https://thenewstack.io/meet-openbao-an-open-source-fork-of-hashicorp-vault/>; The Register, 8/12/2023: <https://www.theregister.com/2023/12/08/hashicorp_openbao_fork/>, y OpenBao: <https://openbao.org> (se usó el resumen de búsqueda)
- **[CX]** Grafana Labs, «Grafana, Loki, and Tempo will be relicensed to AGPLv3», 20/4/2021: <https://grafana.com/blog/2021/04/20/grafana-loki-tempo-relicensing-to-agplv3> (se usó el resumen de búsqueda)
- **[CY]** CNCF, «Keycloak joins CNCF as an incubating project», 11/4/2023: <https://cncf.io/blog/2023/04/11/keycloak-joins-cncf-as-an-incubating-project>, y página del proyecto: <https://www.cncf.io/projects/keycloak> (se usó el resumen de búsqueda)
- **[CZ]** cert-manager, anuncio de la graduación, 12/11/2024: <https://cert-manager.io/announcements/2024/11/12/cert-manager-graduation>, y HashiCorp, «Issue certificates with cert-manager»: <https://developer.hashicorp.com/vault/docs/deploy/kubernetes/vso/cert-manager> (se usó el resumen de búsqueda)
- **[DA]** CNCF, anuncio de la graduación de OpenTelemetry, 21/5/2026: <https://www.cncf.io/announcements/2026/05/21/cloud-native-computing-foundation-announces-opentelemetrys-graduation/>, y OpenTelemetry, «Prometheus and OpenTelemetry - Better Together»: <https://opentelemetry.io/blog/2024/prom-and-otel/> (se usó el resumen de búsqueda)
- **[DB]** O'Reilly, *Cloud Native Observability*, capítulo 4: <https://www.oreilly.com/library/view/cloud-native-observability/9781098158958/ch04.html> (se usó el resumen de búsqueda)
- **[DC]** Kapsch TrafficCom, hoja de datos de la RIS-9260: <https://www.kapsch.net/_Resources/Persistent/3d251a8445e0bf50093903ad70b3dbed34dec7e7/KTC-CVS_RIS-9260_DataSheet.pdf> (se usó el resumen de búsqueda)
- **[DD]** Kapsch TrafficCom, «DOT I-70 Mountain Corridor», proyecto de referencia: <https://www.kapsch.net/en/newsroom/reference-projects/dot-i-70-mountain-corridor> (se usó el resumen de búsqueda)
- **[DE]** Teletime, «V2X no Brasil: segurança, padronização e desafios da conectividade veicular», 27/11/2025: <https://teletime.com.br/27/11/2025/v2x-no-brasil-seguranca-padronizacao-e-desafios-da-conectividade-veicular/> (se usó el resumen de búsqueda)
- **[DF]** UIT-R, Informe M.2444-1, 2023: <https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-M.2444-1-2023-PDF-E.pdf> (se usó el resumen de búsqueda)
- **[DG]** GSMA, «EU Member States reject connected cars legislation after telecoms lobby»: <https://www.gsma.com/about-us/regions/europe/news/eu-member-states-reject-connected-cars-legislation-after-telecoms-lobby/>, y RCR Wireless, 23/4/2019: <https://www.rcrwireless.com/20190423/5g/wi-fi-edges-europes-fight-over-driving-tech> (se usó el resumen de búsqueda)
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

No se pudieron leer: TRL, informe LR1014 (<https://www.trl.co.uk/uploads/trl/documents/LR1014.pdf>, escaneo sin texto), y NCHRP Synthesis 403, «Adaptive Traffic Control Systems: Domestic and Foreign State of Practice» (National Academies Press, bloquea la lectura automática).
