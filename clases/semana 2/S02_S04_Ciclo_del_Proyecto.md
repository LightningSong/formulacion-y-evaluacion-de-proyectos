# Semana 02 — Sesión 04: Ciclo del Proyecto y Estudio de Viabilidad Económica

> **Archivo original:** `SEM02_SES04_ForEvalProyectos_FKTGLM.pdf` (28 diapositivas)  
> **Unidad:** Unidad 01 — Semana 02 — Sesión 04  
> **Temas:** Ciclo de vida del proyecto (5 fases) y Estudio de Viabilidad Económica

---

## 🗺️ Mapa Mental y Conceptual de la Sesión

```mermaid
mindmap
  root((Ciclo del Proyecto y Viabilidad Económica))
    Ciclo de Vida 5 Fases
      1. Identificación / Iniciación
        Detección de necesidad u oportunidad
        Definición de objetivos y alcance
        Partes interesadas y perfil preliminar
      2. Formulación y Evaluación
        Estudios de mercado, técnico y financiero
        Inversión, rentabilidad y riesgos
      3. Planificación
        Cronograma Gantt y asignación de recursos
        VAN, TIR, PRI básico y PRI avanzado
      4. Ejecución
        Implementar actividades planificadas
        Controlar costos y ajustar presupuesto
      5. Cierre y Evaluación
        Desempeño económico real vs proyectado
        Medición de impacto y lecciones aprendidas
    Viabilidad Económica 5 Componentes
      1. Estimación de Costos e Ingresos
      2. Análisis de Rentabilidad VAN y TIR
      3. Análisis de Sensibilidad / Riesgo
      4. Punto de Equilibrio
      5. Flujo de Caja Proyectado
```

```mermaid
flowchart LR
    F1["1️⃣ Identificación\nEstudio preliminar"] --> F2["2️⃣ Formulación y Evaluación\nMercado, Técnico, Inversión, VAN/TIR"]
    F2 -->|Viable| F3["3️⃣ Planificación\nGantt, Recursos, Financiamiento"]
    F2 -->|No viable| RE["🔁 Ajustar tamaño / costos / precios\n(Caso Cafetería Saludable)"]
    RE --> F2
    F3 --> F4["4️⃣ Ejecución\nControl presupuestal"]
    F4 --> F5["5️⃣ Cierre y Evaluación\nReal vs Proyectado y Lecciones"]
```

---

## 1. Logro de la Sesión y Caso Motivador (Diapositivas 1–8)
* **Logro:** Analizar las etapas del ciclo de vida de un proyecto, comprendiendo su importancia en la gestión estructurada de iniciativas económicas y su impacto en la toma de decisiones empresariales.
* **Caso motivador (*"El proyecto que parecía perfecto"* — Cafetería Saludable Zano):**
  * Luis, Carla y Diego formulan una cafetería orgánica con pedidos digitales: validan mercado, diseñan servicio, consiguen proveedores y hacen pruebas piloto con amigos.
  * Al presentar ante un inversionista (*"Yo invierto en números, no en ideas"*), construyen por primera vez el flujo de caja completo: **inversión inicial alta**, **costos fijos elevados**, ventas iniciales optimistas $\rightarrow$ **VAN negativo**, **TIR $<$ costo de capital**, recuperación demasiado lenta.
  * *Aprendizaje clave:* El ciclo del proyecto sirve para **filtrar, evaluar y decidir antes de perder dinero**. Reajustan el tamaño del proyecto, reducen inversión inicial y optimizan costos $\rightarrow$ el proyecto se vuelve viable.

---

## 2. Escalera de Progresión Metodológica (Diapositiva 9 — *Reflexionamos*)
```mermaid
flowchart LR
    N1["1. Evaluación del Proyecto\nComprender necesidad de evaluar antes de ejecutar"] --> N2["2. Análisis de Viabilidad\nTomar decisiones informadas"]
    N2 --> N3["3. Herramientas para Evitar Errores\nExplorar herramientas preventivas"]
    N3 --> N4["4. Optimización de Recursos\nLograr una mejor ejecución"]
```

---

## 3. El Ciclo de Vida del Proyecto (5 Fases) y Viabilidad Económica (Diapositivas 10–19)

### Ruta de los 5 Componentes de la Viabilidad Económica (Diapositiva 14)
1. **01 Estimación de Costos e Ingresos:** Identifica inversión total (equipos, RR.HH., capital de trabajo) y pronostica ventas.
2. **02 Análisis de Rentabilidad:** Mide creación de valor con **VAN** (Valor Actual Neto) y **TIR** (Tasa Interna de Retorno).
3. **03 Análisis de Sensibilidad / Riesgo:** Evalúa cómo cambian los resultados ante variaciones en costos o ingresos.
4. **04 Punto de Equilibrio:** Determina el volumen o momento en que los ingresos igualan a los costos ($\text{Ingresos} = \text{Costos Totales}$).
5. **05 Flujo de Caja Proyectado:** Verifica liquidez para asegurar que el proyecto pueda financiarse y sostenerse.

### Detalle Integrado por Fase del Ciclo del Proyecto
| Fase | Flujo / Proceso Visual en Diapositiva | Relación Directa con la Viabilidad Económica | Ejemplo de Diapositiva |
|:---|:---|:---|:---|
| **1. Identificación (Iniciación)** | 4 subpasos lineales: Detección de necesidad/oportunidad $\rightarrow$ Definición de objetivos y alcance $\rightarrow$ Identificación de recursos y partes interesadas $\rightarrow$ Estudios preliminares y Perfil | Evaluación preliminar de costos y beneficios potenciales | Nueva línea de productos basada en tendencias de mercado |
| **2. Formulación y Evaluación** | Detalle técnico, comercial y económico para confirmar conveniencia antes de invertir | Estimación detallada de inversión, rentabilidad (VAN/TIR) y riesgos | Empresa evalúa ampliar producción verificando primero si existe demanda suficiente |
| **3. Planificación** | Matriz 4 cuadrantes (*Herramientas de Análisis Financiero y Riesgo*):<br>• Cuad. 1: **Análisis de VAN** (atención si baja rentabilidad / alto riesgo)<br>• Cuad. 2: **Análisis de TIR** (alta rentabilidad / riesgo asociado)<br>• Cuad. 3: **PRI Básico** (rentabilidad baja / riesgo bajo, poco atractivo)<br>• Cuad. 4: **Análisis de PRI Avanzado** (alta rentabilidad / bajo riesgo, ideal) | Optimización de costos, cronograma (Gantt) y estructura de financiamiento | Uso de diagramas de Gantt para programar actividades y optimizar flujo financiero |
| **4. Ejecución** | Ciclo de engranajes: *Implementar actividades planificadas $\rightarrow$ Controlar costos $\rightarrow$ Ajustar presupuesto $\rightarrow$ Asignar y gestionar recursos* | Monitoreo de ejecución financiera y mecanismos de ajuste ante desviaciones | Constructora enfrenta alza de precios de materiales: evalúa impacto en viabilidad |
| **5. Cierre y Evaluación** | 4 niveles de evaluación:<br>1. Desempeño Económico<br>2. Comparación de Costos (proyectados vs. reales)<br>3. Medición del Impacto<br>4. Documentación de Lecciones Aprendidas | Auditoría económica ex-post: confirmar si se cumplieron ingresos y costos esperados | Empresa de software evalúa si el desarrollo generó los ingresos proyectados |

---

## 4. Conexión con la Toma de Decisiones (Diapositiva 20)
* **4 Pilares (Gráfico llave):** (1) *Éxito del Proyecto* (cumplir presupuesto y objetivos), (2) *Análisis de Costos y Beneficios* (maximizar retorno), (3) *Sostenibilidad Organizacional* (estabilidad a largo plazo), (4) *Herramientas de Evaluación* (precisión financiera).
* **Casos reales de fracaso por falta de viabilidad económica sostenible citados en clase:** **Quibi** y **WeWork**.

---

## 5. Práctica Grupal: 4 Casos de Análisis de Viabilidad (Diapositivas 21–25)
* **Dinámica:** Grupos de 4–5 integrantes (8 grupos), 15 minutos.

| Caso | Empresa / Contexto | Dilema Económico | Preguntas Sugeridas |
|:---:|:---|:---|:---|
| **1. Expansión con Riesgo** | **Laura — Pastelería *Dulce Tentación*** | Abrir segunda tienda en centro comercial con alquiler y costos fijos altos; dudas entre ahorros propios o préstamo | 1. ¿Qué fase enfrenta y qué analizar antes de decidir?<br>2. ¿Qué factores económicos afectan la viabilidad? |
| **2. Tecnología o Tradición** | **Carlos — Agricultor de café (15 años)** | Invertir en tecnología de secado y empaquetado (inversión inicial alta) vs. método tradicional; indaga subsidios | 1. ¿Qué métodos económicos usar para decidir?<br>2. Si sigue tradicional, ¿qué riesgos enfrenta? |
| **3. El Restaurante Saludable** | ***Green Bites*** | Público quiere comida sana pero a precios bajos; evalúan bajar calidad vs. menús diferenciados y alianzas con gimnasios/oficinas | 1. ¿Cómo afecta la viabilidad reducir calidad?<br>2. ¿Qué opciones hacen sostenible el proyecto sin perder clientes? |
| **4. La Fábrica de Textiles** | ***TextilAndes*** | Maquinaria moderna costosa vs. producción convencional mientras competencia ya innova; evalúa liquidez y demanda | 1. ¿Qué criterios económicos evaluar antes de modernizar?<br>2. ¿Cómo influye la competencia en la viabilidad? |

---

## 6. Conclusiones y Debate Final (Diapositivas 26–28)
* **Conclusión central:** Un estudio de viabilidad económica bien estructurado permite tomar decisiones informadas, reducir riesgos y optimizar recursos en cada fase del ciclo.
* **Preguntas para debatir:**
  1. *¿Es posible que un proyecto con baja viabilidad económica siga siendo viable desde perspectivas social, ambiental o estratégica? ¿En qué casos?*
  2. *Si dos proyectos tienen la misma rentabilidad esperada, pero uno requiere una inversión mayor, ¿cuál deberíamos elegir y por qué?*
