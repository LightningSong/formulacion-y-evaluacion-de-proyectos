# Semana 04 — Sesión 07: Estudios Técnicos y Determinación del Tamaño del Proyecto

> **Archivo original:** `SEM04_SES07_ForEvalProyectos_VENBAS.pdf` (23 diapositivas)  
> **Unidad:** Unidad 01 — Semana 04 — Sesión 07  
> **Temas:** Estudios técnicos del proyecto y factores que determinan su tamaño óptimo

---

## 🗺️ Mapa Mental y Conceptual de la Sesión

```mermaid
mindmap
  root((Estudios Técnicos y Tamaño del Proyecto))
    Estudio Técnico
      Viabilidad operativa y eficiencia
      Tamaño óptimo según demanda y recursos
      Localización óptima
      Procesos productivos e infraestructura/maquinaria
    Factores del Tamaño
      Capacidad de producción e infraestructura
      Demanda esperada del mercado
      Recursos disponibles MP, personal, tecnología
      Localización y restricciones legales/normativas
      Recursos financieros disponibles
    Métodos para Determinar Tamaño
      Análisis de Demanda y Oferta
      Análisis Técnico y Tecnológico
      Análisis Financiero y Punto Equilibrio
    Fórmula Básica
      Tamaño óptimo = Demanda esperada / Capacidad por unidad de tiempo
    Errores e Impacto
      Sobredimensionamiento: Inversión ociosa y costos fijos altos
      Subestimación: Pérdida de clientes
      Escalabilidad progresiva en costos fijos/variables
```

```mermaid
flowchart LR
    S6["Sesión 6: Estimar Demanda"] --> ET["Estudio Técnico\nCapacidad, procesos, maquinaria"]
    ET --> TAM["Determinación del Tamaño Óptimo\nTamaño = Demanda / Capacidad por tiempo"]
    TAM --> ERR1{"¿Sobredimensionado?"}
    TAM --> ERR2{"¿Subestimado?"}
    ERR1 -->|Sí| F1["❌ Capital ocioso + Costos Fijos elevados"]
    ERR2 -->|Sí| F2["❌ Quiebres + Pérdida de clientes"]
    ERR1 -->|No| BAL["⚖️ Equilibrio Tamaño vs Rentabilidad\nEscalabilidad progresiva"]
    ERR2 -->|No| BAL
```

---

## 1. Logro, Caso Motivador y Conexión (Diapositivas 1–8)
* **Logro:** Analizar los estudios técnicos de un proyecto, identificando los factores que determinan su tamaño con base en criterios de viabilidad y eficiencia operativa.
* **Caso (*"Ni muy grande, ni muy pequeño... pero ¿cuánto es suficiente?"* — Food truck *Sabores sobre Ruedas*):** Equipo de Carla compra camión grande, contrata 4 personas y adquiere equipos de alta capacidad asumiendo alta demanda universitaria; sufren costos fijos elevados, capacidad ociosa en horas valle y flujo negativo. Al mudarse y achicar operaciones, quedan subdimensionados frente a la inversión realizada. *Moraleja:* antes de invertir se define el tamaño técnico considerando demanda, capacidad, costos y recursos.
* **Secuencia visual (Diapositiva 8):** `Aprender a Estimar la Demanda` $\rightarrow$ `Aplicar Análisis al Tamaño del Proyecto`.

---

## 2. Introducción al Estudio Técnico e Importancia del Tamaño (Diapositivas 9–12)

### Objetivos del Estudio Técnico (Diapositiva 9)
1. Definir el **tamaño óptimo** del proyecto según demanda y recursos.
2. Seleccionar la **mejor localización** para minimizar costos y maximizar accesibilidad.
3. Identificar los **procesos de producción** o prestación de servicios más eficientes.
4. Evaluar la **infraestructura, maquinaria y tecnología** requerida.
* *Ejemplo:* Fábrica de calzado verifica si puede producir `500 pares/día` con recursos disponibles.

### Factores Clave y Métodos para Determinar el Tamaño (Diapositivas 10–12)
* **4 Factores determinantes:** (1) *Capacidad de producción* (infraestructura y maquinaria), (2) *Demanda del mercado*, (3) *Recursos disponibles* (MP, personal, tecnología), (4) *Localización y restricciones legales* + *Recursos financieros*.
  * *Ejemplo Catering (Diapositiva 11):* Equipo de cocina (`1 master chef`, `3 cocineros`, `2 asistentes`) + Equipo de atención (`4 mozos`, `1 anfitriona`) debe dimensionarse para atender eventos de distinta escala (*boda 100 personas*, *fiesta promo 100 parejas*, *reunión familiar*).
* **3 Métodos integrados (Diapositiva 12):**
  1. **Análisis de Demanda y Oferta** (brecha de mercado).
  2. **Análisis Técnico y Tecnológico** (eficiencia de procesos y maquinaria).
  3. **Análisis Financiero** (costos de producción y punto de equilibrio).
* *Ejemplo Panadería (Diapositiva 10):* Demanda zonal de `500 panes/día` $\rightarrow$ producir `200` pierde mercado; producir `1,000` genera pérdidas por desperdicio.

---

## 3. Cálculo Básico, Errores Comunes (Ishikawa) y Rentabilidad (Diapositivas 13–15)

### Fórmula de Cálculo Basado en Demanda (Diapositiva 13)
$$\text{Tamaño óptimo} = \frac{\text{Demanda esperada}}{\text{Capacidad de producción por unidad de tiempo}}$$
* *Consideraciones:* Fluctuaciones de demanda, estacionalidad y **capacidad instalada vs. capacidad utilizada**.
* *Ejemplo:* Fábrica de chocolates con demanda de `10,000 unidades/mes` y capacidad de `500 unidades/día` (necesita `20 días efectivos/mes` o ajuste de turnos/equipos).

### Diagrama de Ishikawa Visual: Errores Comunes en Planificación del Tamaño (Diapositiva 14)
```mermaid
flowchart LR
    S1["Sobredimensionamiento\n(Inversión excesiva en infraestructura)"] --> D1["Demanda insuficiente\n(Capacidad ociosa, ej. 200 bicicletas sin demanda)"]
    S2["Subestimación\n(Capacidad inadecuada)"] --> D2["Pérdida de clientes\n(Incapacidad de abastecer demanda)"]
    D1 --> P["🐟 Resultado:\nSobredimensionamiento y Subestimación\nen la Planificación de Proyectos"]
    D2 --> P
```

### Equilibrio Tamaño del Proyecto vs. Rentabilidad (Diapositiva 15)
* **Balanza visual:** `Tamaño del Proyecto` (*Impacto de Costos Fijos* + *Efectos de la Escalabilidad*) vs. `Rentabilidad` (*Impacto de Costos Variables* + *Crecimiento del Mercado*).
* **Principio clave:** Optar por **escalabilidad progresiva** (crecer por fases o módulos, ej. abrir local pequeño y luego expandir sucursales) para evitar costos fijos asfixiantes al inicio.

---

## 4. Práctica Grupal (4 Casos), Conclusiones y Debate (Diapositivas 16–23)

| Caso Práctico (10 min) | Situación y Falla Técnica | Preguntas de Análisis |
|:---|:---|:---|
| **1. Planta de Conservas (Junín)** | Ubicada a $>8\text{ h}$ del puerto, sin vías pavimentadas ni red eléctrica estable; fletes $+40\%$ sobre lo estimado y necesidad de generadores/cisternas; cerró al año 2 | 1. ¿Qué errores cometieron en análisis técnico de localización?<br>2. ¿Qué criterios técnicos debieron evaluar? |
| **2. Fábrica de Snacks (Arequipa)** | Proyectó `20 t/mes` (3 turnos), pero demanda real fue `<5 t/mes` ($\text{uso} < 30\%$ por 18 meses); altos costos fijos y venta de equipos | 1. ¿Qué errores cometieron al definir tamaño?<br>2. ¿Cómo influye el estudio técnico en capacidad instalada? |
| **3. Tecnología Sofisticada en Cacao (Ucayali)** | Cooperativa recibió maquinaria europea de última generación donada por ONG, sin operadores capacitados ni repuestos locales; cerró en 3 meses | 1. ¿Qué variables del estudio técnico se omitieron?<br>2. ¿Qué criterios considerar al elegir tecnología (**apropiabilidad tecnológica** y **capacidad operativa**)? |
| **4. Extractos Medicinales sin Prueba Piloto (Ayacucho)** | Taller con equipos incompatibles, maceración y embotellado desincronizados, alto desperdicio y calidad irregular por no hacer prototipo ni prueba piloto | 1. ¿Qué importancia tiene el diseño del proceso?<br>2. ¿Cómo reduce riesgos técnicos una prueba piloto? |

* **Conclusión clave:** El tamaño no es solo espacio físico o volumen, sino una **decisión estratégica** ligada a demanda, costos, inversión inicial y escalabilidad.
* **Debate final:** (1) Cómo prever crecimiento futuro al fijar capacidad inicial; (2) Cuándo conviene infraestructura escalable frente a una gran inversión inicial.
