# Semana 06 — Sesión 12: Casos Prácticos a Desarrollar (DAP y Layout)

> **Archivo original:** `S06 S12 Casos a desarrollar_KOBOBO.pdf` (12 páginas)  
> **Estructura común por equipo:** Consigna + 3 Pasos de trabajo (15 min) + Entregable grupal rápido de 1 página (`1. Matriz Resumen DAP con los 5 símbolos`, `2. Propuesta y justificación de Layout`, `3. Punto Crítico de Control PCC Go/No-Go`).

---

## 🗺️ Matriz Comparativa de los 6 Casos S06_S12

| Grupo / Proyecto | Escala / Área | Problema Central de Flujo y Espacio | Layout Recomendado en Consigna | PCC Go/No-Go y Meta |
|:---|:---|:---|:---|:---|
| **1. Los Carnívoros** *(Planta Cárnica Lurín)* | Inicio `150 kg/día` vs. maquinaria `3 t/día` (`3,400 kg/mes`) | Cruces áreas sucias/limpias, rotura cadena frío (`0–4 °C`, `-18 °C`), demora `D` en despiece | **Layout Por Producto / En Línea en "U"** o **Celular/Mixto** separando zonas sucias/limpias | Inspección sanitaria SENASA y temperatura previa a empacado al vacío |
| **2. Taller Kaisen** *(Sofás Cama VES)* | `66 u/mes` (`3 u/día`, demanda `50 u/mes`) | Polvo/viruta de carpintería contamina espumas/telas de tapicería; retrocesos | **Layout Celular o Mixto** con aislamiento acústico/polvo entre carpintería y área limpia | Prueba **Go/No-Go** del mecanismo metálico articulado antes de engrapar tela |
| **3. AgroTrace** *(Plataforma Digital B2B2C Lima Sur)* | Piloto `10–15` productores, `50–100` lotes | Demora **hasta 48 h** en validación manual de certificado SENASA; arquitectura UI | **Layout funcional de 4 áreas** (Dirección, IT, Datos, Admin) + **Arquitectura UI $\le 3$ clics / $\le 5$ s** | Validación automática de resolución SENASA vigente antes de activar código QR |
| **4. Proyectados** *(Planta Pirólisis NFU VES)* | `4,000 m²` (nave `2,500 m²`) | Almacenamiento NFU obstruye vías internas; cruce biochar/acero con aceite inflamable | **Layout Híbrido en "U"** o **Por Producto con celdas de seguridad** para inflamables | Inspección **Go/No-Go** de filtrado/condensación (LMP MINAM) y enfriamiento seguro del reactor |
| **5. SIGMA** *(Áreas Verdes UTP Lima Sur)* | Tramos Av. Mateo Pumacahua–Pedro Miota (`50 m²` / `100 m²`, total `>2,000 m²`) | Cruce de voluntarios, daños por sol y pruebas de riego tardías tras tapar raíces | **Layout Celular por cuadrillas (`50 m²`)** con acopio a la sombra y zona cisterna | Prueba **Go/No-Go** de presión/estanqueidad del riego por goteo antes de tapar raíces |
| **6. Frutiva Perú (Visionarios)** *(Jugos Pasteurizados Lurín km 40)* | `400 m²`, `1,000 L/día` (`260,000 L/año`, 6 sabores) | Cruce zona sucia (recepción/lavado) con limpia (pasteurizado/llenado); espera `D` degrada vitamina C | **Layout Por Producto en "U"** separando estrictamente área húmeda/sucia y área esterilizada | Control **Go/No-Go** de pasteurización, cierre hermético y vacío antes del etiquetado |

---

## 🧠 Mapa Conceptual y Flujo Común del Entregable (`15 min`)

```mermaid
flowchart LR
    S["5 Símbolos ASME DAP<br/>◯ Operación | ☐ Inspección<br/>⇨ Transporte | D Demora | ▽ Almacén"] --> P1["Paso 1: Matriz Resumen DAP<br/>(Contar, reducir D/⇨ y eliminar retrocesos)"]
    P1 --> P2["Paso 2: Propuesta de Layout<br/>(Línea en 'U', Celular o Funcional/UI)"]
    P2 --> P3["Paso 3: PCC Go/No-Go<br/>(Control obligatorio previo al cierre)"]
```

```mermaid
mindmap
  root((Casos S06 S12: DAP y Layout))
    Los Carnívoros (Lurín)
      Layout en U / Celular sucio vs limpio
      PCC: Temperatura + SENASA antes del vacío
    Taller Kaisen (VES)
      Layout Celular aislando polvo/viruta
      PCC: Prueba Go/No-Go del mecanismo clic
    AgroTrace (Lima Sur)
      Layout funcional 4 áreas + UI <= 3 clics
      PCC: Validación automática SENASA pre-QR
    Proyectados (VES)
      Layout Híbrido en U + celdas inflamables
      PCC: LMP MINAM y enfriamiento seguro reactor
    SIGMA (Lima Sur)
      Layout Celular por cuadrillas de 50 m2
      PCC: Presión y estanqueidad del riego por goteo
    Frutiva Perú (Lurín km 40)
      Layout en U área húmeda vs esterilizada
      PCC: Pasteurización, cierre hermético y vacío
```

---

## Detalle de Requerimientos ASME por Caso
1. **Los Carnívoros (Págs. 1–2):** Contabilizar `◯, ☐, ⇨, D, ▽` desde recepción/romana hasta congelado, reduciendo recorridos y manteniendo separación sanitaria.
2. **Taller Kaisen (Págs. 3–4):** Columna principal Madera/Tableros + ramales Espuma/Tela y Herrajes; registrar `⇨` entre estaciones e inspecciones antes del tapizado y embalaje final.
3. **AgroTrace (Págs. 5–6):** Adaptación ASME a flujo de datos: `◯` (registro/procesamiento/QR), `☐` (SENASA/autenticación), `⇨` (transferencia vía API/internet), `D` (latencia/validación manual), `▽` (custodia en nube).
4. **Proyectados (Págs. 7–8):** Flujo NFU $\rightarrow$ reactor + 3 subproductos (aceite pirolítico, biochar, acero); `⇨` (montacargas, bombeo aceite, transporte magnético); `D` (enfriamiento de reactor); zonas ventiladas e inflamables.
5. **SIGMA (Págs. 9–10):** `◯` (limpieza, hoyado, hidrogel, siembra, tendido), `☐` (profundidad, estanqueidad), `⇨` (acarreo plantones), `D` (espera cisterna), `▽` (acopio a la sombra).
6. **Frutiva Perú / Visionarios (Págs. 11–12):** Garantizar inocuidad DIGESA/BPM, flujo continuo sin cruces ni demoras en tanques mezcladores para preservar vitamina C de camu camu y aguaymanto.
