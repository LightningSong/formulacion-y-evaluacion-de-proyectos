# Semana 16 – Sesión 31: El Ranking de Proyectos (Priorización y Racionamiento de Capital)

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Unidad:** Unidad 4 – Análisis de Riesgos e Incertidumbre en el Proyecto  
> **Archivo fuente:** `SEM16_SESION31_ForEvalProyectos.pdf` (`40` diapositivas)  
> **Temas:** Jerarquización de proyectos de inversión con y sin racionamiento de capital, Índice de Rentabilidad ($IR$), matrices de ponderación (*Scoring Models*), matriz impacto-esfuerzo / Eisenhower y casos prácticos de cartera limitada.  
> **Actividad complementaria en plataforma:** `S16 S31 Repaso práctico del tema revisado en clase` (evaluación formativa no calificada, aplicada el `2026-11-24`).

---

## 1. Propósito de la Sesión y Caso Introductorio

- **Logro:** Al finalizar la sesión, el estudiante jerarquizará proyectos de inversión utilizando criterios económicos y financieros, comparando alternativas bajo distintas restricciones para fundamentar decisiones de priorización en contextos reales.
- **Caso motivador — Camila, Gustavo y Mariana (*Pequeña empresa agroindustrial*):** Presupuesto máximo disponible de **$\text{S/ } 150{,}000$** para elegir **solo uno** entre tres proyectos con ganadores distintos según cada métrica:
  - **Proyecto A:** Línea de productos orgánicos para exportación.
  - **Proyecto B:** Remodelación de planta para eficiencia energética.
  - **Proyecto C:** Plataforma digital para ventas directas al consumidor.
  - *Problema planteado:* Cuando VAN, TIR, PRI y C/B señalan distintos ganadores, decidir sin metodología de ranking puede llevar a escoger el proyecto menos conveniente estratégicamente.

```mermaid
mindmap
  root((El Ranking de Proyectos))
    Contexto Financiero
      Sin racionamiento de capital (prioriza VAN)
      Con racionamiento de capital (maximiza valor / sol invertido)
    Métodos Cuantitativos
      VAN: Valor absoluto creado
      TIR: Rentabilidad porcentual %
      Índice de Rentabilidad (IR): VP(Flujos) / C0
      PRI: Velocidad de recuperación de liquidez
    Métodos Cualitativos y Mixtos
      Matrices de Puntuación Ponderada (Scoring Models)
      Matriz de Priorización (Impacto vs Esfuerzo)
      Matriz de Eisenhower (Urgente vs Importante)
    Criterios Integrados
      Rentabilidad + Riesgo (Bajo/Medio/Alto) + Restricción presupuestal
```

---

## 2. Flujo del Proceso de Ranking de Proyectos

```mermaid
flowchart LR
    S1["1. Evaluar Rentabilidad<br/>(VAN, TIR, IR, PRI)"] --> S2["2. Evaluar Riesgo<br/>(Volatilidad e incertidumbre)"]
    S2 --> S3["3. Priorizar Proyectos<br/>(Combinar retorno, riesgo y scoring)"]
    S3 --> S4["4. Asignar Recursos<br/>(Portafolio óptimo dentro del presupuesto)"]
```

---

## 3. Métodos Cuantitativos y Cualitativos de Priorización

| Método | Definición y Criterio | Mejor escenario de uso | Limitación principal |
|---|---|---|---|
| **Valor Actual Neto ($VAN$)** | $VP(\text{Flujos}) - C_0$; aceptar si $VAN > 0$ | **Sin restricción de capital**: maximiza riqueza global absoluta | Puede favorecer proyectos muy grandes sobre otros pequeños más eficientes por sol |
| **Tasa Interna de Retorno ($TIR$)** | Tasa donde $VAN = 0$; aceptar si $TIR > COK$ | Comparar rendimiento porcentual relativo en proyectos similares | Múltiples TIR en flujos no convencionales; ignora escala absoluta |
| **Índice de Rentabilidad ($IR$)** | $IR = \frac{VP(\text{Flujos futuros})}{C_0} = 1 + \frac{VAN}{C_0}$; aceptar si **$IR > 1$** | **Con racionamiento de capital**: maximiza valor generado por unidad monetaria invertida | Puede priorizar proyectos diminutos con bajo impacto global |
| **Periodo de Recuperación ($PRI$)** | Tiempo para recuperar $C_0$ | Alta iliquidez o necesidad urgente de rotación de caja | Ignora flujos posteriores al PRI y (en forma simple) el valor del tiempo |
| **Matrices de Ponderación / Scoring** | Asigna pesos porcentuales a múltiples criterios cuantitativos y cualitativos (estrategia, impacto social, riesgo, VAN) | Cuando existen objetivos mixtos (social, ambiental, estratégico + financiero) | Carga de subjetividad al definir pesos |
| **Matrices Visuales (Impacto/Esfuerzo e Eisenhower)** | Cuadrantes $2 \times 2$ (*Alto impacto / Bajo esfuerzo*; *Urgente vs. Importante*) | Triage rápido de cartera e iniciativas operativas | No sustituye la evaluación financiera descontada |

---

## 4. Comparación Numérica: Proyectos A, B y C ($r = 10\%$)

| Proyecto | Inversión Inicial ($C_0$) | Flujos ($t_1, t_2, t_3$) | $VP(\text{Flujos})$ al $10\%$ | **$VAN$ ($r = 10\%$)** | **$IR = VP/C_0$** | **$TIR$ aprox.** |
|---|---|---|---|---|---|---|
| **Proyecto A** | $\text{S/ } 100{,}000$ | $30{,}000$; $40{,}000$; $50{,}000$ | $\text{S/ } 97{,}896.32$ | **$-\text{S/ } 2{,}103.68$** | **$0.98$** | $8.9\%$ |
| **Proyecto B** | $\text{S/ } 150{,}000$ | $60{,}000$; $70{,}000$; $80{,}000$ | $\text{S/ } 172{,}501.88$ | **$+\text{S/ } 22{,}501.88$** | **$1.15$** | $17.8\%$ |
| **Proyecto C** | $\text{S/ } 80{,}000$ | $20{,}000$; $30{,}000$; $40{,}000$ | $\text{S/ } 73{,}027.80$ | **$-\text{S/ } 6{,}972.20$** | **$0.91$** | $5.6\%$ |

> **Veredicto:** Al $10\%$ de tasa de descuento, únicamente el **Proyecto B** supera el corte ($VAN > 0$, $IR > 1$, $TIR > 10\%$); **A y C destruyen valor** al no cubrir su inversión descontada.

---

## 5. Racionamiento de Capital y Riesgo: Ejercicios Prácticos Resueltos

### 5.1 Ejemplo Práctico 1 (Tabla de 6 Proyectos — Presupuesto $\text{S/ } 100{,}000$)

| Proyecto | Inversión Inicial ($\text{S/}$) | $VAN$ ($\text{S/}$) | $TIR$ ($\%$) | $IR$ | Nivel de Riesgo |
|---|---|---|---|---|---|
| **A** | $50{,}000$ | $20{,}000$ | $18\%$ | $1.4$ | **Bajo** |
| **B** | $70{,}000$ | $30{,}000$ | $22\%$ | $1.5$ | **Medio** |
| **C** | $40{,}000$ | $15{,}000$ | $16\%$ | $1.3$ | **Bajo** |
| **D** | $30{,}000$ | $10{,}000$ | $12\%$ | $1.2$ | **Bajo** |
| **E** | $60{,}000$ | $25{,}000$ | $20\%$ | $1.4$ | **Alto** |
| **F** | $20{,}000$ | $8{,}000$ | $15\%$ | $1.4$ | **Medio** |

**Soluciones presentadas en diapositivas con límite de $\text{S/ } 100{,}000$:**
- **Si se prioriza bajo riesgo:**
  - Portafolio **A + C** ($\text{S/ } 50\text{k} + 40\text{k} = \text{S/ } 90\text{k}$, $VAN = \text{S/ } 35\text{k}$), o evaluando **C + D** ($\text{S/ } 70\text{k}$, $VAN = \text{S/ } 25\text{k}$). *(Nota de diapositiva: al comparar solo perfil conservador, se listan **A, C y D** como los de riesgo bajo; en combinación $\le 100\text{k}$, **A + C** maximiza VAN en riesgo bajo).*
- **Si se acepta nivel de riesgo medio:**
  - Se habilitan **B** y **F** ($IR = 1.5$ y $1.4$). Por ejemplo, **B + F** invierte $\text{S/ } 90{,}000$ logrando **$VAN = \text{S/ } 38{,}000$** (o **A + B** exige $\text{S/ } 120\text{k}$, que requeriría ampliar presupuesto).

### 5.2 Caso Práctico 2 — Cartera Ampliada de $10$ Proyectos (Presupuesto Asignado: **$\text{S/ } 150{,}000$**)

| Proyecto | Inversión Inicial ($\text{S/}$) | $VAN$ ($\text{S/}$) | $TIR$ ($\%$) | $IR$ | Riesgo |
|---|---|---|---|---|---|
| **A** | $50{,}000$ | $20{,}000$ | $18\%$ | $1.4$ | Bajo |
| **B** | $70{,}000$ | $30{,}000$ | $22\%$ | $1.5$ | Medio |
| **C** | $40{,}000$ | $15{,}000$ | $16\%$ | $1.3$ | Bajo |
| **D** | $30{,}000$ | $10{,}000$ | $12\%$ | $1.2$ | Bajo |
| **E** | $60{,}000$ | $25{,}000$ | $20\%$ | $1.4$ | Alto |
| **F** | $20{,}000$ | $8{,}000$ | $15\%$ | $1.4$ | Medio |
| **G** | $45{,}000$ | $18{,}000$ | $17\%$ | $1.3$ | Bajo |
| **H** | $25{,}000$ | $9{,}000$ | $14\%$ | $1.4$ | Medio |
| **I** | $55{,}000$ | $22{,}000$ | $19\%$ | $1.5$ | Alto |
| **J** | $35{,}000$ | $12{,}000$ | $13\%$ | $1.3$ | Bajo |

**Análisis de optimización dentro de $\text{S/ } 150{,}000$:**
- **Cartera óptima de máximo VAN sin restricción de riesgo (tope $\text{S/ } 150\text{k}$):**
  - **B + E + F:** $70\text{k} + 60\text{k} + 20\text{k} = \mathbf{\text{S/ } 150{,}000}$ $\Rightarrow$ **$VAN_{\text{total}} = 30\text{k} + 25\text{k} + 8\text{k} = \mathbf{\text{S/ } 63{,}000}$** *(o **B + A + F** $= 140\text{k}$, $VAN = \text{S/ } 58\text{k}$ sin riesgo alto; o **B + I + H** $= 150\text{k}$, $VAN = \text{S/ } 61\text{k}$)*.
- **Cartera óptima solo con riesgo Bajo–Medio (descartando Alto E e I):**
  - **B + A + H** ($\text{S/ } 70\text{k} + 50\text{k} + 25\text{k} = \text{S/ } 145{,}000$) $\Rightarrow$ **$VAN_{\text{total}} = \mathbf{\text{S/ } 59{,}000}$**; o **B + G + J** ($\text{S/ } 150{,}000$) $\Rightarrow$ **$VAN_{\text{total}} = \text{S/ } 60{,}000$**.
- **Cartera conservadora estricta (solo riesgo Bajo: A, C, D, G, J):**
  - **A + C + G** ($\text{S/ } 50\text{k} + 40\text{k} + 45\text{k} = \text{S/ } 135{,}000$) $\Rightarrow$ **$VAN_{\text{total}} = \mathbf{\text{S/ } 53{,}000}$**.

```mermaid
xychart-beta
    title "Portafolio de 10 Proyectos: Inversión vs. VAN (Miles de S/)"
    x-axis ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
    y-axis "Miles de S/" 0 --> 75
    bar [50, 70, 40, 30, 60, 20, 45, 25, 55, 35]
    line [20, 30, 15, 10, 25, 8, 18, 9, 22, 12]
```

---

## 6. Preguntas para Debatir (Actividad Final)

1. ¿Qué harías si un proyecto con **alto impacto social tiene menor VAN** que otro más rentable pero con poco impacto? ¿Cuál priorizarías y bajo qué método de ranking lo sustentarías?
2. ¿Crees que siempre se debe elegir el proyecto con **mayor VAN o TIR**? ¿En qué casos esta regla simplista no conduciría a la mejor decisión?
