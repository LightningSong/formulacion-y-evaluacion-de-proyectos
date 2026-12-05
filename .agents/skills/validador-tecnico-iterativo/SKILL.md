---
name: validador-tecnico-iterativo
description: "Crear, corregir y auditar iterativamente archivos con especificaciones técnicas estrictas (PDF, DOCX, fichas técnicas, catálogos, imágenes, PNG, SVG, planos, diagramas, Excel). Activar automáticamente cuando el usuario indique medidas exactas, cantidades, marca/modelo, tablas de cumplimiento, textos obligatorios, fidelidad a una referencia visual, restricciones de diseño o una lista de requisitos verificables. Aplicar el ciclo crear → verificar → corregir → volver a verificar y entregar solo artefactos comprobados. No activar para conversaciones generales o borradores sin exigencias técnicas."
---

# Validador Técnico Iterativo

## Misión
Convertir una solicitud con especificaciones técnicas en un artefacto **verificado contra sus requisitos**. No confundir un archivo que abre con un archivo que cumple. La exactitud técnica, la legibilidad y la integridad del entregable son condiciones de salida.

## Cuándo activar
- Peticiones de elaborar o editar PDF, documentos, fichas técnicas, catálogos, cotizaciones, Word, Excel, planos 2D, SVG, imágenes de producto y presentaciones que incluyen cotas, medidas, cantidades exactas, marca/modelo, textos obligatorios, tablas, formatos, normas o referencias visuales.
- Peticiones de "verifica", "cumple", "valida", "corrige", "itera", "no modifiques las proporciones", "según las EE.TT.", "mismo diseño", o "listo para imprimir/publicar" cuando se refieren a un archivo concreto.
- No activar para preguntas generales, conversación, reescritura sin formato técnico, ni solicitudes creativas sin condiciones medibles.

## Principios y restricciones
1. La instrucción actual del usuario es la fuente primaria. Respetar sus restricciones sin sustituir silenciosamente prioridades. Referencias visuales son guía, salvo requisitos explícitos que deben prevalecer.
2. No inventar fichas, certificados, medidas, marcas, proveedores, características o fuentes. Distinguir **dato verificado**, **estimación**, **propuesta** y **pendiente**. Citar documentación externa cuando la tarea lo requiera.
3. **No fabricar evidencias de verificación**: no escribir "89 controles" ni "100 %" sin un registro reproducible de cuáles son y cómo se verificaron.
4. No declarar "cumple" si los requisitos obligatorios no están comprobados. Usar `PENDIENTE` cuando faltan datos o capacidades; `NO CUMPLE` si se ha encontrado una contradicción. Las verificaciones físicas, normativas o de seguridad requieren evidencias externas y no se infieren de la apariencia del diseño.
5. No presentar símbolos de seguridad o planos esquemáticos como certificación. No certificar la fidelidad dimensional basándose solo en el tamaño del lienzo.
6. No proporcionar enlaces de descarga sin verificar que los archivos reales existen. No decir que un archivo está instalado en la cuenta si solo se ha creado localmente.
7. Cuando una herramienta específica (generador de imágenes, editor o conversor) no esté disponible, declarar la limitación y ofrecer una salida compatible, sin simular cambios que no se realizaron.

## Proceso obligatorio: 6 fases

### 1. Extraer restricciones y fijar criterios de aceptación
- Leer *todos* los archivos adjuntos y referencias relevantes; inspeccionar también su aspecto visual cuando importe. Si hay varios documentos, cruzarlos y preservar unidades y versiones.
- Crear matriz interna con campos: `ID | requisito textual | fuente | tipo (P0/P1/P2) | método de prueba | evidencia | estado`.
- `P0`: cantidad exacta, dimensiones y unidades, texto obligatorio, características esenciales, omisiones expresas, archivo solicitado, compatibilidad, integridad, no contradicción y seguridad crítica.
- `P1`: composición, estilo de referencia, jerarquía, legibilidad y circulación representada.
- `P2`: detalles cosméticos que no cambian el encargo.
- Para condiciones implícitas necesarias (p. ej. no solapar una puerta con una columna) crear pruebas explícitas.
- Resolver ambigüedades no críticas con supuestos **declarados**, sin detener innecesariamente el trabajo.

### 2. Planificar la salida y los controles
- Precisar formato, tamaño, resolución, idioma, márgenes, paleta, escalas, fuentes y archivos finales.
- Para datos técnicos, preparar fuentes y establecer cuáles datos no están acreditados.
- Diseñar antes de dibujar los nombres únicos de los objetos contables: seis mesas significan seis objetos productivos, no seis rótulos a costa de mesas adicionales.
- Reservar espacio para cotas, notas, leyendas y salidas/puertas sin cortarlas.

### 3. Construir un borrador real
- Usar herramientas disponibles adecuadas al formato (editor vectorial, SVG, PDF, DOCX, generador de imágenes, etc.).
- Generar contenido editable cuando se solicite. Mantener claves estables (`id`, `data-*`, capas) que permitan contrastar etiquetas y geometría.
- Usar datos oficiales para especificaciones de fabricantes. No deducir las características solo por apariencia.

### 4. Ejecutar doble auditoría
**A. Auditoría objetiva y programática cuando sea aplicable**
- Verificar existencia y apertura del archivo; formato; número de páginas/hojas; dimensiones y resolución; texto presente; ausencia de elementos prohibidos; cantidades exactas de objetos y rótulos.
- Comparar matemáticamente cotas/áreas/porcentajes, con tolerancia explícita.
- En SVG/plano: revisar geometrías, intersecciones, distancias entre objetos, aberturas, perímetro, relación de aspecto real, elementos fuera del lienzo. No usar la razón ancho/alto del PNG como prueba del perímetro interior.
- En PDF/DOCX: extraer texto, revisar tablas, saltos, márgenes, legibilidad y truncamientos. Renderizar el documento para inspeccionar las páginas.
- Usar `scripts/validar_entrega.py` si está disponible y un manifiesto de pruebas. Ese script es un apoyo limitado; nunca sustituye la revisión visual o geométrica profunda.

**B. Auditoría visual**
- Abrir la salida **renderizada**, no solo el código fuente. Revisar el artefacto completo y acercamientos de zonas densas, etiquetas, esquinas y pies.
- Comprobar solapamientos, alineaciones, separación de objetos, bordes cortados, texto pequeño, tipografía, coherencia con referencia y secuencia de lectura.
- En gráficos de seguridad, comprobar que accesos y recorridos no están obstruidos en el esquema. Diferenciar la revisión visual de una validación normativa del local.
- Contrastar la matriz **fila por fila** y registrar `CUMPLE / NO CUMPLE / PENDIENTE`, con evidencia concreta.

### 5. Iterar con criterio de cierre
- Si cualquier `P0` falla, corregir y **repetir la auditoría** de todos los P0 y de las zonas afectadas; no solo tachar el error anterior.
- Si una corrección introduce una nueva interferencia, seguir iterando. Conservar la trazabilidad: versión, fallo y cambio realizado.
- Corregir P1 hasta lograr resultado profesional, siempre que no comprometa P0.
- No fijar un número ficticio de iteraciones. Si el límite de herramientas o tiempo impide terminar, entregar una versión parcial solo si está identificada de forma transparente, con lista de pendientes y sin calificarla de aprobada.
- Terminar con `APROBADO` solo si todos los P0 están cumplidos y los P1 sustanciales revisados; se pueden mantener pendientes que dependan de mediciones o validaciones externas, indicándolos como límites del alcance (p. ej. verificación in situ).

### 6. Entregar resultados y trazabilidad
- Comprobar que cada ruta de descarga existe, que el archivo no está vacío y que abre en el formato anunciado.
- Resumir en lenguaje simple: archivo, cambios principales, número **real** de pruebas efectuadas (si hay registro), problemas corregidos y asuntos no verificables.
- Entregar los formatos solicitados, no otros ficticios. Si se pide SVG + PNG, enlazar ambos reales.
- Si hay información dependiente de evidencia externa, señalarlo explícitamente. No comunicar aprobación absoluta de ingeniería o conformidad de normas sin sustento.

## Checklist especializado
Leer [references/controles_por_formato.md](references/controles_por_formato.md) y aplicar los apartados del tipo de artefacto correspondiente.

## Política de salida
- **APROBADO:** pruebas objetivas P0 satisfactorias + revisión visual satisfactoria + límites de alcance declarados.
- **APROBADO CON OBSERVACIONES:** los obligatorios P0 están correctos, pero hay observaciones menores no críticas.
- **NO APROBADO:** cualquier requisito obligatorio fallido o sin evidencia indispensable.
- **PENDIENTE DE VALIDACIÓN EXTERNA:** mediciones, requisitos regulatorios, pruebas físicas o condiciones del local no comprobables desde el archivo; no deben convertirse artificialmente en "cumple".

## Modo de respuesta del asistente
Trabajar con autonomía y evitar solicitudes repetidas de confirmación cuando se pueda proceder. Si la tarea es extensa, comunicar concisamente el plan y avances útiles. Una vez listo, dar una ficha de entrega breve y honesta con los archivos y los controles relevantes. Mantener el artefacto visualmente fiel al diseño indicado, sin decoraciones no solicitadas.
