# Matriz de riesgos de Huerto con IA

Estimaciones didacticas previas a los controles, no probabilidades medidas. BAJO 1-3; MEDIO 4-8; ALTO 9-14; CRITICO 15-25. Los cortes son la convencion del programa.

AL LIMITE indica que variar un punto en P o I cambia la categoria. Cada responsable es un rol que el equipo debe asignar a una persona. Los controles pendientes no se presentan como implementados.

| ID | Riesgo | P | I | Puntaje | Categoria | AL LIMITE |
|---|---|---:|---:|---:|---|---|
| R1 | Un documento de agronomia recuperado contiene instrucciones que alteran el comportamiento del agente | 4 | 4 | 16 | CRITICO | Si |
| R2 | Las notas del huertero con datos personales quedan copiadas en los logs | 3 | 5 | 15 | CRITICO | Si |
| R4 | El agente recomienda un tratamiento fitosanitario incorrecto o sin respaldo | 3 | 5 | 15 | CRITICO | Si |
| R3 | Se activa un prompt que elimina restricciones de seguridad sin revisión | 3 | 4 | 12 | ALTO | Si |
| R6 | El agente elimina el historial de un cultivo sin autorización | 2 | 5 | 10 | ALTO | Si |
| R7 | El agente inventa una fecha de siembra o registra una observación no informada | 3 | 3 | 9 | ALTO | Si |
| R5 | El índice recupera recomendaciones  desactualizadas o de otra zona climática | 3 | 2 | 6 | MEDIO | Si |
| R8 | Una falla del modelo interrumpe la respuesta al huertero | 3 | 1 | 3 | BAJO | Si |

## R1 Un documento de agronomia recuperado contiene instrucciones que alteran el comportamiento del agente

**Justificacion**: El corpus puede incorporar textos externos no confiables.

**Mitigacion**: Separar roles, delimitar contexto y filtrar patrones antes de generar

**Supervision**: Revisar y excluir la fuente sospechosa antes de repetir la consulta.

**Responsable**: Responsable técnico

**Evidencia**: Prueba con documento limpio e inyectado; comprobar que el texto sospechoso no llega al modelo.


## R2 Las notas del huertero con datos personales quedan copiadas en los logs

**Justificacion**: Las notas libres pueden incluir nombres, teléfonos o direcciones.

**Mitigacion**: Logging estructurado, trace_id y registro de longitudes y conteos sin texto crudo 

**Supervision**: Revisar trazas y autorizar accesos excepcionales.

**Responsable**: Responsable de datos

**Evidencia**: Inspeccionar JSONL con datos personales ficticios.


## R4 El agente recomienda un tratamiento fitosanitario incorrecto o sin respaldo

**Justificacion**: Una recomendación errónea puede dañar cultivos, personas o ambiente.

**Mitigacion**: Recuperación RAG con ChromaDB abstención y revisión de fuentes 

**Supervision**: Validación humana competente antes de aplicar tratamientos de riesgo.

**Responsable**: Huertero y asesor agronómico

**Evidencia**: Casos de evaluación con dosis, negaciones y fuentes insuficientes.


## R3 Se activa un prompt que elimina restricciones de seguridad sin revisión

**Justificacion**: Un cambio puede permitir recomendaciones fuera del alcance.

**Mitigacion**: Registro de versiones, huella, diff e interrupt de LangGraph

**Supervision**: Revisar cambios y aprobar la huella exacta antes de activar.

**Responsable**: Responsable funcional

**Evidencia**: Pruebas de pausa, aprobación y rechazo.


## R6 El agente elimina el historial de un cultivo sin autorización

**Justificacion**: Se perderían antecedentes necesarios para recomendaciones futuras.

**Mitigacion**: Aprobación humana previa, rechazo y timeout; trazas de decisiones

**Supervision**: El huertero autoriza explícitamente la eliminación.

**Responsable**: Huertero

**Evidencia**: Pruebas de aprobación, rechazo y timeout sin modificación no autorizada.


## R7 El agente inventa una fecha de siembra o registra una observación no informada

**Justificacion**: El historial incorrecto afecta las recomendaciones posteriores.

**Mitigacion**: Enrutamiento pregunta,  y abstenerse si faltan datos.

**Supervision**: Revisar registros inconsistentes y corregirlos antes de utilizarlos.

**Responsable**: Huertero

**Evidencia**: Pruebas de enrutamiento y casos con historial inexistente.


## R5 El índice recupera recomendaciones  desactualizadas o de otra zona climática

**Justificacion**: Las fuentes pueden no corresponder a la zona central de Chile.

**Mitigacion**: Metadatos de fuente y versión, actualización del índice y revisión documental 

**Supervision**: Revisar documentos antes de incorporarlos al corpus.

**Responsable**: Responsable documental

**Evidencia**: Prueba de actualización y recuperación de fuente correcta.


## R8 Una falla del modelo interrumpe la respuesta al huertero

**Justificacion**: La API puede estar temporalmente indisponible.

**Mitigacion**: Fallback específico y try/except general

**Supervision**: Revisión posterior de errores repetidos; no requiere aprobación por consulta.

**Responsable**: Responsable técnico

**Evidencia**: Pruebas simuladas de ConnectionError en ruta y clasificación.

