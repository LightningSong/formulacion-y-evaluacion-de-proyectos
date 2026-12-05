# GUÍA DE DESARROLLO: AVANCE DE PROYECTO FINAL 2 (APF2)

**Universidad Tecnológica del Perú (UTP)**  
**Curso:** Formulación y Evaluación de Proyectos  
**Unidad 2:** Ingeniería, Planificación, Organización y Administración

> **Nota de transcripción:** Este archivo reúne, en orden de páginas 1 a 8, el contenido de las cuatro fotografías proporcionadas. Se conservaron los encabezados, las preguntas y las indicaciones del documento; la disposición se adaptó a Markdown para facilitar su lectura. Los pies de página repetidos se consignan al final.

## Propósito del APF2

Simular la presentación de un expediente técnico ante un comité de inversión. No se busca «rellenar páginas», sino **demostrar coherencia interna**: que tu proceso productivo (DOP/DAP) justifique tu distribución de planta (Layout), que tus permisos legales tengan un costo presupuestado, y que tus costos de operación reflejen fielmente la maquinaria y los insumos de tu proceso.

# GUÍA DE DESARROLLO POR BLOQUES

## BLOQUE 1: Ingeniería del Proyecto (Sesiones 11 y 12)

**Propósito del bloque:** Definir el «cómo» se transformarán los insumos en el producto o servicio final de manera técnica y eficiente. La ingeniería del proyecto es el corazón operativo: establece el proceso productivo óptimo, identifica las actividades que agregan valor y las que no, y diseña la distribución física que minimiza costos de manipulación y cuellos de botella. Un error aquí se propaga a todos los demás bloques (costos, legal, ambiental).

### Entregables obligatorios en el informe

1. **Descripción del Proceso Productivo:**
   - Flujo de transformación completo: entradas (materias primas, insumos), proceso (transformación, ensamblaje, control) y salidas (producto terminado, subproductos, residuos).
   - Descripción clara de cada etapa con su propósito técnico.

2. **DOP (Diagrama de Operaciones del Proceso):**
   - Representación gráfica formal usando estrictamente la simbología ASME/ISO 9000: **solo círculos (○) para operaciones y cuadrados (□) para inspecciones**.
   - Debe ser cronológico y mostrar la secuencia lógica de transformación desde la recepción de insumos hasta el producto final.
   - Incluir identificación de maquinaria/equipos en cada operación y tiempos estándar si aplica.

3. **DAP (Diagrama de Actividades del Proceso):**
   - Representación detallada usando la simbología ASME completa: operación (○), inspección (□), transporte (→), demora/espera (D) y almacenamiento (▽).
   - **Matriz de tiempos y distancias:** Tabla que registre para cada actividad: descripción, tiempo (minutos), distancia (metros) y tipo de actividad.
   - **Cuadro resumen cuantitativo:** Total de operaciones, inspecciones, transportes, demoras y almacenamientos, con sus tiempos y distancias acumuladas.

4. **Distribución de Planta (Layout):**
   - Plano o esquema visual del espacio físico.
   - Identificación del tipo de layout elegido: por proceso (funcional), por producto (en línea), celular (manufactura celular) o posición fija.
   - Justificación técnica de por qué ese diseño optimiza los recorridos, elimina cuellos de botella y reduce costos de manipulación de materiales, basándose en la secuencia del DAP.

### Nivel de profundidad esperado

El Layout debe ser una representación lógica y coherente de la secuencia establecida en el DAP. Si en el DAP la actividad 5 es «transporte de 20 m desde la máquina A hasta la máquina B», en el Layout esas dos máquinas deben estar físicamente cercanas. El estudiante debe demostrar que el diseño del espacio responde al análisis de actividades, no a criterios estéticos o arbitrarios.

### Errores comunes a evitar (causales de penalidad)

- **Confundir DOP con DAP:** Presentar un DAP que es idéntico al DOP (sin transportes, demoras ni almacenamientos) o usar simbología incorrecta (ej. rombos para decisiones, que no corresponden a ASME).
- **DAP sin matriz de tiempos/distancias:** Presentar solo el diagrama visual sin la tabla cuantitativa que respalde el análisis de eficiencia.
- **Layout desconectado del proceso:** Diseñar un layout que no refleja la secuencia del DAP (ej. la máquina de empaque está antes que la de llenado, o las zonas de almacenamiento están lejos de la producción).
- **Justificación superficial del Layout:** Decir «elegimos layout por producto porque es más eficiente» sin explicar por qué es más eficiente para este proyecto específico (volumen, variedad, flujo).
- **Falta de coherencia con costos:** Si en el Layout aparecen 3 máquinas, en el Bloque 4 (Costos) deben aparecer exactamente esas 3 máquinas en la inversión.

## BLOQUE 2: Estructura Organizacional y Aspecto Legal (Sesiones 13 y 14)

**Propósito del bloque:** Definir quién ejecutará el proyecto, bajo qué reglas del juego operará, y cuantificar el impacto económico real de la formalidad. Un proyecto técnicamente perfecto fracasa si la estructura que lo dirige es ambigua o si ignora las barreras legales que impactan el cronograma y el presupuesto.

### Entregables obligatorios en el informe

1. **Estructura Organizacional:**
   - Organigrama estructural del proyecto, justificando el modelo elegido (funcional, por proyecto o matricial) según la complejidad y tamaño de la iniciativa.
   - Manual de Organización y Funciones (MOF) o fichas de puesto descriptivas para los cargos clave.
   - Matriz RACI (Responsable, Aprobador, Consultado, Informado) aplicada a los hitos operacionales principales del proyecto.

2. **Aspecto Legal y Efectos Económicos:**
   - **Matriz de cumplimiento regulatorio sectorial:** Identificación específica de las normas que aplican (ej. zonificación, licencias municipales, saneamiento físico-legal, registro de marca en INDECOPI, normas sanitarias DIGESA, Ley N.° 29783 de Seguridad y Salud en el Trabajo).
   - **Presupuesto de formalización:** Cuantificación de los gastos de trámites, licencias y gastos preoperativos legales (incluidos como costos intangibles en la inversión).
   - **Análisis de riesgos legales:** Evaluación de qué pasaría si se omite un requisito (multas, litigios, retrasos), demostrando cómo esto podría incrementar el presupuesto de inversión (ej. hasta un 20% por renegociaciones o paralizaciones) y la estrategia de mitigación correspondiente.

### Nivel de profundidad esperado

No se trata de hacer un «copia y pega» de leyes de Internet. Se espera que el estudiante demuestre criterio gerencial: si el proyecto es una planta de carne, debe mencionar DIGESA y Ley 29783; si es una app, debe mencionar protección de datos o INDECOPI. Además, debe haber una conexión clara entre el riesgo legal y el presupuesto.

### Errores comunes a evitar (causales de penalidad)

- Presentar organigramas genéricos de 50 personas para un proyecto que apenas inicia (debe ser coherente con la escala del proyecto).
- Listar leyes sin asignarles un costo en soles, un tiempo de gestión en días, o un plan de mitigación.
- Olvidar la Ley N.° 29783 en proyectos que involucren planta física, maquinaria o personal operativo.

## BLOQUE 3: Aspecto Ambiental (Sesiones 15 y 16)

**Propósito del bloque:** Demostrar que el proyecto es técnica, legal y ambientalmente sostenible. Un ingeniero industrial no solo diseña procesos eficientes, sino que anticipa las externalidades negativas de su operación (emisiones, efluentes, residuos) y diseña un sistema de control que tiene un costo real y debe estar presupuestado.

### Entregables obligatorios en el informe

1. **Línea Base Ambiental y Categoría del Estudio:**
   - Breve diagnóstico del entorno previo a la ejecución (medio físico, biótico y socioeconómico).
   - **Justificación técnica** de la categoría ambiental que le corresponde al proyecto según la normativa peruana: Declaración de Impacto Ambiental (DIA — impactos leves), EIA Semidetallado (EIAsd — moderados) o EIA Detallado (EIAd — significativos).

2. **Plan de Manejo Ambiental (PMA) y Mitigación:**
   - Matriz de identificación de impactos ambientales desglosada por fases del proyecto (construcción, operación y cierre/abandono).
   - Fichas de medidas de mitigación clasificadas claramente en: **preventivas, correctivas y compensatorias**.

3. **Plan de Monitoreo Ambiental:**
   - Matriz de monitoreo que incluya: parámetros/indicadores ambientales normados (ej. dB para ruido, mg/m³ para emisiones, ppm para efluentes), frecuencia de evaluación y responsables de la medición.

4. **Presupuesto de Gestión Ambiental:**
   - Estimación de los costos de implementar las medidas de mitigación y el plan de monitoreo (este monto debe cruzarse posteriormente con los costos de inversión y operación del Bloque 4).

### Nivel de profundidad esperado

Se espera que el estudiante cruce el Aspecto Ambiental con el Bloque 1 (Ingeniería). Por ejemplo, si en el DAP identificó una caldera o un proceso de pintado, en el PMA debe haber una medida preventiva para esas emisiones específicas, y en el Plan de Monitoreo un indicador para medir material particulado o COVs.

### Errores comunes a evitar (causales de penalidad)

- **Generalidades «de relleno»:** Poner «contaminación del suelo por basura» en lugar de identificar el residuo específico del proceso (ej. retazos de madera con barniz, lodos de la planta de jugos, cenizas de la pirólisis).
- **Falta de justificación de la categoría:** Decir «haremos una DIA» sin argumentar por qué los impactos son leves y no moderados.
- **Presupuesto fantasma:** Diseñar un PMA robusto con filtros de carbón activado o plantas de tratamiento de efluentes, pero olvidar incluir el costo de esos equipos en los costos de inversión del proyecto.

## BLOQUE 4: Costos del Proyecto (Sesiones 17 y 18)

**Propósito del bloque:** Cuantificar con rigor los recursos económicos necesarios para poner en marcha y operar el proyecto. Un ingeniero industrial debe demostrar que su diseño técnico (Bloque 1) y sus requisitos legales (Bloque 2) tienen una traducción financiera coherente, permitiendo evaluar la viabilidad operativa a través del Punto de Equilibrio.

### Entregables obligatorios en el informe

1. **Matriz Consolidada de Inversión Inicial:** Desglose claro y detallado en:
   - **Activos Tangibles:** Terrenos, maquinaria, equipos, infraestructura y obras civiles del Layout.
   - **Activos Intangibles:** Licencias, estudios, marcas y los costos de trámites y permisos legales identificados en el Bloque 2.
   - **Capital de Trabajo:** Estimación de los fondos necesarios para cubrir el ciclo operativo inicial.

2. **Estructura de Costos de Operación:**
   - Tabla de clasificación rigurosa que separe los **Costos Fijos (CF)** (se mantienen constantes en el corto plazo, ej. alquiler, sueldos administrativos) de los **Costos Variables (CV)** (varían en proporción directa al volumen de producción, ej. materia prima, energía por unidad, mano de obra directa).
   - Proyección de costos operativos a **3-5 años** (mencionando si se consideran factores inflacionarios o economías de escala).

3. **Análisis del Punto de Equilibrio (PE):**
   - Cálculo matemático del PE en unidades físicas y en unidades monetarias, aplicando la fórmula: **Qₑ = CF / (P − CVᵤ)**.
   - Representación gráfica del Punto de Equilibrio (ejes de Ingresos/Costos vs. Volumen).

4. **Consideraciones de Tasa de Interés (si aplica financiamiento):**
   - Cuadro de amortización de la deuda incorporando la **Tasa Efectiva Anual (TEA)**, o la justificación de la tasa de oportunidad si el proyecto se financia con capital propio.

### Nivel de profundidad esperado

Se exige **coherencia interna absoluta**. La maquinaria listada en la inversión debe ser exactamente la misma que aparece en el DAP y el Layout (Bloque 1). Los costos variables deben derivarse lógicamente del consumo de insumos de tu proceso productivo. No se aceptan cifras «redondas» o arbitrarias sin una memoria de cálculo o fuente de cotización en los anexos.

### Errores comunes a evitar (causales de penalidad)

- **Mezclar CAPEX con OPEX:** Incluir la compra de una máquina como «gasto mensual» o poner el alquiler del local como «inversión inicial» (a menos que sea compra del inmueble).
- **Olvidar los intangibles legales:** No incluir en la inversión los costos de licencias, DIGESA, municipalidad o INDECOPI que se detallaron en el Bloque 2.
- **Punto de Equilibrio mal clasificado:** Calcular el PE sin haber definido y justificado previamente qué costos se consideran fijos y cuáles variables unitarios.
- **Uso de tasas incorrectas:** Utilizar Tasa Nominal Anual (TNA) en lugar de la Tasa Efectiva Anual (TEA) para las proyecciones financieras.

---

# BONUS: GUÍA DE ELABORACIÓN Y CUESTIONARIO ORIENTADOR

## A. PREGUNTAS GENERALES DE INTEGRACIÓN Y CONTINUIDAD

1. ¿De qué manera el Diagrama de Operaciones (DOP) y el Diagrama de Actividades (DAP) justifican técnicamente el tamaño de la planta y la inversión inicial en maquinaria?
2. ¿Cómo se vincula la estructura organizacional elegida con el presupuesto de costos fijos operacionales y la asignación de responsabilidades legales?
3. ¿Cuál es el efecto económico directo que generan las exigencias del Plan de Manejo Ambiental en el cálculo del Punto de Equilibrio del proyecto?
4. ¿Cómo influye la elección entre comprar o alquilar un activo (terreno o infraestructura) en la estructura de la Inversión Inicial y en los costos fijos anuales?
5. ¿De qué forma el análisis de tasas de interés y amortización bancaria modifica el flujo de caja operativo y el margen de ganancia del proyecto?

## B. CUESTIONARIO ESPECÍFICO

### 1. Ingeniería del proyecto

- **Pregunta 1.1:** ¿Cómo se define formalmente la Ingeniería del Proyecto y cuál es su objetivo principal según la literatura técnica?
- **Pregunta 1.2:** ¿Cuáles son las diferencias conceptuales al aplicar el análisis de procesos en la producción de bienes físicos frente a la prestación de servicios?
- **Pregunta 1.3:** ¿Qué símbolos establece la norma ASME/ISO 9000 para la representación exclusiva de un Diagrama de Operaciones del Proceso (DOP) y qué representa cada uno?
- **Pregunta 1.4:** ¿Cuáles son los 5 pasos secuenciales requeridos para elaborar un DOP de manera precisa y técnicamente válida?
- **Pregunta 1.5:** ¿De qué forma la elaboración del DOP permite fundamentar las decisiones de inversión en infraestructura y la definición de tiempos estándar?

### 2. Diagrama de actividades de la producción DAP. Distribución de la planta (layout)

- **Pregunta 2.1:** ¿Qué es un Diagrama de Actividades del Proceso (DAP) y en qué se diferencia del DOP en cuanto al tipo de actividades registradas?
- **Pregunta 2.2:** ¿Cuáles son los 5 símbolos de la norma ASME utilizados en un DAP y qué tipo de ineficiencias ayudan a visibilizar la espera y el almacenamiento?
- **Pregunta 2.3:** ¿Cuáles son los principales componentes que deben analizarse en la plantilla de un DAP para calcular la distancia total recorrida y los tiempos de fabricación?
- **Pregunta 2.4:** ¿Qué tipos de distribución de planta (layout) existen y qué criterios se deben considerar para lograr la optimización del espacio físico?
- **Pregunta 2.5:** ¿De qué manera un diseño de layout deficiente impacta negativamente en los costos operativos y en la productividad global de la empresa?

### 3. Estructura Organizacional: Organización y administración del proyecto

- **Pregunta 3.1:** ¿Cuáles son las características, ventajas y desventajas de las estructuras organizacionales funcional, matricial y por proyecto?
- **Pregunta 3.2:** ¿En qué consisten los principios administrativos de unidad de mando, jerarquía, especialización y amplitud de control?
- **Pregunta 3.3:** ¿Cuál es la función del Manual de Organización y Funciones (MOF) y de las fichas de cargo en la administración del proyecto?
- **Pregunta 3.4:** ¿Cómo se estructura una Matriz RACI y qué significan las siglas R, A, C e I en la asignación de responsabilidades?
- **Pregunta 3.5:** ¿Qué diferencia existe entre la organización formal y la organización informal, y cómo afecta esta última la ejecución del proyecto?

### 4. Aspecto legal del proyecto. Efectos económicos del estudio legal

- **Pregunta 4.1:** ¿Cuáles son las principales leyes y reglamentos peruanos (RNE, Ley N.° 29090, Ley N.° 28611, Ley N.° 29783) que condicionan la viabilidad legal de un proyecto?
- **Pregunta 4.2:** ¿Qué impacto económico generan la falta de saneamiento físico-legal de los terrenos y la incompatibilidad de la zonificación municipal?
- **Pregunta 4.3:** ¿Por qué las exigencias sanitarias de DIGESA/SENASA representan un costo de cumplimiento obligatorio en proyectos de alimentos y bebidas?
- **Pregunta 4.4:** ¿Cuáles son los beneficios económicos que aporta el cumplimiento regulatorio a la sostenibilidad financiera y reputación de la empresa?
- **Pregunta 4.5:** ¿Qué costos directos e indirectos enfrenta un proyecto si incurre en litigios, controversias contractuales o sanciones administrativas?

### 5. El impacto ambiental del proyecto: Estudio del impacto ambiental

- **Pregunta 5.1:** ¿Cómo se definen las tres categorías de evaluación ambiental en el Perú: DIA, EIAsd y EIAd?
- **Pregunta 5.2:** ¿Cuáles son las etapas del procedimiento formal para la revisión y aprobación de un Estudio de Impacto Ambiental ante la autoridad competente?
- **Pregunta 5.3:** ¿En qué se diferencian las medidas de mitigación ambientales preventivas, correctivas y compensatorias?
- **Pregunta 5.4:** ¿De qué manera la integración oportuna de la variable ambiental transforma un requisito regulatorio en una ventaja competitiva?
- **Pregunta 5.5:** ¿Qué consecuencias operativas y económicas sufre un proyecto al omitir la evaluación de impactos sobre el uso de suelo, agua y energía?

### 6. Evaluación del impacto ambiental. Alcance del estudio del impacto ambiental

- **Pregunta 6.1:** ¿Qué es la Línea Base Ambiental y por qué es fundamental para medir las alteraciones causadas por el proyecto?
- **Pregunta 6.2:** ¿Cómo se definen y delimitan los límites espaciales (Área de Influencia Directa e Indirecta) y temporales de un EIA?
- **Pregunta 6.3:** ¿Cuáles son los componentes clave que deben estructurarse dentro de una matriz de Plan de Monitoreo Ambiental (indicadores, frecuencia, responsables)?
- **Pregunta 6.4:** ¿Por qué la evaluación de alternativas tecnológicas y de localización es un paso previo indispensable para reducir el alcance de los impactos negativos?
- **Pregunta 6.5:** ¿Qué riesgos económicos, legales y sociales comprometen la viabilidad de un proyecto si se define de forma incorrecta el alcance del estudio ambiental?

### 7. Costos del proyecto: Costo fijo, costo variable y costo total. Estimar costos (costos de inversión y costos de operación)

- **Pregunta 7.1:** ¿Cuál es la definición conceptual de Costo Fijo y Costo Variable, y qué ejemplos aplican a una empresa productiva?
- **Pregunta 7.2:** ¿Qué representa el Margen de Contribución Unitario y cómo se calcula matemáticamente?
- **Pregunta 7.3:** ¿Cuál es la fórmula matemática para calcular el Punto de Equilibrio en Unidades Físicas (Q_E)?
- **Pregunta 7.4:** ¿Cómo se calcula el Punto de Equilibrio en Ventas Monetarias (PE_S/) utilizando el margen de contribución porcentual?
- **Pregunta 7.5:** ¿De qué manera el análisis del Punto de Equilibrio apoya la toma de decisiones estratégicas ante variaciones en el precio o aumentos en los costos fijos?

### 8. Costos del proyecto: Costo fijo, costo variable y costo total

- **Pregunta 8.1:** ¿En qué se diferencian fundamentalmente los Costos de Inversión Inicial de los Costos de Operación?
- **Pregunta 8.2:** ¿Cómo se subdivide la Inversión Inicial entre Activos Tangibles, Activos Intangibles y Capital de Trabajo?
- **Pregunta 8.3:** ¿Cómo se proyectan los costos operativos a lo largo del tiempo considerando la capacidad instalada y la negociación con proveedores?
- **Pregunta 8.4:** ¿Cuál es la diferencia conceptual y matemática entre la aplicación de la Tasa de Interés Simple y la Tasa de Interés Compuesto?
- **Pregunta 8.5:** ¿De qué manera el costo del financiamiento bancario y la Tasa Efectiva Anual (TEA) afectan la liquidez y la rentabilidad neta del proyecto?

---

*Pie de página del documento original: «Elaborado usando QWEN IA y Gemini Notebook. Adecuación propia».*
