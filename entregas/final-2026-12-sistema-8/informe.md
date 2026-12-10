---
materia: Ingeniería de Software II
trabajo: "Final: informe de arquitectura"
grupo: "Sistema 8: control centralizado de semáforos y tráfico urbano"
integrantes:
  - Branda, Franco (65506)
  - Costa, Francisco (65202)
  - Garbarz, Andrés (65488)
  - Migliaro, Eugenio (65508)
fecha: 09/12/2026
encabezado: Ingeniería de Software II - Final
---

## 1. Introducción

El sistema 8 renueva la infraestructura de control vehicular de una capital metropolitana. Recopila en tiempo real datos de cámaras, bucles magnéticos y reportes de navegación para sincronizar miles de semáforos; modifica la duración de los verdes para descongestionar las avenidas principales; cede el paso a ambulancias y bomberos, y debe aislar las fallas: si se pierde la conexión con el centro, cada esquina sigue operando de forma autónoma y segura.

El enunciado no fija la ciudad, los volúmenes ni el punto de partida. Cuatro definiciones de alcance condicionan todo el diseño:

- **Ciudad de referencia:** la Ciudad Autónoma de Buenos Aires (CABA), con unos 4.000 cruces semaforizados [7] gestionados a nivel ciudad desde un centro de monitoreo [8].
- **«Renovar»:** una renovación gradual. La plataforma central es nueva, y los controladores viejos y nuevos conviven mientras se migra por zonas.
- **«Segura»:** operar sin accidentes y resistir ataques, como dos características del mismo atributo.
- **Infraestructura:** dos centros de datos alquilados (*colocation*), sin nube. Todo el software es *open source*, y lo instala y lo opera la Ciudad.

El informe sigue *Attribute Driven Design* [1]: de la funcionalidad y los atributos ordenados se pasa a los estilos, y cada escenario que la arquitectura resuelve queda como no riesgo. Los escenarios se organizan en un árbol de utilidad [5]. Como referencia del dominio se estudiaron SCATS y SCOOT, los dos sistemas adaptativos de control de tráfico más difundidos [15], y el manual de operaciones del centro de monitoreo de la Ciudad [8]. De ahí sale una idea que organiza el diseño: perder la conexión con el centro no es una excepción, sino un modo de operación más.

Vocabulario: la **esquina** es el cruce semaforizado con su gabinete; el **centro** son los servidores, repartidos en dos **sitios**, y no la sala donde trabajan los operadores. Los escenarios se citan por su identificador (SEG-1 a MAN-3), definido en la sección 3.2.

## 2. Funcionalidad requerida

En orden de importancia:

1. **Operar cada cruce sin conflictos.** Ejecutar la secuencia de fases de cada esquina y garantizar, en toda condición, que nunca haya dos verdes que se cruzan.
2. **Operar la esquina sin el centro.** Si se pierde la conexión, la esquina se ajusta sola con sus detectores y mantiene la coordinación con las vecinas.
3. **Dar prioridad a ambulancias y bomberos.** El vehículo le pide paso a la esquina, y el centro programa una onda verde a partir del recorrido que informa la central de despacho.
4. **Ajustar los verdes en forma dinámica.** Calcular el ciclo, el reparto del verde y el desfase de cada zona y de cada corredor para descongestionar las avenidas.
5. **Recopilar y validar datos en tiempo real.** Conteos de bucles y de cámaras y reportes de navegación, contrastados entre sí antes de usarlos.
6. **Monitorear y operar.** Ver en una consola el estado de cada esquina, recibir alarmas, forzar un corredor en casos puntuales y pedir un clip corto de una cámara.
7. **Gestionar los equipos de campo.** Darlos de alta, configurarlos, actualizarlos a distancia y revocarlos.
8. **Convivir con los controladores existentes** durante la renovación.
9. **Guardar el historial** de conteos, eventos y planes, para calibrar el algoritmo, simular y reconstruir qué pasó en un incidente.
10. **Administrar usuarios, roles y auditoría.**

## 3. Atributos de calidad

### 3.1 Orden y justificación

El orden indica qué atributo prevalece cuando dos entran en conflicto. El criterio es qué falla sería más catastrófica para el negocio.

| # | Atributo | Por qué ocupa ese lugar | Cómo se mide |
|---|---|---|---|
| 1 | **Seguridad** | Un verde en conflicto mata gente, y un sistema que maneja la vía pública es un blanco. Ninguna otra cualidad compensa un accidente. Incluye operar sin accidentes y resistir ataques | Cero verdes en conflicto; tiempos de detección y de revocación |
| 2 | **Tolerancia a fallos** | Es la única cualidad que el enunciado pide en forma explícita: sin el centro, la esquina sigue autónoma y segura. En CABA los cortes de luz son frecuentes [11], y el centro ya pierde hoy la conexión con esquinas [8] | Comportamiento degradado definido para cada falla |
| 3 | **Performance** | La prioridad sirve si el verde llega antes que la ambulancia, y el control adaptativo, si corrige en el ciclo siguiente | Tiempos de respuesta: 2 s, 5 s y 30 s |
| 4 | **Disponibilidad** | Sin el centro no hay descongestión, que es el objetivo del sistema. Va cuarta porque la esquina autónoma cubre lo vital mientras el centro no está | SLO (*Service Level Objective*) mensual: 99,9 % y 99,95 % |
| 5 | **Interoperabilidad** | El Estado compra por licitación: sensores, controladores y vehículos van a ser de fabricantes distintos, y hay que convivir con lo instalado | Esfuerzo para integrar un equipo o un proveedor nuevo |
| 6 | **Confiabilidad** | Con 4.000 esquinas, una falla por esquina por año son 11 esquinas por día para el mantenimiento | Fallas por año, MTTR (*Mean Time to Repair*) |
| 7 | **Mantenibilidad** | El algoritmo va a cambiar con lo que se mida en la calle, y una corrección tiene que llegar a 4.000 gabinetes sin visitarlos | *Lead time* de un cambio |

*Tabla. Atributos de calidad, en orden de importancia.*

Dos aclaraciones. La tolerancia a fallos y la disponibilidad van separadas porque el enunciado pide un comportamiento degradado ante fallas, no un porcentaje de tiempo en línea. Y el orden no es la importancia de cada escenario: un atributo de la mitad inferior puede tener escenarios de importancia alta. El orden resuelve conflictos. Por ejemplo, la transición de una prioridad nunca acorta el despeje peatonal (el tiempo para que los peatones terminen de cruzar), aunque demore a la ambulancia: la seguridad está antes que la performance.

### 3.2 Árbol de utilidad

Cada escenario lleva el par (importancia, dificultad), con A, M y B por alta, media y baja [5]. El enunciado no da números: los umbrales son supuestos del grupo (sección 7.1). Hay una tabla por atributo, y cada escenario dice a qué característica del atributo responde. Los cinco escenarios (A, A) son la base de los puntos críticos de la sección 5.

| Id | Característica | Escenario y respuesta esperada | (I, D) |
|---|---|---|---|
| SEG-1 | Operación sin accidentes | El centro envía, por error o por un ataque, un plan con dos verdes que se cruzan. La esquina lo rechaza antes de aplicarlo, sigue con el vigente y avisa | (A, M) |
| SEG-2 | Operación sin accidentes | Falla el software del controlador y quedan dos verdes en conflicto. Un monitor independiente pasa la esquina a amarillo intermitente en menos de 0,5 s | (A, B) |
| SEG-3 | Operación sin accidentes | Toda transición, incluida la de una prioridad, puede cortar el «camine» (el tiempo en que el peatón puede empezar a cruzar), pero nunca acorta el despeje peatonal, el amarillo ni el todo rojo | (A, B) |
| SEG-7 | Operación sin accidentes | Dos vehículos de emergencia piden paso por accesos que se cruzan. Gana el primer pedido válido, nunca hay dos verdes, y el segundo pasa al terminar el despeje del primero | (A, M) |
| SEG-4 | Protección ante ataques | Alguien transmite un pedido de prioridad desde un equipo no autorizado, o graba uno válido y lo repite. La esquina lo rechaza, y el centro recibe la alerta en menos de 1 min | (A, M) |
| SEG-5 | Protección ante ataques | Se compromete un gabinete. El atacante no alcanza otras esquinas ni el centro, obtiene a lo sumo unos minutos de video, y la credencial se revoca en menos de 15 min | (A, A) |
| SEG-6 | Protección ante ataques | Una persona sin permiso intenta cambiar tiempos, forzar un corredor («onda verde») o ver video. Se le niega y queda registrado; todo acceso permitido al video también | (A, B) |
| SEG-8 | Protección ante ataques | Un tercero inyecta reportes de navegación falsos que simulan una congestión. Se contrastan con bucles y cámaras, se descartan y no cambian los tiempos | (A, A) |
| SEG-9 | Protección ante ataques | Un vehículo, por ejemplo con un equipo robado, sigue pidiendo paso en la misma esquina. Nadie sostiene la prioridad más de un tiempo máximo | (M, B) |
| SEG-10 | Protección ante ataques | Alguien falsifica la señal satelital. La esquina detecta el salto o la diferencia con el centro, pasa a su reloj local y avisa | (M, M) |

*Tabla. Escenarios de seguridad.*

| Id | Característica | Escenario y respuesta esperada | (I, D) |
|---|---|---|---|
| TOL-1 | Pérdida de conexión con el centro | Se corta el enlace de una esquina. Dentro del ciclo en curso pasa a ajustarse sola con sus bucles, sin amarillo intermitente ni cortar una fase | (A, A) |
| TOL-2 | Pérdida de conexión con el centro | Se cae el centro entero. Las ondas verdes se mantienen sin límite de tiempo, con la hora satelital. Sin señal satelital, el desfasaje entre vecinas es menor que 1 s durante 24 h | (A, M) |
| TOL-3 | Pérdida de conexión con el centro | Vuelve el enlace. La esquina retoma el plan central con una transición gradual de no más de 3 ciclos (vueltas completas de todas las luces del semáforo) | (M, M) |
| TOL-7 | Pérdida de conexión con el centro | Con el centro caído, un vehículo de emergencia obtiene paso en cada esquina de su camino, con la cola de autos despejada al llegar | (A, M) |
| TOL-8 | Pérdida de conexión con el centro | Se corta la fibra de un tramo. Sus esquinas pasan al enlace celular, y el centro no deja de verlas por más de 1 min | (M, M) |
| TOL-4 | Fallas de sensores | Falla un bucle o una cámara. Se detecta en menos de 5 min, y el acceso sigue con la otra fuente; el horario fijo queda para cuando no hay ninguna | (M, M) |
| TOL-5 | Aislamiento entre componentes centrales | El proveedor de navegación no responde, o su ingesta se satura. La optimización sigue con cámaras y bucles, y la prioridad no se afecta | (A, M) |
| TOL-6 | Corte de energía | Se corta la luz de una zona. La esquina sigue con batería (de 4 a 6 h las críticas, 2 h el resto), se apaga en orden y arranca sola de forma segura | (A, M) |

*Tabla. Escenarios de tolerancia a fallos.*

| Id | Característica | Escenario y respuesta esperada | (I, D) |
|---|---|---|---|
| PER-1 | Prioridad de emergencia | Un vehículo de emergencia pide paso a una esquina. La esquina lo detecta a unos 580 m en una avenida ancha e inicia la transición segura en menos de 2 s | (A, M) |
| PER-2 | Prioridad de emergencia | La central de despacho informa el recorrido de una ambulancia. El centro programa la onda verde de esas esquinas en menos de 5 s | (A, A) |
| PER-3 | Control adaptativo | Se detecta una congestión. El centro calcula la corrección en menos de 30 s y la aplica desde el ciclo siguiente, con ajustes de pocos segundos | (M, M) |
| PER-4 | Control adaptativo | Un conteo está disponible para el optimizador en menos de 2 s desde que se mide (percentil 99) | (M, B) |

*Tabla. Escenarios de performance.*

| Id | Característica | Escenario y respuesta esperada | (I, D) |
|---|---|---|---|
| DIS-1 | Servicio central de optimización | La optimización central cumple un SLO de 99,9 % mensual, unos 43 min de caída por mes | (A, M) |
| DIS-2 | Servicio central de optimización | Se cae un sitio entero. El otro toma el control en menos de 5 min, sin perder los planes vigentes, y nunca mandan los dos a la vez | (M, M) |
| DIS-3 | Recepción de recorridos de emergencia | La recepción de recorridos de emergencia cumple un SLO de 99,95 % mensual | (A, M) |
| DIS-4 | Autoridad certificante de los vehículos | La autoridad certificante de los vehículos cae durante horas. Ningún vehículo pierde la prioridad | (A, B) |

*Tabla. Escenarios de disponibilidad.*

| Id | Característica | Escenario y respuesta esperada | (I, D) |
|---|---|---|---|
| INT-1 | Sensores de distintos fabricantes | Se incorpora una cámara de otro fabricante, sin tocar el optimizador, en no más de 2 semanas-persona | (A, M) |
| INT-2 | Sistemas externos | Cambia el proveedor de reportes de navegación, o su formato. Solo cambia su adaptador | (M, M) |
| INT-3 | Sistemas externos | La central de despacho envía recorridos por una interfaz documentada y versionada | (A, M) |
| INT-4 | Controladores existentes | Conviven zonas con controladores viejos y nuevos. El centro opera ambas, y una onda verde cruza de una a otra sin cortes | (A, A) |
| INT-5 | Vehículos de otras jurisdicciones | Un vehículo de otra jurisdicción, con un equipo que cumple el estándar y un certificado reconocido, obtiene paso sin cambios en las esquinas | (M, M) |

*Tabla. Escenarios de interoperabilidad.*

| Id | Característica | Escenario y respuesta esperada | (I, D) |
|---|---|---|---|
| CON-1 | Controladores de campo | Cada esquina tiene a lo sumo una falla por año que la lleve a amarillo intermitente: unas 11 esquinas por día en la ciudad | (A, M) |
| CON-2 | Controladores de campo | Se cuelga el software del controlador. En menos de 2 s, el monitor de conflictos pasa la esquina a amarillo intermitente. Un temporizador de vigilancia (*watchdog*) reinicia la aplicación en menos de 30 s, y esta avisa al centro. La esquina vuelve a operar cuando un técnico restablece el monitor | (A, M) |
| CON-3 | Controladores de campo | Falla una actualización. La esquina vuelve sola a la versión anterior | (A, M) |
| CON-4 | Datos de campo | Se corta el enlace durante horas. La esquina guarda al menos 24 h de conteos y eventos y los envía sin pérdidas al reconectarse | (M, B) |

*Tabla. Escenarios de confiabilidad.*

| Id | Característica | Escenario y respuesta esperada | (I, D) |
|---|---|---|---|
| MAN-1 | Algoritmo de optimización | Se cambia el algoritmo de optimización. Pasa por el simulador y por el modo sombra, se activa zona por zona en menos de 1 semana desde su aprobación y se vuelve atrás sin desplegar nada | (M, M) |
| MAN-2 | Reglas de prioridad | Se suma un tipo de vehículo con prioridad, como el Metrobus. Es configurar un rol y su nivel, en no más de 2 semanas-persona | (M, B) |
| MAN-3 | Software de los controladores | Se detecta un error en el software de los controladores. La corrección llega a todas las esquinas en menos de 2 semanas, por tandas y sin visitar los gabinetes | (A, M) |

*Tabla. Escenarios de mantenibilidad.*

### 3.3 Atributos que no entraron al orden

| Atributo | Dónde reaparece |
|---|---|
| Escalabilidad | Como no riesgo (sección 7.3): el volumen de unas 4.000 esquinas es chico, siempre que el video se analice en la esquina |
| Testeabilidad | Como táctica de MAN-1: simulador, modo sombra y banco de pruebas |
| Auditabilidad | Como decisión de diseño: ClickHouse guarda las fases, los parámetros y las prioridades de cada esquina con la hora satelital, y PostgreSQL, las versiones de los planes locales y quién hizo qué, incluido quién vio cada video |
| Gestionabilidad | En la observabilidad y los procesos de operación (secciones 4.6 y 4.10) |

*Tabla. Atributos que no entraron al orden.*

## 4. Arquitectura candidata

La figura 1 resume la arquitectura candidata. Arriba y a la izquierda están los actores y los sistemas externos. El recuadro punteado es el centro, que corre replicado en dos sitios, con un testigo que desempata. Todo lo que está adentro, incluidos el firewall y el balanceador (LB), existe en cada sitio, y los clientes conocen las direcciones de los dos: ninguno es un punto único de falla (sección 6). Abajo está una esquina, que se repite unas 4.000 veces. Las cajas apiladas son componentes con varias instancias: «RabbitMQ ×3», por ejemplo, son los tres nodos de un mismo cluster, que hace a la vez de broker de las esquinas y de bus interno del centro (4.6). Los cilindros son bases de datos con su primario (P) y su réplica (S), y las barras, firewalls. El resto de la sección la detalla por partes.

![](arquitectura.png)

*Figura 1. Arquitectura candidata.*

### 4.1 Vistas y diagramas

La documentación combina dos modelos: C4 para la estructura, por su zoom, y UML para el comportamiento y el despliegue, organizados en las vistas del modelo 4+1 [2]. Cada diagrama corresponde a una de esas vistas:

- **Escenarios (+1)**, en las secciones 3.2 y 5: el árbol de utilidad. Cada punto crítico remite a sus escenarios.
- **Lógica**, en las secciones 4 y 4.3 a 4.8: la arquitectura candidata (fig. 1); C4 de contexto (fig. 2) y de contenedores de la esquina (fig. 3) y del centro (fig. 4); entidades y relaciones (fig. 5), y el modelo de mensajes.
- **Desarrollo**, en las secciones 4.10 y 5: C4 de componentes de los cuatro contenedores críticos (figs. 7, 9, 14 y 15), y el monorepo con sus *pipelines* (fig. 6).
- **Procesos**, en la sección 5: UML de estados de la esquina (fig. 8), UML de secuencia (figs. 10 a 13, 16 y 17) y el flujo de la validación cruzada (fig. 14).
- **Física**, en la sección 6: UML de despliegue de los sitios del centro (figs. 18 y 19) y del gabinete con la red de campo (fig. 20).

Los niveles 1 y 2 de C4 se ubican en la vista lógica, y el diagrama de estados, en la de procesos, porque los modos de la esquina son comportamiento en tiempo de ejecución. Todos los diagramas usan los mismos nombres.

### 4.2 Decisiones estructurales

**Niveles de control.** Es la primera decisión, porque condiciona todo lo demás. Se analizaron tres opciones:

- **A, elegida.** Dos niveles físicos: un centro redundante y esquinas inteligentes. Las zonas son particiones lógicas dentro del centro, con un optimizador aislado por zona.
- **B, descartada.** Tres niveles físicos: centro, un nodo regional por zona y esquina, como la jerarquía de SCATS [15].
- **C, descartada porque no cumple TOL-1.** Centralizado puro: la esquina solo guarda un plan fijo de respaldo.

B ofrecía un escalón más de degradación, el adaptativo por zona. Fue la alternativa más considerada, y se descartó porque:

- La falla más frecuente es el corte del enlace de una esquina, y ahí el nodo regional no ayuda. En SCATS, la esquina que pierde la conexión cae a su propio modo de respaldo, no al nivel regional [15].
- El nodo regional corre el mismo software que el centro: un despliegue defectuoso falla igual.
- Un nodo en un solo local ronda el 99,9 %, menos que un centro en dos sitios.
- Las avenidas cruzan zonas: sin el centro, la coordinación se corta en cada frontera.
- Dos autoridades sobre cada esquina, el centro y su nodo regional, obligan a un protocolo para que no manden las dos a la vez (*split brain*), y son seis transiciones de modo para probar en lugar de dos.
- Cada sitio regional controla cientos de esquinas y está peor custodiado que un centro de datos (SEG-5).
- No resuelve la prioridad sin el centro: cada nodo necesitaría su propia integración con el despacho.

**Reparto de responsabilidades.**

| Nivel | Qué decide | Si falta el otro nivel |
|---|---|---|
| Esquina | Control táctico: extiende, corta o saltea fases con sus detectores. Aplica las reglas de seguridad, atiende la prioridad que llega por radio y tiene hora propia | Sigue sola y coordinada por la hora |
| Centro | Control estratégico: ciclo, reparto y desfase por zona y por corredor. Programa la onda verde de una emergencia, valida las fuentes, monitorea y gestiona los equipos | Ve la esquina como caída o aislada y sigue con las demás |

*Tabla. Reparto de responsabilidades entre la esquina y el centro.*

**Cuatro criterios** se repiten en todas las decisiones:

1. **La seguridad vial no depende del centro ni del software propio.** La garantiza un monitor de conflictos de hardware. Aunque un atacante tome el centro, no hay verdes en conflicto.
2. **El hardware se compra por una norma abierta, y la lógica es de la Ciudad.** Controladores ATC, radios V2X y un formato de mensajes publicado permiten que cada licitación la gane un fabricante distinto.
3. **Todo es *open source*, y lo opera la Ciudad.** Se revisó la licencia vigente de los componentes principales, porque varias elecciones habituales dejaron de ser libres o de mantenerse: EMQX, Vault y Nomad pasaron a la licencia BSL [37]; [46], CockroachDB cerró su edición libre [39], MinIO archivó la suya [43], y TimescaleDB e InfluxDB dejan funciones clave fuera de su edición libre [41].
4. **Todo sistema con estado sigue el mismo esquema:** réplicas en los dos sitios y un tercer voto en otro lugar.

**Estilos arquitectónicos** [1]:

| Estilo | Dónde | Debilidad conocida | Cómo se trata |
|---|---|---|---|
| *Publish–subscribe* | Esquinas y centro por MQTT; bus del gabinete | Hay que tratar la pérdida de eventos | QoS 1 (*Quality of Service*) con confirmación recién cuando una mayoría de réplicas guardó el mensaje; 24 h de registro local; número de secuencia para detectar huecos y repetidos |
| *Broker* | RabbitMQ entre las esquinas y los servicios | Es un punto único de falla con estado | Cluster repartido en tres lugares; la esquina no lo necesita para operar |
| Flujos de eventos (*pipes and filters*) | Los *streams* son los *pipes*; la validación cruzada, el optimizador y el cargador, los filtros | Baja tolerancia a errores; garantizar un tiempo exige capacidades dedicadas | *Streams* replicados y con relectura; relevo automático de cada lector; la prioridad de emergencia no pasa por el bus |
| Servicios | Unos diez servicios propios sin estado, cada uno con una responsabilidad | Complejidad operativa | Un solo lenguaje, un monorepo y un formato de mensajes común |
| Adaptadores | Controladores viejos, navegación, despacho y radio V2X | — | Lo externo cambia sin tocar el núcleo (INT-1, INT-2, INT-4) |
| *Batch* | Solo fuera de línea: el simulador, que prueba un algoritmo nuevo con días de datos grabados, y los reportes históricos sobre ClickHouse | No sirve para tiempo real | Fuera del camino de control, que va de los sensores al cambio de luces en tiempo real |

*Tabla. Estilos arquitectónicos de la solución.*

### 4.3 Contexto

```mermaid
flowchart LR
  classDef persona fill:#08427b,stroke:#052e56,color:#ffffff
  classDef sistema fill:#1168bd,stroke:#0b4884,color:#ffffff
  classDef externo fill:#6b6b6b,stroke:#4a4a4a,color:#ffffff

  op(["Operador y supervisor<br/>[Persona]"]):::persona
  tec(["Técnico de mantenimiento<br/>[Persona]"]):::persona
  fun(["Funcionario habilitado<br/>para ver video [Persona]"]):::persona
  desp["Centrales de despacho<br/>del SAME y de Bomberos<br/>[Sistema externo]"]:::externo
  nav["Proveedor de reportes<br/>de navegación<br/>[Sistema externo]"]:::externo
  veh["Vehículos de emergencia<br/>[Unidad de a bordo C-V2X]"]:::externo

  sis["<b>Sistema de control<br/>de semáforos</b><br/>[Sistema de software]<br/>Un centro en dos sitios<br/>y unas 4.000 esquinas"]:::sistema

  leg["Controladores existentes<br/>[Equipos de terceros]"]:::externo
  asi["ASI<br/>[Organismo de la Ciudad]"]:::externo
  dir["Directorio de identidad<br/>de la Ciudad<br/>[Sistema externo]"]:::externo

  op -->|"Monitorea, configura<br/>y fuerza corredores"| sis
  tec -->|"Da de alta y<br/>repara equipos"| sis
  fun -->|"Ve clips"| sis
  desp -->|"Recorridos de emergencia<br/>[HTTPS, TLS mutuo]"| sis
  nav -->|"Reportes de congestión<br/>[HTTPS]"| sis
  veh <-->|"Pedido y respuesta de prioridad<br/>[C-V2X, mensajes firmados]"| sis
  sis <-->|"Planes y estado<br/>[protocolo de cada familia]"| leg
  sis <-->|"Raíces, certificados de los<br/>vehículos y tercera copia"| asi
  sis -->|"Federación de usuarios<br/>[Active Directory]"| dir
```

*Figura 2. C4, nivel 1: contexto del sistema.*

La Agencia de Sistemas de Información (ASI) es un organismo separado del equipo de tránsito. Custodia lo que nadie dentro del centro debe poder emitir ni borrar: las claves raíz, los certificados de los vehículos y la tercera copia de los datos.

### 4.4 La esquina

```mermaid
flowchart TB
  classDef propio fill:#1168bd,stroke:#0b4884,color:#ffffff
  classDef comprado fill:#e8eef5,stroke:#7a8ca3,color:#1d1d1f
  classDef externo fill:#6b6b6b,stroke:#4a4a4a,color:#ffffff

  veh["Vehículo de emergencia"]:::externo

  subgraph GAB["Gabinete de la esquina"]
    rsu["Unidad de vía<br/>[C-V2X, 5,9 GHz]"]:::comprado
    gnss["Receptor satelital<br/>y reloj TCXO"]:::comprado
    cam["Cámaras"]:::comprado
    subgraph ATC["Controlador ATC 5201 [Linux, TPM]"]
      v2x["Adaptador V2X<br/>[Rust]"]:::propio
      app["Aplicación de control<br/>[Rust, ATC 5401]"]:::propio
      bus["Bus del gabinete<br/>[Mosquitto]"]:::comprado
      ag["Agente de enlace<br/>[Rust, SQLite]"]:::propio
    end
    vid["Computadora de video<br/>[PC industrial, TPM,<br/>ONNX Runtime u OpenVINO]"]:::propio
    mon["Monitor de conflictos<br/>[hardware certificado]"]:::comprado
    campo["Lámparas LED, bucles<br/>y sensor de puerta"]:::comprado
  end

  centro["Centro<br/>[broker MQTT, puerta S3 y OpenBao]"]:::externo

  veh <-->|"C-V2X"| rsu
  rsu <-->|"UDP, SNMPv3"| v2x
  gnss -->|"hora"| app
  cam -->|"video [RTSP]"| vid
  v2x <--> bus
  app <--> bus
  vid <-->|"conteos, eventos<br/>y órdenes"| bus
  bus <--> ag
  app <-->|"entradas y salidas"| campo
  app -->|"señal de vida"| mon
  mon -.->|"vigila las salidas y<br/>fuerza el intermitente"| campo
  ag <-->|"MQTT 5 sobre TLS"| centro
  vid -->|"clips [HTTPS]"| centro
```

*Figura 3. C4, nivel 2: contenedores de la esquina. En azul, el software de la Ciudad; en gris claro, lo que se compra por norma.*

| Componente | Implementación elegida | Razones | Alternativas descartadas | Debilidades |
|---|---|---|---|---|
| Controlador | Hardware según la norma ATC 5201: una placa con Linux y un módulo de entradas y salidas, con chip TPM. Se compra por licitación | Lo venden varios fabricantes, y la norma separa el hardware del software de aplicación [23] | - Controlador cerrado de fabricante: un software distinto por cada licitación, y MAN-3 y TOL-1 dependerían de terceros<br>- Una sola computadora para todo: una falla del video arrastraría al control | Detalles que varían entre fabricantes: el pliego exige la suite de validación de la ATC 5401 y una prueba en banco de cada modelo, con lámparas y detectores simulados |
| Aplicación de control | Propia, en Rust, sobre la interfaz ATC 5401. Igual en todas las esquinas nuevas (punto crítico 1) | Una corrección se escribe una vez y llega a todas (MAN-3). Rust evita los errores de memoria que cuelgan un controlador, sin pausas de recolector | - La aplicación del fabricante: el mismo *lock-in* con hardware abierto<br>- C o C++: errores de memoria<br>- Java o Go: pausas del recolector y una placa limitada para ellos | La Ciudad pasa a desarrollar software de control; hay pocos programadores de Rust y de ATC |
| Monitor de conflictos | Hardware certificado e independiente. Pasa la esquina a intermitente si ve dos verdes en conflicto o si la aplicación deja de dar su señal de vida por 1,5 s [23]; [24] | La seguridad no depende del software propio: se especifica y se compra (SEG-2) | Confiar solo en la validación de la aplicación | El intermitente es seguro, pero degrada el cruce (CON-1) |
| Bus del gabinete | Mosquitto de un solo nodo, entre el control, el video y la radio | Un equipo nuevo no obliga a cambiar los demás | Conexiones directas entre cada par de equipos | Un proceso más; si cae, el control de la esquina sigue |
| Agente de enlace | Proceso propio en Rust. Guarda cada conteo y cada evento en SQLite, con número de secuencia, y lo borra cuando el centro lo confirma | Cumple las 24 h de CON-4, y una falla de comunicaciones no tira el control | La cola del puente de Mosquitto: tiene un tope y descarta en silencio; la cola persistente es de la edición paga [51] | Código propio |
| Detección | Los bucles siguen siendo la detección principal. Las cámaras miden lo que el bucle no ve (cola, giros, peatones, incidentes) y sirven de contraste | Un estudio de Oregón y la FHWA (*Federal Highway Administration*) recomienda cautela con el video para el control adaptativo, y encontró fallas en más de la mitad de los bucles: dos fuentes por acceso permiten detectar cuándo una falla [17] | - Que las cámaras reemplacen a los bucles<br>- Usar una u otra según el acceso: dos comportamientos para probar | Dos tecnologías para mantener |
| Computadora de video | PC industrial sin ventilador, separada del controlador. Lee el video estándar de cualquier cámara y publica solo conteos y eventos. Los modelos corren en ONNX Runtime u OpenVINO, motores abiertos que no dependen del fabricante de la cámara [52]. Guarda los últimos 15 min | Funciona sin el centro y por celular: la ciudad entera mueve menos de 200 Mbps, contra unos 30 Gbps si el video fuera al centro. Es la intervención mínima que pide la Ley 2602 [10]; [18] | - Analizar en la cámara: el algoritmo cambiaría con cada licitación<br>- Analizar en el centro: fibra obligatoria y video de personas concentrado<br>- Modelos YOLO de Ultralytics: licencia AGPL o paga [52] | Unas 4.000 computadoras más para mantener, en gabinetes con calor |
| Video para el operador | No hay video en vivo. La esquina preserva un clip si detecta un incidente o si un operador lo pide. Para confirmar una falla, el operador pide los últimos 2 min de una cámara, que suben por el mismo camino y se borran al día siguiente | Conserva la confirmación visual que usan hoy los operadores [8] sin sumar componentes. Un archivo tolera mejor el celular que un flujo | - Video en vivo: cuatro piezas nuevas para algo que no está en ningún camino crítico, y su caso principal, la pérdida de comunicación, es justo cuando el video tampoco llega<br>- Días de video en la esquina: un gabinete comprometido los expondría<br>- Todo el video en el centro por 60 días: unos 20 PB | El operador ve el clip con segundos de demora y no sigue un incidente en vivo |
| Unidad de vía | Radio C-V2X en 5,9 GHz. Reenvía los pedidos al adaptador sin interpretarlos (punto crítico 2) | Es un estándar con varios fabricantes [32] | Ver punto crítico 2 | Banda sin atribuir en Argentina; costo |
| Hora | Receptor satelital de varias constelaciones y un oscilador compensado en temperatura (TCXO). Con conexión, se contrasta con la hora del centro | Da la hora sin el centro y sin luz, y es la misma del vehículo. Dos fuentes y un reloj local, como recomienda el DHS (*Department of Homeland Security*) [26] | - Solo la hora del centro: tras un reinicio sin centro no hay hora<br>- La frecuencia de la red eléctrica: desaparece en los cortes | La señal se puede falsificar (SEG-10) |
| Energía | Batería en todas las esquinas: de 4 a 6 h en las críticas y 2 h en el resto. Con batería activa, se apaga el video para que dure más | En CABA los cortes son frecuentes y masivos [11], y hoy solo los cruces críticos tienen UPS [8]. El rango es el habitual con LED [25] | - Todas con 2 h<br>- Solo las críticas, como hoy: un corte apaga decenas de esquinas | Costo y recambio de baterías |
| Actualizaciones | Paquetes firmados, que la esquina descarga del centro. Dos versiones instaladas: si la nueva no arranca bien, vuelve la anterior (RAUC, *Robust Auto-Update Controller*, en la computadora de video [51]). Se distribuyen por tandas | Ninguna esquina queda fuera de servicio por una actualización (CON-3), y no hay que visitar 4.000 gabinetes (MAN-3) | - Actualizar sin copia anterior<br>- Visitar los gabinetes | Durante una distribución conviven dos versiones del software |

*Tabla. Componentes de la esquina.*

### 4.5 La red de campo y los mensajes

| Parte | Decisión | Razones | Alternativas descartadas | Debilidades |
|---|---|---|---|---|
| Medio | La red de tránsito que ya tiene la Ciudad, con fibra, enlaces inalámbricos y módems, que se renueva con su propio contrato [9]. Se le exige doble salida por zona donde hay fibra: dos caminos independientes hasta el centro, para que un solo corte no deje aislada la zona. Cada gabinete suma un módem celular con APN privado | La red no se construye: se le exigen condiciones. El celular evita que un corte de fibra deje al centro a ciegas, una falla que hoy existe [8] | - Solo celular: una caída del operador corta toda la ciudad<br>- Solo la red existente: un corte de fibra deja a las esquinas del tramo sin conexión con el centro | La red depende de otro contrato, y la doble salida todavía no existe |
| Segmentación | Las esquinas solo hablan con el centro, nunca entre sí. Todas las conexiones las abre la esquina. Un firewall deja pasar únicamente MQTT, la puerta de objetos (subir clips y bajar paquetes), el enrolamiento y la consulta de hora. Sin salida a Internet | Acota lo que alcanza un atacante desde un gabinete (SEG-5) | Comunicación entre esquinas vecinas | Una esquina no puede pasarle a la siguiente un pedido de prioridad |
| Protocolo | MQTT 5 sobre TLS, con un certificado por equipo y QoS 1 | Es el *publish–subscribe* habitual en IoT [22], y tolera enlaces intermitentes como el celular | - NTCIP 1202: estadounidense y basado en consultas SNMP<br>- OCIT-O: de un grupo de fabricantes, no es abierto [22]<br>- El protocolo de cada fabricante: *lock-in* | QoS 1 puede repetir un mensaje: se descarta por su número de secuencia |
| Formato | Protocol Buffers. Los archivos `.proto` son el formato que la Ciudad publica, versiona y adjunta a cada pliego. Una versión nueva solo agrega campos [49] | Lo que se comparte con la esquina es el formato, no el lenguaje. Binario: ocupa menos en el celular | - JSON: más legible, pero más pesado<br>- Avro: atado al ecosistema de Kafka y a un registro de esquemas | Un mensaje binario no se lee a simple vista al depurar |
| Tópicos | Un árbol por esquina: `v1/esquina/{id}/{tipo}`. El identificador coincide con el nombre del certificado, y los permisos del broker limitan a cada esquina a su propio árbol [35] | El broker, y no el código del centro, impide que una esquina publique o lea en nombre de otra | - Por zona: mover una esquina de zona obligaría a reconfigurarla<br>- Por tipo, con el identificador dentro del mensaje: el broker no podría controlar quién publica como quién | Una orden para toda la ciudad son 4.000 mensajes |

*Tabla. Decisiones de la red de campo.*

Son siete tipos de mensaje. Todos llevan el identificador de la esquina, un número de secuencia, la hora satelital y la versión del formato. La esquina le manda cuatro al centro:

- `conteo`: por acceso, los vehículos, la ocupación, la fuente y el estado del detector. Uno por ciclo.
- `estado`: el modo, los parámetros vigentes, la fase, la versión, la fuente de hora, la batería y el enlace activo. Uno por minuto.
- `evento`: un cambio de fase o de modo, la falla de un detector, la actuación del monitor de conflictos, una prioridad atendida o un pedido rechazado, o la puerta abierta.
- `respuesta`: si aplicó o rechazó lo que mandó el centro, y por qué.

El centro le manda tres a la esquina:

- `parametros`: el ciclo, el reparto y el desfase, con la hora desde la que valen y la hora en que vencen.
- `prioridad`: el pedido de onda verde, con el vehículo, el acceso y la hora estimada de llegada.
- `orden`: subir un clip, instalar una actualización o cambiar el plan local.

Los mensajes del centro llevan su vencimiento adentro. Unos parámetros viejos que llegan tarde, después de un corte, no se aplican. Si vencen sin reemplazo, la esquina pasa a su modo local.

### 4.6 El centro

```mermaid
flowchart LR
  classDef propio fill:#1168bd,stroke:#0b4884,color:#ffffff
  classDef infra fill:#e8eef5,stroke:#7a8ca3,color:#1d1d1f
  classDef externo fill:#6b6b6b,stroke:#4a4a4a,color:#ffffff

  leg["Controladores<br/>existentes"]:::externo
  desp["Centrales de<br/>despacho"]:::externo
  nav["Proveedor de<br/>navegación"]:::externo
  esq["Esquinas"]:::externo
  ope["Operadores"]:::externo

  subgraph CENTRO["Centro, replicado en dos sitios"]
    adl["Adaptadores de<br/>controladores viejos"]:::propio
    pri["Servicio de<br/>prioridad"]:::propio
    adn["Adaptador de<br/>navegación"]:::propio
    clip["Servicio<br/>de clips"]:::propio
    act["Servicio de<br/>actualizaciones"]:::propio
    mq["Broker y bus<br/>[RabbitMQ:<br/>MQTT y streams]"]:::infra
    val["Validación<br/>cruzada"]:::propio
    opt["Optimizador por zona<br/>y modo sombra"]:::propio
    carg["Cargador de<br/>telemetría"]:::propio
    oper["Servicio de operación<br/>y consola [React]"]:::propio
    pg[("PostgreSQL y PostGIS<br/>[planes, configuración<br/>y auditoría]")]:::infra
    ch[("ClickHouse<br/>[telemetría cruda]")]:::infra
    ceph[("Ceph, puerta S3<br/>[clips, paquetes<br/>y copias]")]:::infra
  end

  leg <-->|"protocolo<br/>propio"| adl
  desp -->|"HTTPS"| pri
  nav -->|"HTTPS"| adn
  esq <-->|"MQTT 5<br/>sobre TLS"| mq
  adl <--> mq
  pri --> mq
  adn --> mq
  clip --> mq
  act --> mq
  mq <--> val
  mq <--> opt
  mq --> carg
  mq <--> oper
  oper --> ch
  ope -->|"HTTPS,<br/>WebSocket"| oper
  carg --> ch
  opt --> pg
  oper --> pg
  clip --> ceph
  act --> ceph
  esq -->|"clips [HTTPS]"| ceph
```

*Figura 4. C4, nivel 2: contenedores del centro. OpenBao, Keycloak y la observabilidad atraviesan a todos y se detallan abajo. No se dibuja que cada servicio lee su configuración de PostgreSQL y registra ahí la auditoría.*

**Servicios propios.** No tienen estado: si una instancia muere, otra la reemplaza, porque el estado está en los *streams* o en las bases. Cada uno corre con al menos dos instancias por sitio.

| Servicio | Responsabilidad |
|---|---|
| Validación cruzada | Contrasta bucles, cámaras y reportes de navegación, y escribe los conteos validados (punto crítico 4) |
| Optimizador por zona | Calcula ciclo, reparto y desfase, y publica los parámetros. El modo sombra corre un algoritmo candidato sin aplicarlo (4.7) |
| Servicio de prioridad | Recibe los recorridos del despacho y programa la onda verde (punto crítico 2) |
| Adaptadores de controladores viejos | Uno por familia: traducen su protocolo a los mensajes de la Ciudad (punto crítico 5) |
| Adaptador de navegación | Trae los reportes del proveedor y los escribe en su *stream* |
| Servicio de operación y consola | Configuración de esquinas y zonas, alta y revocación de equipos, forzado de corredores y estado en vivo para la consola |
| Servicio de clips | Ordena la subida de clips, verifica el rol de quien los pide y registra cada acceso |
| Servicio de actualizaciones | Decide las tandas por zona y publica los paquetes firmados |
| Cargador de telemetría | Lee los *streams* e inserta en ClickHouse |

*Tabla. Servicios propios del centro.*

**Mensajería.**

| Componente | Implementación elegida | Razones | Alternativas descartadas | Debilidades |
|---|---|---|---|---|
| Broker MQTT | RabbitMQ con su plugin MQTT, en un cluster de tres nodos: uno por sitio y un tercero en el lugar del testigo [35] | Es el único candidato *open source* con el *clustering* incluido. Su consenso por mayoría es el esquema de dos sitios más un tercer voto. Unas 8.000 conexiones y menos de 10.000 mensajes por segundo son poco para él | - EMQX: la licencia BSL permite un solo nodo<br>- Mosquitto: es de un solo nodo; el *clustering* es pago [37]<br>- VerneMQ: binarios con cuota comercial | El tercer nodo guarda datos, a diferencia de los otros testigos. Las sesiones de las esquinas no se replican: al caer un nodo, la esquina se reconecta y el centro le reenvía los parámetros |
| Bus interno | *Streams* de RabbitMQ en el mismo cluster: un log replicado que cada lector lee a su ritmo y puede releer. Los conteos validados van en un *super stream* con una partición por zona. Cada lector usa el consumidor activo único: lee una instancia, y si cae, otra toma su lugar [35]; [36] | Da varios lectores, relectura para el modo sombra y un optimizador por zona con relevo automático, sin sumar otro sistema | - Kafka con un puente: la más considerada. Suma un segundo sistema y tres piezas en serie, para un volumen que RabbitMQ maneja solo<br>- Colas de quórum: no permiten releer<br>- Sin bus: un lector caído pierde mensajes | Los lectores internos comparten el cluster con las esquinas. Las ventanas de la validación y el último valor por esquina son código propio |

*Tabla. Mensajería del centro.*

Hay ocho *streams*, con 7 días de retención: `conteos`, `navegacion`, `conteos-validados`, `estados`, `eventos`, `parametros`, `parametros-sombra` y `prioridades`. La prioridad de emergencia y las órdenes no dependen del bus: van del servicio que las emite directo al *exchange* de las esquinas, y el bus solo guarda una copia.

**Datos.** Son tres clases de datos, y no todas eligen lo mismo ante el teorema CAP [3]: los planes y los clips, consistencia; la telemetría, disponibilidad (T8).

| Componente | Implementación elegida | Razones | Alternativas descartadas | Debilidades |
|---|---|---|---|---|
| Base transaccional | PostgreSQL con PostGIS. Dos nodos por sitio. Patroni promueve una réplica si cae el primario, y un etcd de tres miembros desempata. Replicación sincrónica entre sitios [38] | Primario–secundario es el modelo más soportado, y no hay que escalar escrituras. Un plan confirmado está en los dos sitios (DIS-2). PostGIS resuelve qué esquinas toca un recorrido | - CockroachDB: ya no tiene edición libre [39]<br>- YugabyteDB: resuelve un problema de escala que no existe<br>- MariaDB con Galera: primario–primario, para escalar escrituras<br>- Replicación asincrónica: puede perder un plan confirmado | Mientras un sitio está caído, lo confirmado queda en uno solo. Durante el relevo, de decenas de segundos, nadie escribe |
| Telemetría | ClickHouse, una base columnar, con una réplica por sitio y replicación asincrónica [40]. Guarda el dato crudo, sin agregados: los mensajes de las esquinas y los parámetros que publicó el centro | Una base columnar es la indicada para consultas de pocas columnas sobre mucho volumen. El crudo permite recalibrar, comparar el modo sombra y volver a simular. No está en el camino crítico: si cae, se pone al día desde los *streams*. No precalcula agregados, a pesar de ser lo habitual en una base analítica, porque la compresión columnar vuelve pagable almacenar el crudo | - TimescaleDB: sus funciones columnares van bajo una licencia propia<br>- InfluxDB 3 Core: es de un solo nodo [41]<br>- Solo PostgreSQL: los reportes competirían con el guardado de los planes<br>- Guardar solo agregados: lo descartado no se recupera | Hasta unos 340 millones de filas por día (cota de S6). Consultas largas sobre el crudo: partición por día y vistas derivadas si hace falta. No tiene copia de respaldo: si se pierden las dos réplicas, solo vuelven los últimos 7 días, desde los *streams* |
| Clips y copias | Ceph con su puerta S3, en modo extendido: datos en los dos sitios y un monitor de desempate en el testigo [42]. Los clips vencen solos a los 60 días, y los vinculados a un procedimiento quedan bloqueados | La Ley 2602 [10] se cumple con funciones del almacenamiento, no con procesos propios que pueden fallar en silencio. Un clip confirmado está en los dos sitios: es evidencia y no se puede volver a pedir | - MinIO: la edición libre quedó sin mantenimiento<br>- SeaweedFS: no se repara solo si falta una copia<br>- Garage: sin versionado ni bloqueo [43]<br>- Un NAS (*Network Attached Storage*) en un sitio: un punto único de falla | Es la pieza más compleja de operar del centro, para un volumen chico. No está en el camino crítico |
| Copias de respaldo | pgBackRest, la herramienta de respaldo de PostgreSQL, hacia un *bucket* con bloqueo que nadie levanta [53]. Un servidor en la ASI *trae* una tercera copia. Una restauración de prueba por mes | Una réplica no es un respaldo: copia también un borrado o un *ransomware*. Traer en vez de enviar hace que una credencial robada del centro no pueda borrar las copias | - Cintas llevadas a mano<br>- Un almacenamiento en una nube pública: es un servicio gestionado | Suma un acuerdo con la ASI |

*Tabla. Persistencia del centro.*

**Plataforma.**

| Componente | Implementación elegida | Razones | Alternativas descartadas | Debilidades |
|---|---|---|---|---|
| Alojamiento | Dos centros de datos comerciales de Buenos Aires, Tier III, en *colocation*. Un **testigo** en un tercer lugar, que solo vota (punto crítico 6) | Sin nube, para cumplir la restricción del enunciado | - El centro de datos de la ASI: su auditoría encontró sistemas obsoletos y registros en papel [12]<br>- Nube con IaaS: la zona local de Buenos Aires depende de otra región [56]<br>- Un solo sitio: ver el punto crítico 6 | Costo de dos alquileres |
| Servicios propios | Contenedores sobre Kubernetes (RKE2, *Rancher Kubernetes Engine 2*), con **un cluster independiente en cada sitio**: tres nodos de control y tres de trabajo [44] | Kubernetes mantiene la cantidad de instancias. Un error de plataforma no alcanza a los dos sitios. RKE2 parte endurecido contra el estándar CIS (*Center for Internet Security*) | - Un cluster estirado entre sitios: un solo dominio de falla<br>- Sin orquestador<br>- Nomad: licencia BSL<br>- OpenShift: pago | Dos clusters para operar |
| Sistemas con estado | Fuera de Kubernetes, en servidores dedicados, instalados con Ansible | Cada uno ya trae su replicación; adentro se apilaría un consenso sobre otro | Operadores dentro de Kubernetes | Dos modelos de operación |
| Despliegue | GitOps: un Argo CD en cada cluster aplica lo que está en Git, primero en un sitio y después en el otro. Un registro de imágenes Harbor por sitio, que solo entrega imágenes firmadas [44] | Queda registro de qué corre en cada sitio, y solo llega a producción lo que salió del *pipeline* | - Un solo Argo CD: cae con su sitio<br>- Desplegar a mano<br>- Registros públicos | Los sitios pueden divergir: una alarma avisa |

*Tabla. Plataforma del centro.*

**Seguridad y observabilidad.**

| Componente | Implementación elegida | Razones | Alternativas descartadas | Debilidades |
|---|---|---|---|---|
| Secretos y autoridad interna | OpenBao, el gestor de secretos derivado de Vault. Aloja una autoridad intermedia, bajo una raíz X.509 propia que está fuera de línea en el HSM (*Hardware Security Module*) de la ASI [46] | Ningún componente del centro puede emitir identidades por su cuenta. Vault, la elección habitual, dejó de ser *open source* en 2023 | - Vault<br>- Una raíz en línea en el centro<br>- Secretos cargados a mano | Arranca sellado: lo abren 3 de 5 custodios |
| Servicios | TLS mutuo entre todos, con certificados de 24 h que cert-manager pide a OpenBao y renueva solo [47] | Quien entra a la red de un sitio no lee ni suplanta | Una malla como Istio: más piezas para unos diez servicios | cert-manager renueva a las 16 h: si OpenBao no firma por más de 8 h, los servicios se quedan sin certificado |
| Operadores | Keycloak, un servidor de identidad, con OpenID Connect y segundo factor obligatorio. Roles: operador, supervisor, funcionario habilitado para video y administrador [47] | La auditoría guarda a la persona real, no una cuenta compartida | Usuarios propios en la base | Si cae, nadie entra a la consola; los semáforos no dependen de ella |
| Observabilidad | OpenTelemetry en los servicios; Prometheus y Alertmanager, Loki, Tempo y Grafana en cada sitio, con discos propios. Cada sitio vigila al otro. La guardia recibe SMS por un módem GSM (*Global System for Mobile Communications*) [47] | La observabilidad no puede caer junto con lo que observa. Ahí se miden los SLO de DIS-1 y DIS-3 y los 5 s de PER-2 | - Un solo Prometheus central<br>- Registros en ClickHouse o en Ceph | Más componentes para operar |

*Tabla. Seguridad y observabilidad del centro.*

### 4.7 El algoritmo adaptativo

| Parte | Decisión | Razones | Alternativas descartadas | Debilidades |
|---|---|---|---|---|
| Quién lo pone | Un algoritmo propio con métodos publicados: el método de Webster, que calcula el ciclo y el reparto según el flujo de cada acceso, como punto de partida, y ajustes por zona y por corredor. Queda detrás de una interfaz: recibe conteos validados y publica parámetros | SCATS y SCOOT son propietarios y traen sus propios protocolos y controladores [15]. La interfaz permite reemplazarlo sin tocar la ingesta ni las esquinas (MAN-1) | - Licenciar SCATS o SCOOT<br>- Un algoritmo descentralizado, como *max-pressure* o SURTRAC [19]: necesita datos de las esquinas vecinas, que no se hablan entre sí, y no garantiza las ondas verdes | El algoritmo y su calibración pasan a ser trabajo de la Ciudad |
| Ritmo | Ajustes chicos y frecuentes, como SCOOT: el reparto cambia de a pocos segundos por ciclo; el desfase, una vez por ciclo; el ciclo, cada pocos minutos [15] | Un salto brusco de plan desordena el tránsito (PER-3, TOL-3) | - Reemplazar el plan completo<br>- Elegir entre planes guardados: menos adaptativo | Tarda varios ciclos en absorber un cambio brusco de la demanda |
| Validación | Tres pasos: el simulador SUMO con datos grabados [20]; el modo sombra, que calcula sin aplicar; y la activación zona por zona con un *feature flag* [6], con vuelta atrás si las métricas empeoran | El modo sombra mide el algoritmo con tránsito real sin que los conductores sufran sus errores | - Pasar del simulador a la calle<br>- Probar directo en una zona | Los umbrales de vuelta atrás se fijan con el piloto |

*Tabla. Decisiones del algoritmo adaptativo.*

Los algoritmos se comparan por tiempo de viaje, demora, detenciones y largo de cola. El optimizador nunca publica un plan por debajo de los mínimos de seguridad; si lo hiciera, la esquina lo rechaza igual (SEG-1). Si el algoritmo falla, cada esquina sigue con sus últimos parámetros y después con su plan local, como piden los documentos modelo de la FHWA [16].

### 4.8 Modelo de datos

```mermaid
erDiagram
  direction LR
  ZONA ||--o{ ESQUINA : agrupa
  ZONA ||--o{ ACTIVACION : recibe
  ALGORITMO ||--o{ ACTIVACION : "se activa en"
  FAMILIA_CONTROLADOR |o--o{ ESQUINA : "adapta las viejas"
  CORREDOR ||--|{ TRAMO : ordena
  ESQUINA ||--o{ TRAMO : integra
  ESQUINA ||--|{ ACCESO : tiene
  ESQUINA ||--|{ FASE : tiene
  FASE }|--o{ ACCESO : "da verde a"
  FASE ||--o{ CONFLICTO : "fase A"
  FASE ||--o{ CONFLICTO : "fase B"
  ESQUINA ||--o{ PLAN : "tiene versiones de"
  ESQUINA ||--o{ EQUIPO : aloja
  ESQUINA ||--o{ ORDEN_TRABAJO : recibe
  ESQUINA ||--o{ CLIP : origina
  CLIP |o--o{ AUDITORIA : "es accedido en"

  ESQUINA {
    string id PK
    geometry ubicacion
    string criticidad
  }
  FASE {
    int verde_minimo_s
    int despeje_peatonal_s
    int amarillo_s
    int todo_rojo_s
  }
  PLAN {
    string franja
    int ciclo_s
    int desfase_s
    int version
    timestamp vigente_desde
  }
  CLIP {
    string motivo
    boolean bloqueado
    date vence
  }
  AUDITORIA {
    string usuario "identificador en Keycloak"
    string accion
    timestamp momento
  }
```

*Figura 5. Entidades y relaciones de la base transaccional.*

La zona es un dato del centro: rezonificar es cambiar una fila, sin tocar la esquina. Solo las esquinas que siguen con un controlador viejo tienen familia, que dice qué adaptador les habla. `CONFLICTO` une dos fases que no pueden estar en verde a la vez, y cada fase dice a qué accesos da verde: con eso el optimizador reparte el verde según el flujo de cada acceso. Las fases, los conflictos y los mínimos se definen acá, pero llegan a la esquina con un técnico, junto con la programación del monitor (5.1): el centro guarda la copia con la que el optimizador evita publicar parámetros que la esquina rechazaría.

`PLAN` guarda, con sus versiones, el plan local de cada esquina: el ciclo y el desfase de cada franja horaria, que usa cuando no tiene parámetros del centro, y que le llegan por una `orden`. Los parámetros que el optimizador publica en cada ciclo no pasan por esta base: viven en el *stream* `parametros`, y el cargador los lleva a ClickHouse. Así, un relevo de PostgreSQL no frena la optimización.

`EQUIPO` guarda el tipo, el certificado, el estado y la versión de cada equipo, y sirve también como el registro de cámaras que exige la Ley 2602 [10]. `ACTIVACION` guarda en qué zonas está activo o en sombra cada algoritmo, y `AUDITORIA`, quién hizo qué y cuándo; si fue ver un clip, queda unida a ese clip (SEG-6). Los usuarios y sus roles no están en este modelo: los administra Keycloak (4.6), y la auditoría guarda el identificador que Keycloak le da a cada persona. La lógica vive en los servicios: no hay procedimientos almacenados.

### 4.9 Lenguajes, *frameworks* y bibliotecas

| Dónde | Elección | Razones | Alternativas descartadas | Debilidades |
|---|---|---|---|---|
| Esquina | Rust. Decodifica los mensajes V2X con `rasn` y verifica las firmas con `aws-lc-rs`, que tiene un módulo con validación FIPS [33]. Protocol Buffers con `prost` [49] | Tiempo real sin pausas y sin errores de memoria, en una placa chica | - C o C++; Java o Go<br>- Bibliotecas criptográficas sin auditar<br>- Una pila V2X comercial: es privativa | Pocos programadores de Rust; `prost` está en mantenimiento pasivo [49] |
| Servicios del centro | Java 25 con Spring Boot 4 sobre Eclipse Temurin, con el soporte de *streams* de Spring AMQP (*Advanced Message Queuing Protocol*) [36]; [48] | El relevo por zona de los *streams* está documentado para Java y Spring: un solo lenguaje en el *backend* ayuda a la mantenibilidad. Las pausas de la JVM, de milisegundos, están lejos de los 2 s y 5 s de los escenarios | - Un lenguaje por servicio<br>- TypeScript o Rust: no se verificó su soporte de *super streams*<br>- Kafka Streams o Flink: más sistemas para un volumen chico<br>- El JDK de Oracle: licencia que cambia | Cada servicio usa más memoria y arranca más lento que con otras opciones |
| Consola | React con TypeScript. Mapa con MapLibre GL JS sobre *tiles* de OpenStreetMap servidas desde el centro [50]. Estado en vivo por WebSocket | El grupo ya construyó una interfaz así. Sin servicios externos | - Mapbox GL JS: dejó de ser libre<br>- Google Maps: servicio privativo | Las *tiles* del mapa hay que generarlas y servirlas |
| Simulación y análisis | Python con SUMO [20]. No corre en producción | Es el ecosistema de la simulación de tránsito | Reescribirlo en Java | Suma un cuarto lenguaje, aunque no llega a producción |

*Tabla. Lenguajes, frameworks y bibliotecas.*

### 4.10 Metodologías y procesos

El proyecto mezcla tres tipos de trabajo, y cada uno usa el método que le corresponde según el tamaño, el equipo y la estabilidad de los requisitos.

| Trabajo | Método | Por qué | Alternativas descartadas |
|---|---|---|---|
| Licitaciones, obras y migración por zonas | Plan predictivo | Requisitos estables y plazos legales | Scrum para todo: una licitación no entra en un *sprint* |
| Software del centro y de la esquina | Scrum | Va a cambiar con lo que se mida en la calle | Predictivo para todo: sirve cuando los requisitos son estables |
| Operación y mantenimiento | Kanban | Es un flujo continuo: unas 11 esquinas con fallas por día (CON-1) | Kanban para todo: cuesta planificar un desarrollo grande |

*Tabla. Metodología por tipo de trabajo.*

Los hitos del plan coinciden con el fin de los *sprints*, y el equipo de operación participa de cada revisión.

```mermaid
flowchart TB
  classDef etapa fill:#e8eef5,stroke:#7a8ca3,color:#1d1d1f
  subgraph REPO["Monorepo [servidor Git propio, dos aprobaciones y dueños de carpeta]"]
    f["formato/<br/>archivos .proto"]
    c["centro/<br/>servicios y consola"]
    e["esquina/<br/>control, enlace,<br/>V2X y video"]
    p["plataforma/<br/>Argo CD y Ansible"]
    s["simulacion/<br/>SUMO y análisis"]
  end
  subgraph PC["Pipeline del centro"]
    c1["Pruebas unitarias"]:::etapa --> c2["Integración con RabbitMQ y<br/>PostgreSQL reales [Testcontainers]"]:::etapa --> c3["Compatibilidad del formato<br/>[buf breaking]"]:::etapa --> c4["Inventario y vulnerabilidades<br/>[Trivy]"]:::etapa --> c5["Firma de la imagen [cosign]<br/>y registro [Harbor]"]:::etapa --> c6["Sitio A, prueba de humo<br/>y sitio B [Argo CD]"]:::etapa
  end
  subgraph PE["Pipeline de la esquina"]
    e1["Pruebas unitarias"]:::etapa --> e2["Banco: controlador ATC real,<br/>monitor de conflictos<br/>y bucles simulados"]:::etapa --> e3["Simulación con datos<br/>grabados [SUMO]"]:::etapa --> e4["Firma del paquete<br/>[compuerta manual,<br/>clave en el HSM]"]:::etapa --> e5["Tandas: zona piloto,<br/>5 %, 20 % y el resto"]:::etapa
  end
  c --> c1
  f --> c3
  e --> e1
```

*Figura 6. Vista de desarrollo: carpetas del monorepo y los dos pipelines.*

- **Repositorio.** Un monorepo en un servidor Git *open source*, que el equipo opera en los servidores del centro. Todo cambio pide dos aprobaciones, y si toca `esquina/` o `formato/`, una es de un dueño de esa carpeta. La regla obliga también a los administradores. Se descartó un servicio de repositorios en la nube y un producto con licencia privativa [57].
- ***Pipelines*.** Los procesos críticos van codificados, con porcentajes crecientes y vuelta atrás automática. Hay pruebas unitarias, de integración, de sistema y de humo. El banco con un controlador real es la prueba de sistema de la esquina. La firma del paquete de la esquina es una compuerta manual: usa una clave que está fuera de línea. Las herramientas de cada etapa están verificadas en su licencia [49]; [53]. El registro solo entrega imágenes firmadas; como mejora queda un segundo control dentro de cada cluster.
- **Operación.** SLO con presupuesto de error, guardia con alertas, análisis de incidentes sin buscar culpables, una prueba anual de caída de un sitio y una restauración de prueba por mes.
- **Seguridad del proceso.** Cada dependencia nueva pasa por una revisión de licencia. Una prueba de penetración por año, del centro y de un gabinete.

### 4.11 Cómo resuelve la arquitectura cada atributo

| Atributo | Mecanismos principales | Escenarios | Detalle |
|---|---|---|---|
| Seguridad: sin accidentes | Monitor de conflictos de hardware; validación de cada plan contra la matriz de conflictos local; transiciones que nunca acortan el despeje peatonal, el amarillo ni el todo rojo; regla fija de desempate | SEG-1, 2, 3, 7 | 5.1, 5.2 |
| Seguridad: ante ataques | Un certificado por equipo, con la clave en un chip; esquinas que solo hablan con el centro; permisos por tópico; pedidos de prioridad firmados, con hora y posición; raíces fuera de línea en otro organismo; validación cruzada de las fuentes; roles y auditoría | SEG-4, 5, 6, 8, 9, 10 | 5.2, 5.3, 5.4 |
| Tolerancia a fallos | Modos de la esquina ordenados, en los que bajar un escalón nunca requiere al centro; hora satelital; batería; enlace celular de respaldo; servicios aislados entre sí | TOL-1 a 8 | 5.1, 5.4 |
| Performance | La prioridad se decide en la esquina, y en el centro, con las esquinas en memoria y sin pasar por el bus; ajustes chicos por ciclo; *streams* con latencia de milisegundos | PER-1 a 4 | 5.2, 4.7 |
| Disponibilidad | Dos sitios y un testigo; relevo automático de cada sistema; certificados de un día para los vehículos | DIS-1 a 4 | 5.6 |
| Interoperabilidad | Normas abiertas (ATC, V2X, MQTT, S3); formato de mensajes publicado; un adaptador por familia o proveedor | INT-1 a 5 | 5.5, 4.5 |
| Confiabilidad | *Watchdog* y procesos separados; dos versiones instaladas; registro local con número de secuencia | CON-1 a 4 | 5.1 |
| Mantenibilidad | Algoritmo detrás de una interfaz, con simulador, modo sombra y *feature flags*; una sola aplicación de control, actualizada por tandas; roles de prioridad por configuración | MAN-1 a 3 | 4.7, 4.10 |

*Tabla. Cómo resuelve la arquitectura cada atributo.*

## 5. Puntos críticos

Los puntos críticos salen de los cinco escenarios (A, A) del árbol, agrupados por componente para no repetir. Se suma el centro en dos sitios: no es (A, A), pero concentra el mayor riesgo técnico del diseño. Cada punto sigue la misma plantilla: escenarios, decisión y alternativas, diseño, modos de falla, verificación y riesgos que quedan.

| # | Punto crítico | Escenario (A, A) | Otros escenarios que cubre |
|---|---|---|---|
| 5.1 | La esquina autónoma | TOL-1 | TOL-2, 3, 4, 6 y 8; SEG-1, 2 y 10; CON-2, 3 y 4 |
| 5.2 | La prioridad de emergencia | PER-2 | PER-1; TOL-7; SEG-3, 4, 7 y 9; DIS-3 y 4; INT-5 |
| 5.3 | Identidad y compromiso de los equipos de campo | SEG-5 | SEG-6 |
| 5.4 | Validación cruzada de las fuentes | SEG-8 | TOL-5; INT-2 |
| 5.5 | Convivencia con los controladores viejos | INT-4 | INT-1 |
| 5.6 | El centro en dos sitios | — | DIS-1, 2 y 3 |

*Tabla. Puntos críticos y escenarios que cubren.*

### 5.1 La esquina autónoma

**Escenarios.** TOL-1: se corta el enlace, y la esquina pasa a ajustarse sola dentro del ciclo en curso, sin intermitente ni cortar una fase. Alrededor están la coordinación sin el centro (TOL-2), la vuelta gradual (TOL-3), las fallas de sensores y de energía (TOL-4, TOL-6) y la operación sin accidentes (SEG-1, SEG-2).

**Decisión.** Hardware ATC comprado por norma y una aplicación de control propia, igual en todas las esquinas (4.4). Con un controlador cerrado, este punto se reduciría a «lo hace el fabricante». La opción centralizada pura (4.2) no cumple el escenario.

**Diseño.**

```mermaid
flowchart TB
  classDef comp fill:#85bbf0,stroke:#5d82a8,color:#000000
  classDef ext fill:#e8eef5,stroke:#7a8ca3,color:#1d1d1f
  bus["Bus del gabinete"]:::ext
  subgraph APP["Aplicación de control [proceso en Rust]"]
    direction TB
    cli["Cliente del bus"]:::comp
    val["Validador de planes<br/>[matriz de conflictos y mínimos]"]:::comp
    prio["Gestor de prioridad<br/>[firma, hora, posición y rol]"]:::comp
    modos["Gestor de modos<br/>[máquina de estados]"]:::comp
    tact["Control táctico<br/>[extiende, corta o saltea fases]"]:::comp
    hora["Sincronizador de hora<br/>[satélite, TCXO y centro]"]:::comp
    motor["Motor de fases<br/>[secuencia y transiciones seguras]"]:::comp
    hal["Interfaz ATC 5401"]:::comp
  end
  io["Lámparas, bucles<br/>y señal de vida"]:::ext
  bus <--> cli
  cli --> val --> modos
  cli --> prio --> motor
  modos --> motor
  tact --> motor
  hora --> motor
  hora --> prio
  motor --> hal
  hal --> tact
  hal <--> io
```

*Figura 7. C4, nivel 3: componentes de la aplicación de control.*

- **Un solo motor de fases.** El modo solo define quién fija los tiempos del ciclo siguiente. La secuencia y las transiciones seguras las ejecuta siempre el mismo motor. Por eso cambiar de modo no corta una fase ni pasa por el intermitente (TOL-1).
- **Validar.** Antes de aplicar un plan, la aplicación lo compara con la matriz de conflictos y con los mínimos de cada fase, que tiene guardados. Se cargan en el gabinete, junto con la programación del monitor, y no se cambian desde el centro. Si no pasa, lo rechaza y contesta por qué (SEG-1).
- **Hora.** El receptor satelital da la hora, y el TCXO la sostiene si falta la señal: deriva menos de 0,1 s por día, contra 1,7 s de un cuarzo común. Si la hora satelital salta o se aleja de la del centro, la esquina deja de usarla y avisa (SEG-10).
- **Procesos separados.** El control, el agente de enlace, el adaptador V2X y el bus son procesos distintos: una falla de comunicaciones no tira el control.

```plantuml
hide empty description
state "Arranque seguro" as Arranque
state "Amarillo intermitente" as Inter
state "Apagado ordenado" as Apagado
state "En operación" as Op {
  state "Plan central" as Central
  state "Adaptativo local" as Local
  state "Horario fijo" as Fijo
  state "Vuelta gradual" as Vuelta
  [*] --> Local
  Local --> Vuelta : llegan parámetros vigentes
  Fijo --> Vuelta : llegan parámetros vigentes
  Vuelta --> Central : en no más de 3 ciclos
  Vuelta --> Local : se corta el enlace
  Central --> Local : vencen los parámetros\no se corta el enlace
  Local --> Fijo : no queda ningún detector
  Fijo --> Local : vuelve un detector
}
[*] --> Arranque
Arranque --> Op : secuencia de arranque completa
Op --> Inter : monitor de conflictos\no falla grave
Op --> Apagado : batería agotada
Inter --> Arranque : reinicio o intervención
Apagado --> Arranque : vuelve la energía
```

*Figura 8. UML de estados: modos de la esquina. Bajar un escalón nunca requiere al centro, y el monitor de conflictos actúa en cualquier modo.*

- **Pasar a local.** Los parámetros del centro llevan su vencimiento. Si vencen sin reemplazo, la esquina toma el ciclo y el desfase de su plan local por franja horaria, anclados a la hora satelital, y reparte el verde con sus detectores. Como todas las esquinas comparten la hora, las ondas verdes del plan local se mantienen sin el centro (TOL-2).
- **Volver.** Cuando llegan parámetros vigentes, la esquina se acerca de a pocos segundos por ciclo, en no más de 3 ciclos (TOL-3).
- **Prioridad.** No es un modo: es una transición que el motor ejecuta en cualquier modo operativo (5.2).

**Modos de falla.**

- **Se corta el enlace o cae el centro.** Adaptativo local dentro del ciclo en curso. El agente guarda 24 h de conteos y eventos y los reenvía al volver (CON-4).
- **Se corta la fibra.** El agente pasa al celular, y el centro sigue viendo la esquina (TOL-8).
- **Falla un bucle o una cámara.** Las dos fuentes dejan de coincidir. El acceso sigue con la otra; sin ninguna, horario fijo (TOL-4).
- **Se cuelga la aplicación.** Deja de dar la señal de vida, y a los 1,5 s el monitor pasa la esquina a intermitente y queda en falla hasta que lo restablecen [24]. El *watchdog* reinicia la aplicación en menos de 30 s, y esta avisa al centro. Cuando un técnico restablece el monitor, la esquina pasa por el arranque seguro y sigue en modo local (CON-2). La aplicación no puede borrar la falla del monitor: si pudiera, un error del software anularía la protección de hardware.
- **Un error enciende verdes en conflicto.** El monitor de conflictos pasa a intermitente en menos de 0,5 s (SEG-2).
- **Falla el agente, el bus o la computadora de video.** El control sigue, con los bucles y en modo local.
- **Se corta la luz.** Batería; se apaga el video. Si se agota, apagado ordenado. Al volver, la esquina completa el arranque seguro antes de atender una prioridad [21] (TOL-6).
- **Falla una actualización.** Vuelve la versión anterior (CON-3).

**Verificación.** En el *pipeline*: un banco con un controlador ATC real, el monitor de conflictos y bucles simulados, donde se inyectan cortes de enlace, planes inválidos y cuelgues; después, la simulación con datos grabados y la distribución por tandas. En producción: el modo de cada esquina, las actuaciones del monitor de conflictos (CON-1) y las esquinas con batería o con celular llegan como métricas.

**Riesgos que quedan.** La Ciudad pasa a mantener software de control, y la placa del controlador puede quedar justa de recursos (R3, sección 7.2).

### 5.2 La prioridad de emergencia

**Escenarios.** PER-2: el despacho informa un recorrido, y el centro programa la onda verde en menos de 5 s. PER-1: el vehículo pide paso, y la esquina inicia la transición en menos de 2 s. Alrededor están las reglas de seguridad (SEG-3, SEG-7), los pedidos falsos (SEG-4, SEG-9) y la disponibilidad (TOL-7, DIS-3, DIS-4).

Son dos mecanismos independientes. Por la esquina, el vehículo pide paso por radio y la esquina resuelve sola. Por el centro, el despacho informa el recorrido y la onda verde se programa con anticipación. **Sin el centro no se pierde la prioridad: se pierde la anticipación** (TOL-7).

**Decisión y alternativas.**

| Parte | Decisión | Razones | Alternativas descartadas |
|---|---|---|---|
| Medio | V2X: radio directa en 5,9 GHz, con mensajes estándar. Pedido y respuesta de SAE J2735, requisitos de SAE J2945/B y firma IEEE 1609.2 [27] | Interoperabilidad y menos *lock-in*: varios fabricantes, seguridad ya especificada y equipos certificables. La Ciudad ya lo prueba en la calle [14]. Sirve también para colectivos (MAN-2) y para otras jurisdicciones (INT-5) | - Radio en banda libre con formato propio: cada proveedor lo desarrolla a medida; queda como plan alternativo<br>- Infrarrojo: necesita línea de vista<br>- Celular a través del centro: sin el centro no hay prioridad |
| Variante de radio | C-V2X en las unidades de vía y en la flota. La radio queda detrás de un adaptador | Hay más fabricantes [32], y es la dirección de Estados Unidos [29]. En Brasil, que reservó la banda, el sector apuesta a C-V2X [30]. Cambiar de variante cambia la radio, no el software | - Unidades duales con ITS-G5: las lista un solo fabricante<br>- El perfil europeo de mensajes: menos equipos con esa combinación |
| Autenticación | El vehículo firma con una clave en un chip seguro. Su certificado dura un turno o un día. La esquina tiene precargada la clave de la autoridad y verifica sola la firma, la hora, la posición y el rol [31] | Funciona con el centro caído. La firma dice quién pide; la hora descarta lo repetido; la posición, lo imposible. Un equipo robado deja de servir solo | - Un código fijo por vehículo: se graba y se repite<br>- Una clave por flota: un equipo robado compromete a toda la flota |
| Quién verifica | La aplicación de control. La unidad de vía reenvía los bytes firmados sin verificarlos, como prevé su especificación [28] | La confianza queda en el software de la Ciudad. Una unidad comprometida puede descartar pedidos, no inventarlos | Que verifique la unidad de vía: la seguridad queda en la caja de un tercero |
| Perfil de firma | Un subconjunto de IEEE 1609.2: certificados explícitos, ECDSA sobre P-384 y una cadena de un solo nivel | Una flota cerrada no necesita toda la norma. El código propio se reduce a decodificar, verificar dos firmas y comprobar campos [33] | - Toda la norma<br>- Certificados implícitos: aritmética de curvas propia |
| Autoridad certificante | La opera la ASI, con la raíz fuera de línea en un HSM | Quien tome el centro no puede emitir certificados de vehículos | El equipo de tránsito: los mismos administradores controlarían el centro y los certificados |
| Desempate | Ambulancias y bomberos tienen el mismo nivel, y gana el primer pedido válido. Los colectivos, si se suman, ceden | Es predecible y fácil de probar | - Por tipo de vehículo<br>- Por menor tiempo de llegada: depende de estimaciones que cambian |
| Peatones | La transición corta el «camine», pero nunca el despeje peatonal, el amarillo ni el todo rojo | La seguridad está antes que la performance | Acortar el despeje: la norma estadounidense lo admite [21], pero deja peatones en la calzada |

*Tabla. Decisiones de la prioridad de emergencia.*

Con unos 15 s de despeje peatonal, 5 s de amarillo y todo rojo y 15 s para vaciar la cola, a 60 km/h la esquina tiene que recibir el pedido a unos 580 m. En cuadras de 100 m, ese alcance cubre varias esquinas a la vez, así que la onda verde local se forma sola.

**Diseño.**

```mermaid
flowchart LR
  classDef comp fill:#85bbf0,stroke:#5d82a8,color:#000000
  classDef ext fill:#e8eef5,stroke:#7a8ca3,color:#1d1d1f
  desp["Central de<br/>despacho"]:::ext
  subgraph PRI["Servicio de prioridad [Spring Boot]"]
    api["API de recorridos<br/>[HTTPS versionada,<br/>TLS mutuo]"]:::comp
    geo["Resolución<br/>del recorrido<br/>[esquinas y accesos<br/>en memoria]"]:::comp
    plan["Planificador<br/>[hora de llegada<br/>a cada esquina]"]:::comp
    pub["Publicador<br/>[un mensaje<br/>por esquina]"]:::comp
    seg["Seguimiento<br/>[respuestas y<br/>prioridades por radio]"]:::comp
  end
  pg[("PostgreSQL<br/>y PostGIS")]:::ext
  mq["RabbitMQ"]:::ext
  al["Alertas"]:::ext
  desp --> api --> geo --> plan --> pub
  pub -->|"publica"| mq
  geo -.->|"carga al arrancar<br/>y cuando cambia"| pg
  seg -->|"lee el stream<br/>de eventos"| mq
  seg -->|"prioridad por radio<br/>sin despacho"| al
```

*Figura 9. C4, nivel 3: componentes del servicio de prioridad.*

```plantuml
participant "Central de despacho" as D
participant "Servicio de prioridad" as P
participant "RabbitMQ" as B
participant "Esquinas del recorrido" as E
D -> P : Recorrido del vehículo [HTTPS]
activate P
P -> P : Resuelve esquinas y accesos, en memoria
P -> P : Calcula la hora de llegada a cada esquina
P ->> B : prioridad, una por esquina
P --> D : Aceptado, con el identificador del pedido
deactivate P
B ->> E : prioridad [MQTT, QoS 1]
activate E
E -> E : Valida y programa la transición segura
E ->> B : respuesta
deactivate E
B ->> P : respuesta, por el stream de eventos
note over P, E : Menos de 5 s (PER-2)
```

*Figura 10. UML de secuencia: onda verde programada por el centro (PER-2). El pedido va directo al exchange de las esquinas, sin pasar por los streams del bus ni consultar la base.*

```plantuml
participant "Unidad de a bordo" as V
participant "Unidad de vía" as R
participant "Adaptador V2X" as A
participant "Aplicación de control" as C
R ->> V : Geometría del cruce y estado de las fases, firmados
V ->> R : Pedido firmado con esquina, acceso, giro y llegada [C-V2X]
R ->> A : Reenvío sin verificar [UDP]
A ->> C : Bytes firmados [bus del gabinete]
activate C
C -> C : Verifica el certificado y la firma [IEEE 1609.2]
C -> C : Verifica hora (menos de 1 s), posición y rol
alt Pedido válido
  C -> C : Corta el «camine» y respeta despeje, amarillo y todo rojo
  C ->> A : Respuesta de aceptación
  A ->> R : Entrega para difundir [UDP]
  R ->> V : Respuesta firmada por la unidad de vía
else Pedido inválido
  C -> C : Lo descarta y publica el evento
end
deactivate C
note over R, C : Menos de 2 s desde que llega el pedido (PER-1)
```

*Figura 11. UML de secuencia: pedido de paso a la esquina (PER-1). No intervienen la red de campo ni el centro.*

El servicio de prioridad mantiene las esquinas y sus ubicaciones en memoria, así que los 5 s no dependen de la base ni de un relevo. Corre separado del optimizador, y el camino del pedido no pasa por el bus: una saturación de la ingesta no lo afecta (TOL-5). El seguimiento lee aparte el *stream* de eventos, para registrar las respuestas y detectar una prioridad por radio que no coincide con ningún despacho. Para un vehículo de otra jurisdicción (INT-5), alcanza con que la ASI reconozca a su autoridad y con distribuir esa clave a las esquinas, como una actualización más. Un mismo vehículo no sostiene la prioridad en una esquina más de un tiempo máximo (SEG-9).

**Modos de falla.**

- **Cae el centro.** Queda el pedido por radio. Se pierde la anticipación (TOL-7).
- **Esquina sin unidad de vía (vieja, o todavía sin equipar).** Solo recibe la onda verde del centro.
- **Interferencia en la radio.** No hay prioridad, y la esquina sigue con su operación normal, que es segura. Interferir no concede nada.
- **Cae la autoridad certificante.** Los certificados duran un día y se renuevan al empezar cada turno, que es más corto: una caída de horas no llega a vencerlos (DIS-4).
- **Equipo robado.** Certificado corto y tiempo máximo por esquina. Con el centro vivo, se detecta una prioridad que no coincide con ningún despacho.
- **Cae un sitio.** El despacho conoce las direcciones de los dos. El pedido lleva un identificador, y la esquina descarta el repetido (DIS-3).

**Verificación.** En el banco, con unidades de vía y de a bordo certificadas: mensajes firmados reales, pedidos repetidos, posiciones falsas y certificados vencidos. En producción: la traza de cada pedido, del despacho a la respuesta de la esquina, mide los 5 s, y el SLO de DIS-3 se calcula con su presupuesto de error. El alcance de la radio se mide en la calle antes de desplegar.

**Riesgos que quedan.** La banda no está atribuida, el alcance no está validado, y la verificación de la firma es código de seguridad propio (R1, R2 y R4).

### 5.3 Identidad y compromiso de los equipos de campo

**Escenarios.** SEG-5: se compromete un gabinete; el atacante no alcanza otras esquinas ni el centro, y la credencial se revoca en menos de 15 min. SEG-6: nadie sin permiso cambia tiempos ni ve video.

Son unos 4.000 gabinetes en la vía pública: alguno se va a abrir. El diseño no busca impedirlo, sino acotar lo que se obtiene y detectarlo.

**Decisión.** Cada cosa que habla tiene su propia identidad, y ninguna raíz está en el centro.

| Qué identifica | Quién emite | Dónde vive la clave | Duración |
|---|---|---|---|
| Controlador y computadora de video | Autoridad intermedia en OpenBao, bajo una raíz fuera de línea en el HSM de la ASI | En el chip TPM del equipo; nunca sale | 30 días; renueva a los 15 |
| Servicios del centro | La misma intermedia, con cert-manager | En el contenedor | 24 h |
| Vehículos | Autoridad de la ASI, con formato IEEE 1609.2 | En un chip seguro | Un turno o un día |
| Unidades de vía | La misma autoridad de la ASI | En la unidad | La fija el pliego |
| Paquetes de software | Clave de firma en el HSM de la ASI | En el HSM | — |
| Operadores | Keycloak, con segundo factor | — | La sesión |

*Tabla. Identidades del sistema.*

Alternativas descartadas: un protocolo de enrolamiento estándar como EST, que OpenBao no trae y pediría un servicio propio en el camino de la seguridad; ACME, que exige que la autoridad llegue al equipo [46]; cargar la clave en fábrica, porque pasa por manos del fabricante; y un certificado que no vence. Las dos raíces van separadas, para no ampliar lo que se pierde si una se compromete.

**Diseño.**

```plantuml
actor "Técnico" as T
participant "Servicio de operación" as O
participant "OpenBao" as S
participant "Agente de enlace" as G
participant "RabbitMQ" as B
T -> O : Alta del equipo, con su orden de trabajo
O -> S : Pide un token de un solo uso
S --> O : Token
O --> T : Token
T -> G : Carga el token en el equipo
G -> G : Genera la clave dentro del TPM
G -> S : Pedido de certificado y token [HTTPS]
S --> G : Certificado de 30 días
G -> B : Conexión MQTT con TLS mutuo
B -> B : El usuario sale del certificado y solo accede a su árbol de tópicos
G ->> B : estado
B ->> G : parametros vigentes
note over G, S : A los 15 días renueva solo, autenticado con el certificado vigente
```

*Figura 12. UML de secuencia: enrolamiento de una esquina.*

```plantuml
participant "Esquina" as G
participant "RabbitMQ" as B
participant "Servicio de operación" as O
participant "Firewall de campo" as F
participant "OpenBao" as S
actor "Operador" as P
alt Puerta abierta
  G ->> B : evento de puerta abierta, por fibra o celular y con batería
  B ->> O : evento
  O -> O : No hay una orden de trabajo abierta para esa esquina
else Anomalía lógica
  O ->> P : Alerta
  P -> O : Decide revocar
end
O -> B : Borra el usuario y cierra la conexión
O -> F : Bloquea la dirección
O -> S : Revoca el certificado
O ->> P : Aviso de la revocación
note over G : La esquina sigue sola con sus bucles (TOL-1)
note over B, P : Menos de 15 min desde la detección (SEG-5)
```

*Figura 13. UML de secuencia: detección del compromiso y revocación.*

La detección combina dos señales. Un sensor en la puerta del gabinete, que se contrasta con las órdenes de trabajo: sin orden, la revocación es automática. Y reglas sobre lo que ya se registra: el mismo certificado desde dos direcciones, intentos de publicar en tópicos ajenos, renovaciones fuera de término y conteos que la validación cruzada descarta seguido. Esas anomalías dan más falsos positivos, así que las decide un operador. Revocar cuesta poco: la esquina sigue sola y vuelve con un enrolamiento nuevo.

| El atacante intenta | Resultado |
|---|---|
| Alcanzar otras esquinas | No puede: las esquinas solo hablan con el centro |
| Publicar o leer en nombre de otra esquina | El broker lo rechaza: los permisos atan cada certificado a su árbol de tópicos |
| Mandar un plan peligroso | No tiene cómo, y la esquina lo validaría igual (SEG-1) |
| Conceder prioridades | No puede: los certificados de los vehículos son de otra autoridad |
| Instalar software | No puede: los paquetes van firmados con una clave que está en la ASI |
| Clonar la identidad en otro equipo | No puede: la clave no sale del TPM |
| Ver video | A lo sumo, los 15 min del búfer de esa esquina |

*Tabla. Qué obtiene quien compromete un gabinete.*

**Acceso de las personas (SEG-6).** Nadie accede al almacenamiento de clips en forma directa. El servicio de clips verifica el rol, registra el acceso con la identidad real y entrega un enlace temporal. El ajuste de tiempos es automático, así que los permisos protegen lo que sí hacen las personas: configurar, forzar un corredor y ver video.

**Modos de falla.**

- **OpenBao reinicia y arranca sellado.** Los certificados vigentes siguen sirviendo. Lo abren 3 de 5 custodios. Con un nodo por sitio y otro en el testigo, el reinicio de uno no corta el servicio.
- **Una esquina pasa semanas sin conexión.** Vence su certificado. Sigue operando sola, una alerta avisa, y un técnico la vuelve a enrolar.
- **Falsa alarma del sensor.** La esquina queda revocada, sigue sola y se vuelve a enrolar.
- **Un atacante anula el sensor y se queda quieto.** No se detecta hasta que hace algo. Lo acota la tabla anterior (R10).
- **Toman el centro.** Se revoca la autoridad intermedia y se emite otra desde la raíz. Las esquinas renuevan su certificado, sin cambiar las claves que tienen precargadas.

**Verificación.** Pruebas de integración de los permisos por tópico contra un RabbitMQ real; un simulacro de revocación con el tiempo medido; la prueba de penetración anual del centro y de un gabinete.

**Riesgos que quedan.** Un compromiso silencioso (R10).

### 5.4 Validación cruzada de las fuentes

**Escenarios.** SEG-8: alguien inyecta reportes de navegación falsos, y el sistema no cambia los tiempos. TOL-5: si el proveedor de navegación se cae o se satura, la optimización sigue. INT-2: cambiar de proveedor solo cambia su adaptador.

El ajuste de los tiempos es automático. El ataque que nace de esa automatización es engañar a los sensores en vez de entrar al sistema, y los reportes de navegación vienen de un tercero y de teléfonos que cualquiera manipula.

**Decisión.** Un filtro obligatorio entre las fuentes y el optimizador: el optimizador solo lee conteos validados. Va separado del optimizador, para que un algoritmo nuevo no tenga que repetir la validación (MAN-1). Se descartó sumar Kafka Streams o Flink: son más sistemas para ventanas de un minuto sobre un volumen chico.

**Diseño.**

```mermaid
flowchart LR
  classDef comp fill:#85bbf0,stroke:#5d82a8,color:#000000
  classDef pipe fill:#e8eef5,stroke:#7a8ca3,color:#1d1d1f
  s1[["stream<br/>conteos<br/>[bucles y<br/>cámaras]"]]:::pipe
  s2[["stream<br/>navegacion"]]:::pipe
  subgraph VAL["Validación cruzada [Spring Boot, consumidor activo único]"]
    lec["Lectores<br/>[descartan<br/>repetidos]"]:::comp
    ven["Ventanas<br/>de 1 min<br/>por zona<br/>[en memoria]"]:::comp
    cmp["Comparador<br/>[reglas de<br/>coincidencia]"]:::comp
    esc["Escritor<br/>[la zona es<br/>la clave]"]:::comp
  end
  s3[["super stream<br/>conteos-validados<br/>[una partición<br/>por zona]"]]:::pipe
  opt["Optimizador<br/>de cada zona"]:::comp
  al["Métricas<br/>y alertas"]:::pipe
  s1 --> lec
  s2 --> lec
  lec --> ven --> cmp --> esc --> s3 --> opt
  cmp -->|"descartes y<br/>detectores en falla"| al
```

*Figura 14. C4, nivel 3, y flujo de datos de la validación cruzada: los streams son los pipes, y el servicio, el filtro.*

Reglas del comparador:

1. El bucle es la referencia, y la cámara lo contrasta, acceso por acceso. La falla de un detector la detecta la esquina (TOL-4, 5.1); el centro deja de usar esa fuente y sigue con las demás.
2. Un reporte de navegación solo nunca cambia los tiempos. Se usa si coincide con lo que miden los bucles y las cámaras de la zona; si no, se descarta y se cuenta.
3. Cada conteo validado lleva su calidad: cuántas fuentes lo respaldan.
4. Los descartes repetidos de una fuente o de una esquina disparan una alerta, que también alimenta la detección de 5.3.

Las ventanas de un minuto de toda la ciudad son un estado chico, que el servicio guarda en memoria. Si la instancia activa cae, la que la reemplaza relee los últimos minutos del *stream*.

**Modos de falla.**

- **El proveedor de navegación no responde o se satura.** Su adaptador corta las llamadas (*circuit breaker* [4]) y tiene su propio *stream*. La validación sigue con bucles y cámaras (TOL-5).
- **Cambia el proveedor o su formato.** Solo cambia su adaptador (INT-2).
- **Cae la instancia activa.** Otra toma el *stream* y relee los últimos minutos.
- **Cae la validación entera.** El optimizador no recibe conteos, los parámetros vencen y las esquinas pasan a modo local. Se degrada en forma segura.

**Verificación.** En el simulador, con datos grabados y reportes falsos inyectados. En modo sombra se mide cuántos descartes hay con tránsito real, para calibrar los umbrales. En producción, los descartes por fuente son una métrica.

**Riesgos que quedan.** Los umbrales de coincidencia se calibran en el piloto, y las ventanas son código propio (R8).

### 5.5 Convivencia con los controladores viejos

**Escenarios.** INT-4: durante la renovación, el centro opera zonas con controladores viejos y nuevos, y una onda verde cruza de una a otra sin cortes. INT-1: una cámara de otro fabricante se integra sin tocar el optimizador.

**Decisión.** Un adaptador por familia de controladores, en el centro, que traduce su protocolo a los mismos mensajes que publica una esquina nueva. Para el resto del centro, una esquina vieja es una esquina más, con menos capacidades. Alternativas descartadas: reemplazar todos los controladores de una vez, porque una capital no se apaga; poner receptores satelitales o unidades de vía en los gabinetes viejos, que es hardware para equipos que se van a retirar.

**Diseño.**

```mermaid
flowchart LR
  classDef comp fill:#85bbf0,stroke:#5d82a8,color:#000000
  classDef ext fill:#e8eef5,stroke:#7a8ca3,color:#1d1d1f
  leg["Controladores<br/>viejos de<br/>una familia"]:::ext
  subgraph AD["Adaptador de una familia [Spring Boot]"]
    con["Conector<br/>[protocolo de<br/>la familia]"]:::comp
    hor["Sincronizador<br/>de hora<br/>[la fija cada hora]"]:::comp
    tra["Traductor<br/>[a los mensajes<br/>de la Ciudad]"]:::comp
    cli["Cliente del broker<br/>[publica por cada<br/>esquina vieja]"]:::comp
  end
  ntp["Hora del sitio<br/>[NTP con receptor<br/>satelital]"]:::ext
  mq["RabbitMQ"]:::ext
  leg <--> con
  con <--> tra
  tra <--> cli
  cli <--> mq
  hor --> con
  hor -->|"lee"| ntp
```

*Figura 15. C4, nivel 3: componentes del adaptador de una familia de controladores.*

```plantuml
participant "Optimizador" as O
participant "RabbitMQ" as B
participant "Esquina nueva" as N
participant "Adaptador" as A
participant "Controlador viejo" as V
A -> V : Fija la hora del centro, cada hora
note over N : Tiene hora satelital propia
O ->> B : parametros de todo el corredor, con ciclo común y desfases
B ->> N : parametros
B ->> A : parametros de la esquina vieja
A -> V : Plan traducido [protocolo de la familia]
N ->> B : respuesta y estado
V --> A : Estado
A ->> B : estado, con el formato de la Ciudad
note over N, V : Misma hora y mismo ciclo: la onda verde cruza la frontera sin cortes
```

*Figura 16. UML de secuencia: una onda verde que cruza de una zona vieja a una nueva.*

Como las zonas son lógicas, el optimizador coordina el corredor entero aunque mezcle esquinas. Lo que falta para que la onda cruce es una hora común: las esquinas nuevas la toman del satélite, y a las viejas se la fija el adaptador cada hora. Con la deriva de un cuarzo común, unos 1,7 s por día, entre un ajuste y el siguiente se separan menos de 0,1 s.

| Capacidad | Esquina nueva | Esquina vieja |
|---|---|---|
| Control estratégico del centro | Sí | Sí, por el adaptador |
| Onda verde desde el despacho (PER-2) | Sí | Sí, por el adaptador |
| Prioridad por radio (PER-1) | Sí | No |
| Autonomía coordinada sin el centro | Sí | La que traiga el equipo |
| Identidad en un chip y actualización por tandas | Sí | No |

*Tabla. Capacidades de una esquina nueva y de una vieja.*

La migración va por zonas, con el plan predictivo de 4.10, y empieza por las avenidas. Para INT-1, la computadora de video lee el video estándar de cualquier cámara, así que una cámara nueva no llega al optimizador.

**Modos de falla.**

- **Cae el centro.** La frontera entre una zona vieja y una nueva se desfasa de a poco. Se acepta: es temporal, y las esquinas viejas hoy tampoco lo cumplen (R9).
- **El protocolo de una familia no permite fijar la hora.** Plan alternativo: la esquina nueva de la frontera sigue a la vieja y ajusta su desfase al ciclo que observa.
- **Cae una instancia del adaptador.** Kubernetes la reemplaza. Mientras tanto, el controlador viejo sigue con su último plan.

**Verificación.** Un banco con un controlador de cada familia, y la medición del desfase en la frontera durante el piloto. Cada zona migrada es un hito del plan.

**Riesgos que quedan.** No se conocen las familias de controladores instaladas ni sus protocolos: el pliego vigente no los nombra [9]. Es un supuesto (S9).

### 5.6 El centro en dos sitios

**Escenarios.** DIS-2: se cae un sitio entero, y el otro toma el control en menos de 5 min, sin perder los planes vigentes y sin que manden los dos a la vez. De eso dependen los SLO de DIS-1 y DIS-3.

**Decisión y alternativas.**

| Parte | Decisión | Razones | Alternativas descartadas |
|---|---|---|---|
| Sitios | Dos centros de datos Tier III, en predios distintos, con rutas de fibra y distribuidoras eléctricas distintas. Todo corre replicado en los dos | Un sitio se cae entero por causas que su energía de respaldo no cubre: la propia cadena de respaldo, que es la primera causa de las caídas graves [54]; un incendio que se lleva el edificio, como en Estrasburgo en 2021 [55]; un corte de la fibra que entra, o un error de mantenimiento. Tier III mide el edificio, no el sistema | - Un solo sitio: es defendible, porque la esquina sigue sola, pero una caída del edificio se resuelve en horas y consume todo el margen del 99,9 %<br>- Un respaldo en frío: el mismo problema |
| Árbitro | Un testigo en un tercer lugar, que solo vota. El candidato es la sala de operadores, que necesita grupo electrógeno de todos modos | Con tres votos, los sitios conmutan solos y nunca mandan los dos | - Conmutar a mano: depende de la guardia<br>- Que un sitio mande siempre: no distingue un corte del enlace de una caída del otro |

*Tabla. Decisiones del centro en dos sitios.*

**Diseño.** Cada sistema con estado tiene su propio mecanismo de relevo, y todos siguen el mismo esquema.

| Sistema | En el testigo | Al caer un sitio | Elección ante una partición [3] |
|---|---|---|---|
| RabbitMQ | Un nodo chico, miembro pleno | El otro sitio y el testigo son mayoría: los *streams* siguen aceptando escrituras. Las esquinas se reconectan y reciben sus parámetros | Consistencia en los *streams*; las sesiones no se replican, porque se pueden rehacer |
| PostgreSQL | Un miembro de etcd | Patroni promueve una réplica del otro sitio en decenas de segundos. Los servicios la encuentran con la lista de nodos del cliente [45] | Consistencia para elegir al primario; sigue escribiendo aunque pierda la réplica |
| ClickHouse | Un nodo de Keeper | La réplica que queda sigue. Lo que no llegó a replicarse se relee de los *streams* | Disponibilidad: una réplica atrasada no afecta a un reporte |
| Ceph | Un monitor de desempate | Sigue en modo degradado y se repara solo cuando vuelve el sitio | Consistencia: un clip es evidencia y no hay de dónde releerlo |
| OpenBao | Un nodo, con datos cifrados | Sigue con mayoría | Consistencia |
| Servicios propios | Nada | Las instancias del otro sitio toman los *streams*, por el consumidor activo único | — |
| Observabilidad y Keycloak | Nada | Cada sitio tiene los suyos | — |

*Tabla. Qué hace cada sistema cuando cae un sitio.*

```plantuml
participant "Esquinas" as E
participant "Sitio A" as A
participant "Testigo" as T
participant "Sitio B" as B
actor "Guardia" as G
note over A : Se cae el sitio entero
B -> T : RabbitMQ, etcd, Keeper, Ceph y OpenBao conservan la mayoría
B -> B : Patroni promueve la réplica de PostgreSQL
B -> B : Los servicios toman los streams, por el consumidor activo único
B ->> G : Alerta por SMS desde el sitio B
E -> B : Reconexión MQTT, con una espera aleatoria
E ->> B : estado
B ->> E : parametros, si difieren de los vigentes
note over E, B : Mientras tanto, cada esquina siguió con sus parámetros o en modo local
note over T, G : Control retomado en menos de 5 min, sin perder planes confirmados (DIS-2)
```

*Figura 17. UML de secuencia: relevo cuando se cae un sitio.*

Qué se pierde y qué no:

- **No se pierden** los planes confirmados, por la réplica sincrónica; ni los mensajes confirmados a las esquinas, que una mayoría de réplicas ya guardó; ni los clips confirmados, que están en los dos sitios.
- **Se rehacen** las sesiones de las esquinas, la telemetría que no llegó a replicarse y lo que estaba en vuelo: la esquina borra un mensaje de su registro recién cuando el centro lo confirma.
- **Mientras queda un solo sitio,** lo que se confirma no tiene réplica. Una alarma lo avisa, y lo cubren las copias de respaldo.

**Modos de falla.**

- **Se corta el enlace entre los sitios.** El lado que conserva la mayoría sigue, y el otro deja de aceptar escrituras. Nunca mandan los dos.
- **Cae el testigo.** Los dos sitios suman mayoría y siguen. Si además cae un sitio, el que queda no puede tomar el control solo: hace falta una intervención.
- **Cae un servidor, no el sitio.** Se resuelve dentro del sitio: Kubernetes reemplaza los contenedores, y hay dos nodos de PostgreSQL por sitio.
- **Unas 4.000 esquinas se reconectan a la vez.** Cada una espera un tiempo aleatorio. Se mide en la prueba anual (R7).
- **Un despliegue defectuoso.** Llega primero a un sitio, y el otro sigue atendiendo.
- **Un borrado por error o un *ransomware*.** La réplica lo copia a los dos sitios. Lo cubre la tercera copia, en la ASI. El historial de ClickHouse no tiene copia: solo vuelven los últimos 7 días, desde los *streams*.

**Verificación.** Una prueba anual de caída de un sitio, para no descubrir el día de la caída que el relevo no funciona. Una restauración de prueba por mes. Los SLO se miden con su presupuesto de error.

**Riesgos que quedan.** Son cinco mecanismos de consenso para operar (R5). La réplica sincrónica tiene que incluir siempre un nodo del otro sitio (R6).

## 6. Vista física

### 6.1 El centro

```plantuml
node "Gabinetes de las esquinas" <<device>> as esq
node "Centrales de despacho y\nproveedor de navegación" <<device>> as ext
node "Consolas de los operadores" <<device>> as cons
node "Centro de datos A\n(colocation Tier III, zona de Edenor)" <<centro de datos>> as SA
node "Centro de datos B\n(colocation Tier III, zona de Edesur)" <<centro de datos>> as SB
node "Testigo (candidato: sala de operadores)" <<device>> as TE {
  artifact "Tercer voto: nodo de RabbitMQ, etcd,\nKeeper, monitor de Ceph y OpenBao" as voto
}
node "ASI (otro organismo)" <<centro de datos>> as ASI {
  node "Servidor de la\ntercera copia" <<device>> as bkp
  node "HSM fuera de línea:\nraíces y firma de paquetes" <<device>> as hsm
  node "Autoridad certificante\nde los vehículos" <<device>> as ca
}
esq -- SA : <<MQTT 5 sobre TLS, HTTPS, NTP>>
esq -- SB
ext -- SA : <<HTTPS, TLS mutuo>>
ext -- SB
cons -- SA : <<HTTPS, WebSocket>>
cons -- SB
SA - SB : <<túnel cifrado: replicación>>
SA -- TE : <<votos>>
SB -- TE : <<votos>>
SA -- bkp : <<S3: la ASI trae las copias>>
```

*Figura 18. UML de despliegue: los dos sitios del centro, el testigo y la ASI.*

```plantuml
node "Centro de datos A" <<centro de datos>> as SA {
  node "Firewall de campo y\nbalanceador de entrada" <<device>> as fw
  node "Servidor NTP con receptor\nsatelital, y módem GSM" <<device>> as ntp
  node "Kubernetes RKE2: 3 nodos de control y 3 de trabajo" <<executionEnvironment>> as k8 {
    artifact "Servicios propios\ny consola" as a1
    artifact "Keycloak, cert-manager\ny Argo CD" as a2
    artifact "Prometheus, Loki,\nTempo y Grafana" as a3
  }
  node "Servidores dedicados (Linux, discos locales)" <<device>> as st {
    artifact "RabbitMQ" as b1
    artifact "PostgreSQL x2,\nPatroni y etcd" as b2
    artifact "ClickHouse\ny Keeper" as b3
    artifact "Ceph con\npuerta S3" as b4
    artifact "OpenBao" as b5
    artifact "Harbor y\nservidor Git" as b6
  }
}
fw -- k8 : <<HTTPS, WebSocket>>
fw -- st : <<MQTT 5 sobre TLS, S3>>
k8 -- st : <<streams, SQL y S3, sobre TLS>>
```

*Figura 19. UML de despliegue: qué corre en cada sitio. El sitio B repite esta estructura, con un cluster independiente y las réplicas.*

- **Plataforma.** Todos los servidores son de la Ciudad y corren Linux. El proveedor de cada centro de datos solo alquila espacio, energía y refrigeración, en una sala o un *rack* exclusivo con control de acceso registrado. Los discos van cifrados, y todo el tráfico que sale de un sitio va cifrado.
- **Fuera de Kubernetes.** RabbitMQ, PostgreSQL, ClickHouse, Ceph y OpenBao usan servidores dedicados con discos locales. También van afuera el registro de imágenes y el servidor Git, para poder reconstruir un cluster caído. El etcd de Patroni es propio: el de cada Kubernetes no cruza sitios.
- **Entrada.** Cada sitio publica sus servicios en sus propias direcciones. Las esquinas, la consola, el despacho y el adaptador de navegación conocen las de los dos sitios y prueban la otra si una no responde.
- **Testigo.** No está en un centro de datos, así que necesita grupo electrógeno propio. El candidato es la sala de operadores, que lo necesita de todos modos.
- **Entorno de pruebas.** Un cluster chico y el banco de la esquina (4.10). Ahí corren las pruebas de integración y las restauraciones mensuales.

### 6.2 El gabinete y la red de campo

```plantuml
node "Unidad de a bordo\n(GPS, radio C-V2X, chip seguro)" <<device>> as veh
node "Lámparas LED, bucles\ny cámaras" <<device>> as calle

node "Gabinete de la esquina (con batería)" <<device>> as GAB {
  node "Unidad de vía C-V2X" <<device>> as rsu
  node "Receptor satelital\ny TCXO" <<device>> as gps
  node "Monitor de conflictos" <<device>> as mon
  node "Controlador ATC 5201 (Linux, TPM)" <<device>> as ctrl {
    artifact "Aplicación de control" as app
    artifact "Agente de enlace" as ag
    artifact "Adaptador V2X" as v2x
    artifact "Mosquitto" as bus
  }
  node "PC industrial de video\n(Linux, TPM, acelerador)" <<device>> as pc {
    artifact "Análisis de video" as vid
  }
  node "Switch y módem celular" <<device>> as red
}

node "Nodo de agregación de la zona\n(con UPS y doble salida)" <<device>> as agg
node "Red celular (APN privado)" <<device>> as cel
node "Firewalls de campo de\nlos sitios A y B" <<device>> as centro

veh -- rsu : <<C-V2X, 5,9 GHz>>
rsu -- ctrl : <<UDP, SNMPv3>>
gps -- ctrl : <<hora>>
calle -- ctrl : <<entradas y salidas>>
calle -- mon : <<vigila las salidas>>
calle -- pc : <<RTSP>>
ctrl -- red : <<Ethernet>>
pc -- red : <<Ethernet>>
red -- agg : <<fibra>>
red -- cel : <<4G o 5G>>
agg -- centro : <<MQTT 5 sobre TLS, HTTPS>>
cel -- centro
```

*Figura 20. UML de despliegue: el gabinete y la red de campo.*

Dentro del gabinete, el controlador y la computadora de video se hablan por MQTT local, a través del *switch*. Los nodos de agregación tienen UPS con la misma autonomía que las esquinas críticas, para que esas esquinas no pierdan la conexión en un corte de luz. Con batería, el gabinete apaga la computadora de video y mantiene el controlador, las lámparas, la unidad de vía, el receptor satelital y el módem.

### 6.3 Protocolos y dimensionamiento

| Enlace | Protocolo |
|---|---|
| Esquina → broker | MQTT 5 sobre TLS, con certificado de cliente y QoS 1 |
| Esquina → puerta de objetos | HTTPS. Sube cada clip con un enlace temporal que sirve para ese clip, y baja los paquetes firmados |
| Esquina → OpenBao | HTTPS, solo las rutas de enrolamiento y renovación, detrás de un proxy |
| Entre el vehículo y la unidad de vía | C-V2X en 5,9 GHz, con mensajes SAE J2735 firmados según IEEE 1609.2 |
| Entre la unidad de vía y el controlador | UDP para los mensajes y SNMPv3 para la gestión |
| Dentro del gabinete | MQTT local, y RTSP desde las cámaras |
| Entre los servicios y RabbitMQ, las bases y el almacenamiento | Protocolo de *streams*, protocolo de PostgreSQL y de ClickHouse, y S3, todos sobre TLS |
| Entre sitios y con el testigo | Túnel cifrado, con la replicación de cada sistema |
| Despacho → servicio de prioridad | HTTPS con TLS mutuo, sobre una interfaz versionada |
| Consola | HTTPS y WebSocket, con sesión de OpenID Connect |
| Hora | Señal satelital en cada gabinete y en cada sitio. NTP desde cada sitio hacia los servicios y hacia las esquinas, que contrastan su hora. A los controladores viejos se la fija el adaptador, con el protocolo de su familia |

*Tabla. Protocolos de cada enlace.*

Órdenes de magnitud, con los supuestos de la sección 7.1:

| Magnitud | Valor |
|---|---|
| Conexiones MQTT | Unas 8.000 |
| Mensajes | Menos de 10.000 por segundo |
| Tráfico de toda la red de campo | Menos de 200 Mbps |
| Telemetría | Hasta unos 340 millones de filas por día |
| Clips preservados | Unos 90 GB por día; 5,4 TB en los 60 días de la ley, y unos 22 TB de disco con las cuatro copias del modo extendido |
| Servidores por sitio | 6 de Kubernetes, 1 de RabbitMQ, 2 de PostgreSQL, 1 de ClickHouse, 1 de OpenBao, 1 para Harbor y el servidor Git, y los de Ceph |

*Tabla. Órdenes de magnitud.*

## 7. Supuestos, riesgos, no riesgos y *trade-offs*

### 7.1 Supuestos

| # | Supuesto | Por qué es razonable | Si no se cumple |
|---|---|---|---|
| S1 | La ciudad es CABA, con unos 4.000 cruces semaforizados | Es el dato oficial [7] | El diseño no depende del tamaño: unos miles de cruces más no cambian la estructura |
| S2 | La Ciudad ya tiene una red de tránsito, y se le puede exigir doble salida por zona | La red existe y se renueva con un contrato propio [9] | Donde no hay fibra, el celular es el enlace principal |
| S3 | Los equipos se compran por licitación pública | Es el régimen de compras del Estado | Sin él, la interoperabilidad pesaría menos |
| S4 | El SAME y Bomberos despachan desde sus centrales, pueden informar recorridos y equipar sus vehículos | Los dos tienen despacho propio; son unos cientos de vehículos | Sin recorridos, queda solo el pedido por radio |
| S5 | Los umbrales de los escenarios (2 s, 5 s, 99,9 %, 15 min) | El enunciado no da números. El grupo los fijó para poder evaluar la arquitectura | Se recalibran con el piloto, sin cambiar la estructura |
| S6 | Un mensaje por segundo por esquina, cuatro cámaras de 2 Mbps y unos 100 incidentes por día. Búfer de 15 min, clips de consulta de 2 min y 7 días de retención en los *streams* | Son cotas superiores: con un conteo por ciclo, el volumen real es menor | Se miden en el piloto y fijan la retención |
| S7 | 15 s de despeje peatonal y 60 km/h, que dan los 580 m de PER-1 | Avenidas anchas de CABA | Depende del alcance real de la radio (R2) |
| S8 | La banda de 5,9 GHz se puede usar para V2X | Ya se usa en una prueba en la Ciudad [14] | Plan alternativo de R1 |
| S9 | Los controladores viejos admiten telemando y que se les fije la hora | Los cruces ya se monitorean desde el centro de la Ciudad [8] | Plan alternativo de 5.5 |
| S10 | Los semáforos son LED, y la Ciudad tiene una tabla de criticidad de cruces | El manual de operaciones menciona la tabla [8] | Sin LED, la batería no alcanza la autonomía |
| S11 | La ASI acepta custodiar las raíces, operar la autoridad de los vehículos y guardar la tercera copia | Es el organismo de sistemas de la Ciudad | Otro organismo separado del equipo de tránsito |
| S12 | La Ciudad sostiene un equipo propio de desarrollo y de operación | La Ciudad ya opera su centro de monitoreo [8] | El diseño pierde su principal ventaja: no depender de un proveedor |
| S13 | El testigo se aloja en la sala de operadores | La sala necesita grupo electrógeno de todos modos | Otro edificio de la Ciudad con respaldo de energía |
| S14 | La Ciudad tiene un directorio de identidad con el que federar a los operadores | Una auditoría de 2024 menciona el Active Directory del Gobierno [13] | Los usuarios se administran en Keycloak |

*Tabla. Supuestos.*

### 7.2 Riesgos

| # | Riesgo | Impacto para el negocio | Mitigación |
|---|---|---|---|
| R1 | La banda de 5,9 GHz no está atribuida a transporte inteligente en Argentina | La radio principal de la prioridad podría no habilitarse | El mismo mensaje firmado viaja sobre una radio de banda libre [34], con otro adaptador. La onda verde del centro no depende de la radio |
| R2 | El alcance real de la radio entre edificios no está validado | La ambulancia llega antes de que se despeje la cola | Se mide antes de desplegar. Con el centro vivo, el recorrido del despacho anticipa el pedido |
| R3 | La Ciudad pasa a desarrollar software de control, sobre una placa con pocos recursos | Un error deja esquinas mal sincronizadas o en intermitente | El monitor de conflictos impide el accidente. Banco con hardware real, simulación y tandas con vuelta atrás. El video corre en otra computadora |
| R4 | La verificación de la firma V2X es código de seguridad propio, y el mercado puede no ofrecer el perfil elegido | Prioridades falsas, o una licitación sin oferentes | Perfil reducido, biblioteca con validación FIPS, pruebas contra equipos certificados y revisión externa anual. El pliego exige el perfil |
| R5 | El centro tiene cinco mecanismos de consenso, Ceph y dos clusters | Errores de operación; hace falta un equipo capacitado | Todos siguen el mismo esquema y se instalan desde el mismo repositorio. Lo más complejo no está en el camino crítico |
| R6 | La réplica que confirma un plan puede ser la del mismo sitio. Y con un sitio caído, lo que se confirma queda sin réplica | La caída de un sitio, o una segunda falla, pierde planes confirmados | Patroni espera a dos de las tres réplicas, así que siempre confirma una del otro sitio. Alarma cuando falta, archivo continuo del registro de transacciones y tercera copia en la ASI |
| R7 | Unas 4.000 esquinas se reconectan a la vez | El relevo supera los 5 min | Espera aleatoria en cada esquina. Mientras tanto, cada una opera sola |
| R8 | La validación y el cargador son código propio, y los lectores internos comparten el cluster con las esquinas | Una relectura larga podría demorar a las esquinas | Las relecturas largas van a ClickHouse. Si se nota en el piloto, los *streams* pasan a un segundo cluster |
| R9 | Sin el centro, los corredores que mezclan esquinas viejas y nuevas se desfasan | Se pierde la onda verde en esas fronteras | Es temporal: desaparece con la migración |
| R10 | Un atacante anula el sensor de un gabinete y se queda quieto | Un compromiso sin detectar | Lo que obtiene está acotado (5.3). La atestación con el TPM queda como mejora |
| R11 | Cada esquina suma una unidad de vía, una computadora de video y una batería | Inversión y mantenimiento de unos 4.000 gabinetes | Se despliega por etapas, empezando por las avenidas. Una esquina sin unidad de vía igual recibe la onda verde del centro |
| R12 | Un proyecto *open source* cambia de licencia o se abandona | Hay que reemplazar un componente | Revisión de licencia de cada dependencia, e interfaces estándar (MQTT, S3, SQL, OpenTelemetry) que acotan el reemplazo |
| R13 | El centro guarda video de la vía pública | Incumplir la Ley 2602 [10] | No hay video en vivo; los clips se borran solos; el acceso es por rol, y queda auditado |
| R14 | La región adopta otra variante de radio, como ITS-G5 o, más adelante, 5G NR-V2X | Hay que cambiar las unidades de vía ya instaladas | La radio queda detrás de un adaptador: cambia el equipo, no la aplicación ni la seguridad. El despliegue por etapas limita cuántas hay montadas |

*Tabla. Riesgos.*

### 7.3 No riesgos

| # | No riesgo | Por qué |
|---|---|---|
| N1 | La escalabilidad del centro | Unas 8.000 conexiones y menos de 10.000 mensajes por segundo están muy por debajo de lo que maneja el broker [35]. El video no viaja al centro |
| N2 | Que tomar el centro provoque accidentes | La esquina rechaza los planes con conflictos, y el monitor es hardware. Un ataque al centro afecta la disponibilidad, no la seguridad vial |
| N3 | Que la caída total del centro detenga el tránsito | Cada esquina sigue adaptándose y coordinada por la hora, y atiende la prioridad por radio |
| N4 | La interferencia de la radio | Anula la prioridad, no la concede |
| N5 | La caída de la autoridad certificante | Los certificados de los vehículos duran un día y se renuevan con anticipación |
| N6 | El ancho de banda de la red de campo | Menos de 200 Mbps en toda la ciudad, porque de la esquina solo salen conteos y eventos |
| N7 | El cómputo del optimizador | Webster sobre 4.000 cruces es poco, aun con dos algoritmos a la vez en modo sombra |
| N8 | La restricción del enunciado | No hay nube ni servicios gestionados, y todo el software es *open source* |
| N9 | La caída de un sistema fuera del camino crítico | Sin Ceph, ClickHouse, Keycloak o el servidor Git, los semáforos, la optimización y la prioridad siguen |
| N10 | La pérdida de datos en un corte de enlace | La esquina guarda 24 h y borra recién cuando el centro confirma |

*Tabla. No riesgos.*

### 7.4 *Trade-offs*

| # | Se ganó | A costa de | Justificación de negocio |
|---|---|---|---|
| T1 | Costo del centro | Disponibilidad: 99,9 % en lugar de 99,99 % | La esquina autónoma cubre lo vital mientras el centro no está. Pagar un nueve más no evita ningún accidente |
| T2 | Seguridad de los peatones | Performance de la prioridad: la esquina necesita detectar a 580 m, no a 330 m | Unos segundos de la ambulancia no valen un peatón en la calzada |
| T3 | Interoperabilidad y menos *lock-in* | Certeza regulatoria y costo por esquina | Un estándar con varios fabricantes abarata cada licitación futura. La banda libre queda como salida |
| T4 | Independencia de proveedores y mantenibilidad | El riesgo y el costo de desarrollar software de control y un algoritmo propios | Con un producto cerrado, cada corrección y cada mejora dependen de un tercero. Londres está reemplazando SCOOT [15] |
| T5 | Simplicidad y seguridad: dos niveles | Un escalón de degradación, el adaptativo por zona | El nodo regional no cubre la falla más frecuente y suma sitios expuestos |
| T6 | Un solo sistema de mensajería | Aislamiento entre los lectores internos y las esquinas, y algo de código propio | Un equipo chico opera bien un sistema. El volumen no justifica Kafka |
| T7 | Aislamiento de fallas entre sitios | Simplicidad: dos clusters y dos modelos de operación | Un error de plataforma no puede dejar a la ciudad sin centro |
| T8 | La garantía justa para cada dato | Uniformidad: planes y clips eligen consistencia; telemetría y sesiones, disponibilidad | Un plan o una prueba no se pueden perder; un conteo se vuelve a leer |
| T9 | Privacidad y menos componentes | Los operadores no tienen video en vivo: ven un clip con unos segundos de demora | Seguir un incidente en vivo es tarea del sistema de cámaras de seguridad, no del de semáforos |
| T10 | Red de campo liviana y análisis sin el centro | Unas 4.000 computadoras más en la calle | Llevar el video al centro exigiría fibra en todas las esquinas |
| T11 | Poder recalibrar y volver a simular | Almacenamiento: se guarda el dato crudo | El algoritmo va a cambiar, y un agregado no se puede deshacer |
| T12 | Control sobre lo que llega a producción | Velocidad: dos aprobaciones en todo cambio | Un error en la aplicación de control llega a 4.000 esquinas |
| T13 | Tiempo de puesta en marcha: se renueva por zonas | Durante años conviven dos generaciones, con menos funciones en las esquinas viejas | Una capital no puede detener el tránsito para migrar, y el presupuesto se reparte |

*Tabla. Trade-offs.*

## 8. Conclusiones

La arquitectura responde a los cuatro pedidos del enunciado con una misma idea: repartir las responsabilidades de modo que lo vital nunca dependa de lo que puede faltar. La seguridad vial queda en la esquina, en un monitor de conflictos de hardware y en reglas que ningún mensaje del centro puede saltear. La prioridad de emergencia tiene dos caminos independientes, así que sin el centro se pierde la anticipación, pero no la prioridad. El centro, replicado en dos sitios, se dedica a lo que solo se puede hacer mirando la ciudad entera: coordinar corredores, validar las fuentes y operar los equipos.

El diseño acepta costos a sabiendas. La Ciudad pasa a mantener software de control y un algoritmo propios, y cada esquina suma equipos. A cambio, cada licitación la puede ganar un fabricante distinto, una corrección llega a todas las esquinas en dos semanas y ningún componente depende de un servicio gestionado ni de una licencia privativa. Lo que queda por validar en un piloto está identificado: el alcance de la radio, los umbrales de los escenarios y el volumen real de datos.

## 9. Bibliografía

Fuentes consultadas entre el 6 y el 9 de diciembre de 2026.

**Arquitectura y proceso**

1. L. Bass, P. Clements y R. Kazman, *Software Architecture in Practice*, 3.ª edición, Addison-Wesley, 2012. M. Richards y N. Ford, *Fundamentals of Software Architecture*, O'Reilly, 2020.
2. P. Kruchten, «Architectural Blueprints: The 4+1 View Model of Software Architecture», IEEE Software 12(6), 1995. S. Brown, «The C4 model for visualising software architecture»: <https://c4model.com/>
3. E. Brewer, «CAP Twelve Years Later: How the "Rules" Have Changed», IEEE Computer 45(2), 2012.
4. M. Nygard, *Release It! Design and Deploy Production-Ready Software*, 2.ª edición, Pragmatic Bookshelf, 2018.
5. R. Kazman, M. Klein y P. Clements, «ATAM: Method for Architecture Evaluation», CMU/SEI-2000-TR-004, Software Engineering Institute, 2000.
6. P. Hodgson, «Feature Toggles (aka Feature Flags)», martinfowler.com, 2017: <https://martinfowler.com/articles/feature-toggles.html>

**La Ciudad**

7. Gobierno de la Ciudad de Buenos Aires, *dataset* «Cruces Semaforizados», BA Data, actualizado el 25/11/2026: <https://data.buenosaires.gob.ar/dataset/cruces-semaforizados>
8. Gobierno de la Ciudad de Buenos Aires, «Manual de sala de operaciones. Centro de Monitoreo y Gestión de la Movilidad Urbana», CGM-002: <https://documentosboletinoficial.buenosaires.gob.ar/publico/PE-RES-MJGGC-SSGMO-641-23-ANX.pdf>
9. A. Sanguinetti, «La Ciudad abre un negocio millonario para modernizar la red que controla el tránsito», iProfesional, 7/7/2026: <https://www.iprofesional.com/negocios/459391-la-ciudad-abre-un-negocio-millonaria-para-modernizar-la-red-que-controla-el-transito>. Pliego de la Resolución 211/MMIGC/26: <https://documentosboletinoficial.buenosaires.gob.ar/publico/PE-RES-MMIGC-MMIGC-211-26-ANX-1.pdf>
10. Ciudad de Buenos Aires, Ley 2602, texto consolidado: <https://digesto.buenosaires.gob.ar/documento/download/Ley%20Ciudad-2602__2df60de6c1be8eaa593eb8991634fdb48b1d5b86.pdf>
11. A. Rossi, «Cortes de luz: qué zonas de Capital Federal y el conurbano sufrirán más este verano», iProfesional, 20/10/2025: <https://www.iprofesional.com/negocios/439934-cortes-de-luz-que-zonas-de-capital-federal-y-el-conurbano-sufriran-mas-este-verano>. Chequeado, 15/1/2026: <https://chequeado.com/el-explicador/cortes-de-luz-mas-de-3-millones-de-usuarios-de-amba-afectados-por-una-falla-en-una-subestacion-de-edenor/>
12. Agencia de Sistemas de Información, Unidad de Auditoría Interna, «Informe Ejecutivo: Infraestructura en el Data Center de Independencia», 2025: <https://buenosaires.gob.ar/sites/default/files/2026-09/IFEXR%2020%20%28IF-2025-51704255-GCABA-UAIASINF%29%20DATA%20CENTER.pdf>
13. Auditoría General de la Ciudad de Buenos Aires, Proyecto N.º 10.23.04, «Registro Informatizado de Bienes y Servicios», informe final, septiembre de 2024: <https://www.agcba.gov.ar/docs/inf-20240917_REGISTRO-INFORMATIZADO-DE-BIENES-Y-SERVICIOS.pdf>
14. Kapsch TrafficCom, «Kapsch lleva la tecnología V2X a las calles de Buenos Aires en una prueba pionera», 17/9/2026: <https://www.kapsch.net/es/prensa/notas/ktc-20260917-es>

**Control de tránsito**

15. Wikipedia, «Sydney Coordinated Adaptive Traffic System»: <https://en.wikipedia.org/wiki/Sydney_Coordinated_Adaptive_Traffic_System>, y «Split Cycle Offset Optimisation Technique»: <https://en.wikipedia.org/wiki/Split_Cycle_Offset_Optimisation_Technique>. NPTEL, clase sobre SCOOT: <https://archive.nptel.ac.in/content/storage2/courses/105101008/577_ATC_A/point6/point.html>. TRL Software, SCOOT: <https://trlsoftware.com/products/traffic-control/scoot/>
16. FHWA, «Model Systems Engineering Documents for Central Traffic Signal Systems», FHWA-HOP-19-019: <https://ops.fhwa.dot.gov/publications/fhwahop19019/appa.htm>
17. E. J. Smaglik y otros, «Improving Adaptive/Responsive Signal Control Performance», SPR 781, Oregon DOT y FHWA, 2017: <https://www.oregon.gov/odot/Programs/ResearchDocuments/SPR781_Adaptive_Responsive_Signal.pdf>
18. S. Ranka y otros, «A Vision of Smart Traffic Infrastructure for Traditional, Connected, and Autonomous Vehicles», MetroCAD 2020: <https://par.nsf.gov/servlets/purl/10332878>
19. A. Kouvelas y otros, «Max-pressure Controller for Stabilizing the Queues in Signalized Arterial Networks», TRB 2014: <https://connected-corridors.berkeley.edu/sites/default/files/Max-Pressure%20Controller%20for%20Stabilizing%20Queues%20in%20Signalized%20Arterial%20Networks.pdf>. S. F. Smith y otros, «SURTRAC: Scalable Urban Traffic Control», TRB 2013: <https://publications.ri.cmu.edu/storage/publications/pub_files/2013/1/13-0315.pdf>
20. Eclipse SUMO, documentación: <https://sumo.dlr.de/docs/Simulation/Traffic_Lights.html> y <https://sumo.dlr.de/docs/TraCI/index.html>
21. FHWA, «Manual on Uniform Traffic Control Devices», 11.ª edición, parte 4, 2023: <https://mutcd.fhwa.dot.gov/pdfs/11th_Edition/part4.pdf>
22. ITE, «NTCIP 1202 v04 Actuated Signal Control»: <https://ite.org/technical-resources/topics/standards/ntcip-1202-v04-actuated-signal-control-asc>. ARC-IT, «EU: OCIT-O Signal Control»: <https://www.arc-it.net/html/comm/solution18450.html>. OASIS, «MQTT Version 5.0», 2019: <https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html>
23. ITE, normas ATC 5201 y ATC 5401: <https://ite.org/technical-resources/standards/atc-controller> y <https://ite.org/technical-resources/standards/atc-api>
24. Caltrans, «Transportation Electrical Equipment Specifications», 2020: <https://dot.ca.gov/-/media/dot-media/programs/traffic-operations/documents/tees/tees2020.pdf>
25. TxDOT, «Traffic Signals Manual», sección sobre UPS y baterías: <https://www.txdot.gov/manuals/trf/tff/traffic_signal_projects/ups_bbs-i1014036.html>
26. DHS, «Best Practices for Resilient PNT Supporting Critical Infrastructure», 2024: <https://dhs.gov/sites/default/files/2025-02/25_0220_st_pnt_best_practices_ci.pdf>

**V2X**

27. SAE J2735_202211: <https://saemobilus.sae.org/standards/j2735_202211-v2x-communications-message-set-dictionary>. SAE J2945/B_202511: <https://saemobilus.sae.org/standards/j2945b_202511-minimum-requirements-support-traffic-signal-priority-preemption>. IEEE 1609.2: <https://standards.ieee.org/ieee/1609.2/10258/>
28. USDOT, «DSRC Roadside Unit (RSU) Specifications», versión 4.1, 2016: <https://www.fdot.gov/docs/default-source/content-docs/traffic/doc_library/pdf/USDOT-RSU-Specification-4-1_Final_R1.pdf>
29. FCC, «Use of the 5.850-5.925 GHz Band», Second Report and Order, FCC 24-123, 2024: <https://docs.fcc.gov/public/attachments/FCC-24-123A1.pdf>
30. Teletime, «V2X no Brasil: segurança, padronização e desafios da conectividade veicular», 27/11/2025: <https://teletime.com.br/27/11/2025/v2x-no-brasil-seguranca-padronizacao-e-desafios-da-conectividade-veicular/>
31. M. Khodaei, H. Jin y P. Papadimitratos, «SECMACE: Scalable and Robust Identity and Credential Management Infrastructure in Vehicular Communication Systems»: <https://arxiv.org/abs/1707.05518>
32. Kapsch TrafficCom, hoja de datos de la RIS-9260: <https://kapsch.net/_Resources/Persistent/a799942d75a3e79bc51460b0c1a066701a00da63/KTC-CVS_RIS-9260_DataSheet.pdf>. Commsignia: <https://www.prweb.com/releases/commsignia-introduces-new-dual-radio-roadside-unit-866462080.html>. Cohda Wireless, MK6: <https://www.cohdawireless.com/solutions/mk6/>
33. `rasn-its`: <https://docs.rs/crate/rasn-its/latest/source/README.md>. `aws-lc-rs`: <https://github.com/aws/aws-lc-rs/blob/main/README.md>
34. ENACOM, Resolución 1132/2023: <https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-1132-2023-388440/texto>

**El centro**

35. RabbitMQ, documentación: «MQTT Plugin», <https://www.rabbitmq.com/docs/mqtt>; «Streams and Super Streams», <https://www.rabbitmq.com/docs/streams>; «Consumer Acknowledgements and Publisher Confirms», <https://www.rabbitmq.com/docs/confirms>; «Access Control», <https://www.rabbitmq.com/docs/access-control>
36. RabbitMQ, cliente Java de *streams*: <https://rabbitmq.github.io/rabbitmq-stream-java-client/stable/htmlsingle/>. Spring AMQP, «Using the RabbitMQ Stream Plugin»: <https://docs.spring.io/spring-amqp/reference/stream.html>
37. EMQ, «EMQX Licensing FAQ»: <https://www.emqx.com/en/content/license-faq>. Cedalo, comparación entre Mosquitto *open source* y Pro: <https://www.cedalo.com/documents/mosquitto-os-pro-feature-comparison.pdf>
38. Patroni, «HA multi datacenter» y «Replication modes»: <https://patroni.readthedocs.io/en/latest/ha_multi_dc.html> y <https://patroni.readthedocs.io/en/latest/replication_modes.html>
39. Cockroach Labs, anuncio del cambio de licencia, 15/8/2024: <https://www.cockroachlabs.com/blog/enterprise-license-announcement/>
40. ClickHouse, replicación y ClickHouse Keeper: <https://clickhouse.com/docs/engines/table-engines/mergetree-family/replication> y <https://clickhouse.com/docs/guides/sre/keeper/clickhouse-keeper>
41. Tiger Data, «TimescaleDB editions»: <https://www.tigerdata.com/docs/about/latest/timescaledb-editions>. InfluxData, «Which InfluxDB 3 should I use?»: <https://docs.influxdata.com/influxdb3/which-influxdb-3/>
42. Ceph, «Stretch Clusters»: <https://docs.ceph.com/en/latest/rados/operations/stretch-mode/>; «Version and Object Lock»: <https://ceph.io/en/news/blog/2025/rgw-deep-dive-3/>; «Ceph Object Gateway S3 API»: <https://docs.ceph.com/en/latest/radosgw/s3/>
43. Blocks and Files, «MinIO users complain after admin UI removed from Community Edition», 19/6/2025: <https://blocksandfiles.com/2025/06/19/minio-removes-management-features-from-basic-community-edition-object-storage-code/>. TT Lab Blog, «How MinIO Community Edition Ended», 17/7/2026: <https://ttlab.hopto.org/blog/2026-07-17-minio-archived-garage-seaweedfs-ceph-rgw?lang=en>. SeaweedFS, «Replication»: <https://github.com/seaweedfs/seaweedfs/wiki/Replication>. Garage, «S3 compatibility status»: <https://garagehq.deuxfleurs.fr/documentation/reference-manual/s3-compatibility/>
44. RKE2, «CIS Hardening Guide»: <https://docs.rke2.io/security/hardening_guide>. Argo CD: <https://argo-cd.readthedocs.io/en/stable/>. Harbor, «Implementing Content Trust»: <https://goharbor.io/docs/main/working-with-projects/project-configuration/implementing-content-trust/>
45. PostgreSQL, documentación de libpq, conexión a varios servidores: <https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-MULTIPLE-HOSTS>
46. HashiCorp, «HashiCorp adopts Business Source License», 10/8/2023: <https://www.hashicorp.com/en/blog/hashicorp-adopts-business-source-license>. OpenBao, motor PKI y método `cert`: <https://openbao.org/docs/secrets/pki/> y <https://openbao.org/docs/auth/cert/>
47. Keycloak: <https://www.keycloak.org/>. cert-manager, emisor Vault: <https://cert-manager.io/docs/configuration/vault/>, y OpenBao, «PKI secrets engine - considerations», que lo propone con su autoridad: <https://openbao.org/docs/secrets/pki/considerations/>. OpenTelemetry: <https://opentelemetry.io/blog/2024/prom-and-otel/>. Prometheus: <https://www.cncf.io/announcements/2018/08/09/prometheus-graduates/>. Grafana Labs, licencia AGPLv3: <https://grafana.com/blog/2021/04/20/grafana-loki-tempo-relicensing-to-agplv3>
48. Spring Boot 4.0, «System Requirements»: <https://docs.spring.io/spring-boot/4.0/system-requirements.html>. Adoptium, preguntas frecuentes: <https://adoptium.net/docs/faq/>
49. Protocol Buffers, «Language Guide (proto 3)»: <https://protobuf.dev/programming-guides/proto3/>. `prost`: <https://github.com/tokio-rs/prost>. Buf, «Detecting breaking changes»: <https://buf.build/docs/breaking/>
50. MapLibre GL JS: <https://unpkg.com/maplibre-gl@6.16.0/README.md>
51. RAUC, documentación: <https://rauc.readthedocs.io/en/stable/basic.html>. Mosquitto, `mosquitto.conf`: <https://mosquitto.org/man/mosquitto-conf-5.html>. Cedalo, «Mosquitto persistent queue»: <https://docs.cedalo.com/mosquitto/2.9/broker/Mosquitto%20Manual/mosquitto-persistent-queue>
52. Licencias de ONNX Runtime: <https://raw.githubusercontent.com/microsoft/onnxruntime/main/LICENSE>, y de OpenVINO: <https://raw.githubusercontent.com/openvinotoolkit/openvino/master/LICENSE>. Ultralytics, «Licensing»: <https://www.ultralytics.com/licensing>
53. Testcontainers para Java: <https://java.testcontainers.org/modules/rabbitmq/>. Trivy, «SBOM»: <https://trivy.dev/latest/docs/supply-chain/sbom/>. Sigstore, cosign con PKCS #11: <https://docs.sigstore.dev/cosign/signing/pkcs11/>. pgBackRest: <https://pgbackrest.org/>
54. Uptime Institute, «Tier Classification System»: <https://uptimeinstitute.com/tiers>, y «Annual outage analysis 2026»: <https://intelligence.uptimeinstitute.com/resource/annual-outage-analysis-2026>
55. OVHcloud, «Información actualizada sobre la situación en Estrasburgo», 2021: <https://corporate.ovhcloud.com/es/newsroom/news/informations-site-strasbourg/>
56. AWS, «Available Local Zones»: <https://docs.aws.amazon.com/local-zones/latest/ug/available-local-zones.html>
57. GitLab, «GitLab Licensing and Compatibility»: <https://docs.gitlab.com/development/licensing/>
