# Semana 14 – Sesión 27: Casos Prácticos a Desarrollar (Evaluación con VAN y TIR + Estrés Adverso)

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Actividad asociada:** `S14 S27 Repaso práctico del tema revisado en clase` (10 nov. 2026)  
> **Archivo fuente:** `S14_S27 Casos a desarrollar.pdf` (`12` páginas – 6 casos grupales)  
> **Objetivo:** Calcular **VAN** y **TIR** a $5\text{ años}$ en **Escenario Esperado ($P_1$)** y **Escenario Adverso ($P_2$)** con factores de descuento explícitos, para sustentar la decisión de **ejecutar, reformular o descartar** el proyecto ($P_3$).

---

## 1. Marco Común de Evaluación ($5\text{ años}$)

```mermaid
flowchart LR
    D["Datos Base (C0, COK, F1..F5)"] --> P1["P1: VAN y TIR<br/>Escenario Esperado"]
    D --> S["Shock Adverso anual<br/>(-ΔF en años 1..5)"]
    S --> P2["P2: Recalcular VAN y TIR<br/>Escenario Adverso"]
    P1 & P2 --> P3{"P3: Decisión Estratégica"}
    P3 -- "VAN_adv > 0 y TIR_adv > COK" --> Ej["EJECUTAR"]
    P3 -- "VAN_esp > 0 pero VAN_adv < 0" --> Ref["REFORMULAR<br/>(Mitigación técnica/comercial)"]
    P3 -- "VAN_esp < 0" --> Desc["DESCARTAR"]
```

---

## 2. Datos Base y Resultados Exactos Calculados (6 Casos)

*(Cálculo verificado con la ecuación exacta $VAN = \sum_{t=1}^{5} \frac{F_t}{(1+COK)^t} - C_0$ sobre los flujos oficiales de cada caso).*

| Proyecto | $C_0$ y $COK$ | Flujos Esperados ($F_1 \dots F_5$) | Escenario Esperado ($P_1$) | Shock Adverso ($P_2$) | Resultado Adverso ($P_2$) y Decisión ($P_3$) |
|---|---|---|---|---|---|
| **1. Los Carnívoros S.A.C.** | $C_0 = \text{S/ } 5{,}492{,}508$ ($40\%$ de $\text{S/ } 13.73\text{M}$); **$COK = 18.0\%$** | $529{,}889$; $1{,}250{,}768$; $1{,}638{,}064$; $2{,}024{,}298$; **$6{,}095{,}793$** *(incl. $\text{S/ } 4{,}059{,}759$ CT)* | **$VAN \approx +\text{S/ } 241{,}363$**; **$TIR \approx 19.3\%$** ($> 18\%$) | **$-\text{S/ } 300{,}000/\text{año}$** (rotura empaque / merma) | $VA(-\text{S/ } 300\text{k}) = -\text{S/ } 938{,}151 \Rightarrow$ **$VAN_{\text{adv}} \approx -\text{S/ } 696{,}788$**, **$TIR \approx 14.0\%$** $\Rightarrow$ **Reformular / blindar** (PMA P4 subproductos, empaque, contratos B2B) |
| **2. Taller KAISEN** | $C_0 = \text{S/ } 57{,}000$; **$COK = 14.0\%$** | $16{,}500$; $21{,}000$; $25{,}500$; $28{,}000$; **$35{,}000$** *(incl. CT y rescate)* | **$VAN \approx +\text{S/ } 25{,}241$**; **$TIR \approx 29.0\%$** ($> 14\%$) | **$-\text{S/ } 8{,}000/\text{año}$** (espuma/madera + reprocesos) | $VA(-\text{S/ } 8\text{k}) = -\text{S/ } 27{,}465 \Rightarrow$ **$VAN_{\text{adv}} \approx -\text{S/ } 2{,}224$**, **$TIR \approx 12.6\%$** $\Rightarrow$ **Reformular** (patrones de corte ODS 12, reducir mermas/retapizado, reajuste B2B) |
| **3. AgroTrace** | $C_0 = \text{S/ } 299{,}896$; **$COK = 15.0\%$** | $25{,}000$; $85{,}000$; $130{,}000$; $160{,}000$; **$380{,}000$** *(incl. $\text{S/ } 180\text{k}$ CT)* | **$VAN \approx +\text{S/ } 151{,}465$**; **$TIR \approx 28.4\%$** ($> 15\%$) | **$-\text{S/ } 48{,}000/\text{año}$** ($F = -23\text{k}, 37\text{k}, 82\text{k}, 112\text{k}, 332\text{k}$) | $VA(-\text{S/ } 48\text{k}) = -\text{S/ } 160{,}903 \Rightarrow$ **$VAN_{\text{adv}} \approx -\text{S/ } 9{,}438$**, **$TIR \approx 14.1\%$** $\Rightarrow$ **Reformular** (*serverless*, checklist previo DAP, módulo analítica B2B) |
| **4. PROYECTADOS S.A.C.** | $C_0 = \text{S/ } 9{,}677{,}080$ ($40\%$ de $\text{S/ } 24.19\text{M}$); **$COK = 10.0\%$** | $1{,}200{,}000$; $2{,}500{,}000$; $3{,}800{,}000$; $4{,}200{,}000$; **$7{,}800{,}000$** *(incl. $\text{S/ } 1.8\text{M}$ CT)* | **$VAN \approx +\text{S/ } 4{,}024{,}705$**; **$TIR \approx 21.8\%$** ($> 10\%$) | **$-\text{S/ } 1{,}200{,}000/\text{año}$** (fletes NFU + energía) | $VA(-\text{S/ } 1.2\text{M}) = -\text{S/ } 4{,}548{,}944 \Rightarrow$ **$VAN_{\text{adv}} \approx -\text{S/ } 524{,}239$**, **$TIR \approx 8.4\%$** $\Rightarrow$ **Reformular** (enfriamiento reactor, circuito hídrico PMA, biochar para minería) |
| **5. Proyecto SIGMA** | $C_0 = \text{S/ } 28{,}597$; **$COK = 10.0\%$** | $7{,}500$; $9{,}000$; $10{,}500$; $11{,}500$; **$14{,}000$** *(incl. $\text{S/ } 900$ CT)* | **$VAN \approx +\text{S/ } 9{,}790$**; **$TIR \approx 21.7\%$** ($> 10\%$) | **$-\text{S/ } 3{,}200/\text{año}$** (tarifa SEDAPAL + vandalismo) | $VA(-\text{S/ } 3.2\text{k}) = -\text{S/ } 12{,}131 \Rightarrow$ **$VAN_{\text{adv}} \approx -\text{S/ } 2{,}341$**, **$TIR \approx 6.9\%$** $\Rightarrow$ **Reformular** (hidrogel $-30\%$ agua, padrinazgos RSU, PMA) |
| **6. Frutiva Perú** | $C_0 = \text{S/ } 831{,}592$ ($50\%$ de $\text{S/ } 1.66\text{M}$); **$COK = 14.0\%$** | $220{,}000$; $280{,}000$; $340{,}000$; $390{,}000$; **$550{,}000$** *(incl. $\text{S/ } 120\text{k}$ CT)* | **$VAN \approx +\text{S/ } 356{,}412$**; **$TIR \approx 28.0\%$** ($> 14\%$) | **$-\text{S/ } 110{,}000/\text{año}$** (acopio fruta + envases PET) | $VA(-\text{S/ } 110\text{k}) = -\text{S/ } 377{,}639 \Rightarrow$ **$VAN_{\text{adv}} \approx -\text{S/ } 21{,}227$**, **$TIR \approx 13.0\%$** $\Rightarrow$ **Reformular** (botellas rPET compra corporativa, contratos Lurín, PMA bagazo/cáscaras) |

---

## 3. Factores de Descuento Oficiales Proporcionados en la Hoja

| Tasa ($COK$) | $(1+r)^{-1}$ | $(1+r)^{-2}$ | $(1+r)^{-3}$ | $(1+r)^{-4}$ | $(1+r)^{-5}$ | Suma $\sum (1+r)^{-t}$ |
|---|---|---|---|---|---|---|
| **$10.0\%$** | $0.9091$ | $0.8264$ | $0.7513$ | $0.6830$ | $0.6209$ | $3.7907$ |
| **$14.0\%$** | $0.8772$ | $0.7695$ | $0.6750$ | $0.5921$ | $0.5194$ | $3.4332$ |
| **$15.0\%$** | $0.8696$ | $0.7561$ | $0.6575$ | $0.5718$ | $0.4972$ | $3.3522$ |
| **$18.0\%$** | $0.8475$ | $0.7182$ | $0.6086$ | $0.5158$ | $0.4371$ | $3.1272$ |

---

## 4. Comparación Gráfica TIR Esperada vs. COK vs. TIR Adversa

```mermaid
xychart-beta
    title "Sensibilidad de la TIR (%) frente al COK en los 6 Casos"
    x-axis ["Carnívoros", "KAISEN", "AgroTrace", "PROYECTADOS", "SIGMA", "Frutiva"]
    y-axis "Tasa anual (%)" 0 --> 32
    bar [19.3, 29.0, 28.4, 21.8, 21.7, 28.0]
    line [14.0, 12.6, 14.1, 8.4, 6.9, 13.0]
```

> **Conclusión didáctica común a los 6 casos:** Todos los proyectos son rentables en su **Escenario Esperado** ($VAN > 0$, $TIR > COK$), pero **todos cruzan al terreno negativo ($VAN_{\text{adv}} < 0$, $TIR_{\text{adv}} < COK$)** al aplicárseles su shock operativo específico. Ninguno debe ejecutarse "a ciegas"; todos exigen **reformulación preventiva** antes del desembolso final.
