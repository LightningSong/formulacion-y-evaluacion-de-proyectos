# Semana 06 — Sesión 12: Diagrama de Actividades de la Producción (DAP) y Distribución de Planta (Layout)

> **Archivo original:** `SEM06_SES12_ForEvalProyectos_YBAFUX.pdf` (29 diapositivas)  
> **Unidad:** Unidad 02 — Semana 06 — Sesión 12  
> **Temas:** Diagrama de Actividades del Proceso (DAP), diferencia frente al DOP, medición operativa y tipos de Distribución en Planta (Layout industrial y de servicios)

---

## 🗺️ Mapa Mental y Conceptual de la Sesión

```mermaid
mindmap
  root((DAP y Distribución en Planta Layout))
    Diagrama DAP
      Muestra TODAS las actividades productivas y no productivas
      5 Símbolos ASME: Operación, Inspección, Transporte, Demora, Almacenamiento
      Mide tiempos, distancias y costos por paso
      Beneficios: Reducir cuellos de botella, tiempos ciclo y desperdicios
      Paso a paso: Identificar -> Simbolizar -> Analizar flujo -> Validar
    Distribución en Planta Layout
      Disposición física de maquinaria, áreas y flujo materiales/personas
      Objetivos: Optimizar flujos, reducir tiempos muertos, aprovechar espacio, seguridad
      5 Tipos Industriales
        1. Por producto en línea
        2. Por proceso funcional
        3. Por posición fija
        4. Celular grupos tecnológicos
        5. Mixto o híbrido
      Impacto Financiero y Riesgos
        CAPEX infraestructura/maquinaria
        OPEX transporte interno y MO
        Evita cuellos de botella y accidentes
```

```mermaid
flowchart LR
    DOP["DOP (Sesión 11)\nOperaciones e Inspecciones clave"] --> DAP["DAP (Sesión 12)\nAgrega Transportes ⇨, Demoras D\ny Almacenamientos ▽ con tiempos y distancias"]
    DAP --> LAY["Diseño de Layout Óptimo\n(Por producto · Funcional · Celular · Posición fija · Mixto)"]
    LAY --> RES["✅ Fluidez operativa, menor CAPEX/OPEX\ny eliminación de cruces y cuellos de botella"]
```

---

## 1. Logro, Caso Motivador y Conexión (Diapositivas 1–8)
* **Logro:** Elaborar un Diagrama de Actividades de la Producción (DAP) y evaluar alternativas de distribución de planta (layout), considerando criterios de eficiencia operativa y uso racional del espacio.
* **Caso (*"El caos operativo de FastFresh Meals"* — Luis, almuerzos saludables en Lima):** Al ampliar su local con recepción, lavado, cocina, empaque y despacho, los operarios recorren largas distancias, hay tiempos muertos esperando insumos, cuellos de botella en empaque, comida que se enfría y cruces constantes del personal $\rightarrow$ falta integrar **flujo + actividades + distribución**.
* **Conexión visual (Diapositiva 8):** `Comprensión del DOP` $\rightarrow$ `Diagrama de Actividades de Producción (DAP)` $\rightarrow$ `Distribución Eficiente (Layout)`.

---

## 2. Diagrama de Actividades del Proceso (DAP) (Diapositivas 9–17)
* **Definición:** Representación gráfica y simbólica que registra **todas** las actividades (productivas y no productivas): **Operaciones (`◯`)**, **Inspecciones (`☐`)**, **Transportes (`⇨`)**, **Demoras (`D`)** y **Almacenamientos (`▽`)**, cuantificando **tiempo** y **distancia recorrida**.
* **Ejemplos mostrados en diapositivas:**
  1. *Fabricación de ficha de peón de ajedrez en aluminio* (hoja de análisis de valor en **TMU** comparando método actual vs. método MTM mejorado).
  2. *Elaboración de perro caliente* (`12` pasos detallados con tiempo total `720 seg` y distancia `101 m`: `8` operaciones [`500 s`], `2` transportes [`90 s`, `101 m`], `1` demora [`60 s`], `1` inspección [`70 s`]).
* **4 Pasos para Implementar un DAP (Diapositiva 14):**
  1. *Identificación de procesos y actividades* (lluvia de ideas, entradas/salidas).
  2. *Diagramación y uso de símbolos estándar* (ASME).
  3. *Análisis de flujos de trabajo y mejora continua* (detectar cuellos de botella, traslados redundantes).
  4. *Validación y ajustes* (verificar metas de tiempo y distancia).
* **Herramientas:** Visio, Lucidchart, plantillas DAP, capacitación de equipo.
* **Beneficios (Diapositivas 15–17):** Productividad (reduce tiempos de ciclo), optimización de materiales/equipos y personal, calidad y estandarización, cultura de mejora continua y soporte estratégico en **manufactura, servicios, logística y salud**.

---

## 3. Distribución de Planta (Layout) (Diapositivas 18–23)
* **Concepto:** Disposición física (o visual en servicios digitales) de elementos en un espacio para lograr fluidez, seguridad y eficiencia (*ilustrado comparando **Layout Funcional** vs. **Layout en Flujo** y diseño responsivo*).
* **Objetivos del Layout Industrial:** (1) Optimizar flujos de personas, materiales e información; (2) Reducir tiempos muertos y recorridos; (3) Maximizar uso del espacio; (4) Flexibilidad al crecimiento; (5) Seguridad laboral; (6) Facilitar mantenimiento y supervisión.

### Los 5 Tipos de Layout Industrial (Diapositiva 22)
| Tipo de Layout | Criterio de Agrupación | Ejemplos |
|:---|:---|:---|
| **1. Por producto (en línea)** | Secuencial según flujo de fabricación (ej. línea recta o "U") | Fábricas de automóviles, embotelladoras, líneas de jugos |
| **2. Por proceso (funcional)** | Agrupación por función o máquina similar | Talleres de reparación, carpintería, laboratorio clínico |
| **3. Por posición fija** | El producto permanece inmóvil; trabajadores/equipos acuden a él | Construcción de aviones, buques, puentes |
| **4. Celular (grupos tecnológicos)** | Celdas dedicadas a familias de productos similares | Producción flexible de lotes medianos |
| **5. Mixto o híbrido** | Combinación adaptada de producto, proceso y/o celda | Plantas con área de preparación por lotes y envasado en línea |

* **Impacto en evaluación de proyectos (Diapositiva 23):** Afecta directamente al **CAPEX** (área, obra civil, instalación), **OPEX** (transporte interno, mano de obra), riesgos laborales y prevención de cuellos de botella.

---

## 4. Práctica, Conclusiones y Debate (Diapositivas 24–29)
* **Práctica grupal (15 min):** `S06 S12 Casos a desarrollar.pdf` con 6 casos personalizados (`Los Carnívoros`, `Kaisen`, `AgroTrace`, `Proyectados`, `SIGMA`, `Frutiva Perú / Visionarios` — gráfico de las 6 llaves).
* **Evaluación formativa registrada en plataforma:** `S06 S12 Repaso práctico del tema revisado en clase` (`2026-09-17 19:30–20:15`, no calificada, vencida sin entrega).
* **Debate final:** (1) Determinancia del layout en servicios frente a bienes; (2) Desafíos para aplicar DAP y layout en entornos con recursos limitados o informalidad.
