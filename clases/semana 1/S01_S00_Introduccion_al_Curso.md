# Semana 01 — Sesión 00: Introducción al Curso (Formulación y Evaluación de Proyectos)

> **Archivo original:** `S01_S00_Introducción_AJJFHK.pdf` (15 diapositivas visuales)  
> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` — Sección `37263`)  
> **Tema:** Presentación, Misión Estratégica, Metodología, Sistema de Evaluación, Hoja de Ruta y Reglas del Curso

---

## 🗺️ Mapa Mental de la Sesión Introductoria

```mermaid
mindmap
  root((S01_S00 Introducción al Curso))
    Identidad y Visión
      Misión Estratégica: Formar diseñadores de soluciones viables, rentables y sostenibles
      Enfoque 2026: ODS 9 y ODS 13
      Desafío: De la Idea al Impacto Real
    Ecosistema de Aprendizaje
      Aprendizaje Autónomo
      Aprendizaje Colaborativo
      Herramientas Era Digital
    Sistema de Evaluación
      20% APF1 Sem 5
      20% APF2 Sem 10
      20% APF3 Sem 15
      40% PROY Sem 18
      Nota mínima aprobatoria 12
      Sin examen rezagado
      Ninguna nota se reemplaza
      Asistencia mínima reglamentaria
    Mapa de Unidades
      Unidad 1: Sem 1-5 Bases, Mercado y Localización
      Unidad 2: Sem 6-10 Ingeniería, Org, Legal, Ambiental y Costos
      Unidad 3: Sem 11-15 Inversión, Flujos y VAN/TIR/C-B/PRI
      Unidad 4: Sem 16-18 Ranking, Monte Carlo y Plan de Riesgo
    Reglas Operativas del Proyecto
      Equipos de 5 estudiantes +/- 1
      50% Informe + 50% Exposición
      Entrega 23:50 h día anterior en PDF
      Elección de Delegado
```

---

## 1. De la Idea al Impacto Real (Diapositiva 1)
* **Título:** *Formulación y Evaluación de Proyectos: De la Idea al Impacto Real.*
* **Pregunta detonante:** *¿Qué transforma una idea en una inversión viable, rentable y sostenible?*
* **Imagen conceptual:** Representación de la transición entre ideación, análisis y ejecución productiva/infraestructura sostenible.

## 2. Nuestra Misión Estratégica (Diapositiva 2)
> "Formar profesionales capaces de diseñar, formular y evaluar proyectos como soluciones viables frente a los desafíos reales de negocio y sociedad."

### Ejes Transversales de Sostenibilidad (Agenda ONU — Sílabo)
| Eje | Nombre | Aplicación en Proyectos |
|:---:|:---|:---|
| **ODS 9** | Industria, innovación e infraestructura | Diseño técnico, modernización tecnológica, infraestructura resiliente e innovación productiva |
| **ODS 13** | Acción por el clima | Evaluación de impacto ambiental, sostenibilidad energética y mitigación de riesgos climáticos |

## 3. Ecosistema de Aprendizaje (Diapositiva 3)
El curso se apoya en un trípode metodológico:

```mermaid
flowchart TB
    EA["🎓 Ecosistema de Aprendizaje\nFormulación y Evaluación de Proyectos"]
    P1["1. Aprendizaje Autónomo\nLectura previa, investigación individual y uso de bibliografía base"]
    P2["2. Aprendizaje Colaborativo\nTrabajo en equipo durante 18 semanas para construir el Proyecto Maestro"]
    P3["3. Herramientas de la Era Digital\nHojas de cálculo financieras, modelamiento, simulación e IA generativa responsable"]

    EA --> P1 & P2 & P3
```

## 4. El Sistema de Evaluación y Reglas Críticas (Diapositivas 4–5)

### Fórmula de Calificación Final
$$\text{PF} = 0.20(\text{APF1}) + 0.20(\text{APF2}) + 0.20(\text{APF3}) + 0.40(\text{PROY})$$

```mermaid
xychart-beta
    title "Ponderación del Sistema de Evaluación (%)"
    x-axis ["APF1 (Sem 5)", "APF2 (Sem 10)", "APF3 (Sem 15)", "PROY (Sem 18)"]
    y-axis "Peso (%)" 0 --> 50
    bar [20, 20, 20, 40]
```

### Reglas Críticas del Sistema
1. **Nota mínima aprobatoria:** **12** (escala vigesimal 0–20).
2. **Sin rezagados:** No existe examen ni entrega de rezagado.
3. **Sin reemplazo de notas:** Ninguna nota evaluada se elimina o sustituye.
4. **Asistencia:** Cumplir estrictamente con el porcentaje mínimo de asistencia exigido por el reglamento académico.

## 5. Tu Hoja de Ruta de 18 Semanas (Diapositivas 6–12)

```mermaid
flowchart LR
    subgraph F1["Fase 1: Concepto a Localización (Sem 1–5)"]
        S1["S1: Definición y Clasificación"] --> S2["S2: Proceso y Ciclo de Vida"]
        S2 --> S3["S3: Mercado y Demanda"]
        S3 --> S4["S4: Estudio Técnico y Localización"]
        S4 --> APF1["🔴 S5: APF1 (20%)"]
    end

    subgraph F2["Fase 2: Ingeniería, Org y Costos (Sem 6–10)"]
        S6["S6: DOP, DAP y Layout"] --> S7["S7: Organización y Legal"]
        S7 --> S8["S8: Impacto Ambiental"]
        S8 --> S9["S9: Estructura de Costos"]
        S9 --> APF2["🔴 S10: APF2 (20%)"]
    end

    subgraph F3["Fase 3: Inversión y Rentabilidad (Sem 11–15)"]
        S11["S11: Inversiones y Capital Trabajo"] --> S12["S12: Ingresos y Egresos"]
        S12 --> S13["S13: Flujo Caja y Descuento"]
        S13 --> S14["S14: Flujos y Criterios VAN/TIR"]
        S14 --> APF3["🔴 S15: APF3 (20%)"]
    end

    subgraph F4["Fase 4: Ranking y Riesgo (Sem 16–18)"]
        S16["S16: Ranking y Monte Carlo"] --> S17["S17: Análisis y Plan de Riesgo"]
        S17 --> PROY["🏆 S18: PROYECTO FINAL (40%)"]
    end

    APF1 --> S6
    APF2 --> S11
    APF3 --> S16
```

| Unidad | Semanas | Logro de Unidad | Hito de Entrega |
|:---:|:---:|:---|:---:|
| **Unidad 1** | 1 – 5 | Elaborar el estudio de mercado y la localización óptima del proyecto | **APF1** (20%) |
| **Unidad 2** | 6 – 10 | Elaborar el estudio de ingeniería, organización, marco legal, impacto ambiental y costos | **APF2** (20%) |
| **Unidad 3** | 11 – 15 | Evaluar la inversión, flujos de caja e indicadores de rentabilidad (VAN, TIR, C/B, PRI) | **APF3** (20%) |
| **Unidad 4** | 16 – 18 | Evaluar el ranking de proyectos y el plan de gestión del riesgo (incl. Monte Carlo) | **PROY** (40%) |

> **Semana 18 — El Proyecto Maestro:** Integración total de los estudios de mercado, técnico/ingeniería, organizacional-legal, ambiental, financiero y de riesgos en una sustentación ejecutiva final.

## 6. Parámetros del Sistema y Dinámica Operativa (Diapositiva 13)
* **Conformación de equipos:** **5 estudiantes ($\pm 1$)** por equipo de trabajo.
* **Composición de la calificación de cada entregable:** **50% Informe escrito** + **50% Exposición oral**.
* **Plazo y formato de entrega:** Se entrega **hasta las 23:50 h del día anterior** a la sesión de evaluación, obligatoriamente en **formato PDF** a través de la plataforma UTP+class.

## 7. Elección del Delegado y Cierre (Diapositivas 14–15)
* **Elección del Delegado de Sección:** Canal oficial de coordinación entre los estudiantes y el docente para avisos operativos, horarios y consultas grupales.
* **Reflexión de cierre:** La formulación rigurosa convierte la incertidumbre en decisiones respaldadas por evidencia técnica, de mercado, ambiental y financiera.
