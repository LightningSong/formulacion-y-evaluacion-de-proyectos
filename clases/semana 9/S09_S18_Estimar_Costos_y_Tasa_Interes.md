# Semana 9 — Sesión 18: Estimar Costos (Inversión y Operación) y Tasa de Interés

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19`) — Sección 37263  
> **Unidad 2:** La Ingeniería, planificación, organización y administración del proyecto  
> **Documento original:** `SEM09_SES18_ForEvalProyectos.pdf` (47 diapositivas)  
> **Logro de la sesión:** Al finalizar la sesión, el estudiante estima los costos de inversión y operación de su proyecto, y aplica conceptos de interés simple e interés compuesto para evaluar su viabilidad económica, identificando el impacto de los costos y tasas de interés en la rentabilidad y sostenibilidad.

---

## 1. Mapa Mental de la Sesión

```mermaid
mindmap
  root((Estimar Costos y Tasa de Interés))
    Casos Iniciales
      Rosa: Panadería que no vio los intereses
      Carlos: Restaurante Nutri-Sano con OPEX creciente
    Clasificación Fundamental
      Costos de Inversión: Únicos al inicio
      Costos de Operación: Recurrentes en marcha
      Tabla práctica: Fábrica de muebles + Retail
    Estimación de Inversión
      Método Paramétrico y Análogo
      4 Factores: Infraestructura, Tecnología, Capital Trabajo, Legales
      Caso Alimentos Frescos S.A.: $1,055,000
    Estimación de Operación
      Producción, Administración y Mantenimiento
      Dinámica temporal: Inflación vs Escala
      Caso Alimentos Frescos 3 años: $500k -> $577.5k
    Tasa de Interés
      Interés Simple: I = P * r * t
      Interés Compuesto: A = P*(1 + r/n)^(n*t)
      Capitalización anual vs semestral vs mensual
    Impacto en Viabilidad y Costo de Oportunidad
      Sensibilidad deuda 6% vs 8%
      Costo de oportunidad del capital
```

---

## 2. Motivación Inicial: Casos "La Panadería" y "Nutri-Sano"

- **Caso Rosa (*"La panadería que no vio venir los intereses"*):** Presupuestó el local, hornos y vitrinas, pidió un préstamo, pero omitió proyectar adecuadamente luz, agua, insumos e intereses mensuales del crédito. Pese a vender constantemente, su margen neto se contrajo.
- **Caso Carlos (*"Nutri-Sano — el restaurante que vendía mucho pero ganaba poco"*):** Proyectó la inversión de arranque, pero subestimó incrementos en proteínas/verduras, energía, mantenimiento, comisiones de *delivery* y cuotas bancarias, quedándose sin liquidez operativa.

```mermaid
flowchart LR
    C1[S17: Costos Fijos y Variables + PE] --> S18[S18: Estimar Inversión, Operación y Tasa de Interés]
    S18 --> FIN[Proyección realista de Flujo de Caja, VAN y TIR]
```

---

## 3. Costos de Inversión vs. Costos de Operación

| Dimensión | Costos de Inversión (CAPEX + Intangibles + CT) | Costos de Operación (OPEX) |
| :--- | :--- | :--- |
| **Naturaleza** | Desembolsos **únicos o iniciales** para establecer, equipar e iniciar la capacidad operativa del proyecto. | Gastos **recurrentes y continuos** para mantener el negocio funcionando período tras período. |
| **Composición Típica** | Terreno, obras civiles, maquinaria/equipos, software/TI, licencias/estudios legales, capital de trabajo inicial. | Materia prima, mano de obra directa, sueldos administrativos, alquileres, electricidad/agua, mantenimiento, marketing. |
| **Clasificación Caso Fábrica de Muebles** | Compra de terreno; construcción de instalaciones; adquisición de maquinaria/equipos; capital de trabajo inicial. | Alquiler de terreno; madera, tornillos y pintura; mano de obra directa; electricidad y agua; mantenimiento de maquinaria. |

> **Ejercicio V/F de Clase (Aclaración conceptual):** No todo costo fijo es inversión ni todo costo variable es el único costo de operación: el **alquiler mensual** de un local es un costo fijo de **operación**; la compra de un edificio es **inversión**.

---

## 4. Estimación de Costos de Inversión

### 4.1 Métodos de Estimación y Factores Determinantes
- **Estimación Paramétrica:** Usa relaciones matemáticas basadas en datos históricos (ej. costo por $\text{m}^2$ construido). Útil en etapas tempranas o proyectos repetitivos.
- **Estimación Análoga:** Usa el costo real de proyectos similares ejecutados previamente (ej. apertura de tiendas de *retail* equivalentes).
- **4 Factores que influyen en la inversión inicial:**
  1. **Infraestructura** (terreno, diseño, obra civil).
  2. **Tecnología** (maquinaria, automatización, software).
  3. **Capital de trabajo** (capital para operar hasta alcanzar el punto de equilibrio).
  4. **Costos legales** (licencias, EIA/DIA, consultorías).

### 4.2 Caso Aplicado: Planta de Producción "Alimentos Frescos S.A." (Inversión Inicial)

| Componente de la Inversión Inicial | Cálculo / Detalle | Monto ($\$$) |
| :--- | :--- | :---: |
| **1. Adquisición de Terreno** | $2{,}000\text{ m}^2 \times \$100/\text{m}^2$ | $\$200{,}000$ |
| **2. Construcción Planta y Oficinas** | $1{,}500\text{ m}^2 \times \$300/\text{m}^2$ | $\$450{,}000$ |
| **3. Compra de Maquinaria y Equipos** | Línea jugos ($\$100\text{k}$) + conservas ($\$80\text{k}$) + embalaje ($\$50\text{k}$) | $\$230{,}000$ |
| **4. Adecuación Local e Instalaciones** | Redes eléctricas, iluminación y áreas | $\$50{,}000$ |
| **5. Costos Legales y Permisos** | Permisos ($\$10\text{k}$) + consultorías legales/ingeniería ($\$15\text{k}$) | $\$25{,}000$ |
| **6. Capital de Trabajo Inicial** | Cobertura de los primeros 3 meses operativos | $\$100{,}000$ |
| **Total Inversión Inicial Estimada** | **Suma integral de arranque** | **$\$1{,}055{,}000$** |

```mermaid
xychart-beta
    title "Composición de Inversión Inicial - Alimentos Frescos S.A. ($ miles)"
    x-axis ["Terreno", "Construccion", "Maquinaria", "Adecuacion", "Legales", "Cap. Trabajo"]
    y-axis "Miles de $" 0 --> 500
    bar [200, 450, 230, 50, 25, 100]
```

---

## 5. Estimación de Costos de Operación

### 5.1 Rubros y Dinámica Temporal
- **Cálculo de costos operativos:** Costo de producción (MP, MOD, energía) + Costos administrativos (planilla administrativa, oficina, servicios) + Gastos de mantenimiento (preventivo y correctivo).
- **Dinámica en el tiempo:** Pueden subir por **inflación / alza de insumos** o bajar unitariamente por **economías de escala / curva de aprendizaje**.

### 5.2 Caso Aplicado: Proyección de Costos Operativos a 3 Años ("Alimentos Frescos S.A.")
*Datos base:* Capacidad anual $= 50{,}000\text{ u}$; Precio de venta $= \$8/\text{u}$; $CVU_{\text{Año 1}} = \$5.00$; $CF_{\text{Año 1}} = \$25{,}000/\text{mes} = \$300{,}000/\text{año}$.

| Año | Demanda Estimada (% Cap.) | $CVU$ ($\$$) | Costos Variables ($\$$) | Costos Fijos ($\$$) | Costo Operativo Total ($\$$) | Factor Explicativo |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | $40{,}000\text{ u}$ ($80\%$) | $\$5.00$ | $\$200{,}000$ | $\$300{,}000$ | **$\$500{,}000$** | Operación inicial al $80\%$ |
| **2** | $45{,}000\text{ u}$ ($90\%$) | $\$5.50$ | $\$247{,}500$ | $\$310{,}000$ | **$\$557{,}500$** | $+10\%$ en materia prima y $+3.33\%$ ($\sim 3\%$) en fijos |
| **3** | $50{,}000\text{ u}$ ($100\%$) | $\$5.25$ | $\$262{,}500$ | $\$315{,}000$ | **$\$577{,}500$** | $-4.5\%$ ($\sim 5\%$) en MP por negociación; $+1.6\%$ en fijos |

```mermaid
xychart-beta
    title "Evolución de Costos Operativos Año 1 al Año 3 - Alimentos Frescos ($ miles)"
    x-axis ["Año 1 (40k u)", "Año 2 (45k u)", "Año 3 (50k u)"]
    y-axis "Miles de $" 0 --> 620
    bar [200, 247.5, 262.5]
    line [500, 557.5, 577.5]
```
*(Barra = Costos Variables Totales; Línea = Costo Operativo Total incluyendo CF).*

### Ejercicio Rápido de Clase: Tienda de Retail
- **Inversión inicial:** Adecuación de local ($\$10{,}000$) + compra de equipos/cajas/estanterías ($\$5{,}000$) $= \$15{,}000$ *(más capital de trabajo si aplica)*.
- **Operación mensual:** Arrendamiento ($\$2{,}000$) + salarios ($\$3{,}000$) + insumos ($\$1{,}500$) + servicios ($\$500$) $= \$7{,}000/\text{mes}$ ($\mathbf{\$84{,}000/\text{año}}$).

---

## 6. Tasas de Interés: Simple, Compuesto y Costo de Oportunidad

### 6.1 Interés Simple vs. Interés Compuesto

| Concepto | Fórmula | Características y Ejemplo de Clase |
| :--- | :--- | :--- |
| **Interés Simple** | $$I = P \cdot r \cdot t$$ $$A = P(1 + r \cdot t)$$ | Se calcula únicamente sobre el capital inicial $P$ (no capitaliza intereses).<br>**Ejemplo:** $\$5{,}000$ al $7\%$ anual durante $4$ años $\Rightarrow I = 5{,}000 \times 0.07 \times 4 = \$1{,}400 \Rightarrow A = \mathbf{\$6{,}400}$. |
| **Interés Compuesto** | $$A = P\left(1 + \frac{r}{n}\right)^{n \cdot t}$$ | Incluye capitalización de intereses generados en cada período ($n$ veces al año: anual $n=1$, semestral $n=2$, mensual $n=12$).<br>**Ejemplo 1 ($n=1$):** $\$5{,}000$ al $7\%$ anual por $4$ años $\Rightarrow 5{,}000(1.07)^4 = \mathbf{\$6{,}554.03}$.<br>**Ejemplo 2 ($n=2$):** $\$3{,}000$ al $5\%$ anual semestral por $3$ años $\Rightarrow 3{,}000(1.025)^6 = \mathbf{\$3{,}479.07}$. |

### 6.2 Comparación de Frecuencia de Capitalización ($P = \$10{,}000$, $r = 8\%$, $t = 5$ años)
- **Proyecto A (Capitalización Anual, $n=1$):** $A = 10{,}000(1 + 0.08)^5 \approx \mathbf{\$14{,}693}$.
- **Proyecto B (Capitalización Mensual, $n=12$):** $A = 10{,}000(1 + 0.08/12)^{60} \approx \mathbf{\$14{,}898}$ *(Nota: en la diapositiva 34 figura impreso como `$14,697` usando factor redondeado `1.4697`, aunque exactamente $(1+0.08/12)^{60} = 1.4898457$; la conclusión didáctica de la sesión se mantiene: mayor frecuencia de capitalización aumenta el monto acumulado)*.

### 6.3 Impacto Financiero de la Tasa de Interés y Costo de Oportunidad
- **Sensibilidad del costo de deuda:** Para un préstamo de $\$100{,}000$ a 5 años (interés simple referencial): al **$6\%$** genera $\$30{,}000$ en intereses; al **$8\%$** genera $\$40{,}000$ ($+\$10{,}000$ de sobrecosto por subir $2$ puntos porcentuales).
- **Costo de Oportunidad:** Rentabilidad sacrificada de la mejor alternativa de inversión no elegida con riesgo comparable:
  - Si un proyecto rinde TIR $= 8\%$ frente a una alternativa al $10\%$, el costo de oportunidad neto perdido es **$2\%$**.
  - Si un inversionista con $\$50{,}000$ elige **Bonos del Gobierno ($4\%$)** en lugar del **Proyecto ($6\%$)** por seguridad, sacrifica **$2\%$** de retorno adicional.

---

## 7. Conclusiones y Actividad Final (Preguntas para Debatir)

- **Conclusión:** Estimar correctamente inversión, operación y el costo financiero/oportunidad del dinero permite anticipar tensiones de liquidez y proteger la sostenibilidad del proyecto.
- **Actividad Final — Preguntas para Debatir:**
  1. *¿Qué puede ser más riesgoso para un proyecto: subestimar los costos de operación o no considerar el efecto de la tasa de interés? ¿Por qué?*
  2. *¿Crees que es mejor alquilar o comprar un activo (como un terreno, local o vehículo) en un proyecto? ¿Qué factores deberíamos considerar para decidir?*
