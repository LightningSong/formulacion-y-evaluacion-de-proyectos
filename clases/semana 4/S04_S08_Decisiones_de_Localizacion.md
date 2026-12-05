# Semana 04 — Sesión 08: Decisiones y Factores de Localización del Proyecto

> **Archivo original:** `SEM04_SES08_ForEvalProyectos_KDHMQE.pdf` (34 diapositivas)  
> **Unidad:** Unidad 01 — Semana 04 — Sesión 08  
> **Temas:** Decisiones de localización estratégica, los 6 factores clave de localización (con casos peruanos), diferencias entre proyectos de producto y de servicio, y análisis de trade-offs

---

## 🗺️ Mapa Mental y Conceptual de la Sesión

```mermaid
mindmap
  root((Decisiones de Localización))
    Importancia Estratégica
      Impacta CAPEX terreno e infraestructura
      Impacta OPEX fletes, salarios, energía
      Define acceso al mercado y tiempos de entrega
    6 Factores Clave
      1. Accesibilidad y cercanía al mercado
      2. Costos de terreno e infraestructura CAPEX
      3. Disponibilidad de mano de obra calificada
      4. Proximidad a proveedores y materia prima
      5. Normativas, zonificación y regulaciones locales
      6. Condiciones climáticas y geográficas
    Producto vs Servicio
      Producto: Optimiza flujo físico MP -> Planta -> Cliente
      Servicio: Optimiza acceso, visibilidad, flujo peatonal y experiencia
        Factores nuevos: Visibilidad, seguridad, entorno, clusters competitivos
    Casos Integradores
      EcoPack Perú: Ate vs Arequipa vs Cusco
      Grupo Andino: Planta Snacks vs Centros Nutricionales
```

```mermaid
flowchart LR
    T["Tamaño del Proyecto\n(Sesión 7)"] --> L["Secuencia de Planificación\nConectar Tamaño y Localización"]
    L --> EVAL["Evaluar 6 Factores\n(Cercanía · Terreno · MO · MP · Normas · Clima)"]
    EVAL --> TIPO{"¿Producto o Servicio?"}
    TIPO -->|Producto Manufactura| IND["Prioriza costos logísticos inbound/outbound,\ninfraestructura industrial y zonificación"]
    TIPO -->|Servicio Presencial| SER["Prioriza accesibilidad del cliente,\nvisibilidad peatonal, seguridad y talento"]
    IND & SER --> TO["Análisis de Trade-offs y Riesgos\nDecisión Óptima Sustentada"]
```

---

## 1. Logro, Caso Introductorio y Marco General (Diapositivas 1–10)
* **Logro:** Identificar los factores clave para determinar la ubicación óptima de un proyecto, evaluando criterios económicos, sociales y logísticos.
* **Caso Introductorio (*Lácteos del Valle S.A.C.*):** Nueva línea de leche deslactosada evalúa:
  * *Ubicación A (Rural cercana a proveedores, `20 km` de leche):* terreno barato, infraestructura limitada, fletes altos al mercado.
  * *Ubicación B (Zona industrial intermedia, `80 km` proveedores / `50 km` mercado):* equilibrada con vías y servicios.
  * *Ubicación C (Cerca al mercado principal, `10 km` distribución):* infraestructura excelente, terreno y operación muy caros.
* **Pros vs. Contras de una ubicación estratégica (Diapositiva 9):** *Pros:* menores costos operativos, mejor acceso al mercado, mayor sostenibilidad, mayor rentabilidad, reducción de riesgos. *Contras:* mayor inversión inicial, posibles problemas regulatorios, impacto ambiental, desafíos de infraestructura, resistencia comunitaria.

---

## 2. Los 6 Factores Clave de Localización y sus Casos Peruanos (Diapositivas 11–22)

| # | Factor | Qué evalúa / Impacto clave | Advertencia / Concepto Clave | Caso Peruano Ilustrativo y Decisión |
|:-:|:---|:---|:---|:---|
| **1** | **Accesibilidad y cercanía al mercado** | Distancia a clientes, carreteras/puertos/aeropuertos, tiempo de entrega y costos de distribución | *Más cerca y accesible = menor costo logístico y mayor satisfacción* | **FreshJuice Perú (Lima):** *Lurín* (terreno barato, `1.5–2 h`, flete $+25\%$, retrasos) vs. **Ate** (terreno caro, `30–45 min`, entregas $<24\text{ h}$) $\rightarrow$ **Elige Ate** por nivel de servicio y menor costo variable |
| **2** | **Costos de terreno e infraestructura** | Compra/alquiler, adecuación, agua, energía, gas, desagüe, internet (**CAPEX** y **OPEX**) | *Un terreno barato puede esconder sobrecostos de habilitación* | **AgroAndes Foods (Arequipa):** *La Joya* (barato pero sin gas ni agua tratada: $+30\%$ habilitación y $+6$ meses) vs. **Parque Industrial Cerro Colorado** (servicios inmediatos) $\rightarrow$ **Elige Cerro Colorado** |
| **3** | **Disponibilidad de mano de obra calificada** | Operarios/técnicos/ingenieros, nivel técnico, salarios, rotación, curva de aprendizaje | *No basta cantidad; debe tener el nivel técnico requerido* | **TecnoPlast Industrial:** *Huancayo* (salarios bajos pero `3–6 meses` de capacitación e inexperiencia automatizada) vs. **Lima** (más talento técnico e institutos) $\rightarrow$ **Elige Lima** por productividad inicial |
| **4** | **Proximidad a proveedores y materia prima** | Distancia, frecuencia, confiabilidad, inventario de seguridad, riesgo de interrupciones | *No evaluar suministro genera quiebres de stock y paradas* | **AndeGrain Snacks (Quinua/Kiwicha):** *Cusco* (junto a productores, abasto constante) vs. *Lima* (cerca a supermercados pero MP $=20\%$ del costo y riesgo de bloqueos) $\rightarrow$ **Trade-off costos inbound vs. outbound** |
| **5** | **Normativas y regulaciones locales** | Zonificación (industrial/comercial/residencial), licencias, normas ambientales, SST, ruidos | *La normativa puede paralizar definitivamente el proyecto* | **BioClean Solutions (Residuos):** *San Juan de Lurigancho* (terreno barato pero residencial, $>8$ meses retraso y rechazo vecinal) vs. **Callao (zona industrial)** $\rightarrow$ **Traslada a Callao** |
| **6** | **Condiciones climáticas y geográficas** | Clima, temperatura, humedad, altitud, estacionalidad (lluvias, huaicos, sismos), relieve | *El entorno natural puede ser ventaja o riesgo operativo crítico* | **Transporte Andino Express:** *Ruta directa Huancayo* (corta pero bloqueos `3–5 días` por lluvias/huaicos) vs. *Ruta Ayacucho* (estable todo el año) $\rightarrow$ **Estrategia mixta** según temporada |

---

## 3. Localización en Proyectos de Productos vs. Proyectos de Servicios (Diapositivas 23–25)
> En **productos**, la localización optimiza flujos físicos ($\text{MP} \rightarrow \text{Planta} \rightarrow \text{Cliente}$).  
> En **servicios**, optimiza el **acceso, la experiencia y el tiempo del cliente**.

| Factor | ¿Aplica en Servicios? | Equivalente / Enfoque en Servicios |
|:---|:---:|:---|
| **Accesibilidad y cercanía al mercado** | **Directo (CRÍTICO)** | Aún más crítico que en manufactura (*restaurantes, clínicas, bancos*); si el cliente no llega fácil, el servicio no existe |
| **Costos de terreno e infraestructura** | **Directo** | Costo de local y alquiler en ubicación *premium* vs. secundaria, ligado directamente al ingreso esperado |
| **Mano de obra calificada** | **Directo (CRÍTICO)** | En servicios, el personal es parte integral del producto y define la calidad percibida (médicos, técnicos, asesores) |
| **Normativas y regulaciones** | **Directo** | Licencias municipales, normas sanitarias, educativas o financieras |
| **Proximidad a proveedores** | **Parcial** | Pierde peso, salvo servicios híbridos (alimentos en restaurantes, plataformas, salud, delivery) |
| **Condiciones climáticas / geográficas** | **Parcial** | Afecta flujo peatonal, accesibilidad y demanda (muy relevante en turismo, transporte y locales físicos) |

### Factores Propios de Servicios (Diapositiva 25)
1. **Visibilidad y flujo de personas:** Tráfico peatonal/vehicular en zonas comerciales (*"un buen servicio mal ubicado no vende"*).
2. **Experiencia del cliente:** Seguridad de la zona, estacionamiento/transporte, entorno (ruido, limpieza, imagen).
3. **Competencia cercana:** Decidir entre aglomeración (**clústeres** como zonas gastronómicas) o diferenciación espacial.

---

## 4. Casos Aplicativos de Evaluación y Debate Final (Diapositivas 26–34)

### Caso 1: *EcoPack Perú* — Planta de Envases Biodegradables (Diapositivas 27–28)
* **Alternativas:** (A) *Lima - Ate* (cerca al mercado y talento, caro, lejos de fibra surandina); (B) *Arequipa - Parque Industrial* (intermedio, costos moderados, puertos/carreteras, regulación favorable, bajo riesgo climático); (C) *Cusco* (junto a materia prima y terreno barato, sin mano de obra ni infraestructura, riesgo lluvias).
* **Entregable solicitado:** Cuadro comparativo por los 6 factores + explicación de **al menos 2 trade-offs clave** + **selección justificada** (costos, operación, riesgos, competitividad) + **2 riesgos principales y mitigación**.

### Caso 2: *Grupo Andino* — Dos Proyectos, Dos Lógicas (Diapositivas 29–30)
* **Proyecto 1 (Producto):** Planta de snacks saludables de quinua para supermercados.
* **Proyecto 2 (Servicio):** Red de centros de atención nutricional urbanos.
* **Alternativas:** *Lima*, *Arequipa* y *Puno*.
* **Entregable:** Análisis comparativo doble (producto vs. servicio), **3 diferencias clave** en ponderación de factores y **decisión diferenciada** e independiente para cada proyecto.

* **Conclusión:** Las decisiones estratégicas de localización combinan método cuantitativo y pensamiento adaptable ante cambios del entorno.
* **Debate final:** (1) Influencia del contexto socioeconómico en ponderación de factores; (2) Cómo actuar cuando los datos sugieren una decisión pero la intuición sugiere otra.
