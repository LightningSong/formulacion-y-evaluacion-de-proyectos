# TALLER KAISEN — BIBLIA MAESTRA AUDITADA Y CONCILIADA

> Archivo histórico. Para continuar el proyecto, seguir el [README](../../readme.md) y consultar las entregas y sus controles vigentes.

**Versión 4.0 — cierre interno del escenario académico (12 de noviembre de 2026)**

**Proyecto:** implementación de taller de diseño y fabricación de sofás cama multifuncionales en Parque Industrial de Villa El Salvador, Lima, Perú. **Razón social propuesta:** KAISEN S.A.C. **Moneda:** soles constantes de noviembre de 2026, importes sin IGV salvo donde se indica.



> **ALCANCE PRECISO DEL CIERRE.** Esta Biblia es una base **matemática y operativamente conciliada para redactar el nuevo informe**. No demuestra por sí sola que existan clientes, alquiler compatible, licencias o cotizaciones a los precios presupuestados. En esas materias se adopta un único escenario explícito; no se transforma un supuesto en un dato comprobado. Por tanto, «viable» significa **viable en el escenario modelado**, no rentabilidad garantizada. Los importes de seguros, instalación, bienes, marketing y alquiler sin cotización se clasifican como hipótesis presupuestarias.



## 0. Criterio de prevalencia y control documental

| Elemento | Regla definitiva |
| --- | --- |
| Secuencia, operaciones y tiempos | Se conserva la Tabla 1 y las 23 actividades de «Taller_KAISEN corregido.docx»; solo se precisa el significado de minutos-persona, capacidad y representación DOP/DAP. |
| Layout | Se conservan los siete ambientes y el perímetro 20×12 m. **Se añade una mesa auxiliar de armado de S/ 530** para eliminar saturación de la única mesa de casco: el plano anterior queda como base, no como figura final. |
| Empleo | Exactamente ocho empleados: dos administrativo/comerciales y seis operarios, incluido el jefe de planta. Ninguna persona cobra dos sueldos. |
| Costos | Se adopta el inventario de seis mesas y todas las partidas monetarias de esta versión. No copiar cifras de V2/V3 como si fueran vigentes. |
| Evidencia | [D] dato aportado en documentos, [C] cálculo, [H] hipótesis monetaria/productiva de planificación, [N] regla normativa consultada. |
| Actualización | Un cambio de sueldo, precio, costo, UIT, tiempo, máquina o capacidad obliga a recalcular todos los subtotales y el flujo completo antes de emitir el informe. |



### 0.1 Cifras rectoras (únicas)

| Variable | Valor |
| --- | --- |
| Área industrial | 240 m²; 20 × 12 m; zonificación I2 requerida [D/H] |
| Producción objetivo | 50 sofás/mes; 600 al año en año 3 y siguientes [D/H] |
| Personal | 8 personas: 2 administrativo-comerciales + 6 operarios [D] |
| Jornada modelada | 8 horas × 25 días = 200 horas/mes por persona; sin turnos extra [H] |
| Capacidad de mano de obra por puesto | 57 sofás/mes nominales; meta 50. No tratar 62 como producción posible sin rebalanceo [C/H] |
| Precio neto unitario | S/ 1,800.00 |
| Precio al consumidor con IGV 18% | S/ 2,124.00 |
| Costo variable unitario | S/ 712.43 |
| Costo fijo de caja mensual | S/ 30,242.35 |
| Depreciación mensual | S/ 288.70 |
| Costo fijo contable mensual | S/ 30,531.05 |
| Margen de contribución por unidad | S/ 1,087.57 |
| Punto equilibrio | 28.07 unidades matemáticas; **29 completas al mes** |
| Tangible | S/ 27,251.17 |
| Preoperativos | S/ 40,655.60 |
| Capital de trabajo | S/ 65,863.85 |
| Inversión inicial total | S/ 156,798.66 |
| VAN a 12% anual | S/ 442,032.52 |
| TIR anual | 69.46% |
| Recuperación simple / descontada | 1.96 / 2.16 años |
| Condición de viabilidad | Solo bajo el escenario y la rampa de 30,40,50,50,50 sofás/mes; no constituye validación de demanda. |



## 1. Ingeniería del proyecto — tabla maestra de actividades

Las líneas **casco/emblanque** y **tela/costura** trabajan en paralelo y se unen en tapizado. La recepción del pedido no está cronometrada; los reprocesos son condicionales y no forman parte del caso base.

| N.º | Actividad | Minutos | Clasificación DAP base | Línea/estado |
| --- | --- | --- | --- | --- |
| 1 | Recepción de pedido | No cronometrada | Comercial; fuera del estándar | — |
| 2 | Recepción/abastecimiento con control | 20 | Inspección | Común previo |
| 3 | Corte de madera | 180 | Operación | Casco |
| 4 | Armado del casco | 240 | Operación | Casco |
| 5 | Secado de cola | 30 | Espera | Casco |
| 6 | Verificación del casco | 10 | Inspección | Casco |
| 7 | Reproceso del casco (si procede) | 45 | Condicional | Casco |
| 8 | Traslado a emblanque | 15 | Transporte | Casco |
| 9 | Colocación Nosag | 45 | Operación | Casco |
| 10 | Instalación click | 10 | Operación | Casco |
| 11 | Corte de espuma | 60 | Operación | Casco |
| 12 | Recubrimiento tocuyo | 17 | Operación | Casco |
| 13 | Pegado de espuma | 30 | Operación | Casco |
| 14 | Corte de tela | 120 | Operación | Tela |
| 15 | Traslado a costura | 2 | Transporte | Tela |
| 16 | Costura y revisión | 130 | Operación + inspección | Tela |
| 17 | Corrección de costura (si procede) | 20 | Condicional | Tela |
| 18 | Traslado de tela a tapizado | 1 | Transporte | Tela |
| 19 | Traslado de casco a tapizado | 3 | Transporte | Casco |
| 20 | Tapizado | 140 | Operación | Convergencia |
| 21 | Armado final | 110 | Operación | Convergencia |
| 22 | Inspección final | 10 | Inspección | Convergencia |
| 23 | Traslado a despacho interno | 5 | Transporte | Convergencia |



### 1.1 DOP y DAP: símbolos, totales y rutas

| Elemento | Cálculo | Resultado |
| --- | --- | --- |
| DOP operaciones | 180+240+45+10+60+17+30+120+140+110 | 10 círculos; 952 min |
| DOP combinada | Costura y revisión | 1 operación+inspección; 130 min |
| DOP inspecciones | Recepción/abastecimiento 20 + verificación 10 + final 10 | 3 cuadrados; 40 min |
| DOP total | 952+130+40 | 1,122 min |
| DAP transporte | 15+2+1+3+5 | 5 traslados; 26 min |
| DAP espera fija | Secado de cola | 1 espera; 30 min |
| Total estándar acumulado DAP | 1,122+26+30 | 1,178 min / sofá |
| Mano de obra directa estándar | 1,178−30 | 1,148 min-persona / sofá |
| Ruta crítica incluyendo secado de cola | 20+max(640,253)+265; el 640 incluye secado 30 | 925 min / sofá = 15 h 25 min |
| Con reprocesos ambos | 1,178+45+20 | 1,243 min acumulados |
| Lead time con reproceso de casco | 925+45; reparación de costura cabe en holgura | 970 min |

**Regla de lectura:** los 1,178 min son suma de actividades que pueden solaparse; no son el tiempo que un sofá permanece en el taller. El lead time mínimo teórico es 925 min de calendario productivo y puede superar una jornada de 8 h: un sofá cruza jornadas y lotes encadenados, sin autorizar horas extra. La cola secándose es una espera de 30 min, no 30 min-persona de trabajo. Los 45 y 20 min de reproceso se muestran fuera del flujo estándar.



**Distancias del DAP:** se conservan 7+3+3+2 = **15 m explícitos** para cuatro traslados. Para el traslado interno final de 5 min, cuya distancia no estaba escrita, se fija **3 m de planificación [H]**, dando **18 m estimados en total**. El tiempo sigue siendo 26 min. Esta distancia adicional es una hipótesis gráfica, no una medición de campo. El nuevo DAP debe marcarla como estimada y no volver a reportar 15 m como distancia de los cinco traslados.

**Regla de diagramación:** las láminas previas guardadas en `entregables/figuras/originales sin usar/DOP_anterior_referencia_diseno.png` y `entregables/figuras/originales sin usar/DAP_anterior_referencia_diseno.png` sirven únicamente como referencia visual de diseño; no reutilizar el DOP con cuatro cuadrados ni el DAP cuyo total es cero como figuras finales. Elaborar figuras nuevas para el APF2: DOP = 10 ○ + 1 combinado + 3 □ (`1,122 min`, donde los `20 min` de recepción/abastecimiento se representan como control inicial; si en sustentación se consulta el criterio de DOP estrictamente productivo sin abastecimiento previo, el tiempo operativo pasa a `1,102 min`, manteniendo invariable el DAP en `1,178 min`); DAP = 10 ○ + 1 combinado + 3 □ + 5 → + 1 espera; la recepción de pedido y los dos reprocesos no se suman al estándar. En DOP las piezas de espuma se **cortan antes de recubrir con tocuyo**; numeración sin duplicados.



### 1.2 Horas-hombre y capacidad real de las estaciones

**Regla que elimina la contradicción anterior:** los 180 min de corte y 240 min de armado son **420 minutos de trabajo humano agregado por sofá**, ejecutados por una célula de dos carpinteros que **trabajan en paralelo en unidades distintas**, y no 420 min reloj con los dos ocupados al mismo tiempo en un único sofá. Cada carpintero realiza aproximadamente la mitad del trabajo total a lo largo del mes (210 min-persona/sofá); el ayudante debe estar formado para armado y manejo seguro de la estación bajo supervisión. Así se mantiene la suma de 1,148 min-persona sin duplicar el tiempo de trabajo. La duración de la ruta crítica es el recorrido secuencial de una unidad; el rendimiento proviene de unidades en curso en estaciones paralelas. La ocupación del puesto de corte y del puesto de armado se mide por operación, no por sumar como tiempo ocupado de ambas personas sobre un mismo sofá.

| Puesto | Min-persona/sofá | Horas/mes a 50 | Uso de 200 h | Responsabilidad estándar |
| --- | --- | --- | --- | --- |
| Jefe de planta/operario líder | 135 | 112.50 | 56.2% | Verificación casco, armado final, inspección, despacho |
| Maestro ebanista | 210 | 175.00 | 87.5% | Mitad del trabajo total de corte y armado del casco |
| Ayudante de carpintería | 210 | 175.00 | 87.5% | Mitad del trabajo total de corte y armado del casco |
| Emblanque | 200 | 166.67 | 83.3% | Abastecimiento, Nosag, click, espuma, traslados |
| Corte y costura | 193 | 160.83 | 80.4% | 60 min corte tela + 130 min costura + 3 min traslados |
| Maestro tapicero | 200 | 166.67 | 83.3% | 60 min corte tela + 140 min tapizado |

**Total:** 1,148 min-persona por sofá × 50 / 60 = **956.67 horas-hombre/mes** (utilización nominal promedio **79.7%** de 1,200 h disponibles). El secado no ocupa personal; el jefe permanece como sexto operario y dedica tiempo no productivo a supervisar.

**Cuello de botella:** cada carpintero demanda 210 min/sofá = 3.5 h/sofá. Límite 200/3.5 = 57.14 sofás/mes por puesto, redondeado conservadoramente a **57**. Los puestos de emblanque y tapicería requieren 200 min/sofá y permiten 60 al mes; costura necesita 193 min/sofá y permite 62. El techo agregado 1,200/19.133 = 62.72 **no** es capacidad real de un taller con especialidades fijas. La meta 50 demanda 87.5% de la capacidad de ambos carpinteros.

**Comprobación de la mesa de armado:** una sola mesa de casco se ocuparía 240×50/60 = 200 h al mes, al 100%, sin reserva operativa. Por eso se añade **una mesa auxiliar de armado a carpintería**, de S/ 530, creando **dos estaciones de armado** dentro de la misma área; la disponibilidad agregada es 400 h/mes contra 200 h requeridas. Se asignan hasta 100 h de armado a cada mesa en la meta 50 y no hay traslados entre áreas adicionales. Los 30 minutos de secado de cola se realizan en la zona de secado y reproceso del layout [H], por lo que no bloquean las mesas de armado. Esta corrección obliga a actualizar la figura de layout del futuro informe tomando como referencia de diseño `entregables/figuras/originales sin usar/layout_taller_kaisen.jpg`; las siete zonas y los 240 m² se conservan. Se prevén limpieza de viruta, extracción, segregación de adhesivos y pasillos despejados.

**Riesgo de ausencia:** presupuestar relevo con S/ 616.67/mes no equivale a disponer de un reemplazo contratado permanentemente ni garantiza rendimiento. Se usa como partida conservadora para cubrir temporalmente feriados/vacaciones y contingencias menores; el escenario mantiene 25 días productivos promedio, sin horas extra.



## 2. Organización y dotación cerrada (ocho empleados)

| N.º | Cargo | Cantidad | Sueldo base/mes | Complemento fijo | Total computable por puesto |
| --- | --- | --- | --- | --- | --- |
| 1 | Gerente general | 1 | S/ 1,500.00 | S/ 123.00 | S/ 1,623.00 |
| 2 | Asesor(a) comercial | 1 | S/ 1,300.00 | S/ 123.00 | S/ 1,423.00 |
| 3 | Jefe de planta y operario líder | 1 | S/ 2,000.00 | S/ 123.00 | S/ 2,123.00 |
| 4 | Maestro ebanista | 1 | S/ 2,000.00 | S/ 123.00 | S/ 2,123.00 |
| 5 | Ayudante de carpintería (capacitado para armado) | 1 | S/ 2,000.00 | S/ 123.00 | S/ 2,123.00 |
| 6 | Operario(a) de emblanque | 1 | S/ 2,000.00 | S/ 123.00 | S/ 2,123.00 |
| 7 | Operario(a) de corte y costura | 1 | S/ 2,000.00 | S/ 123.00 | S/ 2,123.00 |
| 8 | Maestro tapicero | 1 | S/ 2,000.00 | S/ 123.00 | S/ 2,123.00 |

**Resumen:** ocho sueldos base = **S/ 14,800.00**; ocho complementos remunerativos de **S/ 123.00** = **S/ 984.00**; remuneración computable total = **S/ 15,784.00** mensuales. El complemento está fijado para **los ocho empleados** como política del escenario: se imputa a **asignación familiar** para quien acredite tener derecho y se mantiene como **bono remunerativo voluntario** para quien no lo acredite, sin pagar dos veces el mismo importe. No se presume conocer el número real de empleados elegibles. Se considera remunerativo para EsSalud, CTS, gratificaciones y primas estimadas. No hay ningún noveno puesto ni doble remuneración para el jefe de planta.

**RACI obligatorio:** gerente es autoridad de constitución, inversión y contratos; jefe de planta aprueba fabricación, control y SST, y ejecuta sus tareas estándar; maestro ebanista y ayudante cortan/arman en células paralelas; emblanque instala Nosag/click/espumas; costura corta/cose; tapicero corta parte de tela y tapiza; asesor comercial recibe pedidos, cotiza y coordina entregas (sin conducir vehículos ni agregar flete a precio neto).



### 2.1 Beneficios y contribuciones

| Concepto | Fórmula/modelo | Costo mensual |
| --- | --- | --- |
| EsSalud (9% de remuneración computable) | 9% × remuneración fija total | S/ 1,420.56 |
| CTS pequeña empresa | (sueldo + 1/12 sueldo) × 15/30 ÷ 12 | S/ 712.47 |
| Gratificaciones (dos medias al año) | 1 sueldo total anual ÷ 12 | S/ 1,315.33 |
| Bonificación extraordinaria de gratificaciones | 9% de las gratificaciones | S/ 118.38 |
| Seguro Vida Ley — prima presupuestada | 0.5% referencial de remuneración | S/ 78.92 |
| SCTR salud + pensión — póliza presupuestada | 2% referencial; se cubren 8 puestos por prudencia | S/ 315.68 |
| Bolsa de sustituciones y vacaciones | S/ 7,400 por año para apoyo por ausencias | S/ 616.67 |
| TOTAL BENEFICIOS, PÓLIZAS Y RELEVOS | Suma de las siete partidas | S/ 4,578.01 |

**Marco adoptado [N/H]:** el presupuesto aplica desde el primer mes condiciones económicas de **pequeña empresa** (15 días de vacaciones, CTS y gratificaciones reducidas, EsSalud), evitando subestimar obligaciones cuando las ventas proyectadas superen 150 UIT. La inscripción efectiva en REMYPE y su categoría dependen de ventas y trámite; si no se accede al régimen especial, sería necesario aplicar régimen laboral general, escenario no modelado y que exige recalcular. A fecha 12-11-2026 no se confirmó un reglamento publicado que active la Ley 32353, por lo que para los derechos del modelo se usan los criterios MYPE recogidos en el TUO D.S. 013-2013-PRODUCE y guías oficiales; la Ley 32353 se cita solo como cambio futuro sujeto a entrada en vigor. El costo de SCTR cubre presupuestariamente a las **ocho** personas y no únicamente a producción, criterio prudente ante la actividad CIIU 3100. Las primas de 0.5% Vida Ley y 2% SCTR son **hipótesis**, no tarifas de aseguradora. Los valores mensuales de CTS y gratificaciones representan **fondos apartados cada mes** para pagos semestrales/anuales; la columna de costos fijos de caja describe **financiación mensual de provisiones**, no una afirmación de desembolso bancario cada mes. Así no aparecen necesidades ocultas en mayo, julio, noviembre o diciembre. No se agrega participación legal de utilidades (plantilla menor o igual a 20) ni contribución SENATI obligatoria (promedio laboral proyectado menor o igual a 20). El pago a ONP/AFP se retiene al trabajador; no se adiciona como costo patronal. [N]

**RMV:** S/ 1,230 desde el 1 de octubre de 2026; el ajuste a S/ 1,300 anunciado para 2027 tiene fecha reglamentaria posterior. Todos los salarios base cumplen incluso S/ 1,300. El modelo se expresa en soles constantes de noviembre de 2026 y se interpreta con una tasa de descuento real del 12%: no se proyectan alzas nominales, pero se requiere volver a valorarlo si se ejecuta en un año con precios/salarios diferentes.



## 3. Planta, equipos e inversión tangible

**Nuevo layout que se debe dibujar:** perímetro **20 × 12 m** y siete zonas: almacén M.P.; carpintería y habilitado con **dos sierras de mesa, una sierra portátil y dos estaciones de armado** (mesa original + nueva auxiliar); emblanque; costura y tela; tapizado; armado final/inspección; despacho/P.T. El showroom está **fuera del taller** y se arrienda aparte. Reubicar dentro de las áreas las cinco estaciones anteriores sin eliminar ninguna; actualizar la figura para mostrar la sexta mesa auxiliar, los tres compresores, dos equipos de corte espuma, cuatro extractores, dos extintores, botiquín y cinco contenedores. No usar la imagen antigua sin esa leyenda/corrección; debe respetar salidas y pasillos. No se cambia área física ni precio por m² suponiendo que la mesa cabe en carpintería.

| Equipo | Cantidad | Costo total |
| --- | --- | --- |
| Sierra circular portátil | 1 | S/ 350.00 |
| Sierras circulares de mesa | 2 | S/ 5,000.00 |
| Compresores | 3 | S/ 2,700.00 |
| Taladora | 1 | S/ 250.00 |
| Grapadoras casqueras | 2 | S/ 500.00 |
| Grapadoras neumáticas | 3 | S/ 330.00 |
| Máquinas de coser industriales | 2 | S/ 2,400.00 |
| Taladros | 5 | S/ 1,800.00 |
| Herramientas manuales/juego | 1 | S/ 50.00 |
| Equipos de corte de espuma | 2 | S/ 1,000.00 |
| Mesas de trabajo del layout original | 5 | S/ 2,650.00 |
| Mesa auxiliar de armado añadida | 1 | S/ 530.00 |
| Racks de almacén | 2 | S/ 406.62 |
| Subtotal producción |  | S/ 17,966.62 |

| Bloque tangible | Contenido / origen | Costo |
| --- | --- | --- |
| Producción | Maquinaria, 6 mesas y racks | S/ 17,966.62 |
| Mobiliario oficina | 2 escritorios, 2 sillas, 2 estanterías/archivadores | S/ 1,880.00 |
| Informática | 2 computadoras y 2 impresoras | S/ 4,500.00 |
| Acondicionamiento | Local 600; electricidad industrial 450; iluminación 150; 4 extractores 368; señalización 50; 2 extintores 240; botiquín 30; 5 contenedores 1,016.55 | S/ 2,904.55 |
| TOTAL CAPEX TANGIBLE | Suma de bloques; no confundir con IGV de inversión | S/ 27,251.17 |



### 3.1 Depreciación (lineal, residual 10% como hipótesis)

| Bloque | Base inicial | Vida | Residual al fin de vida | Depreciación anual |
| --- | --- | --- | --- | --- |
| Máquinas de producción y seis mesas | S/ 17,966.62 | 8 años | S/ 1,796.66 | S/ 2,021.24 |
| Mobiliario de oficina | S/ 1,880.00 | 10 años | S/ 188.00 | S/ 169.20 |
| Informática | S/ 4,500.00 | 4 años | S/ 450.00 | S/ 1,012.50 |
| Instalaciones y contenedores | S/ 2,904.55 | 10 años | S/ 290.46 | S/ 261.41 |
| TOTAL | S/ 27,251.17 | — | S/ 2,725.12 | S/ 3,464.35 |

**Gasto contable mensual:** S/ 288.70. Se compra una renovación informática de S/ 4,500.00 al **final del año 4**; la base anual de depreciación se mantiene en la evaluación porque ese activo reemplaza el grupo informático original al año 5. El valor recuperado en año 5 se fija en **S/ 2,275.12** (10% de maquinaria, mobiliario e instalaciones, excluyendo computadoras), sin atribuir valor a software o equipo informático. Es un ingreso terminal prudente antes de posibles gastos de venta; se presupone inexistencia de ganancia fiscal positiva en ese rescate (valor de venta menor al valor contable restante).



## 4. Aspectos legales y presupuesto de constitución

| Concepto | Costo preoperativo |
| --- | --- |
| Reserva de nombre SUNARP | S/ 24.00 |
| Notaría y constitución | S/ 400.00 |
| RUC/REMYPE | S/ 0.00 |
| Licencia e ITSE inicial | S/ 330.00 |
| Pozo a tierra y protocolos | S/ 200.00 |
| Marca clase 20 con descuento REMYPE | S/ 401.20 |
| SST preoperativo, EPP y matriz IPERC | S/ 2,000.00 |
| TOTAL LEGAL Y SST | S/ 3,355.20 |

**Otros desarrollos intangibles y preoperativos:**

| Concepto | Costo |
| --- | --- |
| Software de diseño | S/ 1,200.00 |
| Diseño de marca | S/ 800.00 |
| Catálogo y web | S/ 1,000.00 |
| Capacitación inicial | S/ 800.00 |
| Asesoría técnica y administrativa | S/ 700.00 |
| TOTAL | S/ 4,500.00 |

**Condiciones legales del escenario:** la dirección del inmueble aún no constituye una prueba de uso I2, por lo que la disponibilidad de un predio realmente compatible es un requisito de ejecución, no un hecho comprobado. Se selecciona ex ante un predio con zonificación I2 compatible y el presupuesto de S/ 4,000 se toma como hipótesis; riesgo ITSE por evaluación municipal, disponibilidad de pozo a tierra y ventilación. La licencia municipal inicial se paga una sola vez; la reserva recurrente S/ 209.10 = arbitrios S/ 195.35 + renovación ITSE (330/24) S/ 13.75. La tasa de marca S/ 401.20 requiere ReMYPE y condiciones de Indecopi (en ausencia de beneficio, costo adicional estimado S/ 133.70 sobre la tasa estándar S/ 534.90). Los S/ 3,355.20 son un **presupuesto académico**, no cotización vinculante de municipalidad, notaría o consultoría.



## 5. Insumos, ambiente y valorización de mermas

| Material base 50 sofás/mes | Entrada kg | Merma técnica | Merma kg | Valorización a costo |
| --- | --- | --- | --- | --- |
| Madera | 2,250.00 | 10% | 225.00 | S/ 750.00 |
| Espuma | 350.00 | 8% | 28.00 | S/ 480.00 |
| Tela + tocuyo | 180.00 | 9% | 16.20 | S/ 1,080.00 |
| Mecanismo click | 450.00 | 0.5% | 2.30 | S/ 6.25 |
| Nosag y fijaciones | 160.00 | 9.8% | 15.70 | S/ 83.30 |
| Embalaje entrante | 60.00 | 100% | 60.00 | S/ 750.00 |
| TOTAL | 3,450.00 | 10.1% aprox. | 347.20 | S/ 3,149.55 |

El valor de **S/ 28,350/mes** es la suma de *materias físicas de estas seis filas*, no equivale a todo el costo variable mensual. Por ejemplo, los S/ 2,500 de comisiones no son materiales. Las masas del mecanismo click y resortes se redondean al primer decimal, por lo que las tasas individuales pueden no reproducir el último decimal de cada kg. La merma monetaria se valora a **costo de compra**, no a precio de venta.

| Destino de residuos | Masa mensual | Tratamiento económico |
| --- | --- | --- |
| Reuso interno: espuma 22 + madera 80 + tela 8 | 110.0 kg | Ahorro técnico neto potencial S/ 548/mes; NO ingresado al flujo financiero |
| Reciclaje exterior: madera 145 + metal 18 + cartón 45 + film 15 | 223.0 kg | Ingreso neto potencial S/ 109.10/mes; NO ingresado al flujo |
| Merma no aprovechable | 14.2 kg | Se agrega a residuos que salen de planta |
| Envases peligrosos adicionales | 12.0 kg | Segregación diferenciada |
| Barrido y otros adicionales | 35.0 kg | Residuos no aprovechables |
| TOTAL RESIDUOS GENERADOS | 394.2 kg | 333 kg valorizados y 61.2 kg dispuestos |
| Tratamiento y disposición externalizados | — | S/ 200.00 / mes, gasto fijo de caja |
| Trabajo propio de segregación | — | S/ 55.00 / mes, ya pagado en sueldos, sin segundo gasto |
| Costo técnico integral | — | S/ 255.00 / mes = 200 externo + 55 interno |

**Convención del empaque:** los 60 kg de envases de entrada corresponden a material/protecciones que se desechan en planta y no se duplican como residuos al cliente; el costo presupuestado S/ 15 por sofá ya está dentro de los S/ 609 de insumos directos. El coste de materiales usa esta convención única para evitar doble contabilización. Los beneficios de economía circular se informan como **potencial no monetizado**; no se reducen el gasto variable ni se suman al EBITDA hasta contar con ahorro verificable.

**Impactos principales:** polvo de madera, ruido de sierras y compresores, vapores de adhesivos, incendios, retazos de madera/tela/espuma y consumo de recursos. Controles: extracción localizada, EPP, IPERC, señalización, ventilación, separación de residuos de acuerdo con NTP 900.058:2019 y operador formal para residuos peligrosos. Vinculación académica con ODS 8, 9 y 12.



## 6. Modelo de costos operativos completo

### 6.1 Fijos mensuales de caja

| Concepto | Importe | Estatus |
| --- | --- | --- |
| Alquiler taller industrial de 240 m² | S/ 4,000.00 | Supuesto: local y almacén, sin IGV |
| Alquiler showroom separado | S/ 2,500.00 | Supuesto de comercialización |
| Ocho remuneraciones base | S/ 14,800.00 | 8 puestos |
| Complemento remunerativo general | S/ 984.00 | 8 × S/ 123, presupuestado para todos |
| EsSalud | S/ 1,420.56 | Planilla |
| CTS | S/ 712.47 | Planilla |
| Gratificaciones | S/ 1,315.33 | Planilla |
| Bonificación 9% grat. | S/ 118.38 | Planilla |
| Vida Ley | S/ 78.92 | Prima indicativa |
| SCTR | S/ 315.68 | Prima indicativa |
| Reemplazos/ausencias | S/ 616.67 | Bolsa anual prorrateada |
| Contabilidad | S/ 400.00 | Servicio contratado |
| Seguro de negocio | S/ 142.00 | Estimación |
| Mantenimiento preventivo | S/ 330.00 | Estimación |
| Arbitrios + prorrateo renovación ITSE | S/ 209.10 | 195.35 + 13.75 |
| Electricidad fija | S/ 602.06 | Taller y showroom |
| Agua y alcantarillado | S/ 250.91 | Taller y showroom |
| Internet y telefonía | S/ 186.27 | Dos puntos de operación |
| Residuos: disposición e insumos externos | S/ 200.00 | 55 S/ de labor interna ya en nómina |
| Reposición EPP | S/ 150.00 | Mensual |
| Capacitación recurrente SST | S/ 100.00 | Mensual |
| Vigilancia de salud ocupacional | S/ 200.00 | Provisión para exámenes y controles |
| Marketing y captación | S/ 600.00 | Mensual |
| ITF y cargos bancarios menores | S/ 10.00 | Provisión mensual |
| TOTAL FIJO EFECTIVO | S/ 30,242.35 | Cálculo comprobado |
| Depreciación no desembolsable | S/ 288.70 | Contable, no integra capital de trabajo |
| TOTAL FIJO CONTABLE | S/ 30,531.05 | Cálculo comprobado |

### 6.2 Variables por unidad

| Concepto | Costo unitario | Costo mensual a 50 |
| --- | --- | --- |
| Madera (tornillo/pino) | S/ 150.00 | S/ 7,500.00 |
| Espuma | S/ 120.00 | S/ 6,000.00 |
| Tela | S/ 220.00 | S/ 11,000.00 |
| Tocuyo | S/ 20.00 | S/ 1,000.00 |
| Mecanismo click | S/ 25.00 | S/ 1,250.00 |
| Nosag | S/ 11.00 | S/ 550.00 |
| Grapas y tornillos | S/ 6.00 | S/ 300.00 |
| Adhesivos | S/ 5.00 | S/ 250.00 |
| Hilos | S/ 14.00 | S/ 700.00 |
| Embalaje | S/ 15.00 | S/ 750.00 |
| Herrajes y complementos | S/ 23.00 | S/ 1,150.00 |
| Electricidad de maquinaria | S/ 10.43 | S/ 521.50 |
| Comisión comercial por venta | S/ 50.00 | S/ 2,500.00 |
| Garantía/postventa consumida prevista | S/ 25.00 | S/ 1,250.00 |
| Incobrabilidad esperada: 1% de S/ 1,800 | S/ 18.00 | S/ 900.00 |
| TOTAL VARIABLE | S/ 712.43 | S/ 35,621.50 |

**Fórmulas de margen y equilibrio:** contribución unitaria = S/ 1,800.00 – S/ 712.43 = **S/ 1,087.57**; costo fijo contable = S/ 30,531.05. Punto de equilibrio continuo = **28.073** unidades; se requieren **29 sofás vendidos** para no incurrir en pérdidas contables antes de IR. Con 50 unidades: ventas S/ 90,000.00; variable S/ 35,621.50; costo fijo S/ 30,531.05; excedente operativo antes de IR S/ 23,847.45; EBITDA S/ 24,136.15. La comisión de S/50 solo ocurre si se vende; el lote piloto no se vende.

**Política comercial de cálculo [H]:** los S/ 1,800 excluyen IGV y flete al cliente; el comprador contrata/paga la entrega por separado. El traslado de 5 min en el DAP solo lleva el sofá al despacho interno. El precio de los insumos se considera **puesto en taller** (incluye transporte de proveedor). Se asigna postventa S/ 25/sofá, morosidad del 1% del precio neto (S/ 18 a precio base) y marketing de S/ 600/mes. Al variar el precio en sensibilidad, **la morosidad debe recalcularse como 1% del nuevo precio**, no mantenerse fija en S/ 18.

**Costos tributarios separados:** no sumar IGV a precios y gastos netos en el estado de resultados. El ITF presupuestado S/10/mes es un costo fijo; ONP/AFP son retenciones salariales, no cargas del empleador. No se incluye SENATI obligatorio con una plantilla de ocho y no se aplica ITAN al no superar S/ 1 millón de activos. La rentabilidad excluye deuda e intereses por financiarse con capital propio.



## 7. Inversión inicial, capital de trabajo e IGV

| Componente | Fórmula / regla | Importe |
| --- | --- | --- |
| Inversión tangible | Incluye mesa adicional | S/ 27,251.17 |
| A. Legal | 7 partidas | S/ 3,355.20 |
| B. Intangibles | 5 partidas | S/ 4,500.00 |
| C. Puesta en marcha | Un mes fijo de caja – mantenimiento – arbitrios/ITSE + 5 pilotos×619.43 | S/ 32,800.40 |
| Total A+B+C preoperativo | A+B+C | S/ 40,655.60 |
| Imprevistos | 5% × (tangible + preoperativo) | S/ 3,395.34 |
| Capital de trabajo | 30 días = fijo de caja + 50 × variable unitario | S/ 65,863.85 |
| Garantías recuperables | 2 meses de taller (8,000) + 2 meses de showroom (5,000) | S/ 13,000.00 |
| IGV temporal inicial | 18% × (tangible + intangibles facturables + SST facturable + lote piloto) | S/ 6,632.70 |
| TOTAL INVERSIÓN REQUERIDA | Suma tangible + preoperativo + imprevistos + CT + garantías + IGV | S/ 156,798.66 |

**Detalle preoperativo:** lote piloto no comercializado de 5 sofás × S/ 619.43 (materia y electricidad, sin comisión ni garantía ni incobrabilidad) = **S/ 3,097.15**. Se usa como muestra/calibración, sin ventas y sin valor de reventa en el modelo. Puesta en marcha = S/ 30,242.35 – S/ 330.00 – S/ 209.10 + S/ 3,097.15 = **S/ 32,800.40**. El mes preoperativo precede al primer año de 12 meses de operaciones, por lo que no hay doble pago por el mismo período.

**IGV:** base hipotética gravada = tangible S/ 27,251.17 + desarrollos con comprobante S/ 4,500.00 + SST facturable S/ 2,000 + piloto S/ 3,097.15 = **S/ 36,848.32**; IGV 18% = **S/ 6,632.70**. Se financia en t=0 y se aplica como crédito contra IGV de ventas en el primer año **solo bajo facturas y requisitos válidos**; es una hipótesis de crédito, no un gasto deducible. La primera mensualidad de ventas (30 unidades × S/1,800 × 18% = S/9,720 de IGV débito) excede el crédito inicial, por lo que la recuperación puede modelarse en el primer año. Los flujos operativos están presentados sin IGV y no se atribuye más de una vez ese crédito.

**Capital de trabajo:** se financia desde año 0 para una **capacidad objetivo de 50 unidades**, aunque el año 1 venda 30 y el año 2 venda 40; esto es conservador y evita ampliaciones tácitas. La necesidad de 30 días de desfase equivale a S/ 65,863.85. Se libera completa al cierre del año 5, no se contabiliza como gasto de operación ni en el VAN dos veces. Los depósitos S/ 13,000.00 se recuperan al cierre de año 5 según hipótesis de restitución íntegra.



## 8. Flujo de caja quinquenal: IR efectivo y pagos a cuenta

El modelo usa 5 ejercicios completos, capital propio, tasa de descuento 12% anual, operaciones estables de 30 / 40 / 50 / 50 / 50 sofás al mes. **IR del RMT (hipótesis fiscal anual [N])**: 10% de la renta neta hasta 15 UIT (S/82,500 a UIT 2026) y 29.5% del exceso. Pago a cuenta mensual modelado 1% de ventas netas (ventas anuales debajo de 300 UIT). Si el adelanto excede el impuesto anual, la diferencia se traslada como crédito al siguiente ejercicio; NO se inventa una devolución inmediata. Gastos de preoperación e intangibles de año 0 **no generan escudo fiscal adicional** en la proyección: criterio prudente hasta definir tratamiento contable; no afecta la igualdad caja–inversión.

### 8.1 Resultado operativo por año

| Año | Unidades | Ventas sin IGV | Variable | Fijos de caja | EBITDA | EBIT tras depreciación |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 360 | S/ 648,000.00 | S/ 256,474.80 | S/ 362,908.20 | S/ 28,617.00 | S/ 25,152.65 |
| 2 | 480 | S/ 864,000.00 | S/ 341,966.40 | S/ 362,908.20 | S/ 159,125.40 | S/ 155,661.05 |
| 3 | 600 | S/ 1,080,000.00 | S/ 427,458.00 | S/ 362,908.20 | S/ 289,633.80 | S/ 286,169.45 |
| 4 | 600 | S/ 1,080,000.00 | S/ 427,458.00 | S/ 362,908.20 | S/ 289,633.80 | S/ 286,169.45 |
| 5 | 600 | S/ 1,080,000.00 | S/ 427,458.00 | S/ 362,908.20 | S/ 289,633.80 | S/ 286,169.45 |

### 8.2 Impuesto anual y su caja efectiva

| Año | IR anual causado | Pagos a cuenta 1% | Crédito IR anterior | IR pagado en caja | Saldo a favor para siguiente año |
| --- | --- | --- | --- | --- | --- |
| 1 | S/ 2,515.27 | S/ 6,480.00 | S/ 0.00 | S/ 6,480.00 | S/ 3,964.73 |
| 2 | S/ 29,832.51 | S/ 8,640.00 | S/ 3,964.73 | S/ 25,867.78 | S/ 0.00 |
| 3 | S/ 68,332.49 | S/ 10,800.00 | S/ 0.00 | S/ 68,332.49 | S/ 0.00 |
| 4 | S/ 68,332.49 | S/ 10,800.00 | S/ 0.00 | S/ 68,332.49 | S/ 0.00 |
| 5 | S/ 68,332.49 | S/ 10,800.00 | S/ 0.00 | S/ 68,332.49 | S/ 0.00 |

**Ejemplo año 1:** anticipo S/ 6,480.00 frente al impuesto anual S/ 2,515.27; no se cobra un reembolso ficticio, sino que queda **S/ 3,964.73 de crédito** usado al año 2. El desembolso de IR del año 2 es menor que el impuesto causado porque aprovecha ese crédito; el resto de ejercicios liquida su tributo anual sin crédito remanente.

### 8.3 Flujo neto total usado para VAN/TIR

| Año | Caja operativa tras IR | IVA/IGV, reposición o recuperaciones | Flujo total |
| --- | --- | --- | --- |
| 1 | S/ 22,137.00 | S/ 6,632.70 | S/ 28,769.70 |
| 2 | S/ 133,257.62 | S/ 0.00 | S/ 133,257.62 |
| 3 | S/ 221,301.31 | S/ 0.00 | S/ 221,301.31 |
| 4 | S/ 221,301.31 | S/ -4,500.00 | S/ 216,801.31 |
| 5 | S/ 221,301.31 | S/ 81,138.97 | S/ 302,440.28 |

**Flujos al valor presente (t=0...5):** –S/ 156,798.66; S/ 28,769.70; S/ 133,257.62; S/ 221,301.31; S/ 216,801.31; S/ 302,440.28. Año 1 incluye recuperación de IGV inicial; año 4 incluye –S/ 4,500 de renovación informática; año 5 incluye liberación de capital de trabajo S/ 65,863.85 + depósitos S/ 13,000.00 + valor residual de tangibles S/ 2,275.12. No se añade la valorización de residuos.

| Indicador | Cálculo | Resultado |
| --- | --- | --- |
| VAN/VPN | −inversión + suma FCFₜ/(1+0.12)^t, t=1..5 | S/ 442,032.52 |
| TIR | tasa que hace VAN=0 | 69.46% anual |
| Recuperación simple interpolada | recuperación con flujo anual no descontado | 1.96 años |
| Recuperación descontada interpolada | recuperación con flujo anual descontado al 12% | 2.16 años |
| Punto de equilibrio | fijos contables / contribución | 28.07→29 sofás |
| Capacidad objetivo/nominal | 50 / 57 sofás al mes | 87.7% de la capacidad nominal |

**Interpretación correcta:** VAN positivo y TIR mayor que 12% indican rentabilidad **en el escenario presupuestado**, sin demostrar ventas futuras, disponibilidad de capital, permisos, estabilidad de precios o cumplimiento de las fechas. Los tributos se estiman con UIT de 2026 en moneda constante; un modelo de años nominales 2027–2031 requeriría UIT y tarifas esperadas de cada año.



## 9. Escenarios de ventas y sensibilidad de precios

**Resultado mensual EBITDA** por volumen al precio base de S/1,800; el IR se calcula a escala anual y por eso no se aplica como una tasa plana a la utilidad mensual:

| Sofás/mes | Ventas netas | EBITDA/mes | Lectura |
| --- | --- | --- | --- |
| 25 | S/ 45,000.00 | S/ -3,053.10 | Bajo equilibrio contable |
| 30 | S/ 54,000.00 | S/ 2,384.75 | Sobre equilibrio contable |
| 40 | S/ 72,000.00 | S/ 13,260.45 | Sobre equilibrio contable |
| 50 | S/ 90,000.00 | S/ 24,136.15 | Sobre equilibrio contable |
| 55 | S/ 99,000.00 | S/ 29,574.00 | Sobre equilibrio contable |
| 57 | S/ 102,600.00 | S/ 31,749.14 | Sobre equilibrio contable |

Sensibilidad de precio **con morosidad dinámica del 1%** del precio (los demás costos unitarios constantes; sin reajustar cantidades ni sueldos):

| Precio sin IGV | Variable unitario ajustado | EBITDA 30 | EBITDA 40 | EBITDA 50 | EBITDA 57 |
| --- | --- | --- | --- | --- | --- |
| S/ 1,400.00 | S/ 708.43 | S/ -9,495.25 | S/ -2,579.55 | S/ 4,336.15 | S/ 9,177.14 |
| S/ 1,600.00 | S/ 710.43 | S/ -3,555.25 | S/ 5,340.45 | S/ 14,236.15 | S/ 20,463.14 |
| S/ 1,800.00 | S/ 712.43 | S/ 2,384.75 | S/ 13,260.45 | S/ 24,136.15 | S/ 31,749.14 |
| S/ 2,000.00 | S/ 714.43 | S/ 8,324.75 | S/ 21,180.45 | S/ 34,036.15 | S/ 43,035.14 |

**Prueba de estrés crítica:** precio S/1,400 y 40 sofás/mes arroja EBITDA negativo; la afirmación de viabilidad no debe separarse de la política de precio y demanda. Si la cantidad vendida al mes es 25, los costos de caja superan los ingresos; los 27/28 sofás que figuraban en otras ediciones NO son la nueva cifra contable de equilibrio.



## 10. Reglas por entregable y delimitación estricta según rúbricas (APF2, APF3 y FINAL)

Cada entrega debe ceñirse exclusivamente a los temas de sus semanas y a su rúbrica oficial, sin agregar secciones ajenas ni adelantar evaluaciones de unidades posteriores:

1. **Ingeniería (APF2 — Semana 6):** desarrollar las 23 actividades, un DOP nuevo de 1,122 min y un DAP nuevo de 1,178 min (18 m estimados); usar las láminas antiguas de `entregables/figuras/originales sin usar/` solo como referencia de diseño y no reutilizar los gráficos antiguos con resumen 0 o cuatro inspecciones. Las figuras vigentes de los entregables permanecen en `entregables/figuras/`; consultar las observaciones de la validación conjunta antes de dar por cerrado su contenido técnico.

2. **Capacidad (APF1 y APF2):** explicar que dos carpinteros trabajan en *unidades distintas y células paralelas* con dos mesas de armado independientes en carpintería. Conservar 1,148 min-persona y 50 sofás meta; 57 es techo nominal por oficio, no 62.

3. **Layout (APF2 — Semana 6):** conservar perímetro 240 m² y siete áreas, agregar la mesa auxiliar y marcar maquinaria, ventilación, contenedores y rutas seguras tomando como base `entregables/figuras/originales sin usar/layout_taller_kaisen.jpg`.

4. **Organigrama, RACI y MOF (APF2 — Semana 7):** 8 puestos, sueldos base S/14,800 + bono S/984, jefe de planta incluido en 6 operarios; no mencionar tubos de acero ni un noveno trabajador.

5. **Legal (APF2 — Semana 7):** presupuestar régimen de pequeña empresa por prudencia, sin afirmar que la Ley 32353 ya está reglamentada; cuantificar efectos económicos en soles y plazos identificando tasas y permisos como supuestos del escenario.

6. **Ambiental (APF2 — Semana 8):** desarrollar EIA, alcance (Línea Base, AID/AII, SEIA) y ODS 8, 9 y 12; usar 3,450 kg de entradas materiales, 347.2 kg de merma, 394.2 kg de residuos totales, S/ 200 de pago a externos y S/ 55 de mano de obra ya remunerada. No ingresar S/ 657.10 de ahorros potenciales al flujo sin pruebas y ajuste de costos.

7. **Costos y punto de equilibrio (APF2 — Semana 9):** usar solo los importes V4.0 de las secciones 6 y 7 (costos fijos, variables, totales, de inversión y de operación, punto de equilibrio de 29 unidades con su gráfico y estructura de financiamiento con capital propio). **Prohibido en APF2:** no incluir Flujo de Caja quinquenal, VAN, TIR, Payback ni Análisis de Sensibilidad (penalizado por la guía actualizada de Semana 10).

8. **Evaluación económica y financiera (exclusivo de APF3 — Semanas 11–15, e integración en FINAL — Semanas 16–18):** desarrollar recién en APF3 los cinco flujos anuales (§8), la fila de pagos a cuenta de IR, la tasa de descuento, VAN, TIR, periodo de recuperación y sensibilidad (§9); reservar ranking de proyectos, simulación de Monte Carlo y plan de riesgos para el informe FINAL.

9. **Conclusiones:** escribir «viable en el escenario de 30/40/50 sofás al precio neto de S/1,800, sujeto a ventas y habilitación efectivas», no «100% viable en la realidad».

10. **Fuentes:** distinguir [D] cifras documentales, [N] obligaciones legales, [C] fórmulas y [H] presupuestos no cotizados; no citar alquiler ni pólizas como si fueran contratos firmados.



## 11. Auditoría automática — criterios y resultados

Se ejecutó una comprobación en aritmética decimal de centavos sobre el mismo conjunto de entradas que genera las tablas de este documento. Las diferencias por redondeo se resuelven tomando **los importes mostrados en cada fila** como base mensual, sumándolos una sola vez y redondeando a dos decimales; la tasa de descuento se aplica al flujo anual con decimales antes de mostrar VAN.

| Prueba implementada | Resultado |
| --- | --- |
| Etapas: 23 | APROBADO |
| DOP: 10 operaciones | APROBADO |
| DOP: 952 min operativos | APROBADO |
| DOP: 40 min inspecciones | APROBADO |
| DOP: 130 min operación combinada | APROBADO |
| DOP total 1,122 min | APROBADO |
| DAP: cinco traslados, 26 min | APROBADO |
| DAP: cinco símbolos de traslado | APROBADO |
| DAP: total 1,178 min | APROBADO |
| Ruta crítica 925 min | APROBADO |
| Mano de obra 1,148 min por sofá | APROBADO |
| 956.67 H-H a 50 unidades | APROBADO |
| 8 personas, S/14,800 base + S/984 bono | APROBADO |
| Inversión tangible conciliada | APROBADO |
| Extras laborales sumados | APROBADO |
| Costos fijos de efectivo sumados | APROBADO |
| Costo variable unitario sumado | APROBADO |
| Costo fijo contable | APROBADO |
| Preoperativos sumados | APROBADO |
| Inversión inicial sumada | APROBADO |
| Mermas 347.2 kg | APROBADO |
| Valorización 333 kg | APROBADO |
| Residuos 394.2 kg | APROBADO |
| Saldo a favor IR entre años | APROBADO |
| Liberación CT + depósitos + rescate activos | APROBADO |
| VAN 5 años a 12% | APROBADO |
| TIR del mismo flujo | APROBADO |
| Capacidad por carpintero >= 57 | APROBADO |
| Capacidad 2 bancadas de armado >=57 | APROBADO |
| DAP base 20 actividades sin condicionales | APROBADO |
| DAP base excluye reprocesos | APROBADO |
| Escenario de estrés 40 sofás y precio S/1,400 negativo | APROBADO |

**Chequeos operativos complementarios:** a 50 sofás la producción requiere 2 sofás diarios de media (50/25). Los carpinteros consumen 350 h-persona/mes combinadas, menores que las 400 h disponibles. La fabricación puede cruzar varios días por su ruta crítica de 925 minutos, pero las dos estaciones y el trabajo en curso permiten mantener rendimiento de 2 sofás terminados por día sin suponer un sofá terminado en 8 horas. La nueva mesa auxiliar protege el cuello de botella de armado y no altera el tiempo unitario. La máquina crítica, las dos sierras de mesa, está incluida en la inversión original.



## 12. Historial de hallazgos V3 → V4

| Hallazgo en V3 | Cierre en V4 |
| --- | --- |
| Una mesa de armado con 200 h de ocupación al mes | Se añaden sexta mesa y segunda estación de armado (+S/530). El layout del nuevo informe deberá mostrarla. |
| Dos carpinteros «en pareja» sin claridad de H-H | Se define operación en paralelo sobre unidades distintas; 420 min-persona agregado/sofá y 210 por carpintero. |
| SCTR estimado solo para seis operarios | Se presupuesta 2% referencial sobre las ocho remuneraciones computables. |
| Ausencia de beneficio familiar con nómina desconocida | Se adopta complemento remunerativo contractual de S/123 para cada uno de ocho puestos; no depende de perfiles no disponibles. |
| Omisión de vigilancia sanitaria e ITF menor | Se añaden S/200/mes de salud ocupacional y S/10/mes de ITF/comisiones. |
| Ley 32353 tratada como régimen vigente | Se distingue ley publicada y condición de reglamento; se utiliza marco de beneficios MYPE aplicable con prudencia. |
| IR anual equiparado a IR pagado cada año | Se incluyen anticipos de 1%, saldo a favor y uso al año siguiente. |
| Morosidad fija al cambiar precio | Se recalcula 1% en cada escenario. |
| VAN/TIR y recuperación de V3 sin reauditar | Se regeneran desde inversión y flujos de efectivo de la V4. |
| DAP de 15 m presentado como suma de cinco traslados | Se distinguen 15 m en 4 traslados registrados + 3 m de traslado final asumido = 18 m estimados. |



## 13. Fuentes, evidencia y límites externos de validación

**Fuentes internas [D]:** «Taller_KAISEN corregido.docx» (procesos, tiempos, áreas y ocho puestos); «BIBLIA MAESTRA CANON - Proyecto Taller KAISEN (UTP).docx» (materiales, inventarios y bases originales); «BIBLIA_MAESTRA_KAISEN_DEFINITIVA.md» V3.0 (entrada revisada). Las decisiones sobre segunda mesa, complementos y provisiones son [H], no provienen de cotizaciones.

**Normas y verificaciones externas [N]:** enlaces públicos consultados y cuya información relevante se revisó. No implican un permiso concreto ni una póliza contratada:

| Referencia | URL |
| --- | --- |
| INEI CIIU 3100 incluye sofás cama | https://proyectos.inei.gob.pe/CIIU/frm_lista_notas.asp?wc_cod=3100 |
| MTPE REMYPE, umbrales de micro/pequeña empresa | https://www.gob.pe/institucion/mtpe/pages/279-registro-de-la-micro-y-pequena-empresa-remype |
| SUNAFIL, empresa inscrita en REMYPE y CTS reducida | https://www.gob.pe/institucion/sunafil/noticias/1389500-pequenas-empresas-que-no-esten-inscritas-en-el-remype-tienen-que-pagar-cts-completa |
| D.S. 013-2013-PRODUCE, régimen laboral MYPE (complementado por guías MTPE) | https://www2.trabajo.gob.pe/archivos/dgt/dgpit/dipticos/9_Diptico_RegimenMype.pdf |
| Ley 32353 y condición de reglamento | https://busquedas.elperuano.pe/dispositivo/NL/2403115-3/ |
| CCL 28/09/2026, reporte de falta de reglamento Ley 32353 | https://lacamara.pe/permanencia-de-las-mypes-en-el-regimen-laboral-especial/ |
| MEF, UIT 2026 = S/5,500 | https://www.gob.pe/institucion/mef/noticias/1314665-mef-establece-en-s-5500-el-valor-de-la-uit-para-el-ano-2026 |
| El Peruano, RMV S/1,230 desde octubre 2026 | https://elperuano.pe/noticia/305879-desde-hoy-rige-la-nueva-rmv-sueldo-minimo-sube-a-s-1230-y-cambia-otros-conceptos-laborales |
| D.S. 008-2022-SA, CIIU 3100 en anexo SCTR | https://www.essalud.gob.pe/downloads/Decreto_Supremo_008_2022_SA.pdf |
| SUNAT, RMT impuesto anual y pagos a cuenta | https://emprender.sunat.gob.pe/ruc/regimenes-tributarios-mype/regimenes-tributarios |
| Indecopi, tasa reducida S/401.20 con REMYPE | https://www.gob.pe/333-registrar-una-marca-registrar-marca-de-producto-y-o-servicio |
| PCM, certificado ITSE vigencia de 2 años | https://www.gob.pe/20962-obtener-certificado-de-inspeccion-tecnica-de-seguridad-en-edificaciones-de-riesgo-alto-y-muy-alto |
| SUNAT, ITF 0.005% | https://www.gob.pe/7960-impuesto-a-las-transacciones-financieras-itf |
| Ley 26272 art. 13, excepción SENATI hasta 20 trabajadores | https://peru.justia.com/federales/leyes/26272-dec-30-1993/gdoc/ |

### Evidencia externa no reemplazada por una estimación

La renta del local, tasa de pólizas, permisos de un predio, cotizaciones de maquinaria y demanda de 30–50 pedidos mensuales **no están comprobados** en los archivos aportados. El modelo **no deja celdas económicas sin importe**: adopta supuestos [H] y sensibilidades, pero no afirma que esas condiciones estén garantizadas. Para solicitar crédito, comprar activos o ejecutar obra deberán aportarse contratos, cotizaciones e inspecciones. Los permisos y ventas no pueden considerarse «100% verificados» por una conciliación documental.



## 14. Acta de cierre para redacción académica

**Estado:** CIERRE INTERNO APROBADO DEL ESCENARIO V4.0. El escenario cuenta con **23 actividades**, **8 colaboradores remunerados**, **dos mesas de armado**, **S/ 30,242.35 de fijo mensual en caja**, **S/ 712.43 de variable unitario**, **S/ 156,798.66 de inversión total**, y proyecciones sin subtotales contradictorios. VAN **S/ 442,032.52**, TIR **69.46%** y equilibrio **29** sofás mensuales **bajo supuestos**. No reproducir el VAN/TIR de V3.0 ni las figuras DOP/DAP antiguas. Este archivo es la única fuente numérica para redactar el siguiente Taller KAISEN. Viabilidad real comercial/técnica/legal: **no demostrable por documentos únicamente**.



**Firma de control numérico:** 32 pruebas ejecutadas y aprobadas. Regla de redondeo: HALF_UP a S/0.01 para filas, presupuestos e IR; tasas e indicadores financieros calculados desde dichos flujos. Fecha de corte de fuentes: 12/11/2026.
