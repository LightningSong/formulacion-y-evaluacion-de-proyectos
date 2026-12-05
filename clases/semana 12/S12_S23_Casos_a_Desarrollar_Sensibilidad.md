# Semana 12 – Sesión 23: Casos Prácticos a Desarrollar (Sensibilidad Simultánea de Ingresos y Costos)

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Actividad asociada:** `S12 S23 Repaso práctico del tema revisado en clase` (27 oct. 2026)  
> **Archivo fuente:** `S12_S23 Casos a desarrollar.pdf` (`12` páginas – 6 casos grupales)  
> **Enfoque:** Análisis del impacto combinado (*doble pinza*) cuando caen volumen/precio y suben simultáneamente los costos unitarios o tarifas.

---

## 1. Dinámica de la "Doble Pinza" en el Margen Operativo

$$
\text{Margen de Contribución Total} = Q_{\text{real}} \times (PV_{\text{real}} - CVU_{\text{real}})
$$

```mermaid
flowchart LR
    V1["Caída de Volumen Q<br/>o Precio PV"] --> M["Compresión del Margen<br/>Q × (PV - CVU)"]
    V2["Alza de CVU / Tarifas<br/>(materia prima, nube, agua)"] --> M
    M --> Compare{"¿Margen cubre<br/>CF efectivo + Deuda?"}
    Compare -- Sí --> Super["Superávit de caja"]
    Compare -- No --> Def["DÉFICIT OPERATIVO"]
```

---

## 2. Matriz Cuantitativa Comparativa de los 6 Casos

| Proyecto | Escenario Base | Escenario de Estrés (Shock Simultáneo) | Brecha / Resultado del Shock |
|---|---|---|---|
| **1. Frutiva Perú** | $Q = 60{,}000\text{ bot/mes}$, $PV = \text{S/ } 6.00$, $CVU = \text{S/ } 3.37$ | $Q$ cae $30\%$ a **$42{,}000\text{ bot}$**; $CVU$ sube a **$\text{S/ } 3.57$** ($\text{MC}_u$ baja de $\text{S/ } 2.63$ a $\text{S/ } 2.43$) | Margen bruto mensual cae de $\text{S/ } 157{,}800$ a **$\text{S/ } 102{,}060$** ($-\text{S/ } 55{,}740/\text{mes}$) antes de CF y cuota BCP |
| **2. SIGMA** | $1{,}865.29\text{ m}^2$; agua $210.60\text{ m}^3 \times \text{S/ } 10 = \text{S/ } 2{,}106$; OPEX base $= \text{S/ } 4{,}026$ semestral | Ola de calor sube consumo $+50\%$ ($210.60 \rightarrow \mathbf{315.90\text{ m}^3}$) y tarifa sube de $\text{S/ } 10 \rightarrow \mathbf{\text{S/ } 12/\text{m}^3}$; tope patrocinio $\text{S/ } 4{,}000$ | Gasto solo de agua sube de $\text{S/ } 2{,}106$ a **$\text{S/ } 3{,}790.80$** ($+\text{S/ } 1{,}684.80$); OPEX total $\approx \text{S/ } 5{,}710.80$ vs tope $\text{S/ } 4{,}000 \Rightarrow$ **déficit $-\text{S/ } 1{,}710.80$** |
| **3. PROYECTADOS** | $Q = 6{,}000\text{ t/año}$ ($500\text{ t/mes}$), $PV = \text{S/ } 1{,}341/\text{t}$, $CVU = \text{S/ } 560/\text{t}$ | $PV$ cae a **$\text{S/ } 1{,}248/\text{t}$**; $CVU$ sube a **$\text{S/ } 620/\text{t}$** ($\text{MC}_u$ cae de $\text{S/ } 781$ a $\text{S/ } 628/\text{t}$) | Pérdida anual de margen contribución $= 6{,}000 \times (\text{S/ } 781 - \text{S/ } 628) = \mathbf{-\text{S/ } 918{,}000/\text{año}}$ ($-\text{S/ } 76{,}500/\text{mes}$) |
| **4. AgroTrace** | $Q = 83\text{ prod/mes}$ de referencia vs meta **$100$**; $PV = \text{S/ } 350$, $CVU = \text{S/ } 70$ | $Q = 100$ prod, $PV$ cae a **$\text{S/ } 280$**, $CVU$ sube a **$\text{S/ } 84$** ($\text{MC}_u = \text{S/ } 196$; $\text{MCT} = \text{S/ } 19{,}600$) | Con CF + BCP de $\text{S/ } 27{,}426.92/\text{mes}$ ($\text{S/ } 23{,}170 + \text{S/ } 4{,}256.92$), resulta **déficit exacto de $-\text{S/ } 7{,}826.92/\text{mes}$** |
| **5. KAISEN** | $Q = 50\text{ sofás/mes}$, $PV = \text{S/ } 700$, $CVU = \text{S/ } 500$ ($\text{MC}_u = \text{S/ } 200$) | $Q$ baja a **$45\text{ sofás}$**, $PV$ baja a **$\text{S/ } 630$**, $CVU$ sube a **$\text{S/ } 560$**, CF sube a **$\text{S/ } 7{,}400$** | $\text{MC}_u = \text{S/ } 70$; $\text{MCT} = 45 \times 70 = \text{S/ } 3{,}150$; menos CF $\text{S/ } 7{,}400 \Rightarrow$ **pérdida mensual $-\text{S/ } 4{,}250/\text{mes}$** |
| **6. Los Carnívoros** | $Q = 2{,}592\text{ t/año}$ ($2{,}592{,}000\text{ kg}$), $PV = \text{S/ } 21.74/\text{kg}$, $CVU = \text{S/ } 19.46/\text{kg}$ | $PV$ baja a **$\text{S/ } 21.41/\text{kg}$**; $CVU$ sube a **$\text{S/ } 19.95/\text{kg}$** ($\text{MC}_u$ cae de $\text{S/ } 2.28$ a $\text{S/ } 1.46/\text{kg}$) | Margen anual cae de $\text{S/ } 5{,}909{,}760$ a **$\text{S/ } 3{,}784{,}320$** (erosión de **$-\text{S/ } 2{,}125{,}440/\text{año}$**) |

---

## 3. Verificación Numérica Destacada por Caso

```mermaid
xychart-beta
    title "Caída de Margen de Contribución Unitario (S/) ante Estrés Combinado"
    x-axis ["Frutiva (S//bot)", "AgroTrace (S//prod)", "KAISEN (S//sofa)", "PROYECT. (S//t)"]
    y-axis "Margen Unitario (S/)" 0 --> 850
    bar [2.63, 280, 200, 781]
    line [2.43, 196, 70, 628]
```

- **Frutiva Perú:** Al caer el volumen $30\%$ a $42{,}000\text{ botellas}$ con $CVU = \text{S/ } 3.57$ ($\text{MC}_u = \text{S/ } 2.43$), el nuevo margen total ($\text{S/ } 102{,}060$) aún supera el CF efectivo + deuda ($\text{S/ } 35{,}872 + \text{S/ } 12{,}502.36 = \text{S/ } 48{,}374.36$), pero reduce el colchón operativo en más de un tercio.
- **SIGMA:** Muestra cómo una variable física exógena (ola de calor $= +50\%$ evapotranspiración) combinada con alza tarifaria ($+20\%$) desborda un presupuesto rígido con tope ($\text{S/ } 4{,}000$).
- **KAISEN y AgroTrace:** Demuestran que cuando el margen unitario se comprime ($-65\%$ en KAISEN, $-30\%$ en AgroTrace), vender más o mantener volumen a precios rebajados no alcanza para cubrir costos fijos + servicio de deuda.
- **Los Carnívoros:** Evidencia la altísima sensibilidad de negocios de volumen con margen porcentual estrecho: apenas $-0.33\text{ S/}$ en precio y $+0.49\text{ S/}$ en CVU ($\Delta\text{MC}_u = -\text{S/ } 0.82/\text{kg}$) destruyen más de $\text{S/ } 2.12\text{ millones}$ anuales sobre $2{,}592\text{ t}$.
