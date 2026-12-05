# Semana 14 – Sesión 27: Criterios de Evaluación de un Proyecto — VAN y TIR

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Unidad:** Unidad 3 – Estudio Económico y Evaluación del Proyecto  
> **Archivos fuente:** `SEM14_SESION27_ForEvalProyectos.pdf` (`36` diapositivas)  
> **Nota de plataforma:** En UTP+class este mismo archivo (`SEM14_SESION27_ForEvalProyectos.pdf`, `36` diapositivas sobre VAN y TIR) figura publicado tanto en el tema *"Flujo económico, de financiamiento neto y financiero del proyecto"* como en *"Criterios de evaluación de un proyecto (VAN - TIR)"*.

---

## 1. Propósito de la Sesión y Caso Motivador

- **Logro:** Al finalizar la sesión, el estudiante aplicará los criterios de evaluación económica del proyecto —**Valor Actual Neto (VAN)** y **Tasa Interna de Retorno (TIR)**— para tomar decisiones de inversión basadas en la rentabilidad esperada.
- **Caso motivador — Gabriela y Marcos (*Cultivo hidropónico en contenedores*):** Egresados de Ingeniería Industrial que estiman una inversión inicial de $\text{S/ } 120{,}000$ con flujos netos acumulados en 5 años $> \text{S/ } 180{,}000$. Aunque nominalmente parece rentable, al descontar al $10\%$ descubren que el **VAN es apenas positivo** y la **TIR apenas supera el $11\%$**, quedando muy cerca de otras alternativas de menor riesgo.

```mermaid
mindmap
  root((Criterios de Evaluación: VAN y TIR))
    Valor Actual Neto (VAN)
      Valor absoluto de riqueza generada hoy
      Fórmula: Σ Ft/(1+r)^t - C0
      Regla de decisión
        VAN > 0: Proyecto viable
        VAN = 0: Indiferente
        VAN < 0: Proyecto inviable
      Ideal sin restricción de capital y proyectos de distinta escala
    Tasa Interna de Retorno (TIR)
      Rentabilidad porcentual intrínseca del dinero retenido
      Fórmula: Σ Fn/(1+TIR)^n - C0 = 0
      Regla de decisión frente a COK
        TIR > COK: Aceptar
        TIR = COK: Indiferente
        TIR < COK: Rechazar
      Limitación en flujos no convencionales (múltiples TIR)
    Comparación y Conflictos
      Escalas distintas: VAN prioriza riqueza absoluta vs TIR % relativo
      Horizontes distintos o tasas de descuento extremas
```

---

## 2. Diferenciación Conceptual: VAN vs. TIR

```mermaid
flowchart LR
    F["Identificar Flujos de Caja Futuros (Ft)"] --> V["Calcular Valor Presente (VAN)"]
    F --> T["Calcular TIR"]
    V --> Q{"¿VAN > 0?"}
    Q -- Sí --> Si["Proyecto Viable"]
    Q -- No --> No["Proyecto No Viable"]
    T --> Comp["Comparar TIR vs COK y entre proyectos"]
```

| Criterio | Valor Actual Neto (VAN) | Tasa Interna de Retorno (TIR) |
|---|---|---|
| **Enfoque** | Valor absoluto añadido en moneda actual | Rentabilidad porcentual relativa promedio anual |
| **Ventaja principal** | Mide creación neta de valor ($\text{S/}$ o $\text{\$}$ de hoy); evalúa flujos no convencionales | Intuitivo como tasa (% anual); permite comparar proyectos alternativos rápidamente |
| **Desventaja / Riesgo** | Depende de estimar con precisión la tasa de descuento ($r = COK$) | Puede generar **múltiples TIR** en flujos con cambios de signo; puede contradecir al VAN en escalas distintas |
| **Uso preferido** | Proyectos excluyentes de **gran escala** o cuando se busca maximizar valor total | Comparación rápida de eficiencia relativa en proyectos de **pequeña escala** |

---

## 3. Fórmulas y Ejemplos Numéricos Resueltos en Clase

### 3.1 Cálculo del Valor Actual Neto ($VAN$)

$$
VAN = \sum_{t=1}^{n} \frac{F_t}{(1 + r)^t} - C_0
$$

Donde $F_t$ es el flujo de caja del periodo $t$, $r$ la tasa de descuento ($COK$) y $C_0$ la inversión inicial.

#### Ejemplo 1 (Inversión $\$100{,}000$, $r = 10\%$)
- Flujos: $F_1 = \$40{,}000$, $F_2 = \$50{,}000$, $F_3 = \$60{,}000$.

$$
VAN = \frac{40{,}000}{(1.10)^1} + \frac{50{,}000}{(1.10)^2} + \frac{60{,}000}{(1.10)^3} - 100{,}000 = 36{,}364 + 41{,}322 + 45{,}079 - 100{,}000 = \mathbf{\$22{,}765}
$$

#### Ejemplo 2 (*Tienda de productos tecnológicos*, Inversión $\$50{,}000$, $r = 8\%$)
- Flujos: $F_1 = \$15{,}000$, $F_2 = \$20{,}000$, $F_3 = \$25{,}000$.

$$
VAN = \frac{15{,}000}{(1.08)^1} + \frac{20{,}000}{(1.08)^2} + \frac{25{,}000}{(1.08)^3} - 50{,}000 = \mathbf{\$881.5}
$$

### 3.2 Cálculo e Interpretación de la $TIR$

$$
0 = \sum_{t=1}^{n} \frac{F_t}{(1 + TIR)^t} - C_0
$$

| Condición | Interpretación económica | Decisión recomendada |
|---|---|---|
| **$TIR > COK$** | Rentabilidad superior al costo de oportunidad mínimo aceptable | **Aceptar el proyecto** |
| **$TIR = COK$** | Rentabilidad igual a invertir en la mejor alternativa equivalente ($VAN = 0$) | **Indiferente** |
| **$TIR < COK$** | Rentabilidad inferior al costo de oportunidad del capital ($VAN < 0$) | **Rechazar el proyecto** |

- **Ejemplo 3 (sobre los datos del Ejemplo 1):** Con $C_0 = \$100{,}000$, flujos $\$40{,}000 / \$50{,}000 / \$60{,}000$ y tasa de corte $10\%$, se obtiene **$TIR = 22\%$** ($> 10\%$ $\Rightarrow$ viable).

---

## 4. Comparación de Conflictos VAN vs. TIR y Casos Prácticos

### 4.1 Ejemplo de Conflicto en Clase

| Alternativa | VAN | TIR | Criterio de decisión |
|---|---|---|---|
| **Proyecto A** | **$+\$10{,}000$** | $12\%$ | Preferible si se busca **maximizar valor absoluto creado (VAN)** |
| **Proyecto B** | $+\$8{,}000$ | **$15\%$** | Atractivo solo si se prioriza **rentabilidad porcentual relativa (TIR)** |

```mermaid
xychart-beta
    title "Comparación VAN de 6 Ejemplos Excluyentes de Clase (S/)"
    x-axis ["Clínica Móvil", "Estático", "UTP A", "UTP B", "Sabores Corto", "Sabores Ext."]
    y-axis "VAN (S/)" 0 --> 115000
    bar [32000, 26000, 80000, 105000, 10000, 25000]
```

### 4.2 Seis Preguntas Verdadero / Falso (Casos Prácticos)

| # | Afirmación evaluada en clase | Respuesta y sustento técnico |
|---|---|---|
| 1 | *"Sabores sobre ruedas presenta flujos positivos por 3 años, pero si el VAN al $12\%$ es negativo, se recomienda no invertir."* | **Verdadero.** Flujos nominales positivos pueden resultar insuficientes para recuperar la inversión al costo de oportunidad del $12\%$. |
| 2 | *"En la expansión de UTP Lima Sur, si $TIR = 8\%$ y $COK = 10\%$, el proyecto es más rentable que otras alternativas."* | **Falso.** Al ser $TIR\ (8\%) < COK\ (10\%)$, rinde menos que la mejor alternativa y destruye valor ($VAN < 0$). |
| 3 | *"En Clínica Móvil rural, $VAN = \text{S/ } 0$ significa que no genera valor financiero adicional (es socialmente viable pero financieramente neutro)."* | **Verdadero.** Cubre exactamente inversión y $COK$, sin excedente económico adicional. |
| 4 | *"Si Electrificación rural tiene $TIR = 15\%$ y $VAN < 0$, es financieramente viable."* | **Falso.** Todo proyecto con $VAN < 0$ a la tasa de descuento del inversionista es inviable (implicaría $COK > 15\%$ o flujos no convencionales). |
| 5 | *"Para comparar proyectos, el VAN elige el de mayor valor presente y la TIR indica cuál tiene mayor rendimiento porcentual."* | **Verdadero.** Miden valor agregado absoluto vs. tasa relativa. |
| 6 | *"Un proyecto con inversión inicial alta pero flujos futuros bajos puede tener una TIR elevada si los plazos son cortos."* | **Falso.** Flujos bajos frente a inversión alta no recuperan la inversión ni en plazo corto; dan TIR baja o negativa. |

### 4.3 Seis Ejemplos Comparativos de Selección (Mutuamente Excluyentes)

| Ejemplo | Opción 1 | Opción 2 | Elección recomendada |
|---|---|---|---|
| **1. Salud rural** | Clínica Móvil: $VAN = \text{S/ } 32{,}000$, $TIR = 14\%$ | Centro Estático: $VAN = \text{S/ } 26{,}000$, $TIR = 16\%$ | **Clínica Móvil** (mayor creación neta de valor: $\text{S/ } 32{,}000$) |
| **2. Expansión UTP Lima Sur** | Opción A (solo pregrado): $VAN = \text{S/ } 80{,}000$, $TIR = 11\%$ | Opción B (pregrado+posgrado+coworking): $VAN = \text{S/ } 105{,}000$, $TIR = 10.5\%$ | **Opción B** (mayor VAN absoluto: $\text{S/ } 105{,}000$) |
| **3. Sabores sobre ruedas** | Corto ($2\text{ años}$): $VAN = \text{S/ } 10{,}000$, $TIR = 17\%$ | Extendido ($4\text{ años}$): $VAN = \text{S/ } 25{,}000$, $TIR = 13\%$ | **Proyecto extendido** (más que duplica la riqueza presente neta) |
| **4. Agua purificada** | Línea $2\text{ L}$: $VAN = \text{S/ } 18{,}000$, $TIR = 12\%$ | Línea $0.5\text{ L}$: $VAN = \text{S/ } 24{,}000$, $TIR = 11\%$ | **Línea $0.5\text{ litros}$** (mayor VAN: $\text{S/ } 24{,}000$) |
| **5. Electrificación rural** | Fase 1 (accesible): $VAN = \text{S/ } 9{,}000$, $TIR = 13\%$ | Fase 2 (remota): $VAN = -\text{S/ } 2{,}000$, $TIR = 7\%$ | **Solo Fase 1** (Fase 2 tiene $VAN < 0$ y $TIR < COK$) |
| **6. Alerta vecinal** | App (smartphones): $VAN = \text{S/ } 30{,}000$, $TIR = 10.5\%$ | SMS básico (cobertura): $VAN = \text{S/ } 22{,}000$, $TIR = 14\%$ | **Versión App** si prima valor ($\text{S/ } 30\text{k}$), evaluando inclusión/riesgo de cobertura de smartphones |

---

## 5. Preguntas para Debatir (Actividad Final)

1. Si un proyecto presenta un **VAN alto pero una TIR baja**, ¿debería aceptarse? ¿Qué factores adicionales (escala de inversión, racionamiento de capital, sensibilidad ante cambios del $COK$) deberían considerarse?
2. ¿Por qué resulta indispensable comparar la **TIR contra el costo de oportunidad del capital ($COK$)** en lugar de juzgar de forma aislada si una tasa porcentual "suena alta"?
