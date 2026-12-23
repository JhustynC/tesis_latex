# Continuidad de la tesis ReqLab

**Actualizado el 17 de diciembre de 2026 para la defensa UIC2.** Esta guía reúne el estado del manuscrito, el material de defensa, la evidencia del estudio y los pasos para el envío y el depósito.

> **Estado de la rama.** Para retomar la defensa, usa la punta de `revision/tutora-2026-12-04`, que reúne la presentación y sus guías. El último cambio del manuscrito es `be7adc0`, que ajustó `edicion_ucuenca/capitulos/09_conclusiones.tex`. El PDF recompilado desde ese commit tiene 92 páginas y el mismo texto que `output/pdf/Trabajo de Titulación - última revisión.pdf`.

> **Variante de título no oficial.** En esta copia local, `edicion_ucuenca/build/variante-titulo-2026-12-08/` y `output/pdf/Trabajo de Titulación - título actualizado.pdf` contienen una prueba de portada con un título reformulado. No está versionada, no es la versión vigente y no modifica el título de `edicion_ucuenca/datos_tesis.tex`.

## Retomar desde otra computadora

1. La edición de revisión está en `revision/tutora-2026-12-04`, separada de `main`. No trabajes sobre `main`: conserva la edición anterior del 3 de diciembre. En el clon de `tesis_latex`, comprueba el estado con `git status --short --branch`; con el árbol limpio, ejecuta `git fetch origin` y `git switch revision/tutora-2026-12-04`. Si la rama ya existía localmente, con esa rama activa basta `git pull --ff-only`: solo sincroniza si no necesita fusionar cambios divergentes.
2. Trabaja en [edicion_ucuenca/main.tex](edicion_ucuenca/main.tex) y sigue las [instrucciones de compilación](edicion_ucuenca/README.md). El PDF se genera localmente en `edicion_ucuenca/build/main.pdf` tras estabilizar los índices y las referencias.
3. Para continuar en otro chat, comparte esta guía y las [propuestas de figuras y redacción](figuras_revision/resultados_oe4/README.md). Para retomar el juez LLM, consulta los capítulos 3, 4, 8 y 9 y el Anexo A. Para OE1 y OE2, consulta los capítulos 5 y 6 y las matrices del Anexo D. La [guía de lectura y defensa](GUIA_LECTURA_DEFENSA.md) reúne los recorridos, las decisiones y sus evidencias.
4. El prototipo se desarrolla en la rama `integration/jev-rag-agents` del [repositorio ReqLab](https://github.com/JhustynC/reqlab). La revisión editorial se apoya en las salidas conservadas de T1.

## Material vigente de la defensa

- La [presentación Cobalt Grid](defensa_reqlab/Defensa-ReqLab-UIC2-Cobalt-Grid.html) es la copia versionada. Ábrela en el navegador junto al [grafo de temas](defensa_reqlab/Grafo-Temas-Defensa-ReqLab-UIC2.html). Ambos archivos se pueden usar localmente sin conexión. La [guía de lectura y defensa](GUIA_LECTURA_DEFENSA.md) recoge los tiempos y las teclas.
- Para ensayar el hilo de la exposición, usa la [guía oral del grafo](defensa_reqlab/GUIA_PRESENTACION_GRAFO.md). Explica el orden de los bloques, cómo presentar sus once subtemas y cómo volver al ejemplo inicial en el cierre.
- La **diapositiva 12** explica cómo se coordinan los seis roles lógicos, dónde intervienen la persona analista y los servicios compartidos, y qué función cumplen los nueve contratos tipados. Las flechas desde el orquestador indican las entregas a cada generador. Los anexos 32 y 33 contienen el detalle de roles y contratos.
- La **diapositiva 15** recorre la interfaz de ReqLab en 90 segundos sobre datos conservados de SIGSAT. La 16 explica la corrección posterior de AT15 y la 17 distingue las seis etapas metodológicas de las cinco pantallas de la demo. Las diapositivas 19–28 enlazan el diseño de la comparación, las valoraciones y los contraejemplos de reapertura y pausas.
- El guion destina **37:30** a las diapositivas 1–30. Las 31–41 son de consulta para preguntas. El comparativo del corpus se consulta en la Tabla 4.2 del manuscrito. Las cifras de esfuerzo quedan en el anexo 40 de la presentación.
- Para seguir editando la defensa desde otra computadora, consulta el [contexto de la presentación](defensa_reqlab/CONTEXTO_PRESENTACION.md), con la paleta, los criterios de diseño y la ubicación del guion y de la demo en el HTML.

## Versión candidata a envío

- **Lectura del manuscrito.** Se aclararon la justificación de SIGSAT, el alcance de la revisión bibliográfica, la definición confirmada y el procedimiento de OE4. Se simplificaron las explicaciones sobre los componentes del prototipo, la procedencia y el modo observacional de Jev. La Figura 6.1 quedó antes del texto de definición interactiva (p. 47).
- **Cierre de resultados.** La discusión vincula los hallazgos con las preguntas de investigación (pp. 68–69), y las conclusiones explicitan qué se logró en cada objetivo y qué no se puede generalizar (pp. 70–71). No se cambiaron las cifras, las calificaciones ni los artefactos de M0 y T1.
- **Anexos.** Se cotejaron visualmente las pp. 75–92. El Anexo A.1 (p. 75) enlaza al ZIP de OE4, desde §4.12.1 (p. 36). Se verificó la descarga sin iniciar sesión y el contenido del ZIP: guía, rúbrica, fichas, fuentes, catálogo y registro en blanco. No incluye respuestas individuales ni la clave de correspondencia. Se precisaron el pie de la Figura B.4 y el encabezado de la Tabla D.2; la Figura B.5 conserva su página apaisada.
- **PDF para el envío.** Tiene 92 páginas y la portada está fechada el 6 de diciembre de 2026. El archivo local es `output/pdf/Trabajo de Titulación - última revisión.pdf` y no se versiona. Conserva el PDF exacto que se use en Strike Plagiarism: una recompilación puede cambiar la huella del archivo aun con el mismo contenido.

## Cambios de la revisión anterior

- **Auditoría de resultados y correcciones.** Las tablas y la figura de completitud coinciden con las devoluciones originales y los registros conservados. El capítulo 8 discute el esfuerzo en PI3 y reserva PI4 para los errores, ambigüedades e inconsistencias que requieren intervención humana. Se distinguen la versión fija de T1 (73/73 archivos) y la copia de trabajo comparada al cerrar OE3 (71/73). Las salidas de T1 y el diseño del experimento no cambiaron.
- **Páginas personales.** Se añadieron la dedicatoria y los agradecimientos después de los índices, antes de la Introducción. La versión actual incorpora el texto indicado por el autor en [paginas_personales.tex](edicion_ucuenca/paginas_personales.tex).
- **Referencias IEEE.** La directora confirmó el estilo IEEE. Las 33 entradas se ordenaron según su primera cita y se cotejaron los datos de revistas, congresos y capítulos con los registros de publicación. Si las anotaciones del capítulo 1 introducen una cita nueva o cambian su ubicación, actualiza el orden en [referencias.tex](edicion_ucuenca/referencias/referencias.tex) y vuelve a compilar.
- **Coherencia y evidencia.** El capítulo 8 responde explícitamente sobre coherencia por ficha y verificabilidad; los tiempos siguen siendo descriptivos y no comparables de extremo a extremo. La tabla de cumplimiento enlaza a la evidencia de cada objetivo y el Anexo A identifica los registros de OE3 y la corrección posterior a T1. La metodología diferencia el apoyo editorial y técnico de la IA de sus usos experimentales. No se volvieron a generar ni valorar los artefactos.
- **Observaciones de la directora.** Se incorporaron sobre la edición institucional más reciente. El capítulo 5 justifica los controles no generativos y delimita la Figura 5.2; el capítulo 6 enlaza cada etapa con sus medidas. Los capítulos 8 y 9 distinguen el dictamen académico favorable de las cifras de revisión técnica. Se actualizaron la brecha, las conclusiones, las limitaciones y el trabajo futuro sin tocar los resultados ni las salidas de T1.
- **Juez LLM.** El [marco teórico](edicion_ucuenca/capitulos/03_marco_teorico.tex) fundamenta el método con Zheng et al. y Liu et al. La [metodología](edicion_ucuenca/capitulos/04_metodologia.tex) documenta la rúbrica, la evidencia disponible por sesión y los límites de interpretación. El capítulo 8 enlaza las tablas 8.6 y 8.7 con el inventario del [Anexo A](edicion_ucuenca/anexos/anexo_a_materiales.tex). El capítulo 9 recoge la coincidencia en la omisión de la reapertura y la discrepancia en consistencia global.
- **Formato institucional.** Los encabezados de capítulo están centrados y hay una línea en blanco antes de las palabras clave del Resumen y el Abstract. El índice de contenido usa puntos guía, separa los números de los títulos y enlaza las listas de figuras y tablas. La rúbrica 4.6 cabe completa en una página, con texto alineado a la izquierda.
- **Control del PDF.** El PDF de esta revisión tiene 92 páginas. La dedicatoria está en la p. 10; los agradecimientos, en la p. 11; el contraste de versiones, en las pp. 59 y 75–76; la discusión de PI3 y PI4, en la p. 69. Se comprobó la compilación y los destinos de la dedicatoria, los agradecimientos y la Introducción en el índice. El PDF no se versiona.

## Estado de los objetivos

| Objetivo | Evidencia disponible | Cómo presentarlo |
| --- | --- | --- |
| OE1. Diseñar la arquitectura | 10/10 criterios propios cubiertos, sin incidencias críticas abiertas. Capítulo 5 y matriz del Anexo D. | Cumplido con dictamen académico favorable; la cifra es de la revisión técnica. Se incorporaron las precisiones sobre los controles y la Figura 5.2. No es certificación ISO ni comparación entre arquitecturas. |
| OE2. Definir el proceso | 6/6 etapas y 36/36 elementos de especificación. Capítulo 6, capítulo 8 y matriz del Anexo D. | Cumplido con dictamen académico favorable. Se incorporaron las referencias a las medidas. Solo 25/26 parámetros quedaron en telemetría; 0,1 era la temperatura solicitada comprobada en el código, no un valor confirmado por el proveedor. El inventario se reconstruyó retrospectivamente. |
| OE3. Implementar el prototipo | 24/24 casos de aceptación funcional. Se distinguen las pruebas controladas del recorrido real de T1. | Completo dentro de su alcance funcional: no acredita usabilidad con usuarios, procesamiento de audio ni aptitud para producción. |
| OE4. Comparar las salidas | Métricas automáticas, dos devoluciones humanas completas, revisión exploratoria con LLM y un avance parcial separado. | Análisis cerrado con los datos del corte del 30 de noviembre. No esperar una tercera entrega para preparar el manuscrito. |

El manuscrito principal distingue **qué se diseñó, qué funcionó y qué calidad tuvieron las salidas**. No tomar el 100 % de cobertura de una matriz como «todo el problema quedó resuelto».

## Resultados que deben mantenerse coherentes

La fuente de edición es el [capítulo 8](edicion_ucuenca/capitulos/08_evaluacion_resultados.tex), contrastado con el [capítulo 9](edicion_ucuenca/capitulos/09_conclusiones.tex) y el [resumen y abstract](edicion_ucuenca/preliminares.tex).

- **Producción y citas:** M0 manual produjo 20 fichas; T1, 63 (24 RF, 19 RNF y 20 HU). Las 83 fichas citan evidencia localizable. 15/20 de M0 y 62/63 de T1 citan al menos un fragmento documental; las restantes citan solo decisiones confirmadas. Más fichas no prueban mayor cobertura; un identificador existente no garantiza que la cita respalde el enunciado.
- **Juicio humano (tabla 8.4):** E02 y E04 puntuaron las mismas 83 fichas (cinco criterios cada una) y ambos conjuntos (tres criterios cada uno). Ambos valoraron mejor a T1 en completitud individual, completitud global y consistencia global. Los RF fueron el único tipo con una mediana de completitud mayor para T1 según ambos revisores. Discreparon sobre la coherencia global con el alcance. Las dos devoluciones completas registraron el mismo orden recibido, M0 antes de T1; no se verificó el orden efectivo de lectura.
- **Verificabilidad por ficha:** E02 calificó a T1 con mediana 3 frente a 1 de M0; E04 dio 4 a ambos. No hubo coincidencia entre revisores en una mejora de verificabilidad.
- **Acuerdo humano (tabla 8.5):** kappa de Cohen ponderado con pesos lineales por criterio y coincidencias exactas. En las 83 fichas, el kappa va de −0,038 a 0,363. No se calculó kappa con solo dos conjuntos. El avance de 15 RF quedó fuera del acuerdo y de las tablas de valoración completa; no se imputaron notas.
- **Juez LLM (tablas 8.6 y 8.7):** una corrida conservada de 12 sesiones, diez por lotes de fichas y dos por conjunto. Las entradas excluyeron las notas humanas y la clave de origen. La tabla 8.7 empareja por ficha y criterio y presenta por separado la concordancia de E02 y de E04 con el modelo. El acuerdo entre expertos se obtiene de las dos devoluciones humanas.
- **Discrepancia que conviene explicar:** en consistencia global E02 dio M0=2 y T1=4; E04 dio M0=2 y T1=3; el LLM dio M0=3 y T1=1. El modelo también coincidió con E04 en señalar la falta de un flujo de reapertura de casos ya cerrados. Su aporte es localizar problemas y contrastar perspectivas, no arbitrar quién tiene razón.
- **Esfuerzo:** los aproximadamente 400 minutos manuales y los 95,13 segundos de generación de T1 cubren actividades distintas. No permiten calcular un ahorro de tiempo de extremo a extremo.

**Conclusión defendible:** ReqLab fue técnicamente viable en SIGSAT y ambos revisores humanos valoraron mejor la completitud de T1. No se observó una mejora uniforme en calidad ni se demostró superioridad general.

### Cómo revisar resultados, discusión y conclusiones

Las [propuestas para el capítulo 8](figuras_revision/resultados_oe4/README.md) conservan las alternativas que se evaluaron. En el manuscrito se incorporó únicamente la figura de barras agrupadas para la completitud, con una discusión de los ejemplos de reapertura y pausas. Las demás figuras se mantienen como alternativas fuera del PDF.

| Qué revisar | Qué debe quedar visible |
| --- | --- |
| Resultados | Cada cifra debe tener tabla y denominador correctos. Mantener separadas las métricas de estructura, la valoración humana y el juicio del modelo. |
| Discusión | Explicar la discrepancia sobre consistencia y los límites de un solo caso, dos revisores completos y un mismo orden registrado. Usar los casos de reapertura y autoridad del proveedor como ejemplos concretos, no como recuento exhaustivo de errores. |
| Conclusiones y resúmenes | Responder al objetivo general y por separado a OE1–OE4. La conclusión de OE4 debe conservar el contraste humano–LLM y no afirmar superioridad general, ahorro de tiempo ni pertinencia perfecta de las citas. |

### Procedencia y privacidad

- El [Anexo A](edicion_ucuenca/anexos/anexo_a_materiales.tex) enlaza directamente a GitHub. T1 se ejecutó sobre **cb060ac** con un parche local posteriormente incorporado en **0ab8046**. El contenido de los 73 archivos del inventario histórico coincidió al normalizar finales de línea. Se comparte **solo el PDF** con quienes revisan el manuscrito.
- El [script de análisis](edicion_ucuenca/analisis/analizar_oe4_humano.py) recalcula el acuerdo humano y acepta opcionalmente el ZIP de continuidad con la corrida del juez para recalcular las dos comparaciones exploratorias. No se necesitan esos insumos para compilar el manuscrito.
- Los originales de E02 y E04, el informe cualitativo, el avance parcial, la clave y las aclaraciones están fuera del repositorio. Se conservaron las notas originales de E02; el contraste de sus observaciones quedó en el registro interno, no en la tesis. Si es necesario recalcular en la laptop, transferir el material reservado por separado y no añadirlo a Git.
- Conserva los informes externos de revisión junto con el PDF exacto que se analizó, dentro del material privado. Así se pueden identificar los pasajes de la versión revisada aunque cambie la paginación del manuscrito.

## Próximos pasos

1. **Cerrar el PDF con la directora.** El autor ya revisó el cuerpo principal y los anexos se cotejaron por separado. Atender solo observaciones nuevas. El dictamen favorable de OE1 y OE2 ya se incorporó. No reabrir T1 ni modificar ReqLab para ajustes editoriales.
2. **Decidir si se amplía OE4.** La versión candidata conserva dos devoluciones completas y un avance parcial separado. Si llega una tercera completa, solo incorporarla con el visto bueno de la directora y tiempo para verificar el archivo, recalcular las tablas y el acuerdo, y revisar discusión y conclusiones. Si es parcial o tardía, mantener el corte documentado y no imputar notas.
3. **Enviar a UIC2.** Cuando el PDF quede cerrado, la directora genera el reporte de Strike Plagiarism con ese mismo PDF y completa la rúbrica del director. Envía los tres adjuntos al director de carrera, con copia al tesista y al docente de UIC2. Los informes de Turnitin de versiones anteriores no sustituyen este reporte.
4. **Depósito.** Confirmar la denominación administrativa, el rol en portada, la fecha oficial y las cláusulas requeridas. Mantener B.5 apaisada salvo indicación de formato. No publicar los registros privados. Para preparar la defensa, usar la [guía de lectura](GUIA_LECTURA_DEFENSA.md).
