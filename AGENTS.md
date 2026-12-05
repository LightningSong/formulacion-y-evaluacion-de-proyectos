# Instrucciones para trabajar en el proyecto Taller KAISEN

Para empezar sin historial de conversación, leer el [contexto y la ruta por tipo de encargo](readme.md).

Este proyecto académico pertenece al curso Formulación y Evaluación de Proyectos. Desarrolla la implementación de un taller de diseño y producción de sofás cama multifuncionales en Villa El Salvador, Lima, Perú. El trabajo culmina en cuatro documentos relacionados entre sí, APF1, APF2, APF3 y FINAL. Cada entrega tiene una rúbrica propia y se construye con los temas de las semanas correspondientes.

## Lectura inicial y autoridad de las fuentes

1. Identificar el APF y su versión aplicable en el [README](readme.md). Para integrar FINAL, partir de los APF y sus controles de correcciones.
2. Identificar la entrega solicitada y leer sus indicaciones, su rúbrica completa y las clases de su unidad. Buscar primero la teoría en `clases/semana N/`, leer el contexto y los ejemplos pertinentes y recurrir a fuentes externas originales cuando falte información o se requiera verificación vigente. La rúbrica determina el contenido y los criterios de evaluación de cada entrega.
3. Revisar el archivo vigente en `entregables/` y su control de correcciones en `revisiones/`, cuando exista. Comprobar el estado real de los archivos al comenzar cada sesión.
4. Aplicar las instrucciones actuales del usuario al trabajo solicitado. Esta guía conserva el contexto entre sesiones y debe actualizarse cuando el usuario cambie el modo de trabajo.

## Sustento académico

Para cada cifra, identificar el supuesto o la fórmula, la unidad, el período y la tabla del APF donde se desarrolla. Los controles de revisión explican cambios entre versiones. En el informe, respaldar las afirmaciones externas con sus fuentes originales y reservar la trazabilidad editorial para los controles internos.

## Entregas y clases

| Entrega | Semanas | Contenido principal | Peso del curso | Indicaciones y rúbrica |
| --- | --- | --- | --- | --- |
| APF1 | 1–5 | Definición, alcance, estudio de mercado, tamaño y localización | 20 % | [Rúbrica APF1](<clases/semana 5/APF1_Indicaciones_y_Rubrica.md>) |
| APF2 | 6–10 | Proceso productivo, DOP/DAP, layout, organización, aspectos legales y ambientales, costos y equilibrio | 20 % | [Rúbrica APF2](<clases/semana 10/APF2_Indicaciones_y_Rubrica.md>) |
| APF3 | 11–14 y sesión 29 de la semana 15 | Inversiones, capital de trabajo, ingresos y egresos, flujos, tasa de descuento y evaluación económica y financiera (incluye escenario adverso) | 20 % | [Rúbrica base](<clases/semana 15/APF3_Indicaciones_y_Rubrica.md>) · [Guía actualizada](<clases/semana 15/Guia_Desarrollo_APF3_Actualizada.md>) |
| FINAL / PROY | 16–18 | Informe gerencial integrado (≤20 págs. Arial 11), ranking, Monte Carlo e implementación del plan de riesgos + defensa escrita | 40 % | [Rúbrica FINAL](<clases/semana 18/PROY_Proyecto_Final_Indicaciones_y_Rubrica.md>) · [Guía Gerencial y Defensa](<clases/semana 18/Guia_Informe_Final_y_Rubrica.md>) |

Cada rúbrica tiene un máximo de 20 puntos. Leer también sus precisiones de estructura, anexos y sustentación. Ceñir cada entregable estrictamente a los temas de sus semanas y a los criterios de su rúbrica, sin agregar secciones innecesarias ni adelantar análisis que correspondan a entregas posteriores. La guía actualizada del APF2 exige desarrollar sus cuatro bloques técnicos (ingeniería, organización/legal, ambiental y costos/punto de equilibrio) y reserva flujos de caja, VAN, TIR y sensibilidad para APF3. Mantener el desarrollo de cada entrega alineado con sus indicaciones.

## Organización de la carpeta y formato

Al producir un Word que integre avances anteriores, reutilizar directamente las figuras, tablas y diagramas vigentes del Word de origen. Seguir el [procedimiento de reutilización](readme.md#reutilizar-recursos-al-preparar-un-word) para localizarlos, incorporarlos y verificar el resultado.

Desarrollar y revisar cada entrega en su `.md` de `entregables/`. La instrucción **«mandar los cambios a producción»** autoriza convertir los cambios revisados a Word y verificar el `.docx` resultante. Los Word de los APF se guardan en `entregables/APF Word/`. El Markdown de APF3 incorpora la versión calificada del Word desde el 4 de diciembre de 2026. Continuar según el [flujo de edición](readme.md).

| Ubicación | Uso |
| --- | --- |
| `readme.md`, `CLAUDE.md`, `GEMINI.md` | Entrada rápida y punteros universales de arranque para cualquier harness o agente |
| `clases/ESTADO_PORTAL_UTP.md` | Registro verificado de UTP+class al 4 de diciembre de 2026 (notas, anuncios, foros, cambios) |
| `clases/semana 1/` a `clases/semana 18/` | Material del curso, casos, indicaciones y rúbricas actualizadas |
| `entregables/` | Documentos académicos vigentes |
| `entregables/APF Word/` | Versiones Word vigentes de APF1, APF2 y APF3, reunidas por solicitud del usuario |
| `entregables/figuras/` | Tres PNG y un SVG oficiales del APF2: DOP, DAP, layout y punto de equilibrio |
| `entregables/figuras/originales sin usar/` | Cuatro imágenes antiguas conservadas únicamente como referencia de diseño |
| `revisiones/` | Auditorías, controles de correcciones y preparación de la sustentación |
| `revisiones/PENDIENTES_VIGENTES.md` | Registro consolidado de pendientes y condiciones de cierre |
| `revisiones/validacion_docx/` | Pruebas reproducibles y resultados de la auditoría conjunta |
| `revisiones/respaldo/` | Versiones anteriores y documentos originales conservados |

Los Markdown de los APF son archivos internos para el equipo que desarrolla el proyecto. Los Word de `entregables/APF Word/` son los informes que leerán el profesor y los compañeros de clase. Cada Word debe entenderse por sí solo y presentar el problema, los supuestos, el análisis, las fuentes y las conclusiones en lenguaje académico. Las instrucciones de edición, rutas de archivos y controles de revisión quedan en la documentación interna. Al actualizar un Word, conservar las cifras y limitaciones académicas acordadas y seguir el modelo visual del usuario. Los índices llevan texto negro, sin subrayado, puntos de relleno ni números de página a la derecha.

El 13 de noviembre de 2026 el usuario solicitó expresamente convertir APF3 a `.docx` usando `ejemplo de diseño de proyecto.docx` como referencia visual y amplió luego la conversión a APF1 y APF2. Por su instrucción posterior los tres Word se reúnen en `entregables/APF Word/`: [APF1](<entregables/APF Word/APF1_Avance_Proyecto_Final_1.docx>), 21 páginas; [APF2](<entregables/APF Word/APF2_Avance_Proyecto_Final_2.docx>), 48 páginas; [APF3](<entregables/APF Word/APF3_Avance_Proyecto_Final_3.docx>), 25 páginas después de completar el beneficio/costo financiero sobre la fuente con escenario adverso del usuario. Se retiraron las tres subcarpetas anteriores al quedar vacías.

El contenido académico y los archivos Word se conservaron íntegros durante el traslado. Los tres Word vigentes tienen índice automático. La auditoría conjunta distingue integridad de conversión, aritmética y cumplimiento académico; consultar su resultado antes de declarar cierre completo. El [readme.md](readme.md) resume el proyecto y la ruta de lectura para cualquier harness o LLM.

El 15 de noviembre de 2026 el usuario aclaró que la edición debía aplicarse a `APF3_Avance_Proyecto_Final_3_escenario_adverso.docx`, trabajado fuera del proyecto. Esa fuente incorpora un escenario adverso integrado y una mitigación técnica y comercial. Se editó ese archivo y se sincronizó el Word del proyecto. La entrega incluye resumen ejecutivo de 156 palabras, 32 tablas, tres figuras y cuatro anexos técnicos A–D. Los anexos B y C de esta fuente contienen cálculos que se conservan. El [control del APF3](revisiones/CONTROL_CORRECCIONES_APF3.md) registra la fuente, las huellas y la validación. El Markdown anterior y su material de preparación se conservan en el [respaldo previo a la conciliación](revisiones/respaldo/APF3_pre_conciliacion_markdown_20261204.md). Para continuar el escenario integrado, consultar el Word vigente y el [respaldo de la fuente del usuario](revisiones/respaldo/APF3_escenario_adverso_original_usuario_20261115.docx).

En el ajuste posterior autorizado se completaron los C/B financieros anuales de las tablas 23 y 25 con 1.1500, 1.1493 y 0.9841. El anexo D contiene la reconstrucción de cobros, desembolsos e impuestos. Registra una diferencia de S/ 0.01 por redondeo frente al VAN publicado de la alternativa con TNA del 24%. Los indicadores de cada escenario tienen interpretación y las conclusiones explicitan sus condiciones de validación.

Editar la entrega vigente en su ubicación. Conservar el contenido válido del autor y limitar las modificaciones al pedido. Utilizar los respaldos para consultar antecedentes y recuperar información histórica. Mantener los enlaces internos relativos para que la carpeta pueda trasladarse.

## Antecedentes de la auditoría del 13 de noviembre de 2026

En ese corte se revisaron [APF1](entregables/APF1_Avance_Proyecto_Final_1.md), [APF2](entregables/APF2_Avance_Proyecto_Final_2.md) y [APF3](entregables/APF3_Avance_Proyecto_Final_3.md) junto con sus Word de entonces. Para el escenario integrado del APF3, la revisión posterior del 15 de noviembre se documenta arriba. La [auditoría conjunta del 13 de noviembre](revisiones/VALIDACION_FINAL_APF1_APF2_APF3.md) confirma la integridad de las conversiones y reproduce la aritmética del modelo declarado, pero registra observaciones de rúbrica, evidencia y coherencia. APF1 tiene cobertura documental de sus cuatro criterios, con límites de evidencia comercial y del predio. APF2 incorpora el SVG recibido. Siguen pendientes el mapa del predio, las proformas, el TUPA aplicable, la compatibilidad I2 y la validación del monitoreo y del pesaje. El equipo dejó APF3 preparado para la sustentación según ese corte. Documenta el tratamiento anual simplificado del impuesto y la diferencia entre la rampa base y el volumen constante del umbral. El registro exhaustivo y las condiciones para cerrar cada punto están en [PENDIENTES_VIGENTES.md](revisiones/PENDIENTES_VIGENTES.md). No presentar los tres documentos como aprobados al 100% ni los únicos pendientes como trámites de implementación. Antes de pasar a producción el `.docx` y `.pdf` de `PROY`, comprobar [PROY_Proyecto_Final.md](entregables/PROY_Proyecto_Final.md) y su [control vigente](revisiones/CONTROL_CORRECCIONES_PROY.md).

Consultar el [control vigente de correcciones del APF1](revisiones/CONTROL_CORRECCIONES_APF1.md), el [control de creación y verificación del APF2](revisiones/CONTROL_CORRECCIONES_APF2.md) y el [control de creación y verificación del APF3](revisiones/CONTROL_CORRECCIONES_APF3.md) para conocer los cambios aplicados, el cotejo interno y las condiciones pendientes. La [revisión de cumplimiento anterior](revisiones/REVISION_CUMPLIMIENTO_APF1.md) conserva la auditoría histórica previa de APF1. La [guía de sustentación](revisiones/GUIA_SUSTENTACION_APF1.md) apoya la preparación del equipo.

Las notas 15/20 del APF1 y 9/20 del APF2 que aparecen en la plataforma corresponden a las entregas originales calificadas (`2026-09-11` y `2026-10-16`). Los archivos reconstruidos en `entregables/` consolidan el contenido técnico de esos avances y el APF3 con escenario adverso obtuvo `18.0/20` (`2026-11-21`). Evaluar los documentos vigentes mediante sus evidencias actuales y las observaciones registradas en `revisiones/`.

## Estado comprobado el 4 de diciembre de 2026 (Preparación para FINAL / PROY)

- **Sincronización del portal UTP+class:** Registrada en [ESTADO_PORTAL_UTP.md](clases/ESTADO_PORTAL_UTP.md). Incluye las notas oficiales acumuladas (`8.40` sobre el `60%`: `APF1 = 15/20`, `APF2 = 9/20`, `APF3 = 18/20`), la actualización de `SEM16_SES32_ForEvalProyectos.pdf` (`35` págs.), `SEM17_SES33_ForEvalProyectos.pdf` (`46` págs. + video Vimeo de caso integrador) y la nueva guía de Semana 18 / Anuncio #1 (`GUIA INFORME FINAL Y RUBRICA.pdf`, `2026-12-04`).
- **Estado de preparación del entregable `FINAL / PROY` (`40%`, tarea `AC-S18-PROY`):** [PROY_Proyecto_Final.md](entregables/PROY_Proyecto_Final.md) ya se encuentra redactado, auditado estilométrica y técnicamente (`N = 10,000` corridas Monte Carlo en [simular_montecarlo_proy.py](revisiones/validacion_docx/simular_montecarlo_proy.py)) y documentado en [CONTROL_CORRECCIONES_PROY.md](revisiones/CONTROL_CORRECCIONES_PROY.md), a la espera de autorización para generar Word/PDF.
  1. **Plazo y entrega:** Vence el **miércoles 9 de diciembre de 2026 a las 13:00 p.m.** (`2` intentos, califica el último, máx. `500 MB`); la guía indica subir el PDF **un día antes** de la presentación presencial.
  2. **Formato obligatorio:** Word convertido a **PDF**, **máximo 20 páginas**, fuente **Arial 11**, enfoque ejecutivo *"Vender el Proyecto"* y estructura de 7 partes (Carátula, Índice, Introducción, Cuerpo de 6 criterios, Conclusiones, Recomendaciones, Bibliografía APA y Anexos). Ver [Guia_Informe_Final_y_Rubrica.md](<clases/semana 18/Guia_Informe_Final_y_Rubrica.md>).
  3. **Fuente financiera vigente y alcance técnico:** Tomar como referencia numérica de los Criterios 4–5 el [Word vigente de APF3](<entregables/APF Word/APF3_Avance_Proyecto_Final_3.docx>) (base, adverso y mitigación) junto con los Criterios 1–3 de APF1 y APF2. Incorporar para el Criterio 6 (`3 pts.`) el plan de riesgos completo (ISO 31000 / PMBOK, 5 pasos) y simulación **Monte Carlo ($\ge 1{,}000$ iteraciones)** con análisis e **implementación** de respuestas/contingencias.
  4. **Defensa escrita en vivo (sin diapositivas):** $6$ rondas $\times$ $10$ minutos (1 criterio por ronda), representante elegido al azar en el momento sin repetir hasta que salgan todos, **sin informe, apuntes, celular ni IA**. Todo el equipo debe dominar íntegramente los 6 criterios y sus cifras.
  5. **Integridad documental:** Mantener la trazabilidad editorial en revisiones; no inventar comprobantes para los pendientes abiertos de [PENDIENTES_VIGENTES.md](revisiones/PENDIENTES_VIGENTES.md) (tratarlos como limitaciones/condiciones previas de implementación y riesgos mitigables).


## Uso de datos, cálculos y evidencia

- Registrar en el control interno de revisión el archivo, la sección o tabla y el escenario que sustentan cada parámetro revisado. Para cifras derivadas, mostrar la fórmula, los datos de entrada, las unidades, el período y el redondeo relevante.
- Mantener coherentes las cantidades entre texto, tablas, anexos y entregas. Distinguir importes con y sin IGV, valores mensuales y anuales, costos unitarios y totales, capacidad y producción objetivo, y tiempos transcurridos y horas-persona.
- Conservar la naturaleza de cada cifra. Presentar los presupuestos y las proyecciones de preinversión como hipótesis adoptadas. Identificar las encuestas propuestas, las observaciones documentales y las mediciones efectivamente realizadas según la evidencia disponible.
- Contrastar entre las entregas correspondientes los atributos del producto, la dotación, los equipos, las áreas, los costos, las ventas y las demás decisiones de KAISEN. Cuando falte un dato, revisar las fuentes disponibles y señalar la carencia que afecte el resultado.
- Usar fuentes externas verificables para respaldar investigación o contexto. Citar la fuente y su fecha de consulta cuando corresponda. Registrar explícitamente cualquier supuesto metodológico necesario para aplicar un método, como los pesos de una comparación.
- Comprobar las operaciones y las unidades de todos los valores utilizados. Ante una discrepancia, localizar su origen y documentar su efecto antes de extenderla a otras tablas.

## Cotejo inicial y revisión de decisiones

Contrastar los supuestos de mercado del APF1 con la capacidad y los costos del APF2 y con los flujos del APF3. Si hay diferencias, consultar el control de la entrega y documentar su origen antes de trasladar cifras al FINAL.

Cuando el trabajo autorizado cambie una decisión del proyecto, justificarla y recalcular sus dependencias en las entregas afectadas. Registrar el razonamiento en los controles internos cuando corresponda. La redacción académica debe presentar la configuración de la empresa y el análisis resultante de forma autónoma.

El APF1 modela la carpintería con 420 minutos-persona agregados por sofá, 210 por carpintero, trabajo paralelo sobre unidades distintas y dos mesas de armado. El APF1 utiliza esta configuración, 57 sofás mensuales nominales y equilibrio contable de 29 unidades. El rendimiento efectivo se contrastará durante la implementación. Las referencias a una ambigüedad aún pendiente y al equilibrio de 27 en respaldos corresponden a versiones anteriores. Consultar el control vigente para continuar desde la revisión más reciente.

## Revisión antes de cerrar una entrega

1. Contrastar cada criterio de máxima puntuación de la rúbrica con una sección, tabla, cálculo o anexo concreto. Corregir las brechas detectadas dentro del alcance solicitado.
2. Revisar la estructura requerida, las referencias utilizadas, los enlaces, la numeración y la correspondencia entre conclusiones y resultados.
3. Recalcular totales y cifras derivadas. Verificar los fundamentos expuestos en el informe y la consistencia con las otras entregas existentes.
4. Registrar en el control correspondiente las correcciones relevantes, las comprobaciones realizadas y las condiciones que sigan pendientes. Registrar en el README las nuevas entregas o los cambios del flujo de trabajo y mantener estas instrucciones coherentes con él.
5. Informar al usuario del resultado concreto y de cualquier punto pendiente que afecte al cierre. La meta es cubrir el estándar máximo de la rúbrica. La nota oficial y la sustentación corresponden a la evaluación docente y al desempeño del equipo.

## Context7 para consultas técnicas

Usar Context7 MCP para obtener documentación actual cuando la consulta trate sobre una biblioteca, framework, SDK, API, herramienta CLI o servicio en la nube. Esto incluye sintaxis, configuración, migraciones, errores específicos y puesta en marcha.

1. Empezar con `resolve-library-id`, usando el nombre de la biblioteca y la pregunta, salvo que el usuario proporcione un identificador exacto con formato `/org/project`.
2. Elegir la coincidencia por nombre, relevancia, cantidad de ejemplos, reputación de la fuente y puntuación. Buscar con otro nombre o consulta si hace falta y usar una versión específica cuando el usuario la indique.
3. Ejecutar `query-docs` con el identificador elegido y la pregunta completa.
4. Basar la respuesta técnica en la documentación obtenida. Preferir Context7 a la búsqueda web para documentación de bibliotecas.

Aplicar este procedimiento a las consultas técnicas indicadas. Las revisiones académicas del proyecto, la lógica de negocio, los conceptos generales de programación y los scripts escritos desde cero pueden resolverse con sus fuentes y herramientas pertinentes.
