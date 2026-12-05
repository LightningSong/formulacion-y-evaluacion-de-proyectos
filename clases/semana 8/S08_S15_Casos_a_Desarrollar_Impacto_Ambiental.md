# Semana 8 — Sesión 15: Casos a Desarrollar — Impacto Ambiental y Plan de Manejo Ambiental (PMA)

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19`) — Sección 37263  
> **Unidad 2:** Estudio de ingeniería, aspectos legales, organización e impacto ambiental  
> **Documentos y evaluaciones de la sesión (Semana 8, Tema 1):**  
> - `S08 S15 Casos a desarrollar.pdf` (12 páginas, 6 casos grupales) *(Nota: En la plataforma UTP+Class esta sesión no contó con PDF teórico separado; se trabajó directamente con los 6 casos prácticos y las dos evaluaciones asociadas).*  
> - `S08 S15 Repaso práctico del tema revisado en clase` (29/09/2026)  
> - `S08 S15 Preguntas para debatir` (30/09/2026 – 01/10/2026)

---

## 1. Mapa Mental y Comparativa Cuantitativa de los 6 Casos

```mermaid
mindmap
  root((S08 S15: Impacto Ambiental y PMA))
    Marco Normativo Peruano Evaluado
      SEIA - Sistema Nacional de Evaluación de Impacto Ambiental
      DIA / EIA-sd
      VMA - Valores Máximos Admisibles en alcantarillado
      LMP - Límites Máximos Permisibles en emisiones
      RAEE - D.S. N.º 009-2019-MINAM
      Fiscalización OEFA, PRODUCE y Municipalidades
    Ejes de Análisis en Cada Caso
      1. Impactos directos/indirectos y sanción inmediata
      2. Pérdida financiera acumulada en caja durante clausura
      3. PMA preventivo vs contingencia + KPI / Gating Factor
    6 Proyectos Analizados
      Frutiva Perú: Efluentes orgánicos sin PTAR
      SIGMA: Compost inestable y riego por manguera
      Proyectados: Emisiones de hollín, SO2 y PM sin scrubber
      AgroTrace: Stickers vinilo PVC no biodegradable y RAEE
      KAISEN: Polvo de madera, vapores COV y quema nocturna
      Los Carnívoros: Sangre, grasas VMA y residuos cárnicos
```

### Comparativa Económica: Impacto Directo vs. Inversión Preventiva en PMA

```mermaid
xychart-beta
    title "Sanción/Daño Directo Inmediato vs Costo PMA Preventivo (S/)"
    x-axis ["Frutiva Peru", "SIGMA", "Proyectados", "AgroTrace", "KAISEN", "Carnivoros"]
    y-axis "Soles (S/)" 0 --> 85000
    bar [56200, 25950, 80000, 30750, 43000, 70000]
    line [40000, 4500, 55000, 6000, 22000, 35000]
```
*(Nota sobre barras vs. línea: Barra = suma de multa pecuniaria + recargo/remediación/pérdida directa explícita reportada en cada caso, ej. en AgroTrace S/ 25,750 + S/ 5,000 de stickers = S/ 30,750, y en KAISEN S/ 30,900 + S/ 12,100 = S/ 43,000; Línea = costo total del PMA preventivo cotizado en la Pregunta 3).*

| Proyecto / Grupo | Falla Ambiental / Regulatoria | Sanción / Daño Directo Inmediato | Paralización Cautelar | Costo PMA Preventivo |
| :--- | :--- | :--- | :---: | :---: |
| **Frutiva Perú** | Vertimiento de $3{,}500\text{ L/día}$ sin PTAR ni IGA (supera VMA). | Multa $8\text{ UIT}$ ($\text{S/ } 41{,}200$) + recargo VMA ($\text{S/ } 15{,}000$) = **$\text{S/ } 56{,}200$** | **45 días hábiles** ($1.5\text{ meses}$) | **$\text{S/ } 40{,}000$** |
| **SIGMA** | Compost no estabilizado ($10\text{ t}$) + riego a presión ($1{,}000\text{ m}^2$) sin DIA/PMA. | Pérdida plantones ($\text{S/ } 4{,}500$) + multa $3\text{ UIT}$ ($\text{S/ } 15{,}450$) + remediación suelo ($\text{S/ } 6{,}000$) = **$\text{S/ } 25{,}950$** | **60 días** ($2\text{ meses}$) | **$\text{S/ } 4{,}500$** |
| **Proyectados** | Operación de pirólisis ($300\text{ t/mes}$) sin *scrubber* ni EIA-sd aprobado (supera LMP). | Multa $12\text{ UIT}$ ($\text{S/ } 61{,}800$) + limpieza/remediación ($\text{S/ } 18{,}200$) = **$\text{S/ } 80{,}000$** | **90 días** ($3\text{ meses}$) | **$\text{S/ } 55{,}000$** |
| **AgroTrace** | $50{,}000$ stickers PVC no biodegradables + $150\text{ kg}$ RAEE a basura común sin DIA. | Confiscación stickers ($\text{S/ } 10{,}000$ inv. lote; $5\text{ mil}$ en inv./com.) + multa $5\text{ UIT}$ ($\text{S/ } 25{,}750$) | **45 días hábiles** ($1.5\text{ meses}$) | **$\text{S/ } 6{,}000$** |
| **KAISEN** | Sin colector de aserrín ni cámara COV + quema nocturna ilegal de $2\text{ t}$ residuos, sin DIA. | Multa $6\text{ UIT}$ ($\text{S/ } 30{,}900$) + remediación y retiro cenizas ($\text{S/ } 12{,}100$) = **$\text{S/ } 43{,}000$** | **60 días** ($2\text{ meses}$) | **$\text{S/ } 22{,}000$** |
| **Los Carnívoros** | $1{,}200\text{ L/día}$ efluentes (sangre/grasa/DBO) al desagüe sin trampa ni DIA + $300\text{ kg/día}$ residuos. | Multa $10\text{ UIT}$ ($\text{S/ } 51{,}500$) + recargo VMA ($\text{S/ } 18{,}500$) = **$\text{S/ } 70{,}000$** | **60 días** ($2\text{ meses}$) | **$\text{S/ } 35{,}000$** |

---

## 2. Casos Detallados a Desarrollar

### Caso 1: Frutiva Perú — *"El amargo efluente de Frutiva Perú en Lurín y la crisis del recurso hídrico"*
- **Objetivo:** Evaluar cuantitativamente impactos ambientales directos (efluentes de alta carga orgánica y consumo ineficiente de agua) y consecuencias financieras por incumplimiento normativo, diseñando medidas de mitigación y un PMA sustentado.
- **Datos del caso:**
  - Planta en Parque Industrial de Lurín ($400\text{ m}^2$); capacidad teórica: **$1{,}000\text{ L/día}$** ($260{,}000\text{ L/año}$) de jugo pasteurizado (mango, maracuyá, camu camu y aguaymanto).
  - Precio promedio: **$\text{S/ } 7.00/\text{L}$**; costo variable unitario: **$\text{S/ } 4.00/\text{L}$**; costo fijo mensual: **$\text{S/ } 10{,}000/\text{mes}$**.
  - Consumo hídrico registrado en pruebas: **$3.5\text{ L agua / L jugo}$** $\rightarrow$ **$3{,}500\text{ L/día}$** de efluentes líquidos con pulpa, azúcares y detergentes alcalinos + **$> 250\text{ kg/día}$** de residuos sólidos orgánicos.
  - Decisión crítica (Javier, Gerente de Operaciones): para ahorrar CAPEX, vertió aguas residuales sin **PTAR** ni **IGA** aprobado.
  - Sanción al 3.er semana: supera **VMA** y sin registro en **SEIA** $\rightarrow$ multa **$8\text{ UIT}$ ($\text{S/ } 41{,}200$)** + recargo VMA ($\text{S/ } 15{,}000$) + **paralización 45 días hábiles** ($1.5\text{ meses}$).
- **Preguntas:**
  1. Identificar impactos ambientales directos, normas vulneradas y calcular impacto económico directo e inmediato ($\text{sanción} + \text{recargo}$).
  2. Determinar pérdida financiera total acumulada en $45\text{ días}$ ($1.5\text{ meses} = 32{,}500\text{ L}$ de jugo no producidos), sumando margen de contribución perdido + costos fijos pagados + daño directo de Pregunta 1.
  3. Evaluar PMA preventivo (**$\text{S/ } 40{,}000$**: IGA + PTAR modular sedimentación/trampas + KPI hídrico) frente al ahorro de agua del cisternado/operación ($\text{2}$ litros o parámetro indicado) y definir KPI + medida obligatoria.

### Caso 2: SIGMA — *"El espejismo verde en la Panamericana Sur y el colapso del suelo en Villa El Salvador"*
- **Objetivo:** Evaluar impactos directos e indirectos mediante Matriz de Leopold y Plan de Manejo Hídrico-Edafológico sobre un proyecto social.
- **Datos del caso:**
  - Berma pública entre Av. Mateo Pumacahua y Av. Pedro Miota (frente a UTP Lima Sur); piloto **$1{,}000\text{ m}^2$**, presupuesto social **$\text{S/ } 25{,}000$**; $500$ plantones nativos donados por SERPAR.
  - Decisión crítica (Sebastián, Jefe de Campo): compró **$10\text{ t}$ de compost orgánico no estabilizado** y regó por manguera abierta desde cisterna (**$4\text{ viajes/mes}$, $\text{S/ } 1{,}000/\text{mes}$** a $\text{S/ } 250/\text{cisterna}$).
  - Impacto a 3 semanas: fermentación anaeróbica, acidificación y muerte del **$60\%$ de plantones** ($300$ unidades valorizadas en **$\text{S/ } 4{,}500$**), erosión y lixiviados hacia vía peatonal.
  - Fiscalización Municipalidad de VES: sin **DIA/PMA** bajo SEIA $\rightarrow$ **paralización 60 días (2 meses)** + multa **$3\text{ UIT}$ ($\text{S/ } 15{,}450$)** + retiro/remediación de suelo contaminado (**$\text{S/ } 6{,}000$**).
- **Preguntas:**
  1. Impactos directos/indirectos, normas vulneradas e impacto económico inmediato ($\text{insumos/flora perdida} + \text{remediación} + \text{multa}$).
  2. Evaluar viabilidad del fondo social comparando pérdida acumulada (incluyendo 2 meses de cisterna) vs. presupuesto de $\text{S/ } 25{,}000$ (% que representa).
  3. Evaluar PMA preventivo (**$\text{S/ } 4{,}500$**: análisis de suelo, compost certificado, goteo con hidrogel $-70\%$ agua ahorrando **$\text{S/ } 700/\text{mes}$** y DIA) y definir reestructuración + KPI.

### Caso 3: Proyectados — *"La nube negra sobre Villa El Salvador y la paralización de los reactores de Proyectados"*
- **Objetivo:** Aplicar Matriz de Leopold y Plan de Manejo de Emisiones Atmosféricas en pirólisis de NFU.
- **Datos del caso:**
  - Planta en Parque Industrial de VES ($4{,}000\text{ m}^2$), capacidad **$300\text{ t/mes}$ NFU**; contrato B2B por **$135\text{ t/mes}$ de aceite pirolítico** a **$\text{S/ } 1{,}200/\text{t}$**; CV: **$\text{S/ } 700/\text{t}$**; CF mensual: **$\text{S/ } 25{,}000/\text{mes}$**.
  - Decisión crítica (Jhonatan, Gerente de Operaciones): pospuso instalación de *scrubber* alcalino y filtro de mangas; quemó gases en chimenea provisional sin **EIA-sd** aprobado.
  - Impacto al 2.ª semana: hollín, $\text{SO}_2$ y $\text{PM}_{2.5}/\text{PM}_{10}$ sobre talleres vecinos $\rightarrow$ **OEFA** + Municipalidad VES constatan exceso de **LMP** $\rightarrow$ multa **$12\text{ UIT}$ ($\text{S/ } 61{,}800$)** + limpieza perimétrica (**$\text{S/ } 18{,}200$**) + **paralización total 90 días (3 meses)**.
- **Preguntas:**
  1. Impactos directos/indirectos, normas vulneradas e impacto inmediato ($\text{multa} + \text{remediación}$).
  2. Pérdida financiera acumulada en 3 meses de paralización (margen perdido del contrato de aceite pirolítico + CF de 3 meses + daño directo).
  3. Evaluar PMA y Sistema de Control de Emisiones preventivo (**$\text{S/ } 55{,}000$**: *scrubber*, filtro mangas, EIA-sd y monitoreo continuo) y definir *Gating Factor* obligatorio.

### Caso 4: AgroTrace — *"La huella oculta de los códigos QR y la crisis de residuos de AgroTrace"*
- **Objetivo:** Gestionar impacto ambiental, **RAEE** y ecoeficiencia en servicios digitales.
- **Datos del caso:**
  - Oficina en Lima Sur, modelo B2B2C SaaS para **$20$ asociaciones** ($\text{S/ } 4{,}000/\text{mes}$ en suscripciones B2B); CF mensual oficina+nube: **$\text{S/ } 3{,}000/\text{mes}$**.
  - Decisión crítica (Jharo, Encargado de TI): compró **$50{,}000$ stickers de vinilo adhesivo sintético PVC no reciclable** ($\text{S/ } 10{,}000$ a $\text{S/ } 0.20/\text{u}$) e instaló 3 servidores usados sin eficiencia energética. A los 2 meses se quemaron/descartaron mallas con vinilo contaminando suelo orgánico con microplásticos y se arrojaron **$150\text{ kg}$ de RAEE** al botadero municipal.
  - Sanción OEFA/Municipio: vulnera **DIA (SEIA)** y **Reglamento RAEE (D.S. N.° 009-2019-MINAM)** $\rightarrow$ confiscación de stickers + multa **$5\text{ UIT}$ ($\text{S/ } 25{,}750$)** + **suspensión preventiva de plataforma por 45 días hábiles ($1.5\text{ meses}$)**.
- **Preguntas:**
  1. Impactos directos/indirectos, normas vulneradas e impacto directo inmediato ($\text{insumos confiscados} + \text{sanción}$).
  2. Pérdida financiera acumulada en $1.5\text{ meses}$ de bloqueo (suscripciones no cobradas + CF de $1.5\text{ meses}$ + daño directo).
  3. Evaluar PMA y Ecoeficiencia Digital preventivo (**$\text{S/ } 6{,}000$**: DIA + etiquetas compostables fécula de maíz $\text{S/ } 0.08/\text{u}$ + convenio RAEE + *Green Hosting*).

### Caso 5: KAISEN — *"El polvo de madera, los solventes sin filtrar y la clausura del taller KAISEN"*
- **Objetivo:** Diseñar PMA y Ecoeficiencia Industrial en manufactura de muebles.
- **Datos del caso:**
  - Taller en Parque Industrial VES; meta **$50\text{ sofás/mes}$** ($600/\text{año}$); PV: **$\text{S/ } 1{,}200/\text{u}$**; CV: **$\text{S/ } 700/\text{u}$**; CF mensual: **$\text{S/ } 9{,}000/\text{mes}$**.
  - Decisión crítica (Bryan, Jefe de Producción): pospuso colector ciclónico de aserrín y cámara con carbón activado para **COVs**; acumuló **$2\text{ t}$ de virutas, poliuretano y telas**, incinerándolas ilegalmente de noche.
  - Fiscalización OEFA/PRODUCE/VES: sin **DIA** $\rightarrow$ multa **$6\text{ UIT}$ ($\text{S/ } 30{,}900$)** + remediación y retiro de cenizas (**$\text{S/ } 12{,}100$**) + **clausura 60 días (2 meses)**.
- **Preguntas:**
  1. Impactos directos/indirectos, normas vulneradas e impacto inmediato ($\text{sanción} + \text{remediación}$).
  2. Pérdida acumulada en 2 meses de clausura ($100\text{ sofás}$ no vendidos: margen perdido + CF + daño directo).
  3. Evaluar PMA y Ecoeficiencia preventivo (**$\text{S/ } 22{,}000$**: DIA ante PRODUCE + colector aserrín + cámara extractores + convenio valorización de retazos) y definir *Gating Factor*.

### Caso 6: Los Carnívoros — *"La crisis de los efluentes cárnicos en Lurín y la clausura de Los Carnívoros"*
- **Objetivo:** Diseñar PMA y sistema de tratamiento de efluentes cárnicos bajo Matriz de Leopold.
- **Datos del caso:**
  - Planta en Lurín ($500\text{ m}^2$), capacidad **$5{,}000\text{ kg/mes}$** ($5\text{ t/mes}$) de cortes al vacío B2B; PV: **$\text{S/ } 38/\text{kg}$**; CV: **$\text{S/ } 24/\text{kg}$**; CF mensual: **$\text{S/ } 15{,}000/\text{mes}$**.
  - Operación genera **$1{,}200\text{ L/día}$** de efluentes con sangre, grasa emulsionada, SST y alta DBO + **$300\text{ kg/día}$** de residuos sólidos orgánicos.
  - Decisión crítica (Jeffry, Jefe de Planta): conectó desagüe directo sin trampa de grasa/sedimentador/DAF y acumuló sebo en patio sin **DIA**.
  - Fiscalización OEFA/VES-Lurín: colapso de red pública y exceso de **VMA** $\rightarrow$ multa **$10\text{ UIT}$ ($\text{S/ } 51{,}500$)** + recargo VMA (**$\text{S/ } 18{,}500$**) + **clausura 60 días (2 meses)**.
- **Preguntas:**
  1. Impactos directos/indirectos, normas vulneradas e impacto inmediato ($\text{sanción} + \text{recargo VMA}$).
  2. Pérdida acumulada en 2 meses de clausura ($10{,}000\text{ kg}$ no vendidos: margen perdido + CF + daño directo).
  3. Evaluar PMA y tratamiento preventivo (**$\text{S/ } 35{,}000$**: DIA + trampa industrial con DAF + convenio diario de sebo/hueso) y definir hito e indicador obligatorio.
