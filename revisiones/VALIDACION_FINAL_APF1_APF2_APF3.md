# Validación conjunta de APF1 APF2 y APF3 en Word

**Cierre posterior para la sustentación.** El APF2 incorpora el SVG recibido y el APF3 está cerrado en el alcance de la Unidad 3. Para las comprobaciones vigentes consultar el [resultado actual](validacion_docx/resultado_validacion.json) y el [estado de observaciones](PENDIENTES_VIGENTES.md). Las matrices que siguen documentan la auditoría anterior.

**Actualización posterior a la auditoría:** APF2 sustituyó el layout y corrigió el rótulo de tapizado en las figuras DOP y DAP. T1 quedó cerrado documentalmente y T2 conserva el pendiente de acreditar el pesaje. Las comparaciones, huellas y hallazgos de esta auditoría corresponden a los archivos anteriores al reemplazo. Véanse el [control APF2](CONTROL_CORRECCIONES_APF2.md) y el [registro vigente](PENDIENTES_VIGENTES.md).

**Fecha:** 13 de noviembre de 2026. **Carpeta auditada:** `entregables/APF Word/`. **Resultado:** integridad de los tres Word confirmada y aritmética del modelo declarado reproducida; **cumplimiento académico completo todavía no acreditado**. APF1 desarrolla sus cuatro criterios con límites de evidencia; APF2 conserva brechas de la guía ampliada y coherencia gráfica; APF3 tiene contradicciones de redacción y supuestos metodológicos que deben precisarse. No se asigna una nota: la sustentación y la evaluación oficial requieren al docente y al equipo.

El encargo fue organizar, documentar y validar. Se conservaron los Markdown académicos, los tres Word y las figuras oficiales sin cambios de contenido. Los hallazgos quedan registrados para su corrección; no se marcaron como resueltos por el hecho de ejecutar pruebas.

## 1. Fuentes y método de revisión

Se consultaron primero las consignas, rúbricas y clases locales. La revisión usó:

| Entrega | Fuente de evaluación | Teoría local cotejada |
| --- | --- | --- |
| APF1 | [Rúbrica semana 5](<../clases/semana 5/APF1_Indicaciones_y_Rubrica.md>) | S05 de mercado/marketing (§§4 y 6); S07 de tamaño; S09 de localización (§2), dentro de semanas 3–5. |
| APF2 | [Rúbrica base y actualizada](<../clases/semana 10/APF2_Indicaciones_y_Rubrica.md>) y [guía ampliada completa](<../clases/semana 10/Guia_Desarrollo_APF2.md>) | S11 proceso/DOP (§§3–4), S12 DAP/layout (§§2–3), S16 ambiente/alcance (§§3–7) y S17 costos/PE (§§3–5), semanas 6, 8 y 9; MOF/RACI contrastados con los requisitos de la guía de semana 10. |
| APF3 | [Rúbrica semana 15](<../clases/semana 15/APF3_Indicaciones_y_Rubrica.md>) y [sesión 29](<../clases/semana 15/S15_S29_Preparacion_Avance_03.md>) | S21 inversión, S22 CT/preoperativos (§§5–6), S26 flujos/descuento (§§3–4) y S28 C/B/PRI (§3), semanas 11, 13 y 14. |

El cotejo interno de arranque utilizó la Biblia Maestra auditada, §§0.1, 1–3 y 5–8. No se trasladaron sus menciones a los informes. Se conservó la diferencia ya justificada del APF3 por depreciación deducible, documentada en [su control, §1](CONTROL_CORRECCIONES_APF3.md). Las pruebas recalculan desde los valores de los Word; repetir una cifra de la guía no cuenta como prueba de corrección.

La validación combina apertura y exportación con Microsoft Word en segundo plano, inspección del paquete OOXML, comparación con Markdown, decodificación y cotejo de imágenes, recálculo independiente, revisión de las 81 páginas renderizadas y matriz académica por criterio. La revisión visual previa a escala original se preserva: las 81 imágenes de la nueva exportación son idénticas píxel a píxel a las últimas páginas aprobadas, y se volvieron a recorrer las 81 páginas en láminas de tamaño original y las figuras técnicas originales por separado. Las imágenes y PDF de trabajo permanecen fuera de `entregables/`.

## 2. Resultado técnico reproducible

| Comprobación | APF1 | APF2 | APF3 |
| --- | ---: | ---: | ---: |
| Páginas exportadas y cotejadas | 20 | 40 | 21 |
| Tablas en Word | 23 | 29 | 13 |
| Párrafos académicos cotejados con Markdown | 94 | 154 | 105 |
| Celdas del cuerpo de tablas verificadas | 596 | 1,369 | 712* |
| Expresiones matemáticas nativas | 0 | 55 | 47 |
| Figuras del desarrollo, además del logotipo UTP | 0 | 6 | 2 |
| ZIP/XML, imágenes, relaciones, vínculos locales y anclas | Conforme | Conforme | Conforme |
| Documento idéntico antes/después del traslado | Sí | Sí | Sí |
| Campo TOC que incorpora nuevos títulos al actualizar | Sí | Sí | No; utiliza PAGEREF |

\* El APF3 contiene 12 tablas de origen; la prueba de liquidez se presenta en dos cuadros vinculados por mes. Una fila de promoción en el Markdown tiene cuatro celdas para cinco encabezados. El Word ya restituyó correctamente la columna de participación con un guion y colocó la explicación en la quinta columna: no hubo pérdida de contenido. El cotejo verifica las 711 celdas de origen más ese guion de presentación. El Markdown sigue requiriendo completar el separador de esa fila.

El script [validar_docx.py](validacion_docx/validar_docx.py) produjo [resultado_validacion.json](validacion_docx/resultado_validacion.json): **515 pruebas conformes, 3 advertencias y 2 fallos de coherencia textual**. El código de salida es `1` porque hay fallos abiertos. Estos conteos dependen del nivel de detalle de las pruebas; no son un porcentaje de cumplimiento de rúbrica. Los hallazgos de revisión humana y contraste de fuentes también forman parte del dictamen aunque no figuren como fallos programáticos.

Las tres advertencias automáticas son: interlineado del APF2 distinto de 1.5, fila incompleta en el Markdown del APF3 e índice PAGEREF del APF3. Los dos fallos son la descripción de OPEX del APF3 y la recomendación temporal de ventas incompatible con su rampa base.

Se reprodujeron las sumas de inversión, fijos, variables, planilla y mermas; DOP `1,122 min`, DAP `1,178 min`, `18 m` agregados, `1,148 min-persona` y `57 u/mes` nominales; las 36 cuotas del préstamo, los seis meses de liquidez, los flujos, el IR bajo la convención anual declarada, VAN, TIR, C/B y PRI interpolado donde corresponde. Las recuperaciones de cierre en los escenarios 30 y 31 u/mes requieren su interpretación temporal expresa; no se acepta el PRI interpolado como cobro anticipado de esas recuperaciones.

| Resultado del modelo reproducido | Valor |
| --- | --- |
| Inversión inicial / CT | S/ 156,798.66 / S/ 65,863.85 |
| Base, VAN / TIR | S/ 441,834.96 / 69.44% |
| Favorable, VAN / TIR, con CT adicional en A2 | S/ 694,923.45 / 115.22% |
| Desfavorable, VAN / TIR, con la convención actual de PAC | −S/ 27,897.08 / 5.96% |
| Umbral 31 u/mes sostenidas, VAN / TIR | S/ 18,369.65 / 15.90% |
| Efecto del préstamo con fechas mensuales | −S/ 1,438.09 de VAN |
| Mínimo del fondo de liquidez sin/con deuda | S/ 17,763.15 / S/ 14,607.96 |

Estos resultados validan las operaciones del escenario actual. El tratamiento de la caja tributaria y la evidencia económica siguen sujetos a los puntos M1/M2 del registro de pendientes; no son una certificación de resultados reales.

## 3. Imágenes y gráficos

| Elemento del Word | Página verificada | Resultado de integridad y contenido |
| --- | ---: | --- |
| APF1: logotipo UTP | 1 | Íntegro. No se exige añadir DOP/DAP al APF1. |
| APF2: entradas, proceso y salidas | 5 | Valores coincidentes con el esquema fuente. El balance de 3,450 kg corresponde a las seis familias cuantificadas; precisar su alcance antes de usarlo como balance exhaustivo de todos los consumibles. |
| APF2: DOP | 7 | Símbolos, secuencia, convergencia, 10 operaciones, 3 inspecciones y una combinada correctos según la convención de clase. Totales reproducidos. Su mención a dos mesas de tapizado requiere conciliación con CAPEX. |
| APF2: DAP y matriz adyacente | 9–11 | Las 23 filas, exclusión de pedido/reprocesos y totales son coherentes. Los 18 m suman correctamente las distancias adoptadas; eso no demuestra que quepan así en el plano. |
| APF2: layout | 13 | Imagen nítida e íntegra, con 240 m² y dos estaciones de casco. **Observado:** correspondencia geométrica de recorridos y conciliación de mesas/balanza. Ver T1 y T2. |
| APF2: organigrama | 15 | Ocho cargos, dos subordinados directos de gerencia y cinco operarios bajo el jefe de planta; corresponde a la dotación y MOF/RACI. |
| APF2: punto de equilibrio | 32 | Ejes, rectas, CF S/ 30,531.05, CVU S/ 712.43, precio S/ 1,800 y cruce 28.0727 → 29 coherentes; pérdidas/ganancias de 28/29 unidades verificadas. |
| APF3: integración de cuatro bloques | 3 | Secuencia y cifras coincidentes con el desarrollo. |
| APF3: demanda y zonas de decisión | 15 | Valores concordantes con los escenarios actuales; el umbral depende de las hipótesis del modelo, incluida caja tributaria. |

Los cuatro PNG oficiales del APF2 están embebidos con exactamente los mismos píxeles que los archivos de `entregables/figuras/`; no se sustituyeron por las láminas antiguas. Se abrieron todas las imágenes embebidas y no hay imágenes ausentes ni enlaces de medios rotos. Las tablas y ecuaciones permanecen dentro de la página. Las láminas técnicas densas se apoyan en tablas de detalle legibles en el cuerpo; conviene usar sus PNG originales para ampliarlas durante la sustentación.

**Observación geométrica concreta:** al aplicar a la figura 4 la escala exterior de 20 m, el trayecto rojo de Act. 19 rotulado `2 m` ocupa aproximadamente `8.5 m` por sus segmentos dibujados. El rótulo `7 m` de Act. 8 tampoco se demuestra mediante cotas interiores de origen/destino. Las flechas pueden orientar el flujo, pero la afirmación de §1.5 «coherencia exacta» y «exactamente 7 m» requiere un plano acotado o una declaración explícita de esquema sin escala. No se modificaron los 18 m adoptados sin una nueva base técnica.

## 4. Correspondencia con las rúbricas

### APF1

| Criterio, máximo oficial | Evidencia actual y páginas | Dictamen documental |
| --- | --- | --- |
| Definición, 4 puntos | §§2.1–2.5, pp. 3–4: nombre, rasgos, clasificación, problema y justificación. | Desarrollado. |
| Alcance, 4 puntos | §§3.1–3.4, pp. 4–6: ocho variables y condiciones de ejecución. | Desarrollado. |
| Mercado, 6 puntos | §§4.1–4.6 y Anexo B, pp. 6–10 y 15–16: investigación documental, oferta, escenarios, FODA, 4P, responsables, presupuesto y control. | Componentes presentes. La demanda no está estimada mediante una base de compradores cuantificada: 30/40/50 son metas condicionadas y el cuestionario no está aplicado. No acredita por sí mismo el estándar máximo de evidencia. |
| Técnicos, 6 puntos | §§5.1–5.4, pp. 10–13: recursos, tamaño, factores y puntuación ponderada con fórmulas y pesos. | Método reproducible; A es un perfil presupuestado y B/C son anuncios no equivalentes, no tres predios habilitados. La selección operativa queda condicionada. |

La extensión de 10 páginas es **sugerida**, no un límite obligatorio. El Word tiene 20 páginas totales, incluidos portada, índice y anexos; no se declara incumplimiento por ese número. Falta reforzar la trazabilidad original de afirmaciones normativas/laborales y presentación APA según F3. El APF1 es documentalmente completo en estructura, con validación comercial y de local pendiente; no equivale a viabilidad real acreditada.

### APF2, rúbrica base

| Criterio, máximo oficial | Evidencia actual y páginas | Dictamen documental |
| --- | --- | --- |
| Ingeniería, 5 puntos | §§1.1–1.5, pp. 4–14; proceso, DOP, DAP, carga y layout. | Los cuatro elementos están presentes. T1/T2 impiden confirmar coherencia total entre plano, recorridos y activos. |
| Organización y legal, 5 puntos | §§2.1–2.5, pp. 14–19; tipo, organigrama, MOF, RACI, planilla y efectos legales en soles/días. | Desarrollado; las tarifas/costos y el predio mantienen las condiciones de campo, y deben precisarse atribuciones normativas. |
| Ambiente, 5 puntos | §§3.1–3.6, pp. 19–25; alcance, categorización, balance, impactos, PMA, monitoreo y tres ODS. | Componentes presentes. Mapa/foto obligatorio ausente, línea base no acreditada para una parcela, DIA pendiente de determinar y monitoreo sin presupuesto identificable. |
| Costos, 5 puntos | §§4.1–4.4, pp. 25–33; inversión, CF/CV/CT, operación, proyección y PE gráfico. | Aritmética conforme. Faltan respaldos comerciales completos y conciliación de recursos/promesas ambientales. |

### APF2, guía actualizada

| Dimensión, máximo oficial | Dictamen |
| --- | --- |
| Formato/estructura, 4 puntos escritos | Portada, índice TOC, resumen introductorio, cuatro bloques, conclusiones, referencias y más de 10 páginas de contenido presentes. **Interlineado distinto de 1.5**: se heredó `259/240 ≈ 1.0792` del ejemplo. Cuerpo Arial 11; tablas con tamaños menores por el diseño aprobado. Referencias APA necesitan revisión. F1/F3 abiertos. |
| Técnica/coherencia, 4 puntos escritos | Cobertura amplia con brechas T1/T2/E1/E2/E3/E4. No se certifica máxima puntuación. No se desarrollan VAN/TIR, flujos ni sensibilidad de APF3; sus menciones delimitan el alcance. |
| Dominio, 4 puntos orales | No evaluable con archivos. |
| Respuestas/defensa, 4 puntos orales | No evaluable con archivos. |
| Protocolo/tiempo/participación, 4 puntos orales | No evaluable con archivos. |

La modalidad actualizada separa **8 puntos escritos y 12 orales**. No corresponde sumar una nota de 20 puntos basándose solo en el Word ni aplicar las notas históricas a esta versión.

### APF3

| Criterio, máximo oficial | Evidencia actual y páginas | Dictamen documental |
| --- | --- | --- |
| Inversión, 5 puntos | §§1.1–1.3, pp. 4–8; tangibles, intangibles/preoperativos, CT y liquidez. | Cuatro componentes presentes y conciliados. La atribución de «seis categorías de S22» no es literal: requiere tabla de correspondencia/adaptación, P3. |
| Estimación económica, 5 puntos | §§2.1–2.3, pp. 8–10; operación/inversión, ingresos/egresos, proyección e IR. | Cobertura presente; **contradicción OPEX** de §2.1, P1, y tratamiento PAC por precisar, M1. |
| Flujos y descuento, 5 puntos | §§3.1–3.3, pp. 10–12 y cronograma pp. 17–18; FCE, FFN, FCF, COK/WACC. | Cálculos reproducidos. COK 12% es un supuesto; WACC referencial no acredita calibración de mercado. Precisar TEA/TCEA y base real/nominal, M2. |
| VAN/TIR/C/B/PRI, 5 puntos | §§4.1–4.3, pp. 13–16 y Anexo A.2, pp. 18–19. | Instrumentos aplicados y reproducidos según el modelo. La decisión de superar 31 desde S2 de A1 contradice la rampa base, P2; el umbral no es universal. |

El APF3 tiene la cobertura de los cuatro bloques. Sus operaciones actuales son coherentes con sus entradas numéricas; las discrepancias textuales y supuestos no permiten dar un cierre incondicional. El índice PAGEREF es utilizable, aunque no es TOC regenerable; la rúbrica del APF3 no lo tipifica como criterio separado.

## 5. Observaciones nuevas y límites del modelo

Los identificadores y condiciones de solución se mantienen en [PENDIENTES_VIGENTES.md](PENDIENTES_VIGENTES.md). Se destacan:

- **T1/T2:** conciliar recorridos a escala y el inventario. El CAPEX distribuye seis mesas con una de tapizado y una de emblanque; el DOP/DAP y el layout muestran dos de tapizado. La balanza de 150 kg aparece en el plano, el DOP y el monitoreo, pero no tiene partida identificada en CAPEX ni sustento de cesión/servicio. Esto requiere decidir y recalcular dependencias si hay inversión adicional.
- **E1/E2/E3/E4:** siguen faltando mapa/foto, soportes comerciales/TUPA y constatación I2. También deben acreditarse la línea base, el instrumento ambiental aplicable y el costo/factibilidad de las mediciones y controles prometidos. Las obligaciones ambientales no se consideran satisfechas solo por sumar 394.2 kg.
- **P1:** en APF3 §2.1, p. 8, el texto enumera destajo, flete de entrega y comisión de S/ 45 (2.5%), mientras APF2 fija S/ 50, garantía S/ 25 e incobrabilidad S/ 18 y deja el flete al cliente. El párrafo también vuelve a agrupar Vida Ley/SCTR ya incluidos en planilla. Rehacer su descripción por partidas antes de afirmar concordancia plena; las tablas de flujos sí usan CVU S/ 712.43 y CF S/ 30,242.35.
- **P2/P3:** APF3 §4.3, p. 16, introduce una meta temporal que no está en la rampa; §1.2 atribuye a S22 seis categorías que son una reorganización propia. La S22 enumera estudios, permisos, capacitación, marketing, instalaciones y gastos financieros. Se requiere correspondencia explícita y «no aplica» en financieros para el caso 100% propio, manteniendo el total sin duplicar partidas.
- **F1/F2/F3:** interlineado de APF2, índice PAGEREF/fila Markdown del APF3 y referencias/citas originales necesitan cierre editorial.

**M1, caja tributaria.** El modelo reproduce `IR caja = máximo(PAC anual, IR causado − crédito anterior)`. Es una convención simplificada; en los escenarios 30/31 u/mes acumula saldos sin usarlos durante el horizonte. SUNAT prevé compensación de saldos acreditados contra pagos a cuenta bajo condiciones y fechas de declaración; por tanto, no se puede tratar el 1% bruto anual como salida inevitable en todos los años. Debe fijarse calendario, compensaciones y saldo terminal y recalcular escenarios, umbral y escudos si se adopta esa alternativa. No se presume una devolución inmediata. Fuente original consultada: [Reglamento LIR, capítulo XI, artículo 55](https://www.sunat.gob.pe/legislacion/renta/regla/cap11.pdf) y [Informe SUNAT 083-2019](https://www.sunat.gob.pe/legislacion/oficios/2019/informe-oficios/i083-2019-7T0000.pdf), 13/11/2026.

**M2, tasas.** La conversión TNA 18% → TEA 19.56% y la cuota son correctas. TEA es interés efectivo; el costo total de crédito requiere considerar TCEA y cargos. El supuesto académico debe declarar ausencia de cargos y aclarar si la tasa se interpreta en moneda constante o se convierte desde nominal. El COK 12% debe mantenerse como hipótesis hasta contar con fundamento verificable; los resultados WACC no lo convierten en una tasa observada. Fuente original consultada: [SBS, Aprende sobre créditos](https://www.sbs.gob.pe/usuarios/aprende-con-la-sbs/aprende-sobre-creditos), 13/11/2026.

**E4, instrumento ambiental.** Las clases explican DIA/EIAsd/EIAd, pero eso no acredita la clasificación de una parcela. PRODUCE identifica disposiciones técnicas para CIIU 3100 y actividades con distintas obligaciones de instrumentos ambientales. Se requiere verificar la aplicabilidad al proyecto antes de escribir «le corresponde DIA» como conclusión normativa. Fuente original consultada mediante el resultado indexado oficial: [PRODUCE, preguntas frecuentes del sector MYPE e Industria](https://www.gob.pe/institucion/produce/pages/81230-preguntas-frecuentes-del-sector-mype-e-industria), 13/11/2026; la apertura directa devolvió 418. [R.M. 147-2023-PRODUCE](https://busquedas.elperuano.pe/dispositivo/NL/2171349-1) identifica las DTA; no se afirma una exoneración específica para KAISEN. El PDF del Anexo 9 devolvió 403 y no se presenta como leído íntegramente.

El ajuste de depreciación del APF3 se contrastó con [Reglamento LIR, capítulo VI, artículo 22](https://www.sunat.gob.pe/legislacion/renta/regla/cap6.pdf), pp. 25–26 del PDF, consultado el 13/11/2026. No se verificaron por este medio permisos, proformas, capacidad real de extractores, sonometrías ni aplicación efectiva del régimen laboral a una empresa constituida.

## 6. Organización aplicada y vigencia del cierre

Los tres `.docx` se trasladaron a `entregables/APF Word/` verificando SHA-256 antes y después. Las carpetas `APF1_Word`, `APF2_Word` y `APF3_Word` se retiraron solo tras comprobar que estaban vacías. Las cuatro referencias antiguas de diseño se trasladaron a `entregables/figuras/originales sin usar/` sin alterar sus bytes. Los cuatro PNG enlazados por APF2 permanecen en su lugar. Las referencias internas de documentación se actualizan a las nuevas rutas; los enlaces de los Word siguen siendo válidos porque conservan la misma profundidad.

| Documento | SHA-256 conservado |
| --- | --- |
| APF1 Word | `df9a339ea424eeb1677e21592d03caa3287cbbd71a65b272bf538682d160bb7f` |
| APF2 Word | `f69dc24101bdd4e9dcb41f1ef351926d1abfc327a0ab983793f2679131b4928b` |
| APF3 Word | `e816651257f7d01429de7209b839173fe4d76ae610c324d2df891136f9c1debb` |

El resultado de esta auditoría prevalece para interpretar los cierres técnicos anteriores: aquellos verificaban conversiones y cálculos concretos; esta revisión también evalúa evidencia, sentido de los textos y correspondencia con clases y rúbrica. Queda actualizado el registro de pendientes y los tres controles. La comprobación de organización verifica tres Word, cuatro PNG oficiales, cuatro referencias archivadas, ausencia de las carpetas antiguas y enlaces locales de la documentación activa sin destinos rotos. No se modificaron supuestos ni resultados académicos para ocultar observaciones o producir un test totalmente verde.

## Actualización editorial y validación del 15 de noviembre de 2026

El [control vigente de APF3](CONTROL_CORRECCIONES_APF3.md) registra la edición autorizada para el profesor y la clase. El Word tiene 18 páginas, resumen ejecutivo de 154 palabras, títulos abreviados y explicaciones simplificadas. Conserva el anexo A. Los anexos B y C de preparación del equipo siguen disponibles en el Markdown interno.

La revisión actual reproduce los cálculos del modelo y compara las 12 tablas técnicas, las 47 ecuaciones y las tres imágenes con el [respaldo anterior a la edición](respaldo/APF3_Avance_Proyecto_Final_3_pre_edicion_20261115.docx). La correspondencia de las redacciones se documenta en [el registro editorial](validacion_docx/apf3_edicion_editorial.json). Se revisaron visualmente las 18 páginas, incluido el índice negro, sin subrayado, relleno ni paginación a la derecha. La validación conjunta produjo **528 comprobaciones aprobadas y cero fallos**. Los APF1 y APF2 mantienen sus huellas y sus 21 y 48 páginas, respectivamente.

Esta actualización conserva los supuestos y las limitaciones académicas ya declarados, incluidos el tratamiento anual de caja tributaria y la evidencia comercial y del predio pendiente. El [registro de pendientes](PENDIENTES_VIGENTES.md) conserva las condiciones para su verificación posterior.

## Integración posterior de la fuente con escenario adverso del usuario

El usuario indicó posteriormente que la edición debía aplicarse a su Word externo con escenario adverso integrado. El [control de APF3](CONTROL_CORRECCIONES_APF3.md) documenta la sustitución de la fuente y sus respaldos. La entrega vigente tiene 24 páginas, 32 tablas y cuatro anexos técnicos. Se preservaron los tres escenarios y los cálculos aportados, así como las figuras y el formato del usuario. El archivo de Downloads y el Word del proyecto son idénticos.

El resumen ejecutivo tiene 156 palabras. La validación vigente utiliza el [registro editorial de esa fuente](validacion_docx/apf3_edicion_editorial.json), compara todas sus tablas e imágenes y reproduce cronogramas, tesorería, flujos y principales indicadores. El resultado conjunto es **717 comprobaciones aprobadas y cero fallos**. La revisión visual comprende las 24 páginas y el índice negro sin subrayado, relleno ni números a la derecha. Las cifras de 18 páginas y 528 pruebas de la sección anterior identifican la edición previa a recibir la fuente correcta.

## Cierre de indicadores e interpretación

El último plan autorizado completa tres C/B financieros anuales y refuerza las explicaciones de los cuatro indicadores, el COK académico y las conclusiones. El Word final tiene 25 páginas. Las relaciones completadas son 1.1500 y 1.1493 en la tabla 23 y 0.9841 en la tabla 25. El anexo D reconstruye cobros y desembolsos y documenta la conciliación con el VAN, incluida una diferencia de redondeo de S/ 0.01 en la alternativa con TNA del 24%. El [control de APF3](CONTROL_CORRECCIONES_APF3.md) contiene el detalle de los cálculos y el respaldo.

La validación conjunta final arroja **741 comprobaciones aprobadas y cero fallos**. Se comprobaron las únicas tres casillas numéricas modificadas, los demás datos de las 32 tablas, las figuras, los cronogramas, los flujos y los principales indicadores. La revisión visual cubre las 25 páginas. Las dos copias Word solicitadas están sincronizadas. Las condiciones de evidencia y los supuestos académicos siguen explícitos en el informe.
