# Semana 17 – Sesión 34: Implementación del Plan de Riesgo del Proyecto

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Unidad:** Unidad 4 – Análisis de Riesgos e Incertidumbre en el Proyecto  
> **Archivo fuente:** `SEM17_SESION34_ForEvalProyectos.pdf` (`36` diapositivas)  
> **Cierre en diapositivas:** Código QR *"CALIFICACIÓN EXPANSIÓN UTP LIMA SUR"*.

---

## 1. Propósito de la Sesión y Caso Motivador

- **Logro:** Al finalizar la sesión, el estudiante valorará la utilidad de la simulación con el **método Monte Carlo** y del análisis del riesgo mediante la interpretación de escenarios con incertidumbre para **implementar acciones concretas que aumenten la viabilidad del proyecto**.
- **Caso motivador — *AgroVerde S.A.C.* (Planta procesadora de productos orgánicos):** Tras aplicar Monte Carlo detectaron dos riesgos críticos:
  1. Retrasos en entrega de maquinaria importada ($40\%$ de probabilidad $\Rightarrow$ $+2\text{ meses}$ de retraso y penalidades contractuales).
  2. Falta de mano de obra calificada local durante el montaje ($+20\%$ en costos de contratación externa).
  - **Error:** No implementaron ningún plan de acción ni contingencia. Ambos eventos ocurrieron y causaron **$\$80{,}000$ de pérdida directa**.
  - **Solución ejecutada:** El nuevo gerente implantó acuerdos alternativos con proveedores, capacitación exprés local y cláusulas de contingencia contractuales, logrando contener futuras desviaciones.

```mermaid
mindmap
  root((Implementación del Plan de Riesgo))
    De Análisis a Acción
      El plan acompaña todo el Ciclo de Vida (Inicio -> Cierre)
      Pasar de predicción estadística a ejecución preventiva
    4 Estrategias de Respuesta
      1. Evitar (eliminar causa)
      2. Mitigar (reducir prob. o impacto)
      3. Transferir (seguro o tercero)
      4. Aceptar (monitorear o reservar)
    Planes Operativos Diferenciados
      Plan de Contingencia (evento previsto y planeado)
      Plan de Emergencia (evento imprevisto y urgente)
    Gobernanza y Herramientas
      Responsables por rol + Matriz RACI + WBS
      Matriz de asignación de recursos
      Registro de Riesgos vivo (Risk Register)
      KRI, Dashboards (Semáforo), Reuniones y Auditorías
```

---

## 2. Análisis vs. Acción y el Plan en el Ciclo de Vida (5 Etapas)

### 2.1 Diferencia Fundamental: Análisis del Riesgo vs. Implementación

| Aspecto | Análisis del riesgo (Sesión 33) | Implementación del plan de riesgo (Sesión 34) |
|---|---|---|
| **¿Qué es?** | Identificar, clasificar y cuantificar riesgos | Aplicar medidas concretas para prevenir o controlar |
| **¿Cuándo ocurre?** | Etapa de planificación y preinversión | Durante la ejecución y operación del proyecto |
| **Herramientas usadas** | Matriz de riesgo, simulaciones (Monte Carlo) | Planes de respuesta, monitoreo, control de cambios |
| **Resultado esperado** | Priorización de riesgos y escenarios posibles | Acciones ejecutadas ante riesgos y seguimiento efectivo |

### 2.2 El Plan de Riesgos Acompaña las 5 Fases del Proyecto

```mermaid
flowchart LR
    F1["1. Inicio<br/>Riesgos estratégicos y viabilidad<br/>(ej. autoridades en Electrificación /<br/>regulación en Clínica Móvil)"] --> F2["2. Planificación<br/>Matriz + Monte Carlo + RACI<br/>(ej. demoras DIGESA Cervecería)"]
    F2 --> F3["3. Ejecución<br/>Activar medidas y contingencias<br/>(ej. desvíos ante protestas /<br/>promoción comunitaria)"]
    F3 --> F4["4. Monitoreo y Control<br/>Tracking en tiempo real y ajustes<br/>(ej. alza de insumos / revisión rutas)"]
    F4 --> F5["5. Cierre<br/>Auditoría final y lecciones aprendidas<br/>(ej. mitigación vandalismo /<br/>protocolos mantenimiento)"]
```

---

## 3. Estrategias de Respuesta, Contingencia y Emergencia

### 3.1 Cuatro Estrategias de Respuesta (Proactivas $\leftrightarrow$ Reactivas)

| Estrategia | Definición operativa | Ejemplo aplicado en clase | Relación con Monte Carlo |
|---|---|---|---|
| **1. Evitar el riesgo** | Eliminar de raíz la causa del riesgo | Cambiar de proveedor ante alto riesgo de incumplimiento | Remueve la cola extrema en el modelo |
| **2. Mitigar el riesgo** | Reducir probabilidad de ocurrencia y/o impacto | Capacitar al personal antes de operar nueva tecnología | Estrecha la varianza de las distribuciones |
| **3. Transferir el riesgo** | Trasladar el impacto financiero a un tercero | Contratar seguro para maquinaria importada | Acota el impacto máximo mediante prima fija |
| **4. Aceptar el riesgo** | Decidir no intervenir preventivamente pero monitorear | Asumir retrasos leves en temporada alta con medidas reactivas | Se cuantifica su impacto aceptado en reserva |

### 3.2 Plan de Contingencia vs. Plan de Emergencia

| Dimensión | Plan de Contingencia | Plan de Emergencia |
|---|---|---|
| **Naturaleza** | Acciones alternativas **predefinidas** que se activan si ocurre un riesgo mapeado | Acciones **inmediatas** ante un evento crítico no previsto |
| **Tipo de evento** | Ocurrencia de riesgo identificado | Evento crítico imprevisto / crisis súbita |
| **Aspecto clave** | **Previsto y planeado** | **Imprevisto y urgente** |
| **Ejemplo de clase** | Uso de paneles solares portátiles si falla el generador rural | Contacto directo médico y vehículo de reemplazo tras accidente |

---

## 4. Asignación de Responsables, Gobernanza y Monitoreo

```mermaid
flowchart LR
    RN["Riesgo No Asignado"] --> AP["Asignar Propietario<br/>(por rol: RACI + WBS)"]
    AP --> AR["Asignar Recursos<br/>(presupuesto y soporte)"]
    AR --> RG["Riesgo Gestionado"]
```

### 4.1 Instrumentos de Ejecución y Seguimiento (5 Herramientas)

1. **Registro de Riesgos Actualizado (*Risk Register*):** Lista viva de riesgos activos, probabilidad, impacto, propietario por rol (RACI/WBS), acciones previstas y estado (ej. *Agua Envasada*: actualización del riesgo de falla en embotelladora e inventario preventivo de repuestos críticos).
2. **Indicadores Clave de Riesgo (*KRI — Key Risk Indicators*):** Señales de alerta temprana antes de que el riesgo golpee (ej. *Alerta Vecinal*: `tiempo promedio de respuesta del proveedor de software > 24 horas`; tras $3$ incidentes se activa cambio de proveedor).
3. **Dashboard de Seguimiento (Semáforo de Riesgos):** Panel visual por estado crítico: **Rojo** (retrasos en permisos municipales), **Ámbar/Amarillo** (sobrecostos en transporte temporal), **Verde** (instalación eléctrica aprobada).
4. **Reuniones Periódicas de Control de Riesgos:** Comités quincenales o semanales para revisar riesgos críticos y redefinir plazos/responsables (ej. *UTP Lima Sur - Centro de Investigación*; revisión cada $15\text{ días}$ en *Electrificación Rural* con KRI `"% de comunidades sin interrupciones en cronograma por lluvias"`).
5. **Auditoría del Plan de Riesgos:** Verificación externa o independiente de ejecución y eficacia (ej. *Clínica Móvil* al cierre del mes $3$).

**Simulación comparativa *"Con plan de control" vs. "Sin medidas"*:**
- **Ejemplo *Agua Envasada*:** No adquirir maquinaria adicional de respaldo frente a picos estacionales provoca una pérdida estimada de **$\text{S/ } 30{,}000$** por pedidos no atendidos en temporada alta; simular ambos escenarios justifica económicamente el CapEx/reserva de mitigación.
- **Ejemplo *Reubicación de Almacén*:** Si Monte Carlo arroja un $40\%$ de probabilidad de sobrecostos logísticos $> \text{S/ } 10{,}000$, dicho monto se incorpora explícitamente como reserva de contingencia en el presupuesto final.

---

## 5. Actividad Final y Preguntas para Debatir

1. ¿Creen que vale la pena invertir tiempo y recursos en implementar un plan de riesgo si el análisis previo indica **baja probabilidad de ocurrencia**? ¿Por qué? *(Evaluar severidad del impacto aunque la probabilidad sea baja).*
2. ¿Qué podría pasar si un equipo de proyecto se enfoca exclusivamente en ejecutar tareas del cronograma sin monitorear ni activar los riesgos identificados en el análisis?
