# Límites de autonomía: agente Huerto con IA

## Herramientas y nivel de riesgo

-  Consultar_historial_cultivo: bajo. Consulta las fechas de siembra, estado e historial de actividades de los cultivos. No modifica la información almacenada.

- Calcular_cantidad_riego: bajo. Realiza cálculos matemáticos relacionados con el volumen de agua a partir de parámetros proporcionados. No ejecuta el riego ni determina por sí mismo las necesidades hídricas del cultivo.

- Registrar_observacion: medio. Registra actividades y observaciones informadas por el huertero, como riegos, cosechas o presencia de plagas. Corresponde a una escritura reversible, ya que la información puede corregirse manualmente.

- Eliminar_historial_cultivo: alto. Elimina información histórica de un cultivo, lo que puede provocar la pérdida de antecedentes necesarios para futuras recomendaciones. Requiere aprobación humana antes de ejecutarse.



## Herramientas que requieren aprobación humana

- Eliminar_historial_cultivo: requiere autorización humana debido a que la eliminación de información histórica puede ser irreversible.

## Revisión de trazas

- Frecuencia: [semanal: una muestra de 10 interaciones de riesgo bajo o medio y 10 alto]

- Qué se busca: 

- Invocaciones consecutivas de una misma herramienta con argumentos iguales o similares, que puedan indicar ciclos innecesarios.
- Ejecución de herramientas de riesgo alto sin un registro de aprobación humana.
- Acciones ejecutadas después de una aprobación rechazada o cancelada por timeout.
- Registro de observaciones duplicadas o no informadas por el usuario.
- Argumentos incorrectos, cultivos inexistentes o cantidades inconsistentes.
- Reintentos de acciones previamente rechazadas por el supervisor.
- Cantidad excesiva de llamadas a herramientas para resolver consultas simples.

## Qué hacer ante un comportamiento inesperado

- Identificar la interacción que presentó el comportamiento inesperado y conservar su traza.
- Si el comportamiento involucra una herramienta de riesgo alto, deshabilitarla temporalmente retirándola del listado de herramientas disponibles para el agente.
-  Revisar los argumentos recibidos por la herramienta, las observaciones devueltas y los registros de aprobación humana.
-  Revisar y ajustar el prompt del agente y la descripción de la herramienta involucrada.