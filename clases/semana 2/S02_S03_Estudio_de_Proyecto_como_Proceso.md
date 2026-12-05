# Semana 02 — Sesión 03: El Estudio de Proyecto como Proceso y sus Alcances

> **Archivo original:** `SEM02_SES03_ForEvalProyectos_BFFAGD.pdf` (31 diapositivas)  
> **Unidad:** Unidad 01 — Semana 02 — Sesión 03  
> **Tema:** Estudio de proyecto como proceso e integración de sus 10 alcances (comercial, técnica, organizacional, legal, ambiental, financiera/económica, vial, ética, emocional y social)

---

## 🗺️ Mapa Mental y Conceptual de la Sesión

```mermaid
mindmap
  root((Estudio de Proyecto como Proceso))
    Fases Generales del Estudio
      1. Identificación: ¿Qué se quiere hacer?
      2. Formulación: ¿Cómo se hará?
      3. Evaluación: ¿Vale la pena hacerlo?
    Alcances / Dimensiones 10
      Comercial: Demanda, competencia, consumidores, 4P
      Técnica: Proceso, localización, tamaño, tecnología, layout
      Organizacional: Organigrama, MOF, CAP, RRHH, clima, stakeholders
      Legal: Normativas, licencias, permisos, contratos
      Ambiental: EIA, matriz de impactos, plan de manejo ambiental
      Financiera / Económica: Flujo de caja, VAN, TIR, punto equilibrio
      Vial: Accesibilidad, rutas, logística, impacto en tránsito
      Ética: Código de ética, transparencia, dilemas
      Emocional: Clima, entrevistas, mapa experiencia del usuario
      Social: Empleo, educación, bienestar, stakeholders
```

```mermaid
flowchart TB
    ID["1️⃣ IDENTIFICAR\n¿Qué se quiere hacer?"] --> FO["2️⃣ FORMULAR\n¿Cómo se hará?"]
    FO --> EV["3️⃣ EVALUAR\n¿Vale la pena hacerlo?"]

    subgraph D10["Estudio Integral Multidimensional (10 Alcances)"]
        direction LR
        C["Comercial"] --- T["Técnico"] --- O["Organizacional"] --- L["Legal"] --- A["Ambiental"]
        F["Financiero/Económico"] --- V["Vial"] --- ET["Ético"] --- EM["Emocional"] --- SO["Social"]
    end

    FO --- D10
    D10 --> EV
    EV -->|Viable en todas las dimensiones| OK["✅ Decisión de Inversión Sostenible"]
```

---

## 1. Logro, Saberes Previos y Reflexión (Diapositivas 1–9)
* **Logro de la sesión:** Identificar el estudio de proyectos como un proceso estructurado y comprender sus diferentes alcances a partir de ejemplos prácticos.
* **Conexión con la Sesión 02 (Gráfico de las 5 llaves en Diapositiva 9 — *Comprensión del Proyecto*):**
  1. *Definición del Proyecto* (distinguir proyectos de actividades operativas)
  2. *Ciclo de Vida del Proyecto* (etapas desde identificación hasta evaluación)
  3. *Factores de Éxito/Fracaso* (elementos que afectan viabilidad)
  4. *Tipos de Proyectos* (clasificación por propósito y alcance)
  5. *Rol del Especialista* (impacto del trabajo del formulador)

### Caso Motivador: *"El proyecto que casi fracasa"* — Snacks de quinua en Ayacucho (Diapositivas 6–8)
* **Protagonista:** María (egresada de ingeniería) lanza planta de snacks saludables de quinua.
* **Fase 1 (Decisiones incompletas):** Solo realiza Estudio Comercial (encuestas favorables) y Estudio Técnico (maquinaria y proceso), omitiendo los demás alcances.
* **Crisis a los 6 meses (7 fallas por estudios omitidos):**
  1. **Legal:** Sin permisos sanitarios $\rightarrow$ cierre temporal.
  2. **Ambiental:** Residuos mal gestionados $\rightarrow$ multa municipal.
  3. **Organizacional:** Sin roles definidos $\rightarrow$ conflictos internos.
  4. **Financiero:** Subestimación de costos $\rightarrow$ falta de liquidez.
  5. **Social:** Rechazo comunitario por ruido de planta.
  6. **Ético:** Publicidad engañosa sobre certificación *"orgánica"*.
  7. **Emocional:** Estrés del equipo $\rightarrow$ renuncias clave.
* **Fase 2 y 3 (Intervención y replanteamiento):** *"No falló tu idea… falló tu estudio integral del proyecto."* María formaliza permisos, dialoga con la comunidad, ordena la organización, recalcula flujos e implementa plan ambiental $\rightarrow$ proyecto viable.

---

## 2. ¿Qué es el Estudio de Proyecto y Cuáles son sus Alcances? (Diapositivas 10–11)
Es una **evaluación integral previa a la ejecución** que minimiza riesgos y maximiza viabilidad mediante tres grandes momentos: **Identificar $\rightarrow$ Formular $\rightarrow$ Evaluar** (ejemplo: construcción de un centro logístico).

No se limita a lo financiero; integra **10 dimensiones**:
1. Comercial
2. Técnica
3. Organizacional
4. Legal
5. Ambiental
6. Financiera / Económica
7. Vial
8. Ética
9. Emocional
10. Social

---

## 3. Desglose Completo de los 10 Estudios y sus Herramientas (Diapositivas 12–23)

| Estudio | Objetivo e Íconos Visuales | Herramientas Clave | Ejemplo Aplicado | Pregunta de Control |
|:---|:---|:---|:---|:---|
| **1. Comercial** | Analiza **Demanda**, **Competencia** y **Consumidores** | • Encuestas y entrevistas (conocer al cliente)<br>• Proyección de demanda y segmentación<br>• Análisis de competencia y **4P del marketing** | Restaurante temático evalúa si hay suficiente público interesado antes de abrir | *¿Qué pasa si no usamos estas herramientas?* (Riesgo de mercado inexistente) |
| **2. Técnico** | Determina la **factibilidad operativa**: (1) Infraestructura, (2) Tecnología, (3) Insumos | • *Diseño productivo:* DAP, Mapa de procesos, flujogramas<br>• *Localización y tamaño:* Factores ponderados, costo-beneficio ubicación, punto equilibrio técnico<br>• *Tecnología/recursos:* Comparativo tecnológico, fichas técnicas, balance de materiales<br>• *Planta:* Layout, diagrama relacional de actividades, **SLP** | Fábrica de cervezas artesanales evalúa maquinaria, materias primas y procesos | *¿Dónde ubicar, qué capacidad tener y qué tecnología elegir?* |
| **3. Organizacional** | Define estructura del equipo, habilidades y modelo de gestión | • *Estructura:* Organigrama, **MOF**, **CAP**<br>• *RR.HH.:* Perfiles de puesto, desempeño, capacitación<br>• *Cultura:* Encuestas clima, diagnóstico<br>• *Procesos:* Mapa organizacional, cadena de valor<br>• *Estrategia:* FODA org., análisis de **stakeholders** | Startup tecnológica (diana organizacional): Roles de Gestión, Roles de Diseño y Roles de Desarrollo | *¿Quién hace qué y cómo evitar conflictos internos?* |
| **4. Legal** | Evalúa normativas, licencias y regulaciones ante entidades | • Cumplimiento normativo aplicable<br>• Gestión de licencias y permisos<br>• Revisión contractual | Hospital privado cumple regulaciones sanitarias y permisos municipales | *¿Qué pasaría si ignoramos estos aspectos?* (Multas y clausuras) |
| **5. Ambiental** | Analiza impactos ambientales y medidas de mitigación (EIA) | • Matriz de impactos ambientales<br>• Identificación de riesgos ambientales<br>• Plan de manejo ambiental (mitigación) | Proyecto minero presenta Estudio de Impacto Ambiental (**EIA**) | *¿Cómo minimizar la huella ambiental y cumplir la norma?* |
| **6. Financiero / Económico** | Determina inversión, costos, ingresos, rentabilidad y liquidez | • Flujo de caja proyectado<br>• **VAN** y **TIR**<br>• Punto de equilibrio, costo-beneficio y sensibilidad | Centro comercial compara si ingresos por alquiler cubren inversión inicial (balanza: *Ingresos Suficientes* vs. *Insuficientes*) | *¿Genera valor económico neto positivo?* |
| **7. Vial** | Evalúa infraestructura de transporte, rutas y accesibilidad | • Análisis de accesos y rutas<br>• Evaluación de transporte y logística<br>• Impacto en tránsito local | Nuevo aeropuerto evalúa (1) conectividad de carreteras y (2) opciones de transporte público | *¿De qué sirve ser rentable si no hay acceso ni logística?* |
| **8. Ético** | Evalúa transparencia, valores e impacto moral en la comunidad | • Código de ética<br>• Evaluación de transparencia y publicidad<br>• Identificación de dilemas éticos | Farmacéuticas garantizan ensayos clínicos éticos | *¿Puede un proyecto rentable fracasar por razones éticas?* |
| **9. Emocional** | Evalúa percepción del público y efectos psicológicos en equipo/usuarios | • Encuestas de clima laboral<br>• Entrevistas al equipo<br>• **Mapa de experiencia del usuario** | Barrios cerrados evalúan percepción y segregación psicológica/social | *¿Cómo impacta psicológicamente en usuarios y colaboradores?* |
| **10. Social** | Evalúa impacto en empleo, educación, salud y bienestar | • Análisis de stakeholders<br>• Evaluación de impacto social<br>• Relación con la comunidad | Programa de becas universitarias para jóvenes de bajos recursos | *¿El proyecto aporta legitimidad y beneficio social?* |

---

## 4. Práctica Grupal: 4 Casos Integradores (Diapositivas 24–28)
* **Dinámica:** Grupos de 4–5 integrantes (8 grupos), 10 minutos por caso.

| Caso | Protagonista y Proyecto | Preguntas / Ejes de Estudio Clave en el Caso |
|:---:|:---|:---|
| **1** | **Lucía — Planta de Energía Solar** (afueras de la ciudad, para comercios y hogares) | • *Comercial:* Electricidad subió 15% en 2 años y >60% de comercios buscan alternativas sostenibles.<br>• *Técnico:* Cantidad de paneles, baterías eficientes, integración a red.<br>• *Legal/Ambiental:* Cerca de área protegida $\rightarrow$ permisos y protección de biodiversidad.<br>• *Financiero:* Costos de instalación, mantenimiento, financiamiento (inversores vs. préstamo). |
| **2** | **Carlos — Red de Clínicas Móviles** (comunidades rurales alejadas) | • *Comercial:* Demanda real y capacidad de pago vs. financiamiento público.<br>• *Técnico:* Equipos médicos, personal médico/enfermería, transporte.<br>• *Legal/Ambiental:* Regulaciones sanitarias y disposición de desechos médicos.<br>• *Financiero:* Costo de adquisición/mantenimiento; operar como ONG o negocio sostenible. |
| **3** | **Pedro — Fábrica de Calzado Sostenible** (materiales reciclados y ética) | • *Comercial:* Disposición a pagar sobreprecio por calzado sustentable.<br>• *Técnico:* Viabilidad de materiales reciclados sin disparar costos.<br>• *Org/Legal:* Permisos operativos y estructura atractiva para socios.<br>• *Financiero:* Inversión inicial, payback y rentabilidad a largo plazo. |
| **4** | **Sofía — Agricultura Hidropónica Urbana** (agua reciclada, espacios reducidos) | • *Comercial:* Compra por restaurantes/supermercados y competitividad en precio.<br>• *Técnico:* Infraestructura hidropónica y uso eficiente del agua.<br>• *Ambiental/Legal:* Regulación de agricultura urbana y trazabilidad ecológica.<br>• *Financiero:* Costo de instalación, payback y convencimiento a autoridades e inversionistas. |

---

## 5. Conclusiones y Debate Final (Diapositivas 29–31)
* **Conclusiones:** El estudio de proyectos es un proceso estructurado; los enfoques técnico, comercial, organizacional, legal, ambiental, financiero y humano deben integrarse.
* **Preguntas para debatir:**
  1. *¿Todos los proyectos deben contemplar todos los estudios revisados?*
  2. *¿Qué pasaría si obviamos un estudio que es necesario?*
  3. *¿Qué tipo de proyecto en el país piensas que puede mejorar porque no se consideró algún estudio?*
