# Semana 06 — Sesión 11: Ingeniería del Proyecto, Proceso Productivo y Diagrama de Operaciones (DOP)

> **Archivo original:** `SEM06_SES11_ForEvalProyectos_KZKAUX.pdf` (33 diapositivas)  
> **Unidad:** Unidad 02 — La ingeniería, planificación, organización y administración del proyecto (Semana 6 — Sesión 11)  
> **Temas:** Ingeniería del proyecto (bienes vs. servicios), estudio y clasificación de procesos productivos, tecnologías de producción y Diagrama de Operaciones del Proceso (DOP — Norma ASME / ISO 9000)

---

## 🗺️ Mapa Mental y Conceptual de la Sesión

```mermaid
mindmap
  root((Ingeniería del Proyecto y DOP))
    Ingeniería del Proyecto
      Traduce idea en especificaciones técnicas y operativas
      Articula: Mercado, Financiero, Organizacional, Ambiental
      Bienes: Diseño físico tangible y tecnología producción
      Servicios: Flujos de atención, TI, experiencia usuario y escalabilidad
    Proceso Productivo
      Entradas Inputs -> Transformación -> Salidas Outputs
      Por Flujo: Continuo, En línea/serie, Por lotes Batch, Por proyectos, Intermitente Taller
      Por Tipo Producto: Estandarizado, Semi estandarizado, Personalizado
      Tecnologías: Manual, Mecánica, Automatizada, Robotizada, Digital/Inteligente 4.0
    Diagrama DOP ASME / ISO 9000
      Símbolos Clave: Operación Círculo e Inspección Cuadrado
      Construcción en 5 pasos
      Beneficios: Comprensión técnica, tiempos estándar, infraestructura, comunicación
```

```mermaid
flowchart LR
    IN["📥 Entradas (Inputs)\nMaterias primas, energía, trabajo, maquinaria"] --> TR["⚙️ Transformación\nActividades físicas, químicas o lógicas"]
    TR --> OUT["📤 Salidas (Outputs)\nBienes o servicios terminados"]
    TR --> MED{"¿Cómo se mide?"}
    MED -->|Bienes| BI["Rendimiento, desperdicio,\ntiempos estándar y costos directos"]
    MED -->|Servicios| SE["Tiempos de atención, ciclos,\ncapacidad de respuesta y satisfacción"]
```

---

## 1. Logro, Caso Motivador y Conexión (Diapositivas 1–9)
* **Logro:** Identificar el proceso productivo y elaborar el Diagrama de Operaciones del Proceso (DOP), considerando requerimientos técnicos y operativos del proyecto.
* **Caso (*"El problema oculto de NutriSnack Andino"* — Carla, Frutos Sagrados):** Al crecer la demanda en Lima, aparecen pedidos tardíos, calidad inconsistente, reprocesos en mezclas y operarios desordenados porque cada operario describe el proceso de forma distinta y nadie sabe dónde se inspecciona la calidad. Un consultor recomienda visualizar el proceso con un **DOP**.
* **Escalera de sesión (Diapositiva 8):** `1. Comprender Estudio Técnico` $\rightarrow$ `2. Identificar Aspectos Clave` $\rightarrow$ `3. Descomponer Proceso` $\rightarrow$ `4. Representar Gráficamente` $\rightarrow$ `5. Estructurar Etapas de Producción`.

---

## 2. Ingeniería del Proyecto: Bienes vs. Servicios (Diapositivas 9–14)
> Estudio técnico-científico que determina el proceso operativo óptimo para aprovechar eficientemente los recursos (adaptado de Vásquez, 2007). Articula el **Mercado**, lo **Financiero**, lo **Organizacional** y lo **Ambiental**.

| Componente | En Proyectos de Bienes | En Proyectos de Servicios |
|:---|:---|:---|
| **Tamaño / Capacidad** | Unidades físicas producidas (demanda, máquinas, turnos, estacionalidad) | Número de atenciones o servicios por periodo (personal, equipamiento, horarios) |
| **Localización** | Cercanía a materias primas, servicios básicos, costos de transporte y expansión | Cercanía al cliente objetivo, visibilidad, accesibilidad, conectividad y demografía |
| **Ingeniería / Diseño Físico** | Planta industrial, oficinas técnicas, almacenes, flujos materiales, seguridad | Espacios de atención, salas de espera, señalización, flujos de personas y comodidad |
| **Tecnología y Procesos** | Paso a paso productivo, máquinas, equipos, controles de calidad | Procedimientos/protocolos de atención, software especializado y estandarización |
| **Organización Técnica y RR.HH.** | Operarios, técnicos de mantenimiento, supervisores de planta y logística | Profesionales especializados, personal de atención, facilitadores y habilidades blandas |

---

## 3. Clasificación de Procesos Productivos y Tecnologías (Diapositivas 15–24)

### A. Por Flujo Productivo (Diapositivas 17, 19–20)
| Tipo de Proceso | Flujo | Volumen | Variedad | Flexibilidad | Costo Unitario | Ejemplo Bienes | Ejemplo Servicios |
|:---|:---|:---|:---|:---|:---|:---|:---|
| **Continuo** | Constante | Muy alto | Muy baja | Muy baja | Muy bajo | Refinería de petróleo, cemento, papel, químicos | Call center automático, streaming, trading |
| **En línea (Lineal / Serie)** | Regular | Alto | Baja | Baja | Bajo | Ensamblaje de autos, electrodomésticos | Cadena comida rápida, atención bancaria |
| **Por lotes (Batch)** | Intermitente | Medio | Media | Media | Medio | Fábrica de pasteles, panadería, ropa | Taller de formación en grupo |
| **Por proyectos** | Bajo o nulo | Muy bajo | Alta (único) | Muy alta | Muy alto | Construcción de edificio, maquinaria a medida | Organización de eventos, arquitectura |
| **Intermitente / Taller (Job Shop)** | Irregular | Bajo | Alta | Alta | Alto | Carpintería personalizada, reparación mecánica | Estudio de arquitectura, consultas médicas |

### B. Por Tipo de Producto (Diapositiva 18)
| Tipo de Producto | Ejemplo Bienes | Ejemplo Servicios | Ventaja / Desventaja |
|:---|:---|:---|:---|
| **Estandarizado** | Fideos, cuadernos, lámparas | Pago de servicios, trámites online | (+) Eficiencia, bajo costo, automatizable / (-) Poca flexibilidad |
| **Semi-estandarizado** | PC por encargo, muebles IKEA | Paquetes turísticos, planes de salud | (+) Equilibrio eficiencia-personalización / (-) Mayor coordinación |
| **Personalizado** | Traje a medida, maquinaria especial | Consultoría estratégica, desarrollo web | (+) Alto valor percibido / (-) Mayor tiempo y costo unitario |

### C. Nivel de Tecnología de Producción (Diapositivas 21–23)
| Tecnología | Inversión Inicial | Flexibilidad | Productividad | Calidad | Ejemplo Bienes | Ejemplo Servicios |
|:---|:---:|:---:|:---:|:---:|:---|:---|
| **Manual** | Baja | Alta | Baja | Variable | Artesanía, fabricación a medida | Clases presenciales 1:1, peluquería |
| **Mecánica** | Media | Media | Media | Estable | Talleres mecánicos, carpintería | Lavanderías semi-industriales |
| **Automatizada** | Alta | Baja | Alta | Buena | Producción en línea, empacado | Kioscos automáticos, autoservicios |
| **Robotizada** | Muy alta | Baja | Muy alta | Muy alta | Automóviles, electrónica precisión | Almacenes última milla automatizados |
| **Digital / Inteligente (4.0)** | Muy alta | Alta | Muy alta | Alta y consistente | Fábricas inteligentes (IoT, Big Data, IA) | Plataformas online, asistentes IA |

> **Criterio clave (Diapositiva 23):** No siempre la tecnología más avanzada es la mejor; debe evaluarse **escalabilidad con personalización**, **volumen y variabilidad de demanda** y **alineación con objetivos/capital del proyecto**.

---

## 4. Diagrama de Operaciones del Proceso (DOP) — Norma ASME / ISO 9000 (Diapositivas 24–29)

### Simbología Normalizada Completa (Diapositiva 26)
| Actividad | Símbolo ASME | Significado |
|:---|:---:|:---|
| **Operación** | `◯` (Círculo) | Principales fases del proceso, método o procedimiento (transformación física/lógica) |
| **Inspección** | `☐` (Cuadrado) | Verificación de calidad y/o cantidad |
| **Transporte** | `⇨` (Flecha) | Desplazamiento o movimiento de empleados, material o equipo |
| **Espera / Demora** | `D` | Demora en el desarrollo de los hechos |
| **Almacenamiento** | `▽` (Triángulo inv.) | Depósito de un objeto o documento dentro de un archivo o almacén |

*(En el **DOP** estricto predominan `◯` Operación, `☐` Inspección y actividades combinadas `◯+☐`; la lámina ilustra el ejemplo de confección de pantalón con columnas `BOLSILLO`, `DELANTERO`, `ESPALDA` convergiendo a la línea principal).*

### DOP en Bienes vs. Servicios (Diapositiva 25)
| Elemento | En Bienes | En Servicios |
|:---|:---|:---|
| **Objeto del proceso** | Material (insumos/productos) | Cliente o información |
| **Enfoque del DOP** | Transformaciones físicas | Interacciones o pasos administrativos |
| **Frecuencia inspecciones** | Más frecuente (control de calidad físico) | Variable según estándar de servicio |
| **Mejora esperada** | Eficiencia, reducción tiempo y calidad | Rapidez, satisfacción cliente, simplificación |

### Construcción en 5 Pasos y 4 Beneficios (Diapositivas 27–28)
```mermaid
flowchart LR
    P1["1. Listar todas las\noperaciones necesarias"] --> P2["2. Identificar controles\ne inspecciones"]
    P2 --> P3["3. Determinar secuencia\nlógica y recursos"]
    P3 --> P4["4. Representar con\nsímbolos cronológicos"]
    P4 --> P5["5. Validar con experto\no técnico del área"]
```
* **Beneficios en formulación:** (1) *Comprensión técnica del proceso*, (2) *Definición de tiempos estándar y asignación de recursos*, (3) *Justificación de infraestructura y equipamiento*, (4) *Comunicación clara a equipos técnicos y financiadores* (+ evaluación técnica de materias primas y patentes).

---

## 5. Actividad Práctica, Evaluación en Plataforma y Cierre (Diapositivas 29–33)
* **Práctica grupal (15 min):** 6 casos personalizados en `S06 S11 Casos a desarrollar.pdf` (ver archivo adjunto convertido en esta misma carpeta).
* **Evaluación formativa registrada en plataforma:** `S06 S11 Repaso práctico del tema revisado en clase` (`1` pregunta, `45 min`, `2026-09-15 19:30–20:15`, no calificada, sin entrega registrada).
* **Debate final:** (1) Ventajas del DOP frente a una simple descripción escrita; (2) Hasta qué punto el DOP influye en las decisiones de inversión.
