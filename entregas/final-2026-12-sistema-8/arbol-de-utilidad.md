# Sistema 8: árbol de utilidad (borrador)

Borrador para la sección de atributos de calidad del informe final. Sistema 8: control centralizado de semáforos y tráfico urbano. [FINAL-2026-12-1, p. 3]

## Cómo leerlo

Sigue la estructura de la clase: raíz *Utility*, atributos de calidad, características que contribuyen a cada uno y escenarios como hojas. Cada hoja lleva el par **(importancia, dificultad)**. [CL09-P, p. 26] Acá se escribe A/M/B (alto, medio, bajo), que equivale al H/M/L de la diapositiva.

Los atributos siguen el orden acordado en la discusión del grupo. Tres criterios explican cómo se agruparon:

- **Seguridad** es un solo atributo. La definición de la clase cubre tanto las acciones maliciosas como las accidentales [CL07-P, p. 19], así que «no provocar accidentes» y «resistir ataques» quedan como dos características del mismo atributo.
- **Tolerancia a fallos y disponibilidad** van separadas, como en la clase 7. [CL07-P, p. 18] La consigna pide un comportamiento degradado ante fallas, no un porcentaje de tiempo en línea. El repaso de la clase 9 pone la tolerancia a fallos dentro de la disponibilidad [CL09-P, p. 22]; la defensa tiene que poder explicar por qué acá se separan.
- **Mantenibilidad** incluye la modificabilidad, como en el repaso de la clase 9: facilidad para cambiar, reparar o evolucionar el sistema. [CL09-P, p. 22]

**El orden y los pares (I, D) miden cosas distintas.** El orden de los atributos indica cuál prevalece cuando dos entran en conflicto: por ejemplo, si verificar la firma de un pedido de prioridad demora la respuesta, gana la seguridad. El par (I, D) califica cada escenario por separado. Por eso un atributo de la mitad inferior del orden puede tener hojas de importancia alta.

**Supuesto:** la consigna no da números. Todos los umbrales de las hojas son supuestos del grupo y hay que validarlos antes de entregar. Las métricas siguen las que propone la clase: SLO para disponibilidad; cantidad de fallas, MTBF y MTTR para confiabilidad y tolerancia a fallos; tiempo de respuesta para performance; *lead time for changes* y MTTR para mantenibilidad. [CL09-P, p. 17]

## Ciudad de referencia

**Supuesto del grupo (6/12/2026):** la «capital metropolitana» de la consigna es la Ciudad Autónoma de Buenos Aires (CABA). [FINAL-2026-12-1, p. 3] Los datos de la tabla son **conocimiento general** y hay que respaldarlos con una fuente pública antes de entregar.

| Dato | Valor supuesto | Escenarios donde pesa |
|---|---|---|
| Cruces semaforizados | Del orden de 4.000 | CON-1 y todo el dimensionamiento |
| Servicios de emergencia | SAME para las ambulancias y Bomberos de la Ciudad; se supone que cada servicio despacha desde su propia central | PER-2, DIS-3, INT-3, SEG-7 |
| Compras del Estado | Por licitación pública: cada compra de equipos puede ganarla un fabricante distinto | INT-1, INT-4 |
| Cortes de suministro eléctrico | Frecuentes en verano, por zonas y durante horas | TOL-6 |
| Carriles exclusivos de colectivos (Metrobus) | Candidatos a recibir prioridad más adelante | MAN-2 |

## Primeros niveles

```mermaid
graph LR
  U((Utility))
  U --> S[1. Seguridad]
  U --> T[2. Tolerancia a fallos]
  U --> P[3. Performance]
  U --> D[4. Disponibilidad]
  U --> I[5. Interoperabilidad]
  U --> C[6. Confiabilidad]
  U --> M[7. Mantenibilidad]
  S --> S1[Operación sin accidentes]
  S --> S2[Protección ante ataques]
  T --> T1[Pérdida de conexión con el centro]
  T --> T2[Fallas de sensores]
  T --> T3[Aislamiento entre componentes centrales]
  T --> T4[Corte de energía]
  P --> P1[Prioridad de emergencia]
  P --> P2[Control adaptativo]
  D --> D1[Servicio central de optimización]
  D --> D2[Recepción de recorridos de emergencia]
  D --> D3[Autoridad certificante de los vehículos]
  I --> I1[Sensores de distintos fabricantes]
  I --> I2[Sistemas externos]
  I --> I3[Controladores existentes]
  I --> I4[Vehículos de otras jurisdicciones]
  C --> C1[Controladores de campo]
  C --> C2[Datos de campo]
  M --> M1[Algoritmo de optimización]
  M --> M2[Reglas de prioridad]
  M --> M3[Software de los controladores]
```

## Hojas

### 1. Seguridad

| Característica | Id | Escenario | (I, D) |
|---|---|---|---|
| Operación sin accidentes | SEG-1 | El centro envía, por un error o por un ataque, un plan que pone en verde dos movimientos que se cruzan. El controlador lo rechaza antes de aplicarlo, sigue con el plan vigente y avisa al centro. Cero verdes en conflicto | (A, M) |
| Operación sin accidentes | SEG-2 | Falla el software del propio controlador y quedan encendidos dos verdes en conflicto. Un monitor de conflictos independiente pasa la esquina a amarillo intermitente en menos de 0,5 s | (A, B) |
| Operación sin accidentes | SEG-3 | Toda transición, incluida la de una prioridad de emergencia, puede cortar el «camine», pero nunca acorta el despeje peatonal, el amarillo ni el todo rojo configurados en la esquina. Cumple el 100 % de las transiciones | (A, B) |
| Operación sin accidentes | SEG-7 | Dos vehículos de emergencia piden paso a la misma esquina por accesos que se cruzan. La esquina resuelve con una regla de desempate fija: ambulancias y bomberos tienen el mismo nivel y gana el primer pedido válido; los colectivos van en un nivel inferior y siempre ceden. Nunca da los dos verdes, y el segundo vehículo pasa apenas termina el despeje del primero | (A, M) |
| Protección ante ataques | SEG-4 | Alguien transmite por radio un pedido de prioridad desde un equipo no autorizado, o graba un pedido válido y lo repite después. La esquina lo rechaza por firma inválida, por hora vencida o por una posición que no corresponde a sus accesos, y el centro recibe la alerta en menos de 1 min | (A, M) |
| Protección ante ataques | SEG-5 | Se compromete un gabinete. El atacante no alcanza otras esquinas ni el centro, obtiene a lo sumo los minutos de video del búfer, y la credencial de ese equipo se revoca en menos de 15 min | (A, A) |
| Protección ante ataques | SEG-6 | Una persona sin permiso, por ejemplo un operador que solo monitorea, intenta cambiar los tiempos de una esquina, forzar un corredor, ver un clip preservado o pedir el clip de una cámara. El sistema se lo deniega y registra el intento con su usuario, fecha y hora; todo acceso permitido al video también queda registrado | (A, B) |
| Protección ante ataques | SEG-8 | Un tercero inyecta reportes de navegación falsos que simulan una congestión. El optimizador los contrasta con las cámaras y los bucles de la zona, los descarta si no coinciden y no cambia los tiempos | (A, A) |
| Protección ante ataques | SEG-9 | Un vehículo, por ejemplo con un equipo robado, sigue pidiendo paso en la misma esquina. Ningún vehículo sostiene la prioridad en una esquina más de un tiempo máximo configurado; después, la esquina vuelve a su plan | (M, B) |
| Protección ante ataques | SEG-10 | Alguien falsifica la señal satelital en una zona. Cada esquina detecta el salto de hora o la diferencia con la hora del centro, pasa a su reloj local y avisa al centro | (M, M) |

**Conocimiento general:** el monitor de conflictos de SEG-2 es un dispositivo de hardware habitual en los controladores de semáforos, que actúa con independencia del software. Por eso SEG-2 tiene dificultad baja: se especifica y se compra, no se desarrolla. Los escenarios de operación sin accidentes no dependen de los de protección ante ataques: aunque un atacante tome el centro, la esquina no da verdes en conflicto.

**Inferencia:** el ajuste de los tiempos es automático, así que nadie publica planes a mano. Por eso SEG-6 protege lo que sí hacen las personas: configurar cada esquina, forzar corredores en casos puntuales y ver video. SEG-8 cubre el ataque que sale de esa automatización: engañar a los sensores en vez de entrar al sistema.

### 2. Tolerancia a fallos

| Característica | Id | Escenario | (I, D) |
|---|---|---|---|
| Pérdida de conexión con el centro | TOL-1 | Se corta el enlace de una esquina. Dentro del ciclo en curso pasa a ajustarse sola con sus bucles, sin pasar por amarillo intermitente ni cortar una fase | (A, A) |
| Pérdida de conexión con el centro | TOL-2 | Se cae el centro entero. Todas las esquinas siguen operando y las ondas verdes de las avenidas se mantienen sin límite de tiempo, con la hora satelital. Si además falta la señal satelital, el reloj local sostiene un desfasaje de menos de 1 s entre esquinas vecinas durante al menos 24 h | (A, M) |
| Pérdida de conexión con el centro | TOL-3 | Vuelve el enlace. La esquina retoma el plan central con una transición gradual de no más de 3 ciclos, sin saltos bruscos en los tiempos de verde | (M, M) |
| Pérdida de conexión con el centro | TOL-7 | Se cae el centro entero. Un vehículo de emergencia en servicio obtiene paso en cada esquina de su camino, con la cola despejada al llegar | (A, M) |
| Pérdida de conexión con el centro | TOL-8 | Se corta la fibra de un tramo. Sus esquinas pasan al enlace celular, y el centro no deja de ver su estado por más de 1 min | (M, M) |
| Fallas de sensores | TOL-4 | Falla un bucle o una cámara. La esquina lo detecta en menos de 5 min, también porque las dos fuentes dejan de coincidir, y el acceso sigue con la otra fuente; el plan horario fijo queda para cuando no queda ninguna. El centro sigue optimizando con las demás fuentes | (M, M) |
| Aislamiento entre componentes centrales | TOL-5 | El proveedor de reportes de navegación deja de responder o el módulo que los ingiere se satura. La optimización sigue con cámaras y bucles, y la prioridad de emergencia no se ve afectada | (A, M) |
| Corte de energía | TOL-6 | Se corta el suministro eléctrico de una zona. Cada esquina sigue operando con batería: de 4 a 6 h las críticas y 2 h el resto. Si la batería se agota, la esquina se apaga de forma ordenada; cuando vuelve la energía, arranca sola con una secuencia segura, la completa antes de atender un pedido de prioridad y retoma su plan sin que vaya una cuadrilla | (A, M) |

**Conocimiento general:** un oscilador de cuarzo común deriva del orden de 1 a 2 s por día. Por eso TOL-2 obliga a que cada esquina tenga una fuente de hora que no dependa del centro: la [decisión 9](decisiones.md#decisión-9-hora-y-energía) eligió un receptor satelital, con un reloj compensado en temperatura de respaldo. Las 24 h de TOL-2 y las autonomías de TOL-6 son supuestos a validar.

### 3. Performance

| Característica | Id | Escenario | (I, D) |
|---|---|---|---|
| Prioridad de emergencia | PER-1 | Un vehículo de emergencia en servicio pide paso a una esquina. La esquina lo detecta a unos 580 m en una avenida ancha e inicia la transición segura en menos de 2 s desde que recibe el pedido, de modo que el vehículo encuentra la cola despejada al llegar | (A, M) |
| Prioridad de emergencia | PER-2 | La central de despacho informa el recorrido de una ambulancia. El centro programa la onda verde de las esquinas de ese recorrido en menos de 5 s | (A, A) |
| Control adaptativo | PER-3 | Se detecta una congestión en una zona. El centro calcula la corrección en menos de 30 s y empieza a corregir el reparto y el desfase desde el ciclo siguiente, con ajustes de pocos segundos por ciclo, sin saltos bruscos | (M, M) |
| Control adaptativo | PER-4 | Un conteo de bucle está disponible para el optimizador en menos de 2 s desde que se mide, en el percentil 99 | (M, B) |

### 4. Disponibilidad

| Característica | Id | Escenario | (I, D) |
|---|---|---|---|
| Servicio central de optimización | DIS-1 | El servicio central de optimización cumple un SLO de 99,9 % mensual, unos 43 min de caída por mes | (A, M) |
| Servicio central de optimización | DIS-2 | Se cae un sitio entero, por ejemplo por un incendio o porque su grupo electrógeno no arranca durante un corte de luz. El otro sitio toma el control en menos de 5 min, sin perder los planes vigentes, y el testigo impide que manden los dos a la vez | (M, M) |
| Recepción de recorridos de emergencia | DIS-3 | La recepción de recorridos desde la central de despacho de emergencias cumple un SLO de 99,95 % mensual | (A, M) |
| Autoridad certificante de los vehículos | DIS-4 | La autoridad certificante queda fuera de servicio durante varias horas. Ningún vehículo pierde la prioridad, porque los certificados duran un día y se renuevan con anticipación | (A, B) |

**Trade-off:** la tolerancia a fallos de las esquinas permite pedirle al centro una disponibilidad moderada, y así bajar su costo. La concesión está en el umbral de DIS-1, 99,9 % en lugar de 99,99 %, y no en su importancia: sin el centro no hay descongestión, que es el objetivo del sistema. Es la tensión entre disponibilidad y costo que plantea la clase. [CL07-P, p. 28]

### 5. Interoperabilidad

| Característica | Id | Escenario | (I, D) |
|---|---|---|---|
| Sensores de distintos fabricantes | INT-1 | Se incorpora una cámara de otro fabricante. Se integra escribiendo un adaptador, sin tocar el optimizador, en no más de 2 semanas-persona | (A, M) |
| Sistemas externos | INT-2 | El proveedor de reportes de navegación cambia su formato o se lo reemplaza por otro. Solo cambia su adaptador | (M, M) |
| Sistemas externos | INT-3 | La central de despacho de emergencias envía recorridos por una interfaz documentada y versionada | (A, M) |
| Controladores existentes | INT-4 | Durante la renovación conviven zonas con controladores viejos y nuevos. El centro opera ambas, y una onda verde cruza de una zona a otra sin cortes | (A, A) |
| Vehículos de otras jurisdicciones | INT-5 | Un vehículo de emergencia de otra jurisdicción, con un equipo que cumple el estándar (C-V2X y el perfil estadounidense) y un certificado de una autoridad reconocida, obtiene paso sin cambios en las esquinas | (M, M) |

### 6. Confiabilidad

| Característica | Id | Escenario | (I, D) |
|---|---|---|---|
| Controladores de campo | CON-1 | Cada esquina tiene a lo sumo una falla por año que la obligue a pasar a amarillo intermitente. Con unos 4.000 cruces, son unas 11 esquinas por día en toda la ciudad, que el servicio de mantenimiento debe poder atender | (A, M) |
| Controladores de campo | CON-2 | Se cuelga el software del controlador. En menos de 2 s, el monitor de conflictos pasa la esquina a amarillo intermitente. Un *watchdog* reinicia la aplicación en menos de 30 s, y esta avisa al centro. La esquina vuelve a operar cuando un técnico restablece el monitor | (A, M) |
| Controladores de campo | CON-3 | Falla la actualización de firmware de una esquina. Vuelve sola a la versión anterior; ninguna esquina queda fuera de servicio por una actualización | (A, M) |
| Datos de campo | CON-4 | Se corta el enlace durante horas. La esquina guarda conteos y eventos durante al menos 24 h y los envía sin pérdidas al reconectarse | (M, B) |

### 7. Mantenibilidad

| Característica | Id | Escenario | (I, D) |
|---|---|---|---|
| Algoritmo de optimización | MAN-1 | Se cambia el algoritmo de optimización. Antes de su aprobación pasa por el simulador con datos grabados y por el modo sombra. Se despliega sin tocar la ingesta ni los controladores, en menos de 1 semana entre su aprobación y su puesta en producción; se activa zona por zona, y si las métricas empeoran se vuelve atrás sin desplegar nada | (M, M) |
| Reglas de prioridad | MAN-2 | Se suma un nuevo tipo de vehículo con prioridad, por ejemplo los colectivos del Metrobus. Es configurar un rol y su nivel, sin equipos ni mensajes nuevos en la esquina, en no más de 2 semanas-persona | (M, B) |
| Software de los controladores | MAN-3 | Se detecta un error en el software de los controladores. La corrección llega a todas las esquinas en menos de 2 semanas desde el reporte, por tandas y sin visitar los gabinetes | (A, M) |

## Escenarios a analizar primero

**Inferencia:** los escenarios (A, A) son los más importantes y difíciles, y son los candidatos naturales a puntos críticos del informe. [CL09-P, p. 26]

| Id | Resumen | Punto crítico candidato |
|---|---|---|
| SEG-5 | Gabinetes comprometidos | Identidad de cada equipo de campo, revocación de credenciales y segmentación de red |
| SEG-8 | Reportes de navegación falsos | Validación cruzada de las fuentes antes de que lleguen al optimizador |
| TOL-1 | La esquina sigue sola sin el centro | Controlador de esquina con modos degradados |
| PER-2 | Onda verde para una ambulancia | Prioridad de emergencia, centralizada y local a la vez |
| INT-4 | Convivencia con controladores viejos | Estrategia de migración por zonas |

## Lo que quedó fuera del árbol

El grupo descartó como atributos la escalabilidad, la testeabilidad, la gestionabilidad y la auditabilidad. **Inferencia:** algunas ideas de esas ramas pueden reaparecer en otras secciones del informe.

- **Escalabilidad:** como no riesgo. El volumen de conteos y eventos de unos pocos miles de esquinas alcanza para un broker sin particionar en exceso, siempre que el video se procese en la esquina y al centro no viaje crudo. Esa decisión es un trade-off entre escalabilidad y complejidad. [CL07-P, p. 28]
- **Testeabilidad:** probar un algoritmo nuevo en un simulador con datos grabados antes de desplegarlo por zonas puede aparecer como táctica de MAN-1, en la sección de arquitectura.
- **Auditabilidad:** el registro de fases, planes y pedidos de prioridad de cada esquina puede aparecer como decisión de diseño, por si en la defensa preguntan cómo se reconstruye lo que pasó en un accidente.

## Pendiente

- Validar con el grupo los umbrales numéricos.
- Respaldar con una fuente pública los datos de CABA de la sección «Ciudad de referencia». La cantidad de cruces semaforizados quedó respaldada el 9/12 con el *dataset* oficial, unos 4.000 ([FI] de la [investigación](investigacion-scats-y-scoot.md#datos-de-caba)). Faltan los servicios de emergencia, las compras por licitación, los cortes de energía y los carriles exclusivos.
- ~~Decidir si TOL-2, que exige una fuente de hora propia en cada esquina, se trata como punto crítico propio.~~ Resuelto el 9/12: va dentro del punto crítico 1, la esquina autónoma ([decisión 13](decisiones.md#decisión-13-puntos-críticos)).
- ~~Definir la regla de desempate de SEG-7.~~ Resuelto en la [decisión 8](decisiones.md#decisión-8-prioridad-de-emergencias): ambulancias y bomberos tienen el mismo nivel y gana el primer pedido válido; los colectivos ceden. Se aplicó al árbol el 9/12 ([cambios al árbol](decisiones.md#cambios-propuestos-al-árbol)).
- ~~Validar la autonomía de batería de TOL-6 y si es la misma para todas las esquinas.~~ Resuelto en la [decisión 9](decisiones.md#decisión-9-hora-y-energía): de 4 a 6 h en las esquinas críticas y 2 h en el resto. Se aplicó al árbol el 9/12 ([cambios al árbol](decisiones.md#cambios-propuestos-al-árbol)).
