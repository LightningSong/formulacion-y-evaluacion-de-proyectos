# Semana 9 — Sesión 17: Casos a Desarrollar — Estructura de Costos y Punto de Equilibrio

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19`) — Sección 37263  
> **Documento original:** `S09 S17 Casos a desarrollar.pdf` (11 páginas, 6 casos grupales)  
> **Evaluaciones vinculadas:** `S09 S17 Repaso práctico del tema revisado en clase` (06/10/2026) y `S09 S17 Preguntas para debatir` (06/10/2026 – 08/10/2026).

---

## 1. Mapa Mental y Comparativa de los 6 Casos (Escenario 1 vs. Escenario 2)

```mermaid
mindmap
  root((S09 S17: Decisiones de Costos y Punto de Equilibrio))
    Lógica Financiera Común
      Escenario 1: Menor Costo Fijo, Mayor Costo Variable Unitario
      Escenario 2: Inversión/Alquiler Tecnológico -> Sube CF, Baja CVU
      Trade-off: Apalancamiento Operativo vs Riesgo ante Baja Demanda
    Comparación de 3 Pasos en Cada Caso
      P1: Calcular MCU_1 y PE_1 inicial
      P2: Calcular MCU_2 y PE_2 con mejora técnica
      P3: Calcular Utilidad Neta Mensual con Demanda Proyectada y decidir
    6 Proyectos Evaluados
      Frutiva Perú: Cámara de congelación en Lurín
      SIGMA: Sistema automatizado de riego por goteo + hidrogel
      Proyectados: Triturado automático NFU + condensador gas
      AgroTrace: Módulo de automatización QR + WhatsApp
      KAISEN: Seccionadora semiautomática + mesa neumática
      Los Carnívoros: Empacadora automática al vacío Skin Pack
```

### Comparativa Cuantitativa de Todos los Casos

| Proyecto | Unidad de Medida | $PVU$ | $CF_1$ / mes | $CVU_1$ | $MCU_1$ | $PE_1$ (mes) | Propuesta Técnica (Esc. 2) | $CF_2$ / mes | $CVU_2$ | $MCU_2$ | $PE_2$ (mes) | Demanda Proyectada / mes |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **Frutiva Perú** | Botella $500\text{ ml}$ | $\text{S/ } 8.00$ | $\text{S/ } 15{,}000$ | $\text{S/ } 5.00$ | $\text{S/ } 3.00$ | **$5{,}000$ bot.** | Cámara congelación ($+\text{S/ } 3{,}000$) | $\text{S/ } 18{,}000$ | $\text{S/ } 3.50$ | $\text{S/ } 4.50$ | **$4{,}000$ bot.** | **$6{,}000$ bot.** |
| **SIGMA** | $\text{m}^2$ apadrinado | $\text{S/ } 10.00$ | $\text{S/ } 3{,}600$ | $\text{S/ } 4.00$ | $\text{S/ } 6.00$ | **$600\text{ m}^2$** | Riego goteo + hidrogel ($+\text{S/ } 600$) | $\text{S/ } 4{,}200$ | $\text{S/ } 2.00$ | $\text{S/ } 8.00$ | **$525\text{ m}^2$** | **$800\text{ m}^2$** |
| **Proyectados** | Tonelada aceite ($t$) | $\text{S/ } 1{,}200$ | $\text{S/ } 25{,}000$ | $\text{S/ } 700$ | $\text{S/ } 500$ | **$50\text{ t}$** | Triturado + recirc. gas ($+\text{S/ } 5{,}000$) | $\text{S/ } 30{,}000$ | $\text{S/ } 450$ | $\text{S/ } 750$ | **$40\text{ t}$** | **$80\text{ t}$** |
| **AgroTrace** | Suscripción B2B | $\text{S/ } 150$ | $\text{S/ } 4{,}000$ | $\text{S/ } 70$ | $\text{S/ } 80$ | **$50$ asoc.** | Automatización QR/API ($+\text{S/ } 800$) | $\text{S/ } 4{,}800$ | $\text{S/ } 30$ | $\text{S/ } 120$ | **$40$ asoc.** | **$70$ asoc.** |
| **KAISEN** | Sofá cama | $\text{S/ } 1{,}200$ | $\text{S/ } 15{,}000$ | $\text{S/ } 700$ | $\text{S/ } 500$ | **$30\text{ u}$** | Seccionadora + mesa neum. ($+\text{S/ } 3{,}000$) | $\text{S/ } 18{,}000$ | $\text{S/ } 450$ | $\text{S/ } 750$ | **$24\text{ u}$** | **$50\text{ u}$** *(cap. $66$)* |
| **Los Carnívoros** | kg carne B2B | $\text{S/ } 38.00$ | $\text{S/ } 28{,}000$ | $\text{S/ } 24.00$ | $\text{S/ } 14.00$ | **$2{,}000\text{ kg}$** | Empacadora Skin Pack ($+\text{S/ } 4{,}000$) | $\text{S/ } 32{,}000$ | $\text{S/ } 18.00$ | $\text{S/ } 20.00$ | **$1{,}600\text{ kg}$** | **$3{,}400\text{ kg}$** |

*(Nota: Los valores de $MCU$, $PE_1$ y $PE_2$ mostrados en la tabla resumen se obtienen directamente por definición algebraica $\frac{CF}{PVU - CVU}$ a partir de los parámetros explícitos de cada caso).*

```mermaid
xychart-beta
    title "Comparativa Porcentual de Reducción de Punto de Equilibrio (PE2 vs PE1, base 100%)"
    x-axis ["Frutiva (-20%)", "SIGMA (-12.5%)", "Proyectados (-20%)", "AgroTrace (-20%)", "KAISEN (-20%)", "Carnivoros (-20%)"]
    y-axis "PE (% respecto a PE1)" 0 --> 110
    bar [100, 100, 100, 100, 100, 100]
    line [80, 87.5, 80, 80, 80, 80]
```

---

## 2. Desarrollo de Parámetros y Preguntas por Caso

### Caso 1: Frutiva Perú — *"El dilema de la pulpa congelada y el punto de equilibrio"*
- **Escenario 1:** Planta Lurín ($400\text{ m}^2$), botellas $500\text{ ml}$ a $PVU = \text{S/ } 8.00$, $CVU_1 = \text{S/ } 5.00$, $CF_1 = \text{S/ } 15{,}000/\text{mes}$.
- **Propuesta (Javier / Andrea):** Alquilar cámara de conservación ($+\text{S/ } 3{,}000/\text{mes}$ $\Rightarrow CF_2 = \text{S/ } 18{,}000/\text{mes}$) para comprar camu camu en cosecha de alta oferta y bajar $CVU_2$ a $\text{S/ } 3.50/\text{botella}$.
- **Preguntas:** (1) $MCU_1$ y $PE_1$; (2) $MCU_2$ y $PE_2$; (3) Utilidad neta mensual con **$6{,}000\text{ botellas/mes}$** ($3{,}000\text{ L/mes}$) y recomendación estratégica.

### Caso 2: SIGMA — *"El reto del padrinazgo ecológico y la eficiencia hídrica"*
- **Escenario 1:** Berma de $1{,}000\text{ m}^2$ (UTP Lima Sur) con programa **Padrinazgo Verde RSU** ($PVU = \text{S/ } 10.00/\text{m}^2/\text{mes}$), $CVU_1 = \text{S/ } 4.00/\text{m}^2$ (cisterna, sustrato, plantones), $CF_1 = \text{S/ } 3{,}600/\text{mes}$.
- **Propuesta (Sebastián / Brigitte):** Riego automatizado por goteo + hidrogel ($+\text{S/ } 600/\text{mes}$ $\Rightarrow CF_2 = \text{S/ } 4{,}200/\text{mes}$), bajando $CVU_2$ a $\text{S/ } 2.00/\text{m}^2$.
- **Preguntas:** (1) $MCU_1$ y $PE_1$ ($\text{m}^2$); (2) $MCU_2$ y $PE_2$; (3) Utilidad/excedente mensual con **$800\text{ m}^2$ apadrinados** y decisión de sostenibilidad.

### Caso 3: Proyectados — *"El reto del gas de proceso y el punto de equilibrio"*
- **Escenario 1:** Planta VES ($4{,}000\text{ m}^2$), aceite pirolítico B2B a $PVU = \text{S/ } 1{,}200/\text{t}$, $CVU_1 = \text{S/ } 700/\text{t}$, $CF_1 = \text{S/ } 25{,}000/\text{mes}$.
- **Propuesta (Jhonatan / Mirella):** Sistema automatizado de triturado de NFU + condensador de recirculación de gas ($+\text{S/ } 5{,}000/\text{mes}$ $\Rightarrow CF_2 = \text{S/ } 30{,}000/\text{mes}$), bajando $CVU_2$ a $\text{S/ } 450/\text{t}$.
- **Preguntas:** (1) $MCU_1$ y $PE_1$ ($\text{t}$); (2) $MCU_2$ y $PE_2$; (3) Utilidad neta con contratos asegurados de **$80\text{ t/mes}$** y recomendación a gerencia.

### Caso 4: AgroTrace — *"La automatización del QR y el punto de equilibrio"*
- **Escenario 1:** Plataforma SaaS B2B en Lima Sur, suscripción $PVU = \text{S/ } 150/\text{mes}$, $CVU_1 = \text{S/ } 70/\text{cliente}$ (soporte personalizado, kits físicos), $CF_1 = \text{S/ } 4{,}000/\text{mes}$.
- **Propuesta (Jharo / Erick):** Módulo automatizado de QR + firma digital + API WhatsApp ($+\text{S/ } 800/\text{mes}$ $\Rightarrow CF_2 = \text{S/ } 4{,}800/\text{mes}$), bajando $CVU_2$ a $\text{S/ } 30/\text{cliente}$.
- **Preguntas:** (1) $MCU_1$ y $PE_1$ (asociaciones); (2) $MCU_2$ y $PE_2$; (3) Utilidad neta con **$70$ asociaciones** y decisión gerencial.

### Caso 5: KAISEN — *"La optimización del corte de tableros y el punto de equilibrio"*
- **Escenario 1:** Sofá cama multifuncional en VES, $PVU = \text{S/ } 1{,}200/\text{u}$, $CVU_1 = \text{S/ } 700/\text{u}$, $CF_1 = \text{S/ } 15{,}000/\text{mes}$.
- **Propuesta (Bryan / Andrea):** Seccionadora semiautomática de tableros + mesa neumática de tapizado ($+\text{S/ } 3{,}000/\text{mes}$ $\Rightarrow CF_2 = \text{S/ } 18{,}000/\text{mes}$), reduciendo $CVU_2$ a $\text{S/ } 450/\text{u}$.
- **Preguntas:** (1) $MCU_1$ y $PE_1$ (unidades); (2) $MCU_2$ y $PE_2$; (3) Utilidad neta con meta de **$50\text{ sofás/mes}$** (capacidad instalada $66\text{ u/mes}$) y decisión de adopción tecnológica.

### Caso 6: Los Carnívoros — *"El empaque al vacío Skin Pack y el punto de equilibrio"*
- **Escenario 1:** Cortes cárnicos al vacío B2B en Lurín, $PVU = \text{S/ } 38.00/\text{kg}$, $CVU_1 = \text{S/ } 24.00/\text{kg}$, $CF_1 = \text{S/ } 28{,}000/\text{mes}$ (nave, planillas, cámaras $-18^\circ\text{C}$ y $0$–$4^\circ\text{C}$).
- **Propuesta (Jeffry / Luis David):** Empacadora automática de doble campana con inyección de gas (*Skin Pack*) + termoformadora ($+\text{S/ } 4{,}000/\text{mes}$ *leasing* $\Rightarrow CF_2 = \text{S/ } 32{,}000/\text{mes}$), bajando $CVU_2$ a $\text{S/ } 18.00/\text{kg}$.
- **Preguntas:** (1) $MCU_1$ y $PE_1$ ($\text{kg}$); (2) $MCU_2$ y $PE_2$; (3) Utilidad neta con demanda de **$3{,}400\text{ kg/mes}$** ($3.4\text{ TM/mes}$) y recomendación a gerencia.
