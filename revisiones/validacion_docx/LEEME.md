# Pruebas de validación de los Word

`validar_docx.py` deduce la raíz del proyecto desde su propia ubicación y revisa los tres documentos de `entregables/APF Word/`. Requiere Python con `lxml`, `Pillow` y `pypdf`; en Codex utilizar el runtime de dependencias de documentos resuelto con `load_workspace_dependencies`, sin instalar paquetes en el proyecto.

```powershell
& $runtimePython revisiones/validacion_docx/validar_docx.py --pdf-dir $carpetaQA
& $runtimePython revisiones/validacion_docx/validar_organizacion.py
```

`$runtimePython` debe contener la ruta absoluta del intérprete y `$carpetaQA` la carpeta con `apf1.pdf`, `apf2.pdf` y `apf3.pdf` recién exportados desde los Word correspondientes. Los PDF de esta revisión se generaron con Microsoft Word, abierto en segundo plano y en modo de solo lectura, y se renderizaron a PNG para revisión visual. No se entregan como versiones académicas adicionales. Si no se pasa `--pdf-dir`, el script omite paginación/PDF; ese recorrido no sustituye la revisión completa.

Para repetir la revisión desde otro entorno, usar un intérprete de Python con las dependencias indicadas y ejecutar los comandos desde la raíz del proyecto. Los scripts comprueban documentos existentes y escriben resultados en esta carpeta. Para producir el Word hay que efectuar la conversión antes de validarlo.

Las huellas de referencia corresponden al cierre documentado de los avances. El SVG se verifica comparando sus bytes con el archivo vectorial incrustado y comprobando que la figura lo utiliza. Comprobar que las huellas del resultado corresponden a los archivos evaluados antes de citar sus conclusiones.

La fuente vigente de APF3 es el Word con escenario adverso integrado aportado por el usuario el 15 de noviembre. Su edición tiene 25 páginas, 32 tablas y cuatro anexos técnicos. [apf3_edicion_editorial.json](apf3_edicion_editorial.json) identifica la fuente, los respaldos, las correspondencias editoriales, los párrafos añadidos y las tres casillas de C/B completadas. `validar_docx.py` detecta esta versión y utiliza `validar_apf3_adverso.py` para cotejar el Word con esa fuente. Compara todas las celdas y admite únicamente las tres completadas que constan en el registro. Reconstruye sus cobros y desembolsos, comprueba los C/B y concilia sus VAN con tolerancia de S/ 0.02 para el redondeo observado. Verifica la prosa y las imágenes, reproduce los cronogramas de 36 y 60 meses, comprueba la tesorería de 24 meses y recalcula los principales VAN y TIR. Los APF1 y APF2 mantienen sus comprobaciones anteriores. El Markdown de APF3 quedó conciliado con este Word el 4 de diciembre de 2026. La versión anterior se conserva en respaldo. Las validaciones de 528 y 717 pruebas corresponden a revisiones anteriores.

- [resultado_validacion.json](resultado_validacion.json): resultados de las comprobaciones y huellas de archivos/imágenes.
- [calculos.json](calculos.json): flujos e indicadores reproducidos.
- [organizacion.json](organizacion.json): estructura y enlaces de los archivos enumerados en el script. El validador de organización conserva una fecha fija del 13 de noviembre y omite CLAUDE.md y GEMINI.md. Para revisar esos puntos de entrada, comprobar sus enlaces directamente.
- [comparacion_visual.json](comparacion_visual.json): registro histórico de 81 páginas de la exportación anterior idénticas en píxeles a la última revisión visual de origen.
- [Informe académico y visual](../VALIDACION_FINAL_APF1_APF2_APF3.md): dictamen humano por rúbrica y límites de las pruebas.
- [Pendientes vigentes](../PENDIENTES_VIGENTES.md): acciones y evidencia requerida para cerrar observaciones.

La salida `1` indica al menos un fallo abierto. `PASS` confirma únicamente lo nombrado en cada prueba. El script no asigna notas, no determina permisos de un predio ni evalúa la sustentación; los puntos de revisión gráfica, fuentes y sentido académico están en el informe.
