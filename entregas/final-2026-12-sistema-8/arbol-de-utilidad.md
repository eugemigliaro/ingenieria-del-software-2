# Sistema 8: árbol de utilidad (borrador)

Borrador para la sección de atributos de calidad del informe final. Sistema 8: control centralizado de semáforos y tráfico urbano. [FINAL-2026-12-1, p. 3]

## Cómo leerlo

Sigue la estructura de la clase: raíz *Utility*, atributos de calidad, características que contribuyen a cada uno y escenarios como hojas. Cada hoja lleva el par **(importancia, dificultad)**. [CL09-P, p. 26] Acá se escribe A/M/B (alto, medio, bajo), que equivale al H/M/L de la diapositiva.

Los atributos siguen el orden acordado en la discusión del grupo. Tres criterios explican cómo se agruparon:

- **Seguridad** es un solo atributo. La definición de la clase cubre tanto las acciones maliciosas como las accidentales [CL07-P, p. 19], así que «no provocar accidentes» y «resistir ataques» quedan como dos características del mismo atributo.
- **Tolerancia a fallos y disponibilidad** van separadas, como en la clase 7. [CL07-P, p. 18] La consigna pide un comportamiento degradado ante fallas, no un porcentaje de tiempo en línea. El repaso de la clase 9 pone la tolerancia a fallos dentro de la disponibilidad [CL09-P, p. 22]; la defensa tiene que poder explicar por qué acá se separan.
- **Mantenibilidad** incluye la modificabilidad, como en el repaso de la clase 9: facilidad para cambiar, reparar o evolucionar el sistema. [CL09-P, p. 22]

**Supuesto:** la consigna no da números. Todos los umbrales de las hojas son supuestos del grupo y hay que validarlos antes de entregar. Las métricas siguen las que propone la clase: SLO para disponibilidad; cantidad de fallas, MTBF y MTTR para confiabilidad y tolerancia a fallos; tiempo de respuesta para performance; *lead time for changes* y MTTR para mantenibilidad. [CL09-P, p. 17]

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
  P --> P1[Prioridad de emergencia]
  P --> P2[Control adaptativo]
  D --> D1[Servicio central de optimización]
  I --> I1[Sensores de distintos fabricantes]
  I --> I2[Sistemas externos]
  I --> I3[Controladores existentes]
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
| Operación sin accidentes | SEG-2 | Falla el software del propio controlador y quedan encendidos dos verdes en conflicto. Un monitor de conflictos independiente pasa la esquina a amarillo intermitente en menos de 0,5 s | (A, M) |
| Operación sin accidentes | SEG-3 | Toda transición, incluida la de una prioridad de emergencia, respeta el verde mínimo peatonal, el amarillo y el todo rojo configurados en la esquina. Cumple el 100 % de las transiciones | (A, B) |
| Protección ante ataques | SEG-4 | Un equipo no autorizado, conectado en un gabinete de la vía pública, envía un pedido de prioridad. La esquina lo rechaza por firma inválida y el centro recibe la alerta en menos de 1 min | (A, A) |
| Protección ante ataques | SEG-5 | Se compromete un gabinete. El atacante no alcanza otras esquinas ni el centro, y la credencial de ese equipo se revoca en menos de 15 min | (A, A) |
| Protección ante ataques | SEG-6 | Un operador sin rol de ingeniería de tránsito intenta publicar un plan. Se le deniega y el intento queda registrado | (A, B) |

**Conocimiento general:** el monitor de conflictos de SEG-2 es un dispositivo de hardware habitual en los controladores de semáforos, que actúa con independencia del software. Los escenarios SEG-1 a SEG-3 no dependen de los SEG-4 a SEG-6: aunque un atacante tome el centro, la esquina no da verdes en conflicto.

### 2. Tolerancia a fallos

| Característica | Id | Escenario | (I, D) |
|---|---|---|---|
| Pérdida de conexión con el centro | TOL-1 | Se corta el enlace de una esquina. Dentro del ciclo en curso pasa a ajustarse sola con sus bucles, sin pasar por amarillo intermitente ni cortar una fase | (A, A) |
| Pérdida de conexión con el centro | TOL-2 | Se cae el centro entero. Todas las esquinas siguen operando y las ondas verdes de las avenidas se mantienen con relojes locales sincronizados, con un desfasaje de menos de 1 s entre esquinas vecinas | (A, M) |
| Pérdida de conexión con el centro | TOL-3 | Vuelve el enlace. La esquina retoma el plan central con una transición gradual de no más de 3 ciclos, sin saltos bruscos en los tiempos de verde | (M, M) |
| Fallas de sensores | TOL-4 | Falla un bucle o una cámara. La esquina lo detecta en menos de 5 min y usa para ese acceso un plan horario fijo; el centro sigue optimizando con las demás fuentes | (M, M) |
| Aislamiento entre componentes centrales | TOL-5 | El proveedor de reportes de navegación deja de responder o el módulo que los ingiere se satura. La optimización sigue con cámaras y bucles, y la prioridad de emergencia no se ve afectada | (A, M) |

### 3. Performance

| Característica | Id | Escenario | (I, D) |
|---|---|---|---|
| Prioridad de emergencia | PER-1 | Un vehículo de emergencia en servicio pide paso a una esquina. La esquina inicia la transición segura en menos de 2 s desde que recibe el pedido | (A, M) |
| Prioridad de emergencia | PER-2 | La central de despacho informa el recorrido de una ambulancia. El centro programa la onda verde de las esquinas de ese recorrido en menos de 5 s | (A, A) |
| Control adaptativo | PER-3 | Se detecta una congestión en una zona. El nuevo plan se calcula en menos de 30 s y rige desde el ciclo siguiente | (M, M) |
| Control adaptativo | PER-4 | Un conteo de bucle está disponible para el optimizador en menos de 2 s desde que se mide, en el percentil 99 | (M, B) |

### 4. Disponibilidad

| Característica | Id | Escenario | (I, D) |
|---|---|---|---|
| Servicio central de optimización | DIS-1 | El servicio central de optimización cumple un SLO de 99,9 % mensual, unos 43 min de caída por mes | (M, M) |
| Servicio central de optimización | DIS-2 | Se cae un nodo central. Otro toma la optimización en menos de 5 min, sin perder los planes vigentes; las esquinas no se enteran | (M, M) |
| Servicio central de optimización | DIS-3 | La recepción de recorridos desde la central de despacho de emergencias cumple un SLO de 99,95 % mensual | (A, M) |

**Trade-off:** la tolerancia a fallos de las esquinas permite pedirle al centro una disponibilidad moderada, y así bajar su costo. Es la tensión entre disponibilidad y costo que plantea la clase. [CL07-P, p. 28]

### 5. Interoperabilidad

| Característica | Id | Escenario | (I, D) |
|---|---|---|---|
| Sensores de distintos fabricantes | INT-1 | Se incorpora una cámara de otro fabricante. Se integra escribiendo un adaptador, sin tocar el optimizador, en no más de 2 semanas-persona | (A, M) |
| Sistemas externos | INT-2 | El proveedor de reportes de navegación cambia su formato o se lo reemplaza por otro. Solo cambia su adaptador | (M, M) |
| Sistemas externos | INT-3 | La central de despacho de emergencias envía recorridos por una interfaz documentada y versionada | (A, M) |
| Controladores existentes | INT-4 | Durante la renovación conviven zonas con controladores viejos y nuevos. El centro opera ambas, y una onda verde cruza de una zona a otra sin cortes | (A, A) |

### 6. Confiabilidad

| Característica | Id | Escenario | (I, D) |
|---|---|---|---|
| Controladores de campo | CON-1 | Cada esquina tiene a lo sumo una falla por año que la obligue a pasar a amarillo intermitente | (A, M) |
| Controladores de campo | CON-2 | Se cuelga el software del controlador. Un *watchdog* lo reinicia y la esquina vuelve a su plan local en menos de 30 s | (A, M) |
| Controladores de campo | CON-3 | Falla la actualización de firmware de una esquina. Vuelve sola a la versión anterior; ninguna esquina queda fuera de servicio por una actualización | (A, M) |
| Datos de campo | CON-4 | Se corta el enlace durante horas. La esquina guarda conteos y eventos durante al menos 24 h y los envía sin pérdidas al reconectarse | (M, B) |

### 7. Mantenibilidad

| Característica | Id | Escenario | (I, D) |
|---|---|---|---|
| Algoritmo de optimización | MAN-1 | Se cambia el algoritmo de optimización. Se despliega sin tocar la ingesta ni los controladores, en menos de 1 semana entre su aprobación y su puesta en producción | (A, M) |
| Reglas de prioridad | MAN-2 | Se suma un nuevo tipo de vehículo con prioridad, por ejemplo el transporte público. Es un cambio de configuración y reglas de no más de 2 semanas-persona | (M, B) |
| Software de los controladores | MAN-3 | Se detecta un error en el software de los controladores. La corrección llega a todas las esquinas en menos de 2 semanas desde el reporte, por tandas y sin visitar los gabinetes | (A, M) |

## Escenarios a analizar primero

**Inferencia:** los escenarios (A, A) son los más importantes y difíciles, y son los candidatos naturales a puntos críticos del informe. [CL09-P, p. 26]

| Id | Resumen | Punto crítico candidato |
|---|---|---|
| SEG-4, SEG-5 | Pedidos de prioridad falsos y gabinetes comprometidos | Identidad de cada equipo de campo, firma de comandos y segmentación de red |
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
- Confirmar la cantidad de esquinas que se va a suponer para el dimensionamiento.
- Decidir si TOL-2, que exige relojes sincronizados en cada esquina, se trata como punto crítico propio.
