# Edición institucional en LaTeX

Esta carpeta contiene una copia de trabajo independiente del manuscrito con formato UCuenca. El punto de entrada es **main.tex**. Los capítulos originales y su PDF permanecen fuera de esta carpeta. Desde ahora, aplicar a esta edición las correcciones destinadas al depósito, evitando editar las dos copias en paralelo.

> **Nota de estado (16-dic-2026).** Esta edición corresponde a la rama `revision/tutora-2026-12-04` (commit de manuscrito `be7adc0`). Las menciones a `main` en las secciones históricas describen revisiones anteriores y no indican la rama de trabajo actual.

Para continuar en otra computadora, empieza por la [guía de continuidad](../CONTINUIDAD_TESIS.md). La [guía de lectura y defensa](../GUIA_LECTURA_DEFENSA.md) indica qué leer primero y cómo localizar las decisiones y evidencias de cada objetivo.

La [presentación de la defensa UIC2](../defensa_reqlab/Defensa-ReqLab-UIC2-Cobalt-Grid.html) se mantiene como HTML en el repositorio. Su diagrama de coordinación adapta las vistas del capítulo 5 y del Anexo B para la exposición. Los pies de las diapositivas remiten a la edición institucional.

Desde el [índice de materiales de defensa](../README.md#defensa-uic2) puedes abrir el grafo de temas, la guía oral para ensayar y el contexto de diseño para retomar la edición.

## Compilar el PDF

Ejecutar en esta carpeta, con XeLaTeX, xdvipdfmx y la fuente Arial disponibles. La compilación se hace en una carpeta nueva bajo **build/** para que no recoja índices o referencias de un intento anterior. No usa Perl:

~~~powershell
$salida = Join-Path (Get-Location).Path 'build'
$temporal = Join-Path $salida ('tex-' + [guid]::NewGuid().ToString('N').Substring(0,8))
New-Item -ItemType Directory -Force -Path $temporal | Out-Null
Copy-Item -LiteralPath main.tex,configuracion.tex,datos_tesis.tex,preliminares.tex,paginas_personales.tex,capitulos,anexos,figuras,referencias -Destination $temporal -Recurse -ErrorAction Stop
Push-Location -LiteralPath $temporal
try {
    $anterior = $null
    foreach ($pasada in 1..5) {
        xelatex -no-pdf -interaction=nonstopmode -halt-on-error -file-line-error main.tex
        if ($LASTEXITCODE -ne 0) { throw "XeLaTeX falló." }
        $estado = ((Get-FileHash -LiteralPath main.aux,main.toc,main.lof,main.lot,main.out).Hash -join ':')
        if ($pasada -ge 3 -and $estado -eq $anterior) { break }
        if ($pasada -eq 5) { throw "Los índices aún no se estabilizan." }
        $anterior = $estado
    }
    xdvipdfmx -q main.xdv
    if ($LASTEXITCODE -ne 0) { throw "No se pudo generar el PDF." }
    Copy-Item -LiteralPath main.pdf -Destination (Join-Path $salida 'main.pdf') -Force -ErrorAction Stop
} finally {
    Pop-Location
}
~~~

Resultado: **build/main.pdf**. Antes de enviar, comprueba que la Introducción, las figuras y las tablas aparecen en las páginas anunciadas por sus índices. No es necesario convertir el manuscrito a Word.

La bibliografía sigue el estilo IEEE y se mantiene en [referencias.tex](referencias/referencias.tex). La numeración la determina el orden de los `\bibitem`. Después de añadir o mover una primera cita, reordena la entrada correspondiente, recompila y comprueba que la primera cita sea `[1]` y que las demás fuentes se incorporen consecutivamente.

## Qué quedó incorporado

- Formato de Biblioteca: A4 vertical, márgenes de 2,54 cm, Arial 11, interlineado de 1,5, texto justificado y sin sangría. Portada, resumen bilingüe, marca, paginación continua y referencias antes de anexos.
- La marca, el número de página y el pie se cotejaron con una exportación PDF de la plantilla oficial en Microsoft Word. El margen de 2,54 cm aplica al cuerpo: los ajustes de la cabecera no lo desplazan.
- Los recursos de marca, ORCID y licencia se tomaron de la plantilla Word. El nombre y ORCID de la directora se cotejaron con su [perfil institucional](https://investigacion.ucuenca.edu.ec/en/persons/ana-gabriela-nu%C3%B1ez-avila/).
- Vistas simplificadas en el cuerpo y vista integral apaisada en el Anexo B. Las tablas de respaldo técnico están en el Anexo D. El capítulo de implementación muestra la definición y la trazabilidad del prototipo, con capturas complementarias en el Anexo E. Se conservaron las tablas editables del manuscrito; no se copiaron como capturas las tablas de UIC 2.
- El capítulo 8 presenta las dos evaluaciones humanas completas, el acuerdo por criterio y la lectura cualitativa de ejemplos. El anexo D contiene las medianas por tipo de ficha. La revisión exploratoria con LLM se informa aparte. Los formularios, el informe identificativo y la clave no están en esta carpeta.

## Versión candidata a entrega del 6 de diciembre de 2026

- El PDF verificado tiene 92 páginas. La metodología (§4.12.1, p. 36) remite al paquete de evaluación con registro en blanco del Anexo A.1 (p. 75). Se revisaron los anexos A–E y se conservó B.5 en horizontal.
- La discusión y las conclusiones (pp. 68–71) delimitan el alcance del caso SIGSAT. Los resultados y las valoraciones no cambiaron respecto del corte documentado.
- La entrega se compone del mismo PDF evaluado por Strike Plagiarism, su reporte y la rúbrica del director completada. Consulta la [guía de continuidad](../CONTINUIDAD_TESIS.md) antes de regenerar el PDF o ampliar la evaluación.

## Revisión del 4 de diciembre de 2026

- La dedicatoria y los agradecimientos son páginas independientes después del índice de tablas y antes de la Introducción, según la guía institucional. El texto inicial es editable en [paginas_personales.tex](paginas_personales.tex); revísalo antes del depósito.
- En la discusión, el esfuerzo pertenece a PI3 y los errores que requieren intervención humana a PI4. Los tiempos de M0 y T1 no miden las mismas actividades; no se volvieron a generar artefactos ni se modificaron las valoraciones.
- El capítulo 8 y el Anexo A distinguen los 73/73 archivos de la versión fija de T1 de los 71/73 de la copia de trabajo comprobada al cerrar OE3. El commit posterior de AT15 incluye también un cambio en el archivo de pruebas.
- La figura de completitud individual por tipo quedó integrada en el capítulo 8. Las leyendas precisan el significado de los colores y las conexiones en los diagramas revisados. Las capturas SIGSAT muestran registros de T1 en el frontend, sin volver a ejecutar el experimento.

## Revisión del 3 de diciembre de 2026

- La bibliografía IEEE sigue el orden de primera aparición. En el PDF de 92 páginas se verificó que la primera cita fuera `[1]` y que las 33 referencias aparecieran consecutivamente.
- Las [vistas previas y el borrador de refuerzo editorial](../figuras_revision/resultados_oe4/README.md) están disponibles para decidir su incorporación. La guía señala las ubicaciones sugeridas, la fuente de los datos y el propósito de cada propuesta.

## Revisión del 2 de diciembre de 2026

- La Tabla 9.1 enlaza las evidencias de cada objetivo; el Anexo A identifica los registros de aceptación funcional y la corrección posterior de AT15, por separado de T1. La discusión explicita la diferencia entre revisores en verificabilidad y aclara el alcance de la medición del esfuerzo.
- La declaración de uso de IA en metodología distingue la asistencia a la redacción y tareas de implementación de los usos experimentales. Se conservan los datos de M0 y T1 y las valoraciones originales. Los informes externos de revisión no se publican con el manuscrito.
- El PDF comprobado tiene 92 páginas. La aceptación funcional quedó integrada en la p. 58; los índices y los enlaces internos se verificaron después de recompilar. El PDF se genera localmente y no forma parte del repositorio.

## Revisión del 1 de diciembre de 2026

- Se incorporó el dictamen académico favorable de OE1 y OE2 y las observaciones de la directora sobre arquitectura, proceso, redacción y conclusiones. No se volvieron a ejecutar el prototipo ni la evaluación.
- El [marco teórico](capitulos/03_marco_teorico.tex) incorpora el fundamento del juez LLM con referencias a Zheng et al. y Liu et al. La [metodología](capitulos/04_metodologia.tex) distingue la aplicación de la rúbrica por ficha y por conjunto. El [Anexo A](anexos/anexo_a_materiales.tex) identifica el protocolo, el programa, las huellas y las respuestas que respaldan las tablas 8.6 y 8.7 del capítulo de resultados.
- La [configuración institucional](configuracion.tex) centra los títulos de capítulo, añade puntos guía a las entradas principales y reserva espacio para la numeración larga. El [índice de contenido](main.tex) enlaza los índices de figuras y tablas. Los [preliminares](preliminares.tex) dejan una línea en blanco antes de las palabras clave en español e inglés.
- La rúbrica 4.6 mantiene sus ocho criterios en una sola página con celdas alineadas a la izquierda. Verifica los índices después de cada revisión que cambie la paginación.

## Revisión del 26 de noviembre de 2026

Trabaja en la carpeta **edicion_ucuenca** después de sincronizar la rama **main**. El PDF se genera en **edicion_ucuenca/build/main.pdf** siguiendo el procedimiento indicado arriba. El archivo compilado queda en **build/** y no se versiona; el repositorio contiene los archivos fuente y los recursos necesarios para reproducirlo.

| Ubicación | Cambio |
| --- | --- |
| [Configuración institucional](configuracion.tex) | Arial en el texto, las tablas y los identificadores. Se conserva el interlineado de 1,5 y se añade separación entre párrafos, espacio entre filas y divisiones suaves en las tablas. |
| [Capítulo 4](capitulos/04_metodologia.tex) | La figura 4.1 conserva las seis fases agrupadas en fundamentación y diseño, y construcción y evaluación. |
| [Capítulo 5](capitulos/05_arquitectura_multiagente.tex) | Las figuras 5.1 a 5.3 muestran la arquitectura por capas, la generación secuencial y el recorrido de la evidencia. |
| [Capítulo 6](capitulos/06_proceso_transformacion.tex) | La figura 6.1 presenta los doce pasos de preparación, transformación y control humano. Los números de esta figura y de la metodología se alinean en la esquina superior izquierda de cada tarjeta. |
| [Anexo B](anexos/anexo_b_vistas_arquitectura.tex) | Contiene las vistas de interfaz web, API, aplicación y persistencia. La figura B.5 presenta la arquitectura integral en una página apaisada. Las diez figuras de la revisión son PDF vectoriales con rótulos en Arial. |
| [Anexo D](anexos/anexo_d_tablas_tecnicas.tex) | Reúne diez tablas de respaldo, incluidas las de contratos, módulos, registros y matrices técnicas. Sus etiquetas y datos se conservaron. Los indicadores y resultados comparativos se consultan en el capítulo 8. |
| [Capítulo 7](capitulos/07_implementacion.tex) y [Anexo E](anexos/anexo_e_capturas_prototipo.tex) | El cuerpo muestra el espacio de trabajo completo, la definición y la trazabilidad. El anexo detalla fuentes, generación y exportación del mismo proyecto sintético. |

La revisión posterior conserva la figura B.5 apaisada, ajusta saltos y tablas, y presenta las capturas de la interfaz en tema claro. La síntesis de OE4 se cerró con dos devoluciones completas al 30 de noviembre de 2026. El avance parcial se registra por separado y no interviene en el acuerdo.

Las capturas en tema claro del 26 de noviembre se obtuvieron con el script de ReqLab `frontend/scripts/capture-thesis-light.cjs` y respuestas de demostración aisladas. Las que las sustituyen en la revisión del 4 de diciembre se obtuvieron con [el script de captura de SIGSAT](../figuras_fuente/revision-tutora/capturar-sigsat.cjs), que reproduce en el frontend los registros conservados de T1 en modo de solo lectura.

La versión actual incorpora la revisión editorial de los capítulos, los diagramas actualizados y la historia de SIGSAT en el Anexo C: origen, corpus inicial, encargo recuperado y verificación de la versión evaluada. El script [analizar_oe4_humano.py](analisis/analizar_oe4_humano.py) recalcula los resultados descriptivos y el acuerdo a partir de los originales reservados. La consolidación de OE4 no modifica las salidas ni los resultados automáticos.

## Antes de depositar

1. Confirmar el nombre administrativo de carrera, el rol que debe figurar en portada y la fecha de portada en `datos_tesis.tex`. La fecha actual es la de la revisión de trabajo, no la fecha de depósito. Usar la misma fecha en las cláusulas.
2. Conservar intactos los formularios originales, el informe y la clave. Hasta que termine cualquier revisión adicional, enviar al evaluador solo su paquete ciego, no el manuscrito con resultados.
3. Conservar por separado el dictamen favorable de OE1/OE2 y los registros de revisión técnica. Atender las observaciones adicionales de la revisión general del manuscrito, si las hay.
4. Cotejar el PDF final con las guías institucionales y enviar las cláusulas firmadas en el archivo aparte indicado por Biblioteca. No entregar la carpeta de evidencias privadas.
5. Confirmar con la carrera si admite la vista integral B.5 apaisada. Revisar el orden de las referencias IEEE si cambia el orden de las citas. Los agradecimientos son opcionales según la guía general.

## Código evaluado en T1

Para revisión basta enviar el PDF. El Anexo A enlaza al repositorio de ReqLab y al [commit fijo 0ab8046](https://github.com/JhustynC/reqlab/tree/0ab8046fe622b313dfc5377aacf86477d553406c). T1 se ejecutó sobre el commit base **cb060ac** con un parche local que se incorporó después en **0ab8046**. Se cotejó el contenido de los 73 archivos del inventario histórico normalizando los finales de línea. No difundir la carpeta reservada ni sustituir la referencia por la punta de la rama actual.
