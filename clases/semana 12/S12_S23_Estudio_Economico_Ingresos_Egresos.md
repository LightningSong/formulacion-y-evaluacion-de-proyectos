# Semana 12 – Sesión 23: Estudio Económico del Proyecto (Estimación de Ingresos y Egresos)

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Unidad:** Unidad 3 – Estudio Económico y Evaluación del Proyecto  
> **Archivo fuente:** `SEM12_SES23_ForEvalProyectos.pdf` (`32` diapositivas)  
> **Temas:** Estructura del estudio económico, clasificación de ingresos y egresos, y presupuestos operativos.

---

## 1. Propósito de la Sesión y Casos Motivadores

- **Logro:** Identificar, clasificar y proyectar los **ingresos** y **egresos** del proyecto dentro del estudio económico como base previa para construir el flujo de caja y evaluar la rentabilidad.
- **Caso introductorio — Esteban (*Delimar delivery marino*):** Contaba con alta aceptación de menú y clientes frecuentes, pero carecía de registro sistemático de cobros reales frente a mermas, comisiones de reparto e insumos variables; desconocía si cada pedido dejaba margen neto positivo.
- **Ejemplo numérico introductorio — Cafetería ecológica:**

| Escenario | Ingresos mensuales | Egresos mensuales | Resultado neto |
|---|---|---|---|
| **Esperado (en plan inicial)** | $\text{S/ } 15{,}000$ | $\text{S/ } 10{,}000$ | **$+\text{S/ } 5{,}000$** |
| **Real (desviación de ventas y costos)** | $\text{S/ } 11{,}000$ | $\text{S/ } 12{,}500$ | **$-\text{S/ } 1{,}500$ (déficit)** |

---

## 2. Mapa Conceptual del Estudio Económico (Ingresos y Egresos)

```mermaid
mindmap
  root((Estudio Económico: Ingresos y Egresos))
    Ingresos del Proyecto
      Ingresos de Operación
        Venta de bienes y servicios del giro
      Ingresos No Operativos
        Alquileres, subproductos, intereses, regalías
      Ingresos de Capital / Inversión
        Aportes, financiamiento o valor de salvamento
      Ingresos Totales
        Suma consolidada por periodo
    Egresos del Proyecto
      Egresos de Operación
        Costos de producción, administración y ventas
      Egresos de Inversión
        Activos tangibles, intangibles y capital de trabajo
      Otros Egresos
        Impuestos, intereses, imprevistos
    7 Presupuestos Operativos
      1. Ventas / Ingresos
      2. Producción
      3. Mano de Obra Directa (MOD)
      4. Materia Prima e Insumos
      5. Costos Indirectos de Fabricación (CIF)
      6. Gastos de Administración y Ventas
      7. Inversiones y Financiación
```

---

## 3. Clasificación de Ingresos y Caso Práctico 1

### 3.1 Tipos de Ingresos

| Tipo | Definición | Ejemplos |
|---|---|---|
| **Ingresos de operación** | Flujos generados directamente por la actividad principal del proyecto | Ventas de productos, suscripciones, tarifas de atención |
| **Ingresos no operativos** | Entradas recurrentes o eventuales ajenas al producto principal | Venta de subproductos/mermas, alquiler de espacios, publicidad secundaria |
| **Ingresos de capital / financieros** | Entradas extraordinarias por financiamiento, aportes o liquidación de activos | Préstamo desembolsado, aporte de socios, valor residual al cierre |
| **Ingresos totales** | Consolidado de todas las entradas monetarias del periodo | $\text{IT}_t = \text{IO}_t + \text{INO}_t + \text{IC}_t$ |

### 3.2 Ejemplo Resuelto — *Sabores sobre Ruedas* (Año 1)

| Rubro de ingreso | Categoría | Monto Año 1 |
|---|---|---|
| Venta directa de platos del food truck | Ingreso de operación | $\text{S/ } 330{,}000$ |
| Venta de bebidas/catering secundario o subproductos | Ingreso no operativo | $\text{S/ } 7{,}000$ |
| Aporte de capital / financiamiento de apertura | Ingreso de capital | $\text{S/ } 100{,}000$ |
| **Ingresos Totales Año 1** | | **$\text{S/ } 437{,}000$** |

```mermaid
xychart-beta
    title "Composición de Ingresos Año 1 - Sabores sobre Ruedas (S/)"
    x-axis ["Operación", "No Operativos", "Capital", "Total Año 1"]
    y-axis "Soles (S/)" 0 --> 460000
    bar [330000, 7000, 100000, 437000]
```

---

## 4. Clasificación de Egresos, Los 7 Presupuestos y Caso Práctico 2

### 4.1 Tres Grupos de Egresos y Presupuestos Derivados

```mermaid
flowchart LR
    E[Egresos del Proyecto] --> E1[1. Egresos de Operación<br/>MP + MOD + CIF + Admin + Ventas]
    E --> E2[2. Egresos de Inversión<br/>Tangibles + Intangibles + Preop + CT]
    E --> E3[3. Otros Egresos<br/>Impuestos + Gastos financieros + Imprevistos]
```

### 4.2 Caso Práctico Resuelto — *Centro Médico Móvil* (Año 1)

| Grupo de egreso | Conceptos representativos | Monto Año 1 |
|---|---|---|
| **Egresos de operación** | Personal médico/conductor, combustible, insumos médicos, mantenimiento | $\text{S/ } 75{,}600$ |
| **Egresos de inversión** | Unidad móvil equipada, equipos biomédicos, software e instalación | $\text{S/ } 85{,}000$ |
| **Otros egresos** | Impuestos, comisiones/intereses y contingencias | $\text{S/ } 4{,}000$ |
| **Total Egresos Año 1** | **$\text{S/ } 75{,}600 + \text{S/ } 85{,}000 + \text{S/ } 4{,}000$** | **$\text{S/ } 164{,}600$** |

---

## 5. Ejercicios de Práctica Integradora en Sesión

### Caso Práctico 1: *Sabores sobre Ruedas* (Expansión Año 2)
- **Parámetros base:** Precio por plato $= \text{S/ } 22$; volumen inicial $= 1{,}000\text{ platos/mes}$ ($\text{S/ } 22{,}000/\text{mes} = \text{S/ } 264{,}000/\text{año}$ operativos).
- **Reto:** Evaluar los presupuestos de ingresos y egresos ante escenario de **expansión en Año 2** (mayor volumen, necesidad de segundo turno o unidad y aumento proporcional de insumos y MOD).

### Caso Práctico 2: *Centro Médico Móvil* (Reducción de Subsidio en Año 2)
- **Parámetros base:** $300\text{ pacientes/mes}$ con tarifa social de $\text{S/ } 20/\text{paciente}$ ($\text{S/ } 6{,}000/\text{mes} = \text{S/ } 72{,}000/\text{año}$ operativos) más convenio/subsidio ONG de $\text{S/ } 24{,}000/\text{año}$ ($\text{Ingresos Año 1} = \text{S/ } 96{,}000$).
- **Shock Año 2:** Reducción del subsidio de la ONG en **$50\%$** ($\text{S/ } 24{,}000 \rightarrow \text{S/ } 12{,}000/\text{año}$), obligando a proyectar medidas de autosostenibilidad (ampliación de volumen de atenciones, tarifas escalonadas o nuevos convenios corporativos/municipales).

---

## 6. Preguntas de Debate y Conclusiones

1. ¿Qué diferencia operativa existe entre un proyecto cuyo resultado neto cae por **caída de ingresos** frente a otro que entra en déficit por **desborde de egresos variables**?
2. ¿Por qué resulta peligroso mezclar ingresos de capital (préstamos o aportes únicos) con ingresos operativos recurrentes al evaluar si el negocio se sostiene por sí mismo?
