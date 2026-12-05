# Semana 14 – Sesión 28: Criterios de Evaluación de un Proyecto — C/B y PRI

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Unidad:** Unidad 3 – Estudio Económico y Evaluación del Proyecto  
> **Archivo fuente:** `SEM14_SESION28_ForEvalProyectos.pdf` (`36` diapositivas)  
> **Temas:** Razón Beneficio/Costo ($C/B$), Periodo de Recuperación de la Inversión ($PRI$), priorización y complementariedad con VAN y TIR.

---

## 1. Propósito de la Sesión y Caso Introductorio

- **Logro:** Al finalizar la sesión, el estudiante evalúa la viabilidad de proyectos mediante los criterios de **Costo-Beneficio ($C/B$)** y **Periodo de Recuperación de la Inversión ($PRI$)**, interpretando sus implicancias para decisiones de inversión.
- **Caso motivador — Fiorella y Kevin (*Desayunos saludables a domicilio*):** Inversión estimada de $\text{S/ } 6{,}000$ en cocina, utensilios y publicidad. Pregunta clave: *¿cuándo recuperamos lo invertido y cuánto ganamos por cada sol gastado?*

```mermaid
mindmap
  root((Criterios Complementarios: C/B y PRI))
    Razón Beneficio / Costo (C/B)
      Fórmula: Beneficios Totales / Costos Totales
      Reglas de decisión
        C/B > 1: Viable (genera excedente)
        C/B = 1: Neutro (equilibrio)
        C/B < 1: No viable (pérdida)
      Ideal para proyectos sociales e infraestructura
      Priorización con presupuesto limitado
    Periodo de Recuperación (PRI)
      Fórmula constante: Inv. Inicial / Flujo Neto Anual
      Flujos variables: acumulación año por año
      Mide liquidez y exposición al riesgo temporal
      Limitaciones
        Ignora flujos posteriores al PRI
        Versión simple ignora valor del dinero en el tiempo
```

---

## 2. Aplicaciones Sectoriales en Clase (Ejemplos de Industria)

| Sector / Proyecto | Indicador destacado | Lectura de decisión |
|---|---|---|
| **Salud (Clínica móvil rural)** | $C/B$ (beneficios sociales / costo $\text{S/ } 300{,}000$) | Aunque comercialmente no sea muy rentable, el beneficio social (menos emergencias y traslados) hace $C/B > 1$ y justifica el proyecto |
| **Construcción (Expansión UTP Lima Sur)** | $C/B > 1$ (matrícula, servicios, convenios vs. costos) | Si la razón supera la unidad, la inversión se encuentra financieramente justificada |
| **Alimentos (Agua purificada envases pequeños)** | $C/B$ de nuevos moldes y maquinaria | Compara incremento esperado en ventas contra costo de implementación |
| **Servicios móviles (*Sabores sobre ruedas*)** | Inversión $\text{S/ } 50{,}000$, neto $\text{S/ } 5{,}000/\text{mes}$ | **$PRI = 10\text{ meses}$** para empezar a generar ganancias netas reales |
| **Electrificación rural (Paneles solares)** | Inversión $\text{S/ } 40{,}000/\text{zona}$, ahorro diésel $\text{S/ } 8{,}000/\text{año}$ | **$PRI = 5\text{ años}$** clave para donantes o Estado |
| **Alimentos orgánicos (Política de recuperación)** | Inversión $\text{S/ } 100{,}000$, neto $\text{S/ } 25{,}000/\text{año}$ | **$PRI = 4\text{ años}$**; si la empresa exige máximo $3\text{ años}$, **el proyecto no califica** |

---

## 3. Desarrollo Matemático y Ejemplos Resueltos

### 3.1 Razón Beneficio / Costo ($C/B$)

$$
C/B = \frac{\text{Beneficios Totales}}{\text{Costos Totales}}
$$

- **Componentes:** Beneficios Totales (ingresos directos e indirectos, ahorros/reducciones de costos) sobre Costos Totales (inversión inicial + costos operativos y de mantenimiento acumulados o descontados).
- **Ejemplo resuelto de clase:**
  - Inversión inicial: $\$50{,}000$; beneficios anuales: $\$20{,}000 \times 4\text{ años} = \$80{,}000$; costos operativos anuales: $\$5{,}000 \times 4\text{ años} = \$20{,}000$.
  - Costos Totales $= \$50{,}000 + \$20{,}000 = \$70{,}000$.
  - $C/B = \frac{\$80{,}000}{\$70{,}000} \approx \mathbf{1.14}$ ($> 1 \Rightarrow$ proyecto rentable: retorna $\$1.14$ por cada $\$1.00$ de costo total).
- **Ejemplo de priorización:** Ante presupuesto para un solo proyecto, entre **Proyecto A ($C/B = 1.8$)** y **Proyecto B ($C/B = 1.3$)**, se prioriza el **Proyecto A** por mayor eficiencia por sol invertido.

### 3.2 Periodo de Recuperación de la Inversión ($PRI$)

$$
PRI_{\text{flujo constante}} = \frac{\text{Inversión inicial}}{\text{Flujo neto anual}}
$$

- **Ejemplo sencillo:** Inversión $\text{S/ } 30{,}000$, flujo anual $\text{S/ } 10{,}000 \Rightarrow PRI = \frac{30{,}000}{10{,}000} = \mathbf{3\text{ años}}$.
- **Flujos variables (Ejemplo resuelto de clase):** Inversión inicial $\$100{,}000$ con flujos $\$30{,}000$ (Año 1), $\$40{,}000$ (Año 2) y $\$50{,}000$ (Año 3):

| Año | Flujo del periodo | Flujo acumulado | Saldo pendiente de recuperar |
|---|---|---|---|
| $1$ | $\$30{,}000$ | $\$30{,}000$ | $\$70{,}000$ |
| $2$ | $\$40{,}000$ | $\$70{,}000$ | $\$30{,}000$ |
| **$3$** | $\$50{,}000$ | **$\$120{,}000$** ($\ge \$100{,}000$) | Recuperado dentro del **Año 3** ($\approx 2.6\text{ años}$ exactos) |

### 3.3 Conflicto de Priorización $C/B$ vs. $PRI$ (Ejemplo Comparativo)

- **Proyecto A:** $C/B = 1.5$, $PRI = 2\text{ años}$ $\rightarrow$ **Mejor en rentabilidad total ($C/B$)**.
- **Proyecto B:** $C/B = 1.2$, $PRI = 1\text{ año}$ $\rightarrow$ **Mejor en rapidez de liquidez ($PRI$)**.

---

## 4. Cuatro Casos Prácticos de Cierre en Diapositivas

| # | Proyecto | Datos principales | Resultados de indicadores en ficha | Análisis solicitado |
|---|---|---|---|---|
| **1** | **Agua para todos** (envases $0.5\text{ L}$ y $1\text{ L}$) | $C_0 = \text{S/ } 70{,}000$; flujo constante $\text{S/ } 30{,}000/\text{año} \times 4\text{ años}$; $B_{\text{tot}} = \text{S/ } 120{,}000$, $C_{\text{tot}} = \text{S/ } 80{,}000$ | $VAN = \text{S/ } 22{,}410$; $TIR = 19\%$; **$C/B = \frac{120\text{k}}{80\text{k}} = 1.50$**; **$PRI = \frac{70\text{k}}{30\text{k}} = 2.33\text{ años}$** | Altamente viable y de recuperación rápida |
| **2** | **Sabores sobre ruedas** (bus turístico) | $C_0 = \text{S/ } 95{,}000$; flujo $\text{S/ } 12{,}000/\text{año} \times 10\text{ años}$; $B_{\text{tot}} = \text{S/ } 140{,}000$, $C_{\text{tot}} = \text{S/ } 100{,}000$ | $VAN = \text{S/ } 13{,}820$; $TIR = 12.3\%$; **$C/B = 1.40$**; **$PRI = \frac{95\text{k}}{12\text{k}} \approx 7.92\text{ años}$** | Rentable al $10\%$, pero recuperación muy lenta ($\sim 8$ años) frente a alternativas de corto plazo |
| **3** | **Luz para crecer** (electrificación rural ONG) | $C_0 = \text{S/ } 60{,}000$; donaciones $\text{S/ } 20{,}000/\text{año} \times 5\text{ años}$; beneficio social $\text{S/ } 150{,}000$; costo total $\text{S/ } 90{,}000$ | $VAN_{\text{fin}} = \text{S/ } 16{,}355$; $TIR = 17.6\%$; **$C/B_{\text{social}} = \frac{150\text{k}}{90\text{k}} = 1.67$**; **$PRI_{\text{fin}} = \frac{60\text{k}}{20\text{k}} = 3.0\text{ años}$** | Viable financieramente por convenios y con fuerte impacto social adicional |
| **4** | **Clínica Móvil** (zonas altoandinas Puno) | $C_0 = \text{S/ } 80{,}000$; flujo $\text{S/ } 25{,}000/\text{año} \times 5\text{ años}$; beneficio social $\text{S/ } 170{,}000$; costo total $\text{S/ } 100{,}000$ | $VAN = \text{S/ } 17{,}480$; $TIR = 14.8\%$; **$C/B_{\text{social}} = 1.70$**; **$PRI = \frac{80\text{k}}{25\text{k}} = 3.2\text{ años}$** | Sólido impacto social ($1.70$) respaldado por recuperación razonable ($3.2$ años) |

---

## 5. Preguntas para Debatir (Actividad Final)

1. ¿Qué tipo de proyectos (o bajo qué contextos de riesgo/iliquidez) deberían priorizarse usando el **$PRI$**, y cuándo resulta más útil que el VAN o la TIR?
2. En un escenario de **presupuesto muy restringido**, ¿cuál de los dos criterios complementarios aporta mayor utilidad decisoria: **$PRI$** o **$C/B$**, y por qué?
