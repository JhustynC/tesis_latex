# Propuestas de figuras y redacción para OE4

**Estado al 3 de diciembre de 2026.** Material para revisión antes de incorporarlo a la edición institucional. Las figuras emplean únicamente resultados agregados o ejemplos ya descritos en el manuscrito. Los PDF son vectoriales y los HTML contienen las versiones editables con SVG. La numeración indicada es tentativa.

## Figuras propuestas

| Propuesta | Ubicación sugerida | Qué permite ver |
| --- | --- | --- |
| **8.1. Trazabilidad documental** ([PDF](trazabilidad-documental-sigsat.pdf), [HTML](trazabilidad-documental-sigsat.html)) | En *Resultados automáticos*, después de la Tabla 8.3 (`tab:metricas-automaticas`) y del párrafo sobre los tipos de evidencia, antes de los controles de historias de usuario. | Las barras al 100 % permiten comparar 20 fichas manuales con 63 de ReqLab. Al menos un fragmento documental fue citado por 15/20 de M0 (75 %) y 62/63 de T1 (98,4 %). Las demás citaron únicamente decisiones confirmadas, también admitidas por el protocolo. La medida indica el tipo de evidencia citada. La pertinencia se evalúa con la rúbrica. |
| **8.2. Completitud individual** ([PDF](completitud-individual-barras.pdf), [HTML](completitud-individual-barras.html)) | En *Resultados del juicio experto*, después de la Tabla 8.4 (`tab:juicio-humano-oe4`) y del comentario sobre las fichas, antes de *Acuerdo entre evaluadores humanos*. | Las barras agrupadas, elegidas por el tesista entre tres versiones, muestran las medianas de E02 y E04 por tipo. Ambos asignaron una mediana mayor a T1 en RF. E02 dio 2 a M0 y 3,5 a T1. E04 dio 3 a M0 y 4 a T1. En RNF solo E02 favoreció a T1. Las HU empataron en 4 y M0 incluyó solo tres. |
| **Opcional. Regla de exclusión de pausas** ([PDF](error-regla-pausas-sigsat.pdf), [HTML](error-regla-pausas-sigsat.html)) | En *Análisis de errores*, justo después del caso de las pausas y antes de los ejemplos comentados por E04. | La aclaración `USR-DEF-011` exige autorización contractual **y** validación de coordinación. La ficha `A-RF-11` de T1 describe la validación por coordinación **o** por una regla y cita la entrevista `SRC-004-F004`. El caso, señalado por el juez LLM, ilustra la importancia de cotejar el enunciado con la decisión confirmada. |

Las figuras se pueden contrastar con el [capítulo 8](../../edicion_ucuenca/capitulos/08_evaluacion_resultados.tex) y las [medianas por tipo en el Anexo D](../../edicion_ucuenca/anexos/anexo_d_tablas_tecnicas.tex). Para comparar diseños de completitud están disponibles la [gráfica de puntos](completitud-individual-sigsat.pdf) y el [mapa de calor](completitud-individual-mapa-calor.pdf).

## Refuerzo de redacción por revisar

- **Resultados.** Presentar el patrón antes de recorrer las cifras. En trazabilidad, explicar que una proporción mayor de T1 citó documentos originales y conservar en la Tabla 8.3 los recuentos de citas e identificadores distintos. En completitud, señalar que los requisitos funcionales fueron el único tipo con una mediana mayor para T1 en ambas valoraciones humanas. El pie de cada figura debe definir las unidades, los denominadores o la escala y la fuente de los datos.
- **Discusión.** Abrir con el hallazgo de completitud de RF en SIGSAT. Vincular el aporte con la procedencia de las fichas desde la generación, retomando MARE y TraceLLM como antecedentes ya citados. Usar la reapertura omitida en ambas salidas para mostrar que una ficha bien descrita puede coexistir con necesidades sin especificar. La cobertura del alcance requeriría un inventario de referencia validado. El ejemplo de las pausas se puede usar para explicar por qué importa contrastar una cita con la aclaración confirmada.
- **Conclusiones.** En OE4, recoger el resultado respaldado por ambos revisores para los RF y el uso práctico de ReqLab como punto de partida para el analista. Mantener el alcance en SIGSAT y explicar qué sigue requiriendo validación humana. Conservar el carácter complementario del juez LLM y el contraste con las valoraciones humanas ya documentado.

Si se aprueba la incorporación, usar los PDF vectoriales en el capítulo 8 y volver a compilar para verificar la numeración, las llamadas y el índice de figuras.
