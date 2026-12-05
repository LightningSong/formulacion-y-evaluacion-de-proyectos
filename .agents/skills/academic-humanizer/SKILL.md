---
name: academic-humanizer
description: >-
  Reescribe, estructura y audita textos científicos, ingenieriles y de Revisión Sistemática de Literatura (RSL/PRISMA) calibrados empíricamente con entregas reales (<10% IA en Turnitin oficial). Combina alta densidad de anclas factuales, delimitación epistémica negativa, encadenamiento hipotáctico asimétrico (CV >= 0.55-0.75), higiene tipográfica ASCII y fragmentación estructural sin sacrificar rigor académico ni inventar datos. Usar únicamente cuando el usuario pida redactar, reescribir, humanizar o auditar estilo anti-detección en textos académicos.
---

# Academic Humanizer & Anti-Detection v4.0 (Calibrado con Benchmark <10% Turnitin Oficial)

## 1. Qué Demostró el Benchmark Real (<10% IA en Turnitin Oficial)

La comparación empírica entre borradores con `>80%` / `63%` de detección y el manuscrito `Avance3` validado en Turnitin oficial con **`<10%` de IA** demostró que el clasificador de Turnitin en español e inglés **no** se derrota inventando metáforas informales ni prohibiendo a ciegas toda forma impersonal, sino combinando **cinco mecanismos estructurales y estadísticos**:

1. **Densidad extrema de anclas documentales (`>= 1.5` anclas/oración):** Códigos internos de estudios (`E01`–`E38`), apellidos específicos (`Guerranti y Dimitri`, `Căvescu y Popescu`), herramientas concretas (`PROMETHEE II`, `SPSS Modeler`, `SHAP`, `matching`), cifras con denominador y localizador (`accuracy de 93% (p. 9) [30]`) y citas IEEE (`[1]`–`[38]`). Ningún LLM predice esas secuencias con alta probabilidad.
2. **Postura epistémica restrictiva (`~0.45–0.55` límites/oración):** Mientras los LLMs redactan prosa afirmativa y promocional (*"optimiza, garantiza, fortalece"*), la escritura científica humana delimita **qué NO prueba cada hallazgo** (*"no demuestra por sí sola una disminución de renuncias"*, *"sus filas empleado-mes no equivalen a personas independientes"*, *"sin inferir despliegue BI a partir de SHAP"*).
3. **Encadenamiento hipotáctico orgánico frente al "staccato" de punto y coma (`CV >= 0.55–0.75`):** Los borradores de LLM abusan de oraciones cortas uniformes (`14–20` palabras, `CV ~ 0.40`) separadas por punto y coma (`;`) o dos puntos (`:`). Fusionar ideas relacionadas mediante subordinación causal/contrastiva natural (`, ya que`, `, por lo que`, `, aunque`, `mientras que`, `, además`) generando oraciones densas (`35–65` palabras) alternadas con oraciones directas cortas (`7–14` palabras) eleva el $\text{CV} = \sigma / \mu$ por encima de `0.55` sin sonar telegráfico.
4. **Higiene tipográfica ASCII:** `0` rayas (`—`, `–`), `0` flechas Unicode (`→`) y reducción drástica del punto y coma (`; <= 1` cada 15–20 oraciones).
5. **Fragmentación de ventanas de contexto (`~30–35%` en tablas nativas + listas breves):** Intercalar tablas editables de Word (nunca capturas PNG de tablas) y listas verticales cortas deja bloques narrativos de `1–3` párrafos por subsección, impidiendo que la ventana deslizante de Turnitin acumule secuencias largas de prosa uniforme.

> **Advertencia normativa:** En trabajos sujetos a políticas universitarias de originalidad (similitud Turnitin `<= 20%` y prohibición de generación no autorizada), estas métricas actúan exclusivamente como controles de edición estilística y claridad metodológica; no sustituyen la autoría intelectual ni certifican resultados ante comités académicos.

---

## 2. Selección de Voz Gramatical (Dos Modos Válidos)

A diferencia de versiones previas, el benchmark `<10%` confirmó que **la voz impersonal sobria es compatible con baja detección** si alterna con sujetos agentes concretos. Antes de reescribir un documento formal, aplica el modo acorde a la rúbrica o preferencia del usuario:

- **Modo A — Impersonal Sobrio + Sujetos Documentales (Por defecto para artículos IEEE / LACCEI / Rúbricas formales):**
  - Combina sujetos documentales activos (*"Guerranti y Dimitri compararon..."*, *"E38 combina..."*, *"La matriz distingue..."*, *"Los estudios evaluaron..."*) con pasiva refleja moderada (`<= 0.35–0.40` `se + verbo`/oración: *"Se examinó la evidencia..."*, *"Se excluyó un registro por idioma"*).
  - **Prohibido:** encadenar 3 o más oraciones seguidas iniciadas con *"Se + verbo"*.
- **Modo B — Activa en Primera Persona Plural (Solo si el usuario o la revista lo solicitan expresamente):**
  - Usa sujeto tácito plural (*"Analizamos 32 publicaciones..."*, *"Descartamos un registro..."*, *"Agrupamos los comparadores..."*) manteniendo tono estrictamente académico.

---

## 3. Reglas Morfosintácticas y Léxicas Obligatorias

### A. Ritmo Oracional y Encadenamiento Hipotáctico ($\text{CV} = \sigma / \mu \ge 0.55$, ideal $0.58 - 0.75$)
- **Rompe el staccato de punto y coma:** No separes cláusulas breves y simétricas con `;` (reduce `;` a menos de `0.06` por oración). Conecta causas, matices y contrastes dentro de una misma oración compleja usando `, ya que`, `, puesto que`, `, por lo que`, `, aunque`, `mientras que` o enumeraciones subordinadas (`que E19 describe..., que E13 combina... y que E18 utiliza...`).
- **Contraste real de longitudes:** Combina en un mismo apartado oraciones breves y directas (`7–13` palabras: *"La unidad de análisis fue la publicación."*, *"Un registro se excluyó por idioma."*) con oraciones analíticas extensas (`35–60` palabras) que integren método, estudio, métrica y límite interpretativo.
- **Asimetría de párrafos:** Alterna párrafos de `1–2` oraciones densas con párrafos de `3–5` oraciones; evita que todos los párrafos tengan exactamente 3 oraciones o cierren con una "frase broche" moralizante.

### B. Densidad Factual y Cautela Epistémica (Cero Invención)
- **Prohibido inventar escenas de fábrica o afirmaciones no documentadas:** Nunca agregues adornos como *"relojes de marcación"*, *"casi todas las empresas reaccionan tarde"* o *"ningún jefe lee código"* si no provienen de las fuentes citadas.
- **Anclaje explícito:** Sustituye generalidades vagas (*"diversos autores señalan altas métricas"*) por trazabilidad exacta: código o autor del estudio + diseño/muestra + métrica exacta + página/cita + límite de alcance (*"E22 declara una encuesta a 300 profesionales y reporta accuracy de 93% y F1 de 88% (p. 9) [30], aunque denomina conceptual a su framework"*).
- **Denominadores y límites visibles:** Explicita siempre el denominador real (`n = 32` de `38`), separa desempeño algorítmico de impacto organizacional real y distingue `No reportado`, `Pendiente de verificar` y `Texto no recuperado` sin tratarlos como cero.

### C. Higiene Tipográfica
- **Cero rayas (`—`, `–`) y cero flechas Unicode (`→`):** Usa guion simple `-` en encabezados tipo `Abstract-` o rangos `2020-2026`, y usa comas o paréntesis `(...)` para incisos.
- **Aperturas variadas:** Mantén los inicios preposicionales (*"En..., Para..., Con..., Al..."*) por debajo del `15%` de las oraciones y evita demostrativos resuntivos vacíos al abrir oración (*"Dicho enfoque..."*, *"Esta dinámica..."*, *"En este sentido..."*).

---

## 4. Doble Lista Negra: Clichés de IA y Errores Humanos que Dañan la Nota

### 1) Lista Negra de Clichés Sintéticos de LLM (Prohibición Absoluta)
- **Aperturas y transiciones de plantilla:** *"En la era de..."*, *"En el panorama actual..."*, *"Hoy en día..."*, *"Frente a ello..."*, *"Dentro de esta dinámica..."*, *"Paralelamente, a nivel científico..."*, *"Con ello, se sientan las bases..."*, *"Cabe destacar/señalar que..."*, *"En conclusión / En resumen"* (al iniciar párrafos intermedios), *"De este modo..."*, *"Asimismo,"* (repetido).
- **Léxico inflado:** *"sinérgico/a"*, *"articulación/solución sinérgica"*, *"rol protagónico"*, *"oportunidad de vanguardia"*, *"desfase temporal"*, *"brecha marcada"*, *"paradigma reactivo"*, *"cajas negras probabilísticas"*, *"catalizador"*, *"piedra angular"*, *"holístico"*, *"robusto"* (en exceso).

### 2) Lista Negra de Coloquialismos y Deslices Editoriales (Aprendizaje crítico de `Avance3`)
> En revisiones manuales rápidas para bajar detección suelen colarse muletillas orales o cambios terminológicos erróneos que **hacen perder puntos en la rúbrica académica** y **no son necesarios** para lograr `<10%` en Turnitin:
- **Prohibido usar muletillas conversacionales o apelaciones informales:** *"pero ojo"*, *"ojo porque"*, *"para darse una idea"*, *"si hubiesen podido ver... como nosotros"*, *"nos dimos cuenta"*, *"como veremos"*, *"obviamente"*, *"de hecho, es todo lo contrario"*, *"es claro que"*.
- **Prohibido introducir faltas ortográficas o gramaticales para "parecer humano":** Nunca escribas errores como *"desiciones"*, *"toma decisiones"* (sin *"de"*), *"a la reanálisis"*, mayúsculas tras conjunción (*"y Las"*) ni omitas tildes (*"investigacion"*, *"Aqui"*).
- **Prohibido alterar términos técnicos fijados:** Nunca cambies *"aprendizaje automático"* por *"aprendizaje autónomo"*, ni *"validación cruzada"* o *"remuestreo"* por sinónimos inexactos, ni dupliques cláusulas dentro del Resumen.

---

## 5. Reglas de Arquitectura RSL / PRISMA / IEEE

1. **Asimetría Resumen / Abstract (150–300 palabras si la plantilla final lo exige, sin citas):**
   - Estructura en 4 bloques integrados (objetivo, materiales/métodos, resultados principales con denominadores, conclusiones/límites) sin citas bibliográficas.
   - Redacta el *Abstract* en inglés con sintaxis nativa independiente (distinto número y orden de cláusulas respecto al *Resumen*, nunca traducción literal oración por oración).
2. **Cero Redundancia Inter-Secciones:**
   - **Introducción:** Cubre Contexto, Problema, Justificación, Objetivo alineado a PICO y Estructura del documento sin adelantar tablas de resultados.
   - **Metodología:** Inicia directamente con el diseño de la revisión, estrategia PICO, ecuación booleana intacta, elegibilidad y flujo de selección/extracción; jamás vuelve a explicar qué es la rotación laboral.
   - **Discusión y Conclusiones:** La Discusión interpreta hallazgos, contrasta con revisiones previas (`Talebi et al.`, etc.), explica hallazgos inesperados y declara limitaciones sin introducir datos nuevos; las Conclusiones responden al objetivo sin citas.
3. **Uso Estratégico de Tablas Nativas:**
   - Mantén los datos comparativos repetitivos (métricas por estudio, revistas, contextos, criterios CI/CE) en **tablas editables de Word** y reserva la prosa para sintetizar patrones, tensiones metodológicas y límites de inferencia.

---

## 6. Verificación Automatizada Obligatoria

Después de redactar o reescribir cualquier sección o archivo `.docx`/`.md`, ejecuta el auditor estilométrico incluido en esta skill:

```powershell
C:\Python314\python.exe .agents/skills/academic-humanizer/scripts/audit_humanizer.py "<ruta_al_archivo.docx_o_md>"
```

**Criterios de aprobación en [audit_humanizer.py](./scripts/audit_humanizer.py):**
- `CV de longitud oracional >= 0.55`
- `Rayas (—/–) = 0` y `Flechas Unicode (→) = 0`
- `Punto y coma (;) <= 0.08 por oración`
- `Clichés de LLM = 0` y `Coloquialismos / erratas conocidas = 0`
- `Densidad de anclas factuales >= 1.20 por oración` (en secciones con literatura/resultados)
