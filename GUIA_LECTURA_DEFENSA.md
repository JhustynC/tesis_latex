# ReqLab: guía de lectura y defensa

Esta guía es para tu revisión personal. El documento que se entrega es el PDF institucional ([cómo compilarlo](edicion_ucuenca/README.md#compilar-el-pdf)); conserva la numeración de secciones y tablas como referencia si cambia la paginación. No envíes con el PDF las evaluaciones originales, la clave de correspondencia ni los informes identificativos de los revisores.

## Ensayar la defensa

Abre la [presentación Cobalt Grid](defensa_reqlab/Defensa-ReqLab-UIC2-Cobalt-Grid.html) en un navegador. Usa las flechas para avanzar y retroceder, **N** para abrir el guion, **I** para el índice y **F** para pantalla completa. El [grafo de temas](defensa_reqlab/Grafo-Temas-Defensa-ReqLab-UIC2.html) enlaza a momentos concretos del recorrido. Guarda ambos HTML en la misma carpeta.

Si vas a editar la presentación, consulta el [contexto de diseño y continuidad](defensa_reqlab/CONTEXTO_PRESENTACION.md).

La [guía oral del grafo](defensa_reqlab/GUIA_PRESENTACION_GRAFO.md) explica el orden de las ramas, lo que sostiene cada subtema y cómo pasar de un bloque al siguiente.

| Tiempo previsto | Diapositivas | Qué explicar |
| --- | --- | --- |
| 00:00–05:45 | 1–6 | Abrir con la regla de pausas, formular el problema y adelantar los resultados que se van a sostener. |
| 05:45–15:15 | 7–13 | Pasar de la brecha y el corpus SIGSAT a la definición, la recuperación, la coordinación de agentes y las citas. |
| 15:15–20:45 | 14–17 | Recorrer ReqLab, explicar la corrección AT15 y mostrar la evidencia de OE1–OE3. |
| 20:45–34:40 | 18–27 | Comparar M0 y T1. Distinguir volumen, citas localizables y valoración del contenido. Mostrar las omisiones y los límites. |
| 34:40–37:30 | 28–30 | Cerrar el aporte observado en SIGSAT y volver al ejemplo que abrió la defensa. |

- **Arquitectura (12, 1:35).** Recorre el diagrama desde la confirmación humana hasta el control por reglas y la revisión asistida. El orquestador entrega evidencia a cada generador y reutiliza como contexto las fichas previas que corresponden. Destaca los seis roles lógicos y los nueve contratos. Para ampliar el detalle, abre los anexos 32 y 33 o consulta las Figuras 5.1 y 5.2 y el Anexo B del manuscrito.
- **Demo (15, 1:30).** Usa la flecha derecha para pasar por las fuentes, la interpretación, la aclaración, la generación, la revisión y la apertura de la cita antes de mostrar la exportación. Una pulsación más tras la exportación abre la diapositiva 16. La demo presenta registros conservados de SIGSAT. El capítulo 6 documenta las seis etapas del proceso de OE2.
- **Preguntas (31–41).** Abre el índice con **I** para saltar al anexo que corresponda. Los controles formales se detallan en el 34 y el esfuerzo en el 40. Para explicar la diferencia entre el corpus previsto y el realizado, consulta la Tabla 4.2 del manuscrito.

## Orden de lectura para dos días

1. **Primera vuelta (90–120 min): introducción, conclusiones y capítulo 8.** Lee primero la pregunta, los objetivos y el alcance (cap. 1); luego las conclusiones y la Tabla 9.1. Regresa a las Tablas 8.1–8.7 para comprobar cómo se obtuvo cada número y qué límite tiene. Tapa la columna de resultados e intenta explicar quién midió cada cosa, cuál fue el denominador y qué se puede concluir.
2. **Segunda vuelta (90–120 min): metodología, diseño y proceso.** Lee el cap. 4 con el Anexo C al lado. Recorre las Figuras 5.1–5.3 y 6.1, el cuadro de decisiones arquitectónicas y las medidas de la Tabla D.6. Lee el cap. 7 para distinguir lo que muestra la interfaz de lo que efectivamente verificaron las pruebas.
3. **Último repaso (30–45 min): antecedentes, fuentes y entrega.** Lee la brecha del cap. 2, comprueba la procedencia de cada referencia que quieras usar en la defensa y localiza en el Anexo A el código fijo y el inventario de evidencias. Revisa personalmente resumen, abstract, conclusiones y declaración de uso de IA. No memorices todo el estado del arte: elige dos o tres antecedentes y explica exactamente qué hacen y qué pregunta distinta responde tu tesis.

## Qué respalda el cumplimiento

| Objetivo | Localiza primero | Cómo explicarlo y qué no afirmar |
| --- | --- | --- |
| **OE1. Diseñar** | Cap. 5; Tabla D.9; resultados del OE1 | Diez criterios técnicos contrastados con vistas, contratos, código y pruebas; cero incidencias críticas abiertas y dictamen académico favorable por separado. No es una certificación ISO ni demuestra que la arquitectura sea mejor que otra. |
| **OE2. Definir** | Cap. 6; Tablas D.6, D.10 y 8.1 | Seis etapas, 36 elementos documentados y controles que se pueden inspeccionar en T1. Se registraron directamente 25 de 26 parámetros; la temperatura solicitada se comprobó en el código, no como valor aplicado por el proveedor. |
| **OE3. Implementar** | Cap. 7; Tabla 8.2 y registros de OE3 del Anexo A | 24/24 casos de aceptación; la suite de 67 y las 12 pruebas complementarias son evidencias separadas, no tres cifras que se suman. Distingue T1 real, recorrido controlado con componentes simulados y capturas de demostración. AT15 se comprobó después de corregir el prototipo; eso no cambió T1. |
| **OE4. Evaluar** | Cap. 8, Tablas 8.3–8.7; Anexo A | M0 entregó 20 fichas, T1 produjo 63 y ambas salidas conservaron citas localizables. Dos revisores completos favorecieron T1 en completitud; discreparon en coherencia con el alcance. El juez LLM fue exploratorio y su concordancia se informó por separado. Evaluar no obliga a demostrar superioridad ni ahorro de tiempo. |

## Decisiones que debes poder explicar sin leer

| Decisión | Razón defendible | Dónde comprobarla |
| --- | --- | --- |
| SIGSAT sintético y entradas congeladas | Permite incluir formatos distintos, tensiones y decisiones rastreables sin depender de entrevistas reales. Ambos procedimientos vieron las mismas entradas; un caso no representa toda la industria. | Cap. 4; Anexo C; verificación de entradas del cap. 8. |
| Separar definición, generación, control y revisión | El usuario confirma el alcance antes de generar; los RF, RNF y HU se generan en secuencia. Las salidas anteriores dan contexto, no son citas. Comprobar IDs y esquemas admite reglas deterministas; interpretar respaldo y conflictos exige otro tipo de juicio. | Figura 5.2, tabla de roles y decisiones del cap. 5; cap. 6. |
| Consolidación determinista | Reúne citas cuando coincide una clave normalizada dentro de la misma dimensión y categoría; no hace fusión semántica y no resuelve contradicciones. | Decisiones del cap. 5 y definición interactiva del cap. 6. |
| Recuperación híbrida y reranking | TF–IDF recupera coincidencias de términos; los embeddings E5 recuperan semejanza; RRF combina posiciones; el reranker reordena candidatos. En T1, Jev reordenó; la validación semántica opcional estaba desactivada. No se aisló el beneficio de cada componente. | Cap. 3, configuración y etapas del cap. 6, registro de T1. |
| M0 frente a T1 y techo de generación | Se comparó la elaboración manual con el flujo implementado. El límite de 24 por tipo se fijó antes de generar, no era una cuota ni un valor de la norma. Solo RF alcanzó el techo, lo cual limita lo que se puede decir sobre cobertura. | Cap. 4 y Tabla 8.3. |
| Controles, rúbrica y concordancia | Verificar que una cita existe no dice si sustenta la ficha. La rúbrica aborda esa diferencia; el kappa ponderado describe acuerdo por criterio y no decide quién tiene razón. El juez LLM ayuda a localizar ejemplos, no reemplaza el juicio humano. | Tablas 4.6, 8.4–8.7. |

Prueba explicar este ejemplo en voz alta: en una regla de T1 aparecía **o** entre dos condiciones para excluir pausas, cuando la aclaración confirmada exigía **y**. El identificador puede existir y, aun así, el requisito cambiar el sentido de la fuente. Ubica el caso en el análisis de errores del cap. 8.

## Cómo revisar tu redacción con los informes

- Empieza por **metodología, decisiones arquitectónicas, discusión y conclusiones**, porque ahí debes poder defender de dónde sale cada afirmación. Las marcas de Turnitin sirven para localizar pasajes que revisar, no para atribuir autoría automáticamente ni fijar una meta de porcentaje.
- Cierra el PDF, explica el párrafo con tus palabras y luego vuelve al texto. Si puedes explicar **qué hiciste, por qué y con qué evidencia**, cambia solo lo vago, repetido o incorrecto. Conserva la cita cuando la idea procede de una fuente, aunque cambie la redacción.
- No reformules la portada, la licencia, los objetivos aprobados ni los nombres de métodos para reducir similitud. Revisa que la declaración de IA describa tus usos reales; si alguna frase no coincide con cómo trabajaste, corrígela antes de entregar.
