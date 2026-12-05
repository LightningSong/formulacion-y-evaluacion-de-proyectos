# Semana 11 – Sesión 21: Análisis de Inversión del Proyecto (Activos Tangibles e Intangibles)

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Unidad:** Unidad 3 – Estudio Económico y Evaluación del Proyecto  
> **Archivo fuente:** `SEM11_SES21_ForEvalProyectos.pdf` (`39` diapositivas)  
> **Temas:** Inversiones del proyecto: análisis de activos tangibles e intangibles, depreciación y valoración financiera.

---

## 1. Logro y Propósito de la Sesión

- **Logro de la sesión:** Al finalizar la sesión, el estudiante analiza la estructura de inversión inicial de un proyecto diferenciando **activos tangibles** (bienes físicos depreciables o no depreciables) y **activos intangibles** (derechos, software, propiedad intelectual y capacidades amortizables), evaluando su cuantificación, vida útil y efecto en los flujos de caja.
- **Conexión previa (Reflexionamos):** Concluidos los estudios de mercado, técnico, organizacional, legal, ambiental y de costos, toda la infraestructura física y los derechos requeridos se consolidan monetariamente en el **presupuesto de inversiones** del proyecto.

```mermaid
mindmap
  root((Análisis de Inversión del Proyecto))
    Activos Tangibles
      Bienes físicos palpables
      Terrenos y edificios
      Maquinaria, equipos y robots
      Muebles, enseres y cómputo
      Depreciación lineal y acelerada
      Valor residual o de rescate
    Activos Intangibles
      Derechos y conocimiento sin forma física
      Marcas, patentes y licencias
      Software ERP y plataformas
      Derechos de autor y franquicias
      Capacitación del personal
      Amortización y payback
    Criterios de Cuantificación
      Cotizaciones de proveedores
      Valor de salvamento
      Riesgo de obsolescencia e incertidumbre
      Efecto en VPN y flujos futuros
```

---

## 2. Motivación: Caso Introductorio — Daniela y su Estudio de Grabación

| Aspecto | Situación del caso |
|---|---|
| **Emprendedora** | **Daniela**, productora interesada en instalar un estudio de grabación profesional |
| **Foco inicial errado** | Invirtió únicamente en activos físicos visibles: consolas, micrófonos, tratamiento acústico y mobiliario |
| **Omisiones críticas** | No contempló el registro de marca, reservas para imprevistos/mantenimiento, contratos legales de servicios/regalías ni liquidez operativa |
| **Lección central** | La inversión de un proyecto **no se agota en los activos físicos**; omitir intangibles, reservas y soporte operativo compromete la continuidad desde el inicio |

---

## 3. Activos Tangibles del Proyecto

### 3.1 Concepto y Ejemplos

Los **activos tangibles** son bienes materiales, medibles y físicamente verificables necesarios para implementar y operar el proyecto:

| Categoría | Ejemplos tradicionales | Ejemplos modernos e industriales |
|---|---|---|
| **Inmuebles no depreciables** | Terrenos, lotes industriales | Terrenos con habilitación urbana |
| **Edificaciones** | Plantas industriales, oficinas, almacenes | Naves logísticas climatizadas |
| **Maquinaria y equipo** | Máquinas de producción, motores, herramientas | Fábricas automatizadas, brazos robóticos |
| **Muebles y enseres** | Estanterías, mesas de trabajo, sillones | Estaciones ergonómicas y laboratorio |
| **Equipo de oficina y TIC** | Computadoras, impresoras, servidores | Equipos de cómputo e infraestructura TI |

### 3.2 Depreciación y Valor Residual

La pérdida de valor sistemática de los activos tangibles por uso u obsolescencia genera un **gasto no desembolsable** que reduce la base imponible del Impuesto a la Renta (escudo fiscal) y exige planificar reposiciones y valor de rescate (**Valor Residual** o de salvamento) al final del horizonte:

$$
\text{Depreciación anual lineal} = \frac{\text{Costo inicial} - \text{Valor residual}}{\text{Vida útil}}
$$

- **Ejemplo ilustrativo de clase:** Máquina con costo inicial de $\$100{,}000$, vida útil de $10\text{ años}$ y valor residual de $\$20{,}000$ (o cálculo base $\frac{\$100{,}000}{10} = \$10{,}000/\text{año}$ según supuesto con o sin rescate).
- **Métodos mencionados:** Depreciación **lineal** (cuota anual uniforme), **depreciación acelerada** (mayor cargo los primeros años) y consideración del **Valor Presente Neto (VPN)** del ahorro tributario.

### 3.3 Caso Práctico Resuelto — Adquisición de Maquinaria Industrial

| Parámetro | Valor |
|---|---|
| Costo inicial de adquisición | $\$500{,}000$ |
| Vida útil estimada | $8\text{ años}$ |
| Valor residual al año 8 | $\$50{,}000$ |
| Ahorro operativo anual esperado | $\$80{,}000/\text{año}$ |

**Desarrollo numérico:**

$$
\text{Depreciación anual lineal} = \frac{500{,}000 - 50{,}000}{8} = \$56{,}250/\text{año}
$$

- **Ahorro operativo acumulado en 8 años:** $8 \times \$80{,}000 = \$640{,}000$.
- **Costo neto depreciable (inversión neta de rescate):** $\$500{,}000 - \$50{,}000 = \$450{,}000$.
- **Beneficio bruto nominal sobre costo neto:** $\$640{,}000 - \$450{,}000 = \$190{,}000$ (antes de descuento e impuestos).

```mermaid
xychart-beta
    title "Acumulación de Depreciación vs. Ahorro Operativo (Maquinaria $500k)"
    x-axis ["Año 1", "Año 2", "Año 3", "Año 4", "Año 5", "Año 6", "Año 7", "Año 8"]
    y-axis "USD (miles)" 0 --> 700
    line [56.25, 112.5, 168.75, 225.0, 281.25, 337.5, 393.75, 450.0]
    bar [80, 160, 240, 320, 400, 480, 560, 640]
```

---

## 4. Activos Intangibles del Proyecto

### 4.1 Concepto, Categorías y Dificultades de Cuantificación

Los **activos intangibles** comprenden recursos identificables de carácter no monetario y sin sustancia física que otorgan ventajas competitivas, habilitación legal o capacidad operativa:

| Tipo de intangible | Aplicación típica en el proyecto |
|---|---|
| **Marcas y patentes** | Registro en INDECOPI, protección de signos distintivos e invenciones |
| **Software y sistemas** | Licencias ERP, CRM, WMS, desarrollo de plataformas/apps |
| **Derechos de autor y licencias** | Permisos regulatorios, certificaciones, concesiones |
| **Franquicias y know-how** | Derecho de uso de modelo de negocio y manuales operativos |
| **Capacitación y entrenamiento** | Formación técnica inicial de operarios y puesta en marcha |

**Cuatro dificultades principales al cuantificar intangibles:**

```mermaid
flowchart LR
    I[Activos Intangibles] --> D1[1. Subjetividad en valoración<br/>sin mercado activo comparable]
    I --> D2[2. Alta incertidumbre de retornos<br/>futuros y adopción]
    I --> D3[3. Horizonte de vida útil y<br/>obsolescencia tecnológica rápida]
    I --> D4[4. Aislamiento del beneficio<br/>atribuible solo al intangible]
```

### 4.2 Caso Práctico Resuelto — Software ERP y Capacitación

| Concepto | Monto |
|---|---|
| Licencia e implementación de software | $\$200{,}000$ |
| Capacitación inicial del personal | $\$50{,}000$ |
| **Inversión intangible total** | **$\$250{,}000$** |
| Gastos operativos anuales base (OPEX) | $\$1{,}000{,}000/\text{año}$ |
| Reducción esperada de costos ($10\%$) | $\$100{,}000/\text{año}$ |

**Cálculo del periodo de recuperación simple (Payback):**

$$
\text{Payback} = \frac{\$250{,}000}{\$100{,}000/\text{año}} = 2.5\text{ años}
$$

---

## 5. Comparación Integral: Tangibles vs. Intangibles

| Criterio | Activos Tangibles | Activos Intangibles |
|---|---|---|
| **Naturaleza** | Bienes físicos y materiales | Derechos, conocimiento, sistemas y licencias |
| **Tratamiento contable/tributario** | Depreciación (excepto terrenos) | Amortización en gastos preoperativos/intangibles |
| **Valor de rescate al cierre** | Suele existir valor residual o de chatarra | Usualmente valor de rescate nulo o muy bajo |
| **Riesgo principal** | Desgaste físico, sobrecostos de obra, mantenimiento | Obsolescencia rápida, incumplimiento normativo, rechazo |
| **Garantía financiera** | Pueden servir de colateral bancario | Difíciles de usar como garantía real |

---

## 6. Ejercicio Comparativo: AgroIndustrial del Norte S.A.

La gerencia evalúa dos desembolsos alternativos de modernización:

| Alternativa | Tipo | Inversión inicial | Datos operativos | Resultado base |
|---|---|---|---|---|
| **Desembolso A: Envasadora Automática** | Activo Tangible | $\$120{,}000$ | Vida útil $5\text{ años}$; valor de chatarra $\$20{,}000$; ahorro anual $\$35{,}000$ | $\text{Dep.} = \frac{120{,}000 - 20{,}000}{5} = \$20{,}000/\text{año}$; ahorro 5 años $= \$175{,}000$; recuperación $\approx 3.43\text{ años}$ |
| **Desembolso B: Software ERP Logístico** | Activo Intangible | $\$30{,}000$ | OPEX actual $\$800{,}000/\text{año}$; ahorro esperado del $5\%$ | Ahorro anual $= 5\% \times \$800{,}000 = \$40{,}000/\text{año}$; $\text{Payback} = \frac{30{,}000}{40{,}000} = 0.75\text{ años}\ (9\text{ meses})$ |

> **Lectura estratégica:** Aunque la envasadora amplía capacidad física, el ERP recupera la inversión en $9\text{ meses}$ con un desembolso cuatro veces menor, demostrando que evaluar intangibles y tangibles bajo métricas homogéneas evita subestimar inversiones de alto impacto en procesos.

---

## 7. Actividad Final y Preguntas de Debate

1. **Prioridad estratégica de inversión:** En un proyecto con presupuesto restringido, ¿qué riesgos asume una empresa al recortar sistemáticamente activos intangibles (ERP, marca, capacitación, certificaciones) para financiar únicamente maquinaria tangible?
2. **Valoración y decisiones:** ¿Por qué resulta indispensable estimar tanto el valor residual de los activos tangibles como la vida económica útil de los intangibles antes de construir el flujo de caja proyectado?
