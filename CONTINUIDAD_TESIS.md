# Continuidad de la tesis ReqLab

**Actualizado el 1 de diciembre de 2026.** Esta guía reúne el estado del manuscrito, la evidencia del estudio y las comprobaciones pendientes para el depósito.

## Retomar desde otra computadora

1. En el clon de `tesis_latex`, comprueba el estado con `git status --short --branch`. Si tienes cambios locales, revísalos antes de cambiar de rama o actualizar. En `main`, ejecuta `git pull --ff-only origin main`.
2. Trabaja en [edicion_ucuenca/main.tex](edicion_ucuenca/main.tex) y sigue las [instrucciones de compilación](edicion_ucuenca/README.md). El PDF se genera localmente en `edicion_ucuenca/build/main.pdf` tras estabilizar los índices y las referencias.
3. Para continuar en otro chat, comparte esta guía y pide que lea los capítulos 3, 4, 8 y 9 y el Anexo A para retomar el juez LLM. Para OE1 y OE2, consulta los capítulos 5 y 6 y las matrices del Anexo D.
4. El prototipo se desarrolla en la rama `integration/jev-rag-agents` del [repositorio ReqLab](https://github.com/JhustynC/reqlab). La revisión editorial se apoya en las salidas conservadas de T1.

## Cambios de esta revisión

- **Juez LLM.** El [marco teórico](edicion_ucuenca/capitulos/03_marco_teorico.tex) fundamenta el método con Zheng et al. y Liu et al. La [metodología](edicion_ucuenca/capitulos/04_metodologia.tex) documenta la rúbrica, la evidencia disponible por sesión y los límites de interpretación. El capítulo 8 enlaza las tablas 8.6 y 8.7 con el inventario del [Anexo A](edicion_ucuenca/anexos/anexo_a_materiales.tex). El capítulo 9 recoge la coincidencia en la omisión de la reapertura y la discrepancia en consistencia global.
- **Formato institucional.** Los encabezados de capítulo están centrados y hay una línea en blanco antes de las palabras clave del Resumen y el Abstract. El índice de contenido usa puntos guía, separa los números de los títulos y enlaza las listas de figuras y tablas. La rúbrica 4.6 cabe completa en una página, con texto alineado a la izquierda.
- **Control del PDF.** La compilación verificada de esta revisión tiene 91 páginas. El índice de contenido ocupa las páginas 4 a 7, la lista de figuras está en la 8 y las 33 entradas de tablas caben en la 9. La rúbrica 4.6 está en la página 33. La paginación puede cambiar con futuras ediciones.

## Estado de los objetivos

| Objetivo | Evidencia disponible | Cómo presentarlo |
| --- | --- | --- |
| OE1. Diseñar la arquitectura | 10/10 criterios propios cubiertos, sin incidencias críticas abiertas. Capítulo 5 y matriz del Anexo D. | Revisión técnica del tesista completa. Falta la confirmación de la tutora sobre la suficiencia de las vistas, los roles, los flujos y su correspondencia con el código. No es certificación ISO ni comparación entre arquitecturas. |
| OE2. Definir el proceso | 6/6 etapas y 36/36 elementos de especificación. Capítulo 6, capítulo 8 y matriz del Anexo D. | Revisión técnica completa, pendiente de comprobación académica. Solo 25/26 parámetros quedaron en telemetría; 0,1 era la temperatura solicitada comprobada en el código, no un valor confirmado por el proveedor. El inventario de 26 se reconstruyó retrospectivamente. |
| OE3. Implementar el prototipo | 24/24 casos de aceptación funcional. Se distinguen las pruebas controladas del recorrido real de T1. | Completo dentro de su alcance funcional: no acredita usabilidad con usuarios, procesamiento de audio ni aptitud para producción. |
| OE4. Comparar las salidas | Métricas automáticas, dos devoluciones humanas completas, revisión exploratoria con LLM y un avance parcial separado. | Análisis cerrado con los datos del corte del 30 de noviembre. No esperar una tercera entrega para preparar el manuscrito. |

El manuscrito principal distingue **qué se diseñó, qué funcionó y qué calidad tuvieron las salidas**. No tomar el 100 % de cobertura de una matriz como «todo el problema quedó resuelto».

## Resultados que deben mantenerse coherentes

La fuente de edición es el [capítulo 8](edicion_ucuenca/capitulos/08_evaluacion_resultados.tex), contrastado con el [capítulo 9](edicion_ucuenca/capitulos/09_conclusiones.tex) y el [resumen y abstract](edicion_ucuenca/preliminares.tex).

- **Producción y citas:** M0 manual produjo 20 fichas; T1, 63 (24 RF, 19 RNF y 20 HU). Las 83 fichas citan evidencia localizable. 15/20 de M0 y 62/63 de T1 citan al menos un fragmento documental; las restantes citan solo decisiones confirmadas. Más fichas no prueban mayor cobertura; un identificador existente no garantiza que la cita respalde el enunciado.
- **Juicio humano (tabla 8.4):** E02 y E04 puntuaron las mismas 83 fichas (cinco criterios cada una) y ambos conjuntos (tres criterios cada uno). Ambos valoraron mejor a T1 en completitud individual, completitud global y consistencia global. Discreparon sobre la coherencia global con el alcance. Ambos siguieron M0 antes de T1: no se logró contrabalanceo entre las dos devoluciones completas y no se descartan efectos de orden.
- **Acuerdo humano (tabla 8.5):** kappa de Cohen ponderado con pesos lineales por criterio y coincidencias exactas. En las 83 fichas, el kappa va de −0,038 a 0,363. No se calculó kappa con solo dos conjuntos. El avance de 15 RF quedó fuera del acuerdo y de las tablas de valoración completa; no se imputaron notas.
- **Juez LLM (tablas 8.6 y 8.7):** una corrida conservada de 12 sesiones, diez por lotes de fichas y dos por conjunto. Las entradas excluyeron las notas humanas y la clave de origen. La tabla 8.7 empareja por ficha y criterio y presenta por separado la concordancia de E02 y de E04 con el modelo. El acuerdo entre expertos se obtiene de las dos devoluciones humanas.
- **Discrepancia que conviene explicar:** en consistencia global E02 dio M0=2 y T1=4; E04 dio M0=2 y T1=3; el LLM dio M0=3 y T1=1. El modelo también coincidió con E04 en señalar la falta de un flujo de reapertura de casos ya cerrados. Su aporte es localizar problemas y contrastar perspectivas, no arbitrar quién tiene razón.
- **Esfuerzo:** los aproximadamente 400 minutos manuales y los 95,13 segundos de generación de T1 cubren actividades distintas. No permiten calcular un ahorro de tiempo de extremo a extremo.

**Conclusión defendible:** ReqLab fue técnicamente viable en SIGSAT y ambos revisores humanos valoraron mejor la completitud de T1. No se observó una mejora uniforme en calidad ni se demostró superioridad general.

### Cómo revisar resultados, discusión y conclusiones

| Qué revisar | Qué debe quedar visible |
| --- | --- |
| Resultados | Cada cifra debe tener tabla y denominador correctos. Mantener separadas las métricas de estructura, la valoración humana y el juicio del modelo. |
| Discusión | Explicar la discrepancia sobre consistencia y los límites de un solo caso, dos revisores completos y un mismo orden de lectura. Usar los casos de reapertura y autoridad del proveedor como ejemplos concretos, no como recuento exhaustivo de errores. |
| Conclusiones y resúmenes | Responder al objetivo general y por separado a OE1–OE4. La conclusión de OE4 debe conservar el contraste humano–LLM y no afirmar superioridad general, ahorro de tiempo ni pertinencia perfecta de las citas. |

### Procedencia y privacidad

- El [Anexo A](edicion_ucuenca/anexos/anexo_a_materiales.tex) enlaza directamente a GitHub. T1 se ejecutó sobre **cb060ac** con un parche local posteriormente incorporado en **0ab8046**. El contenido de los 73 archivos del inventario histórico coincidió al normalizar finales de línea. Se comparte **solo el PDF** con quienes revisan el manuscrito.
- El [script de análisis](edicion_ucuenca/analisis/analizar_oe4_humano.py) recalcula el acuerdo humano y acepta opcionalmente el ZIP de continuidad con la corrida del juez para recalcular las dos comparaciones exploratorias. No se necesitan esos insumos para compilar el manuscrito.
- Los originales de E02 y E04, el informe cualitativo, el avance parcial, la clave y las aclaraciones están fuera del repositorio. Se conservaron las notas originales de E02; el contraste de sus observaciones quedó en el registro interno, no en la tesis. Si es necesario recalcular en la laptop, transferir el material reservado por separado y no añadirlo a Git.
- Conserva los informes externos de revisión junto con el PDF exacto que se analizó, dentro del material privado. Así se pueden identificar los pasajes de la versión revisada aunque cambie la paginación del manuscrito.

## Próximos pasos

1. **Tutora:** pedirle que confirme si los capítulos 5 y 6 y las matrices del Anexo D sustentan OE1 y OE2. No tiene que ejecutar ReqLab ni llenar otra matriz. Registrar lo que confirme o el criterio que pida reforzar; no declarar ratificación antes de recibirla.
2. **Formato:** consultar si la carrera admite la lámina B.5 apaisada y qué estilo de referencias pide. Si confirma IEEE, ordenar la bibliografía por primera cita. Los agradecimientos son opcionales según la guía general.
3. **Depósito:** resolver las observaciones, verificar portada y fecha institucional, hacer coincidir la fecha de las cláusulas, compilar y comprobar los tres índices y enlaces. Las cláusulas se tramitan aparte; no se envían en esta revisión.

No reabrir T1 ni modificar el prototipo para resolver observaciones editoriales. Si llega otra evaluación después del corte, conservar el original y decidir expresamente si se amplía el análisis; no mezclarla con las devoluciones anteriores sin documentarlo.
