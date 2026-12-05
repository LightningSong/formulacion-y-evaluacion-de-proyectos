# Semana 9 — Sesión 17: Costos del Proyecto y Punto de Equilibrio

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19`) — Sección 37263  
> **Unidad 2:** La Ingeniería, planificación, organización y administración del proyecto  
> **Documento original:** `SEM09_SES17_ForEvalProyectos.pdf` (34 diapositivas)  
> **Logro de la sesión:** Al finalizar la sesión, el estudiante identifica y analiza los diferentes tipos de costos de un proyecto (costos fijos, variables y totales) y aplica metodologías para su cálculo y gestión, evaluando su impacto en la viabilidad y rentabilidad del proyecto.

---

## 1. Mapa Mental de la Sesión

```mermaid
mindmap
  root((Costos del Proyecto y Punto de Equilibrio))
    Situación Motivadora
      Caso 1: Carla y Diego - Jugos Naturales
      Caso 2: Martín - Restaurante que vendía pero perdía
    Importancia de los Costos
      Define precio de venta
      Soporta decisiones financieras
      Determina rentabilidad real
    Clasificación por Comportamiento
      Costos Fijos - CF
      Costos Variables - CV
      Costo Total: CT = CF + CV
      Aplicación a 8 Proyectos Modelo
    Punto de Equilibrio - PE
      Fórmula en Unidades y en Soles
      Margen de Contribución Unitario
      Zonas: Pérdida vs Equilibrio vs Utilidad
    4 Usos en Evaluación de Proyectos
      1. Nivel mínimo de operación
      2. Evaluación de viabilidad vs capacidad
      3. Fijación de precios y control de costos
      4. Comparación de escenarios técnicos
      Casos especiales: Servicios y Suscripciones
```

---

## 2. Casos Introductorios y Conexión Curricular

### Caso 1: *"¿Estamos vendiendo o realmente ganando?"* (Carla y Diego)
- **Contexto:** Carla y Diego implementan una planta de jugos naturales cerca de una zona de oficinas. Estimaron vender $1{,}500\text{ botellas/mes}$ a $\text{S/ } 8/\text{botella}$.
- **Primer mes:** Vendieron **$1{,}200$ botellas**, pero el resultado económico fue mucho menor al esperado porque afrontaban gastos independientes del volumen (alquiler, administrativos, servicios mínimos) además de fruta, envase y etiqueta por cada botella.
- **Dilema:** Antes de contratar personal o abrir una segunda línea, necesitan conocer cuánto deben vender como mínimo para cubrir todos sus costos.

### Reflexionamos: Del Impacto Ambiental a las Consideraciones Económicas

```mermaid
flowchart LR
    IA[Impacto Ambiental - S16: Garantiza sostenibilidad] <-->|Decisión técnica tiene reflejo económico| CE[Consideraciones Económicas - S17: Planificación financiera realista]
```

### ¿Por qué es Importante Conocer los Costos?
El análisis de costos traza un continuo entre el **Enfoque en Costos** y el **Enfoque en Ganancias** mediante tres pilares:
1. **Precio:** Valor monetario mínimo requerido para cubrir costos y posicionarse en el mercado.
2. **Decisiones Financieras:** Elecciones de inversión, financiamiento, capacidad y ajustes operativos.
3. **Rentabilidad:** Capacidad real del proyecto para generar utilidad sostenible.

---

## 3. Clasificación de Costos según Comportamiento

| Tipo de Costo | Definición | Comportamiento ante Producción = 0 | Ejemplos Típicos |
| :--- | :--- | :--- | :--- |
| **Costo Fijo ($CF$)** | Gastos que permanecen constantes en el corto plazo independientemente del volumen producido o vendido. | Se asumen en su totalidad ($100\%$). | Alquiler de local, sueldos administrativos/supervisión, depreciación, vigilancia, licencias periódicas. |
| **Costo Variable ($CV$)** | Gastos que cambian en proporción directa al nivel de producción o actividad ($CV = CVU \times Q$). | Es cero ($\text{S/ } 0$). | Materia prima, envases/etiquetas, energía de proceso productivo, empaque, flete por unidad/envío. |
| **Costo Total ($CT$)** | Suma integral de todos los costos incurridos en el período de operación. | Igual al Costo Fijo ($CT = CF$). | Base total para evaluar rentabilidad y punto de equilibrio. |

### Fórmula del Costo Total
$$CT = CF + CV = CF + (CVU \times Q)$$

---

## 4. Aplicación a los 8 Proyectos Modelo de Clase (CF vs. CV)

| Proyecto | Costo Fijo ($CF$) | Costos Variables ($CV$) |
| :--- | :--- | :--- |
| **Alerta Vecinal** *(sistema celular)* | Alquiler/hosting de servidores, desarrollo/soporte, sueldos equipo técnico | Recarga de módulos/chips, envío de notificaciones (SMS/datos móviles), material para charlas |
| **Centro Médico Móvil** | Sueldo personal médico fijo y conductor, mantenimiento del vehículo | Combustible del vehículo, medicamentos e insumos médicos, descartables |
| **Cervecería Artesanal** | Alquiler del local de producción/laboratorio, permisos | Compra de camu camu, frutas amazónicas, malta y otros insumos; botellas/etiquetas por lote; electricidad de elaboración |
| **Electrificación Rural** *(Cajamarca)* | Sueldo técnico de instalación/ingenieros, alquiler de vehículo todoterreno | Transporte de equipos a zonas rurales, cables/paneles/baterías/inversores por unidad, combustible |
| **Envasado Agua Purificada** | Sueldo de operarios/personal de planta, alquiler de planta | Botellas plásticas y tapas ($0.5$–$2\text{ L}$), energía eléctrica por bombas/filtración |
| **Expansión UTP Lima Sur** | Seguridad y vigilancia, renta mensual del local, salarios docentes y administrativos | Material didáctico/educativo por alumno (papelería, libros), servicios básicos (agua/luz) por uso |
| **Reubicación de Almacén** | Alquiler/renta del nuevo almacén, salarios del personal de almacén | Combustible de transporte y reparto, embalajes y etiquetas por envío |
| **Sabores sobre Ruedas** *(food truck)* | Seguro vehicular anual, permisos, salarios del personal (chef, conductor) | Ingredientes frescos y alimentos para platos diarios, gas y combustible operativo, limpieza por uso |

---

## 5. Cálculo del Punto de Equilibrio ($PE$)

### Caso Motivador 2: *"El restaurante que vendía... pero perdía"* (Martín)
Martín abrió un restaurante criollo siempre lleno de clientes, pero sin ganancia neta al cierre del mes: había subestimado costos fijos (alquiler, sueldos) y desconocía el volumen mínimo mensual para cubrirlos.

### Concepto y Fórmulas
El **Punto de Equilibrio** es el nivel de ventas o producción en el cual **Ingresos Totales ($IT$) $=$ Costos Totales ($CT$)** ($\text{Utilidad} = 0$).

- **Punto de Equilibrio en Unidades ($Q_{PE}$):**
$$Q_{PE} = \frac{CF}{PV - CVU} = \frac{CF}{MCU}$$
Donde:
  - $CF$: Costos Fijos Totales.
  - $PV$: Precio de Venta Unitario.
  - $CVU$: Costo Variable Unitario.
  - $MCU = PV - CVU$: **Margen de Contribución Unitario**.
- **Punto de Equilibrio en Soles / Monetario ($PE_{\text{S/}}$):**
$$PE_{\text{S/}} = \frac{CF}{\text{Margen de Contribución } (\%)} = \frac{CF}{\frac{PV - CVU}{PV}}$$

### Gráfico Conceptual del Punto de Equilibrio (Ejemplo Resuelto: $CF=\$40{,}000$, $PV=\$50$, $CVU=\$30$)
$$Q_{PE} = \frac{40{,}000}{50 - 30} = \frac{40{,}000}{20} = 2{,}000\text{ unidades} \quad \left(IT = CT = \$100{,}000\right)$$

```mermaid
xychart-beta
    title "Punto de Equilibrio: Ingresos vs Costo Total ($)"
    x-axis ["0 u", "1000 u", "2000 u (PE)", "3000 u", "4000 u"]
    y-axis "Miles de S/ o $" 0 --> 210
    line [40, 70, 100, 130, 160]
    line [0, 50, 100, 150, 200]
```
*(Línea 1 superior al inicio = Costo Total $CT = 40 + 0.03Q$ en miles; Línea 2 desde el origen = Ingresos Totales $IT = 0.05Q$ en miles. Debajo de $2{,}000\text{ u}$ hay **Zona de Pérdida**; en $2{,}000\text{ u}$ se cruzan en $\$100{,}000$ [**Punto de Equilibrio**]; encima de $2{,}000\text{ u}$ hay **Zona de Utilidad**).*

---

## 6. Utilidad del Punto de Equilibrio y Casos de Decisión

### 6.1 Cuatro Aplicaciones Prácticas en Proyectos
1. **Determinación del Nivel Mínimo de Operación:** Saber si las ventas mínimas son alcanzables antes de invertir.
2. **Evaluación de Viabilidad frente a Capacidad:** Si $Q_{PE} > \text{Capacidad Máxima}$, el proyecto es inviable bajo ese diseño.
3. **Toma de Decisiones Estratégicas (Precios y Expansión):** Evaluar aumentos de capacidad o compra de nueva maquinaria frente a su efecto en $CF$ y $CVU$.
4. **Comparación de Escenarios Financieros:** Simular cambios en costos de insumos, arriendos o precios.

### 6.2 Ejercicio Práctico Integrado de Clase (Escenarios de Capacidad)

| Ítem | Escenario Base | Escenario 1 (+200 u con efectos especiales) | Escenario 2 (Nueva máquina) |
| :--- | :---: | :---: | :---: |
| **Alquiler de máquina ($CF$)** | $\text{S/ } 2{,}400/\text{mes}$ | $\text{S/ } 2{,}400 + \text{adicional } \text{S/ } 500$ | $+ \text{Nueva máquina } \text{S/ } 1{,}700$ |
| **Pago de salarios ($CF$)** | $\text{S/ } 3{,}500/\text{mes}$ | $\text{S/ } 3{,}500/\text{mes}$ | $+1\text{ trabajador adicional}$ |
| **Costo materiales ($CVU$)** | $\text{S/ } 1.30/\text{u}$ | $\text{S/ } 2.50/\text{u}$ *(nuevo material)* | Variable según caso |
| **Precio de venta ($PV$)** | $\text{S/ } 10.00/\text{u}$ | Hasta $\text{S/ } 15.00/\text{u}$ *(nota lámina: sube en S/ 5)* | Variable según caso |
| **Capacidad máxima/mes** | $650\text{ u}$ | $+200\text{ u} = 850\text{ u}$ | $+500\text{ u}$ |

*(En el escenario base: $CF = \text{S/ } 5{,}900$, $MCU = \text{S/ } 8.70/\text{u} \Rightarrow PE = \frac{5{,}900}{8.70} \approx 679\text{ u}$, lo cual **supera la capacidad máxima de $650\text{ u}$** y obliga a evaluar las alternativas de expansión o reajuste de precio/costos).*

### 6.3 Fórmula de $PE$ Adaptada a los 8 Proyectos (Bienes, Servicios y Suscripciones)

| Proyecto | Fórmula del $PE$ Aplicable | Supuestos Clave ($CF$, $PV$, $CV$) |
| :--- | :--- | :--- |
| **Alerta Vecinal** | $PE = CF/(P-CV)$ (licencias o kits vendidos) | $CF$: hosting, desarrollo, soporte. $P$: instalación/suscripción. $CV$: chips/activación. |
| **Centro Médico Móvil** | $PE = CF/(P-CV)$ (atenciones médicas) | $CF$: médico, conductor, mant. vehículo. $P$: convenio/cobro por atención. $CV$: medicamentos/descartables. |
| **Cervecería Artesanal** | $PE = CF/(P-CV)$ (litros o cajas) | $CF$: alquiler local, sueldos, permisos. $P$: botella/caja. $CV$: ingredientes, botellas, etiquetas. |
| **Electrificación Rural** | $PE = CF/(P-CV)$ (**proyectos ejecutados**) | $CF$: ingenieros, herramientas, base. $P$: pago por proyecto entregado. $CV$: paneles/cables por comunidad. |
| **Envasado Agua Purificada** | $PE = CF/(P-CV)$ (litros o botellas) | $CF$: planta, operarios. $P$: botella ($0.5$, $1$ o $2\text{ L}$). $CV$: botella, tapa, agua tratada, energía. |
| **Expansión UTP Lima Sur** | $PE = CF/(P-CV)$ (**alumnos matriculados**) | $CF$: alquiler, docentes, servicios. $P$: matrícula promedio/alumno. $CV$: materiales, licencias por alumno. |
| **Reubicación de Almacén** | $PE = CF/(P-CV)$ (envíos logísticos) | $CF$: alquiler almacén, personal. $P$: ingreso por envío/servicio. $CV$: combustible y embalaje por envío. |
| **Sabores sobre Ruedas** | $PE = CF/(P-CV)$ (platos o días) | $CF$: chef, mantenimiento bus, permisos. $P$: combo/plato. $CV$: insumos por plato, gas, limpieza. |

---

## 7. Conclusiones y Preguntas de Debate

- **Conclusión clave:** Diferenciar $CF$ y $CV$ y calcular el Punto de Equilibrio define con precisión el nivel mínimo de actividad necesario para no perder dinero y evaluar cambios operativos.
- **Preguntas para debatir (`S09 S17 Preguntas para debatir`):**
  1. *¿Qué podría pasar si un proyecto no distingue claramente entre sus costos fijos y variables al momento de planificar?*
  2. *¿Es posible que un proyecto con alto impacto social fracase por una mala estimación de costos? ¿Por qué?*
