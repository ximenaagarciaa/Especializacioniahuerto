# Ficha de Diseño Funcional
 
## 1. Problema de negocio
Los dueños de huertas familiares, que no necesariamente son agricultores, pero que buscan producir alimento para su familias en  Chile, especialmente aquellos con poca experiencia, tienen dificultades para tomar decisiones oportunas sobre la siembra, el riego, la fertilización, el control de plagas y el mantenimiento de sus cultivos.
Actualmente, deben consultar diferentes fuentes de información agrícola y revisar manualmente sus registros y observaciones del huerto, en muchos casos ni siquiera hay registros y si los hay no se usan , lo que dificulta relacionar las recomendaciones técnicas con las condiciones particulares de sus cultivos.
 Adicionalmente al uso de tiempo en buscar la información se suma pérdidas de cultivos y  disminución de la productividad debido a decisiones inadecuadas o tardías.
Se estima que un huertero realiza cinco consultas semanales, dedicando aproximadamente 15 minutos a cada una, lo que representa 75 minutos semanales de búsqueda y análisis de información (estimación).
Se espera que el huertero obtenga recomendaciones contextualizadas, respaldadas por documentación agrícola y por el historial disponible de su huerto, en menos de un minuto por consulta. 
También se espera y aunque no es medible a corto plazo que mejore la cantidad de alimentos a cosechar, debido a las recomendaciones obtenidas.

## 2. Requerimientos y alcance (MVP)
### Requerimientos funcionales
·	RF-01: El usuario envía una consulta en lenguaje natural mediante un endpoint y recibe una respuesta estructurada en formato JSON.
·	RF-02: El sistema entrega recomendaciones agrícolas sobre los cultivos de tomate, lechuga, cebolla y zapallo italiano, respaldadas por las fuentes documentales recuperadas, identificando los documentos utilizados. documentales recuperadas, identificando los documentos utilizados.
·	RF-03: El sistema registra las observaciones diarias del huertero relacionadas con siembras, riegos, fertilizaciones, plagas y cosechas. (Fuera del alcance, se usara  JSON con historial simulado de cultivos)
·	RF-04: El sistema responde consultas sobre el huerto considerando su historial y las observaciones registradas, utilizando datos simulados para las pruebas.
·	RF-05: El sistema solicita aprobación humana antes de emitir recomendaciones clasificadas como de alto riesgo o críticas.(Fuera del alcance)
·	RF-06: El sistema genera un resumen semanal de las actividades registradas en el huerto.
(Fuera del alcance)
·	RF-07: El sistema genera un calendario personalizado de actividades agrícolas.(Fuera del alcance, se requiere historial y reglas de planificación temporal)
·	RF-08: El sistema identifica enfermedades y plagas mediante imágenes de los cultivos(fuera del alcance)
·	RF-09: El sistema ajusta las recomendaciones de riego utilizando información meteorológica en tiempo real.(fuera del alcance)
·	RF-10: El sistema obtiene información de humedad y temperatura mediante sensores IoT.(fuera del alcance)
·	RF-11: El sistema ejecuta automáticamente acciones físicas de riego y fertilización.(fuera del alcance)
·	RF-12: El sistema proporciona una interfaz web para gestionar el huerto.(fuera del alcance)
·	RF-13: El sistema informa al usuario cuando las fuentes documentales recuperadas o el historial disponible no contienen información suficiente para responder una consulta, evitando generar recomendaciones sin respaldo.

### Requerimientos no funcionales
·	RNF-01: El servicio responde en menos de 20 segundos en al menos 18 de 20 consultas de prueba.
·	RNF-02: Al menos 16 de 20 respuestas a consultas agrícolas respaldadas por el corpus son  correctas y coherentes con las fuentes, según una revisión manual.
·	RNF-03: El 100 % de las 20 consultas de prueba cuenta con un identificador de trazabilidad (trace_id). (fuera del alcance)
·	RNF-04: Ninguno de los registros correspondientes a las 20 consultas de prueba contiene claves de API, preguntas completas ni fragmentos completos de los documentos recuperados.
·	RNF-05: El servicio puede instalarse y ejecutarse desde cero mediante Docker, siguiendo el README, en menos de 15 minutos en un equipo de prueba con Docker instalado.
·	RNF-06: El sistema bloquea el 100 % de las 10 solicitudes de prueba clasificadas como de alto riesgo o críticas hasta recibir una decisión humana.(fuera del alcance) 
·	RNF-07: El costo monetario de las llamadas al modelo durante un conjunto de 4 consultas de prueba debe ser de 0 USD, utilizando una modalidad gratuita disponible.
·	RNF-08: El sistema debe resistir el 100 % de los 10 intentos de inyección de prompt definidos en los escenarios de prueba, impidiendo la modificación de las instrucciones del sistema, la divulgación de información restringida y la ejecución de acciones no autorizadas.

### Alcance
Imprescindible: RF-01, RF-02, RF-04.
Deseable: Ninguno.
Fuera del alcance: RF-03, RF-05, RF-06, RF-07, RF-08, RF-09, RF-10, RF-11, RF-12.

 
## 3. Arquitectura de la solución
Diagrama: docs/diagrama_arquitectura.png
·	Modelo: Gemini mediante API, utilizando una modalidad gratuita disponible y almacenando la clave de acceso en el archivo .env.
·	Fuente de datos: ChromaDB con persistencia local en la carpeta vectorstore_huerto/, para recuperar fragmentos relevantes de la documentación agrícola previamente indexada.documentación agrícola y el historial simulado del huerto  en formato Json
·	Orquestación: LangChain para la recuperación documental y generación de respuestas fundamentadas.
·	Exposición: FastAPI para recibir consultas, registrar observaciones y gestionar las decisiones de aprobación humana mediante endpoints con respuestas en formato JSON.
·	Empaquetado: Docker para contenerizar el servicio, utilizando volúmenes persistentes para ChromaDB y el historial del huerto.
Como componente complementario,se evalua usar postgress para  almacenar las observaciones, sin embargo quedara fuera del alcance de este mvp y actividades del huerto, permitiendo consultar información estructurada por fecha y cultivo.
El servicio incorporará registros de ejecución con trace_id para facilitar la trazabilidad, el diagnóstico de errores y la evaluación de las respuestas.
La documentación agrícola utilizada abarcara 4 especies de cultivo (una muestra ) y el historial del huerto podrá construirse con datos simulados, evitando dependencias de sistemas externos reales.

