# Semana 06 — Sesión 11: Casos Prácticos a Desarrollar (DOP y Proceso Productivo)

> **Archivo original:** `S06 S11 Casos a desarrollar_DVGBOV.pdf` (13 páginas)  
> **Contexto:** Casos aplicados por equipo emprendedor de la Sección 37263 utilizando simbología ASME / ISO 9000, clasificación de flujo/tecnología y Puntos Críticos de Control (PCC).

---

## 🗺️ Mapa Conceptual de los 6 Casos S06_S11

```mermaid
mindmap
  root((6 Casos Prácticos S06 S11 - DOP))
    Los Carnívoros
      Planta cárnica en Lurín 3,400 kg/mes
      Cuello de botella: despiece vs empacado al vacío
      Inspección SANITARIA SENASA y 0-4 °C
    Taller Kaisen
      Sofás cama 60 u/mes VES
      Principal Madera + 3 ramales Espuma/Tela, Herrajes, Embalaje
      Inspección Go/No-Go antes tapizado
    Los Cinco AgroTrace
      Plataforma B2B2C QR trazabilidad orgánica
      Demora 48h validación manual SENASA
      Validación API < 5 min
    Planta Proyectados
      Pirólisis NFU en VES 3 subproductos
      Ramales: Acero, Gas/Aceite pirolítico, Biochar
      PCC LMP MINAM scrubbers
    Grupo SIGMA
      RSU Área verde Av Mateo Pumacahua VES
      Principal Suelo/Siembra + Ramal Riego goteo
      PCC Prueba presión antes del tapado
    Visionarios Frutiva Perú
      Jugos naturales Lurín 1,000 L/día
      Corregir error Almacenamiento Triángulo inv y demora térmica Vitamina C
      PCC Cierre hermético y vacío
```

---

## Matriz Comparativa y Ficha Completa de los 6 Casos

### Caso 1: Grupo **"Los Carnívoros"** — *"El cuello de botella y la estandarización"* (Págs. 1–2)
* **Contexto:** Procesadora de cortes cárnicos en Lurín para supermercados y HORECA (`3,400 kg/mes`).
* **Problemas identificados:** Acumulación de cortes tras despiece/deshuesado frenando el empacado al vacío; inspecciones sanitarias (`0–4 °C`) y gramaje empíricas; falta de un DOP ASME.
* **Desafío:**
  1. Construir DOP completo con `◯` (pesado, corte, despiece, empacado al vacío, etiquetado) y `☐` (inspección SENASA, temperatura `0–4 °C`, gramaje) numerados cronológicamente hasta congelado/refrigerado.
  2. Clasificar flujo productivo (**en línea/serie vs. lotes vs. taller**) para `3,400 kg/mes`.
  3. Identificar cuello de botella (despiece vs. empacado al vacío), **PCC Go/No-Go** (DIGESA/SENASA) y redistribución.
  4. *Entregable:* Lienzo DOP + Cuadro Resumen (`◯`, `☐`, combinadas).

### Caso 2: Grupo **"Kaisen"** — *"El reto de la personalización y los cuellos de botella"* (Págs. 3–4)
* **Contexto:** Taller en Villa El Salvador para muebles multifuncionales (sofás cama, demanda `50 u/mes`, capacidad `66 u/mes` = `3 u/día`).
* **Problemas:** Desbalance carpintería vs. tapicería; controles tardíos cuando el sofá ya está embalado generando reprocesos; falta de DOP unificado.
* **Desafío:**
  1. DOP con **línea principal** (*Madera/Tableros*) + **3 alimentadores**: (1) *Espuma y Tela*, (2) *Mecanismo metálico/Herrajes*, (3) *Accesorios y embalaje*, cerrando con `▽` Almacenamiento.
  2. Clasificar **flujo** (*lotes* vs. *intermitente/taller* para `50 u/mes` personalizados) y **tecnología** (mecánico/semi-industrial).
  3. Identificar cuello de botella y ubicar inspección `☐` crítica *Go/No-Go* del mecanismo metálico **antes** del tapizado.

### Caso 3: Grupo **"Los Cinco"** — *"Optimizando el flujo de datos y la validación en AgroTrace"* (Págs. 5–6)
* **Contexto:** Plataforma digital B2B2C en la nube con códigos QR para trazabilidad orgánica (`10–15` productores piloto, `50–100` lotes).
* **Problemas:** Validación manual SENASA tarda **hasta 48 h**; comercialización logró generar QR sin resolución vigente (riesgo ético/legal).
* **Desafío:**
  1. DOP de **servicio digital** integrando *Línea Principal B2B SaaS* + *Línea Secundaria App B2C* usando `◯` (registro, QR, nube, renderizado) y `☐` (validación SENASA, autenticación).
  2. Clasificar flujo (¿continuo vs. lotes por cosechas?) y sustentar arquitectura **Digital/Inteligente** escalable.
  3. Ubicar **PCC Go/No-Go** bloqueando impresión QR sin SENASA y proponer automatización vía API (`< 5 min`).

### Caso 4: Grupo **"Proyectados"** — *"Proceso térmico de pirólisis e integración de subproductos"* (Págs. 7–8)
* **Contexto:** Planta de valorización de Neumáticos Fuera de Uso (NFU) en VES mediante pirólisis generando 3 subproductos: **aceite pirolítico**, **biochar (negro de carbón)** y **acero recuperado**.
* **Problemas:** Desfragmentación en 3 fases físicas simultáneas; descalce entre reactor por lotes y condensación continua; falta de puntos formales de inspección de azufre/pureza/emisiones (LMP MINAM).
* **Desafío:**
  1. DOP ramificado: *Columna vertebral* (`NFU -> Desalambrado -> Reactor`) $\rightarrow$ **Ramal 1 (Metálica)**, **Ramal 2 (Gaseosa/Líquida: condensación + recirculación gas + aceite)**, **Ramal 3 (Sólida: biochar)** hasta `▽` por subproducto.
  2. Clasificar flujo (**lotes** vs. **híbrido reactor lotes / condensación continua**) y justificar tecnología **Automatizada / Digital-SCADA** (control T°/P° y prevención de riesgos inflamables).
  3. Ubicar cuello de botella y **PCC Go/No-Go** en depuración (*scrubbers*/filtros LMP MINAM).

### Caso 5: Grupo **"SIGMA"** — *"Acondicionamiento y mantenimiento sostenible del área verde"* (Págs. 9–11)
* **Contexto:** Proyecto RSU en Av. Mateo Pumacahua – Av. Pedro Miota (VES) para compensar déficit de área verde (`1.4–1.5 m²/hab` vs. `8 m²/hab` OMS) con plantas nativas (SERPAR) y riego por goteo.
* **Problemas:** Voluntariado desordenado; prueba de estanqueidad del riego hecha *después* de tapar raíces; ausencia de DOP ambiental.
* **Desafío:**
  1. DOP de servicio ambiental: *Línea Principal (Acondicionamiento suelo y vegetación)* + *Ramal Secundario (Sistema de riego por goteo)* incluyendo `▽` acopio temporal.
  2. Clasificar flujo (**por proyectos** vs. **por lotes/tramos** para `>2,000 m²`) y tecnología **híbrida Manual + Mecánica/Semi-automatizada** (riego con temporizadores/hidrogel).
  3. Ubicar cuello de botella y **PCC Go/No-Go** del riego antes del tapado de raíces (`tiempo ciclo por 100 m²`).

### Caso 6: Grupo **"Visionarios"** — *"Estandarización, balance térmico y corrección del DOP en Planta Frutiva Perú"* (Págs. 11–13)
* **Contexto:** Planta agroindustrial de jugos pasteurizados naturales en Lurín (`1,000 L/día`, `260,000 L/año`, demanda `598,677 L/año`, 6 frutas, envases `255 ml`, `500 ml`, `1 L`).
* **Problemas:** Error de simbología (paso 13 *Almacenamiento* graficado con `◯` en vez de `▽`); falta de ramales secundarios; tanques batch antes de pasteurizador continuo degradan **vitamina C** por demora `D` a temperatura ambiente; falta inspección de sellado hermético y vacío pre-etiquetado.
* **Desafío:**
  1. DOP corregido (ej. camu camu / aguaymanto) integrando **Ramal 1 (Agua tratada + ácido cítrico/vitamina C)** y **Ramal 2 (Botellas y tapas)** con simbología estricta `◯`, `☐`, `D`, `▽`.
  2. Clasificar flujo (**en línea/serie** vs. **híbrido batch mezcla / continuo pasteurización-envasado**) y tecnología de línea de 9 máquinas (**Mecánica** vs. **Automatizada**).
  3. Identificar cuello de botella térmico/físico entre las 12 etapas y ubicar **PCC Go/No-Go** de cierre hermético/vacío.
