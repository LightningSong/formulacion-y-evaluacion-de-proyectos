# Semana 03 — Sesión 06: Análisis de la Oferta, Fuentes de Información y Pronóstico de Demanda

> **Archivo original:** `SEM03_SES06_ForEvalProyectos_MVYUEE.pdf` (40 diapositivas)  
> **Unidad:** Unidad 01 — Semana 03 — Sesión 06  
> **Temas:** Análisis de la oferta, herramientas estratégicas (Benchmarking, MPC, FODA, Posicionamiento, PESTEL, Porter, Océano Azul), fuentes peruanas y técnicas cuantitativas/cualitativas de pronóstico de demanda

---

## 🗺️ Mapa Mental y Conceptual de la Sesión

```mermaid
mindmap
  root((Oferta y Pronóstico de Demanda))
    Análisis de la Oferta
      Variables: Precio, Calidad, Distribución, Publicidad, Postventa
      Fuentes Públicas: INEI/ENAHO, PRODUCE, BCRP, Promperú, Google Trends
      Fuentes Privadas: Arellano, Kantar, Ipsos, Euromonitor, CCR Cuore
      Herramientas Universales
        Benchmarking
        Matriz de Competitividad MPC
        FODA de la Oferta
        Mapa de Posicionamiento Precio vs Calidad
        PESTEL, 5 Fuerzas de Porter, Mystery Shopper
      Enfoque Estratégico
        Océano Rojo vs Océano Azul
    Técnicas de Pronóstico
      Cualitativas Sin datos históricos
        Juicio de expertos / Delphi
        Encuestas intención de compra
      Cuantitativas Con series históricas
        Promedio Móvil Simple y Ponderado
        Tendencia Lineal Mínimos Cuadrados
        Correlación / Regresión Simple
```

```mermaid
flowchart LR
    OF["Análisis de la Oferta\nCompetidores, MPC, PESTEL, Porter"] --> BRE{"Brecha de Mercado\nDemanda Proyectada vs Oferta Actual"}
    DE["Pronóstico de Demanda\nPromedio Móvil · Tendencia Lineal · Juicio Expertos"] --> BRE
    BRE -->|Déficit / Espacio o Océano Azul| DEC["✅ Dimensionar producción,\ninversión y plan comercial"]
    BRE -->|Mercado Saturado| DIF["🧭 Diferenciación / Estrategia\nOcéano Azul"]
```

---

## 1. Logro, Caso Motivador y Conexión (Diapositivas 1–9)
* **Logro:** Aplicar técnicas de análisis de oferta y pronóstico de demanda para tomar decisiones estratégicas fundamentadas en el proyecto.
* **Caso (*"El éxito que se convirtió en problema"* — Agua Pura Andina):** Al mes 1 la demanda desborda los pedidos (quiebre de stock y pérdida de clientes); al mes 3 producen en exceso y la demanda cae $\rightarrow$ **remates por sobre-stock**, agravado por un nuevo competidor con precios más bajos. La solución visual mostró pasar de *Crisis (Meses 1–3)* a *Capacitación en pronósticos, análisis de datos históricos y ajuste de inventario*.
* **Embudo de sesión (Diapositiva 8):** `Análisis de Mercado` + `Identificar Competencia` + `Analizar Oferta` + `Segmentar Consumidores` + `Predecir Demanda` $\rightarrow$ **Formulación de Proyecto Informada**.

---

## 2. Análisis de la Oferta: Variables, Fuentes y Competencia (Diapositivas 9–14)
Estudia quiénes abastecen el mercado, estructuras de mercado (monopolio, oligopolio, competencia perfecta), barreras de entrada/salida y características del competidor:

| Variable | Qué observar | Ejemplo |
|:---|:---|:---|
| **Precio** | Estrategia tarifaria y promociones | Descuentos por volumen, combos |
| **Calidad** | Certificaciones, presentación, durabilidad | Certificado orgánico, empaques biodegradables |
| **Distribución** | Canales usados y cobertura | Tiendas físicas vs. plataformas digitales |
| **Publicidad** | Estrategia comunicacional | Influencers, redes sociales, ferias |
| **Servicio postventa** | Garantías, devoluciones, soporte | Línea de atención 24/7 |

### Fuentes de Información en el Contexto Peruano (Diapositiva 13)
* **Primarias:** Entrevistas a clientes/distribuidores, visitas a puntos de venta, encuestas de preferencia, *Mystery Shopper*.
* **Secundarias Públicas y Gratuitas:**
  * **INEI / ENAHO:** Datos demográficos, ingresos, gastos y consumo.
  * **PRODUCE:** Desempeño sectorial (retail, pesca, manufactura, Mipymes).
  * **BCRP:** Reportes de inflación, tipo de cambio y proyecciones macroeconómicas.
  * **Promperú:** Exportación y turismo (*Turismo In*).
  * **Google Trends:** Tendencia de búsqueda de marcas y categorías.
* **Secundarias Privadas (Inteligencia de Mercado):**
  * **Arellano Consultoría** (Estilos de Vida en Perú), **Kantar Worldpanel** (canasta familiar FMCG), **Ipsos Perú** (NSE y perfiles), **Euromonitor International** (reportes sectoriales globales/Perú), **CCR Cuore** (auditoría de canales y participación en góndola).

---

## 3. Herramientas Estratégicas para Analizar la Oferta (Diapositivas 15–24)

### 3.1 Benchmarking — Ejemplo Comparativo Farmacias (Diapositiva 15)
| Atributo | Inkafarma | Mifarma | Farmacia de Barrio |
|:---|:---|:---|:---|
| **Promesa de valor** | Precio más bajo | Ahorro acumulado / Monedero | Atención personalizada / Confianza |
| **Programa de lealtad** | InkaClub (descuentos directos) | Monedero del Ahorro (puntos/dinero) | Ninguno o convenios locales |
| **Presencia digital** | App propia robusta | Web y App integrada | Solo WhatsApp / Teléfono |
| **Surtido** | Masivo, mucho genérico | Especializado en belleza/salud | Stock limitado a alta rotación |

### 3.2 Matriz de Perfil Competitivo (MPC) — Pollerías en Lima (Diapositiva 16)
| Factores Críticos de Éxito | Peso | Pardos Chicken | Norky's | Granja Azul |
|:---|:---:|:---:|:---:|:---:|
| **Sabor y Calidad (Receta)** | $0.25$ | $4$ (Muy Fuerte) | $3$ (Fuerte) | $4$ (Muy Fuerte) |
| **Precio / Accesibilidad** | $0.20$ | $2$ (Menor) | $4$ (Muy Fuerte) | $1$ (Debilidad) |
| **Ubicación y Cobertura** | $0.15$ | $4$ (Muy Fuerte) | $4$ (Muy Fuerte) | $2$ (Menor) |
| **Servicio y Experiencia** | $0.15$ | $4$ (Muy Fuerte) | $2$ (Menor) | $4$ (Muy Fuerte) |
| **Delivery y App** | $0.15$ | $4$ (Muy Fuerte) | $3$ (Fuerte) | $2$ (Menor) |
| **Marketing y Marca** | $0.10$ | $4$ (Muy Fuerte) | $3$ (Fuerte) | $3$ (Fuerte) |
| **TOTAL PONDERADO** | **$1.00$** | **$3.70$** | **$3.20$** | **$2.85$** |

### 3.3 FODA de Oferta — Operador de Fibra Óptica (ej. Win/Wow vs. Movistar/Claro) (Diapositiva 17)
* **Fortalezas:** Tecnología 100% fibra óptica, baja latencia (ping), imagen "fresca", flexibilidad de planes.
* **Debilidades:** Cobertura limitada, falta de contenido propio, menor soporte físico.
* **Oportunidades:** Teletrabajo/híbrido, migración de usuarios insatisfechos, digitalización de Mypes, expansión a provincias.
* **Amenazas:** Guerra de precios, 5G Fijo/Satelital, regulación OSIPTEL, vandalismo y robo de cables.

### 3.4 Mapa de Posicionamiento (Precio vs. Calidad — Supermercados Perú) (Diapositiva 18)
| | **PRECIO BAJO** | **PRECIO ALTO** |
|:---|:---|:---|
| **ALTA CALIDAD** | **PlazaVea / Tottus** (*modernidad, frescura y precios competitivos*) | **Wong / Vivanda** (*experiencia premium, gourmet e importados*) |
| **CALIDAD ESTÁNDAR** | **Mass / Makro** (*ahorro máximo, marcas propias, eficiencia operativa*) | **Metro** (*promociones masivas y consumo diario*) |

### 3.5 Herramientas Adicionales y Especializadas por Sector (Diapositivas 19–20)
* **PESTEL:** Político, Económico, Social, Tecnológico, Ecológico, Legal (permisos municipales, DIGESA/DIGEMID).
* **5 Fuerzas de Porter:** Poder proveedores, poder clientes, nuevos competidores, productos sustitutos (ej. pollo a la brasa vs. pizza), rivalidad entre existentes.
* **Cliente Incógnito (Mystery Shopper):** Auditar tiempos de espera, atención, limpieza y coherencia promesa web-tienda.
* **Métricas por sector:** Retail (*Zonas Frías y Calientes*, planimetría); Banca/Seguros (*Credit Scoring*); Hotelería/Aerolíneas (*Revenue Management / Precios Dinámicos*); Gastronomía (*Ingeniería de Menú / BCG de platos*).

### 3.6 Océano Rojo vs. Océano Azul (Diapositivas 22–24)
| Enfoque | **Océano Rojo** | **Océano Azul** |
|:---|:---|:---|
| **Competencia** | Lucha intensa entre oferentes existentes | Competencia irrelevante (nuevo espacio de valor) |
| **Objetivo** | Ganar participación de mercado | Crear nueva demanda |
| **Estrategia** | Ser mejor que el rival | Ser diferente al rival |
| **Resultado** | Reducción de precios y márgenes | Creación de valor y rentabilidad sostenible |
| **Ejemplos** | Competencia tradicional de lavanderías o alquiler físico | *Cirque du Soleil* (circo+teatro), *Netflix* (streaming), *Rappi/Glovo* |

---

## 4. Técnicas de Pronóstico de la Demanda (Diapositivas 25–30)

| Categoría | Método | Cuándo usar / Fórmula clave |
|:---|:---|:---|
| **Cualitativa** *(sin datos históricos)* | **Juicio de expertos / Método Delphi** | Productos nuevos o innovadores; consenso de jefes comerciales/distribuidores |
| **Cualitativa** | **Encuestas de intención de compra** | Fase inicial para medir disposición de compra y frecuencia |
| **Cuantitativa** *(con historial)* | **Promedio móvil simple o ponderado** | Demanda estable o con leve variación; $\hat{Y}_{t} = \frac{1}{k}\sum_{i=1}^k Y_{t-i}$ o $\sum w_i Y_{t-i}$ |
| **Cuantitativa** | **Tendencia lineal (Mínimos Cuadrados)** | Series con tendencia sostenida:<br>$Y_t = a + bt$, donde $b = \frac{N\sum (tY) - \sum t \sum Y}{N\sum t^2 - (\sum t)^2}$ y $a = \bar{Y} - b\bar{t}$ |
| **Cuantitativa** | **Correlación / Regresión simple** | Demanda dependiente de variable explicativa (población, ingreso, precio) |

> **Validación y escenarios:** Comparar con promedios del sector, ajustar por eventos externos/estacionalidad y construir escenarios **optimista, probable y pesimista**.

### Ejercicio Aplicativo Resuelto: *EcoDrink S.A.C.* (Diapositivas 29–30)
Datos semestrales (en miles de unidades): `2023-I (t=1): 28`, `2023-II (t=2): 32`, `2024-I (t=3): 36`, `2024-II (t=4): 41`, `2025-I (t=5): 46`, `2025-II (t=6): 51`.

| Método aplicado | Cálculo para `2026-I (t=7)` y `2026-II (t=8)` | Resultado (miles unid.) |
|:---|:---|:---|
| **1. Tendencia Lineal** | $Y_t = 22.80 + 4.63t$<br>$t=7 \Rightarrow 22.80 + 4.63(7) = 55.21$<br>$t=8 \Rightarrow 22.80 + 4.63(8) = 59.84$ | **`55` / `60`** |
| **2. Promedio Móvil Simple ($k=3$)** | $t=7$: $\frac{41 + 46 + 51}{3} = 46$<br>$t=8$ (recursivo): $\frac{46 + 51 + 46}{3} = 47.67$ | **`46` / `48`** |
| **3. Juicio de Expertos (+8% semestral)** | Parte de `51`: ajusta tasa esperada (+8%) | **`55` / `60`** *(aprox. según lámina)* |

```mermaid
xychart-beta
    title "EcoDrink S.A.C.: Historial y Pronóstico por Tendencia Lineal (miles u.)"
    x-axis ["2023-I", "2023-II", "2024-I", "2024-II", "2025-I", "2025-II", "2026-I*", "2026-II*"]
    y-axis "Demanda (miles)" 20 --> 65
    line [28, 32, 36, 41, 46, 51, 55.21, 59.84]
```

---

## 5. Práctica Grupal (4 Ejercicios Cuantitativos), Conclusiones y Debate (Diapositivas 32–40)

| Ejercicio | Datos de Demanda | Oferta / Mercado | Tareas Solicitadas |
|:---|:---|:---|:---|
| **1. Lácteos Andinos S.A.C.** *(Yogurt natural)* | Ene `8,500`, Feb `8,900`, Mar `9,200`, Abr `9,600`, May `10,100`, Jun `10,500` | 3 competidores producen `7,000 u/mes` (entrevistas a distribuidores) | Promedio móvil 3 meses para julio; comparar vs. oferta; fuentes y herramientas de validación |
| **2. Planta de Queso Madurado** | `2020: 120`, `2021: 135`, `2022: 150`, `2023: 170`, `2024: 190` (toneladas) | Capacidad instalada competidores `200 t/año` al **80%** de uso (`160 t/año`) | Tendencia lineal para 2025; oferta efectiva; déficit o superávit; fuentes de capacidad instalada |
| **3. Nueva Marca de Leche Evaporada** | Ene `15`, Feb `14`, Mar `16`, Abr `18`, May `17`, Jun `19` (miles de litros) | Estacionalidad leve; competidores concentran el **85%** del mercado | Promedio móvil ponderado julio (**pesos `0.5, 0.3, 0.2`**); interpretar tendencia, concentración 85% y herramienta de competencia |
| **4. Producción de Mantequilla** | Trimestres `T1: 60`, `T2: 65`, `T3: 70`, `T4: 80` (toneladas) | 5 competidores relevantes; producción total mercado `350 t/año` | Tendencia lineal siguiente trimestre; demanda anual estimada; comparar vs. mercado; tipo de fuente ("informe sectorial" = secundaria) |
