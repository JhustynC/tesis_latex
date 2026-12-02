# Edición institucional en LaTeX

Esta carpeta contiene una copia de trabajo independiente del manuscrito con formato UCuenca. El punto de entrada es **main.tex**. Los capítulos originales y su PDF permanecen fuera de esta carpeta. Desde ahora, aplicar a esta edición las correcciones destinadas al depósito, evitando editar las dos copias en paralelo.

Para continuar en otra computadora, empieza por la [guía de continuidad](../CONTINUIDAD_TESIS.md). Resume el cierre de OE4, qué resultados sostienen las conclusiones y los pendientes de revisión.

## Compilar el PDF

Ejecutar en esta carpeta, con XeLaTeX, xdvipdfmx y la fuente Arial disponibles. La compilación se hace en una carpeta nueva bajo **build/** para que no recoja índices o referencias de un intento anterior. No usa Perl:

~~~powershell
$salida = Join-Path (Get-Location).Path 'build'
$temporal = Join-Path $salida ('tex-' + [guid]::NewGuid().ToString('N').Substring(0,8))
New-Item -ItemType Directory -Force -Path $temporal | Out-Null
Copy-Item -LiteralPath main.tex,configuracion.tex,datos_tesis.tex,preliminares.tex,capitulos,anexos,figuras,referencias -Destination $temporal -Recurse -ErrorAction Stop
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

## Qué quedó incorporado

- Formato de Biblioteca: A4 vertical, márgenes de 2,54 cm, Arial 11, interlineado de 1,5, texto justificado y sin sangría. Portada, resumen bilingüe, marca, paginación continua y referencias antes de anexos.
- La marca, el número de página y el pie se cotejaron con una exportación PDF de la plantilla oficial en Microsoft Word. El margen de 2,54 cm aplica al cuerpo: los ajustes de la cabecera no lo desplazan.
- Los recursos de marca, ORCID y licencia se tomaron de la plantilla Word. El nombre y ORCID de la directora se cotejaron con su [perfil institucional](https://investigacion.ucuenca.edu.ec/en/persons/ana-gabriela-nu%C3%B1ez-avila/).
- Vistas simplificadas en el cuerpo y vista integral apaisada en el Anexo B. Las tablas de respaldo técnico están en el Anexo D. El capítulo de implementación muestra la definición y la trazabilidad del prototipo, con capturas complementarias en el Anexo E. Se conservaron las tablas editables del manuscrito; no se copiaron como capturas las tablas de UIC 2.
- El capítulo 8 presenta las dos evaluaciones humanas completas, el acuerdo por criterio y la lectura cualitativa de ejemplos. El anexo D contiene las medianas por tipo de ficha. La revisión exploratoria con LLM se informa aparte. Los formularios, el informe identificativo y la clave no están en esta carpeta.

## Revisión del 1 de diciembre de 2026

- El [marco teórico](capitulos/03_marco_teorico.tex) incorpora el fundamento del juez LLM con referencias a Zheng et al. y Liu et al. La [metodología](capitulos/04_metodologia.tex) distingue la aplicación de la rúbrica por ficha y por conjunto. El [Anexo A](anexos/anexo_a_materiales.tex) identifica el protocolo, el programa, las huellas y las respuestas que respaldan las tablas 8.6 y 8.7 del capítulo de resultados.
- La [configuración institucional](configuracion.tex) centra los títulos de capítulo, añade puntos guía a las entradas principales y reserva espacio para la numeración larga. El [índice de contenido](main.tex) enlaza los índices de figuras y tablas. Los [preliminares](preliminares.tex) dejan una línea en blanco antes de las palabras clave en español e inglés.
- La rúbrica 4.6 mantiene sus ocho criterios en una sola página con celdas alineadas a la izquierda. La compilación de referencia tiene 91 páginas. Se comprobó la correspondencia de las entradas de los tres índices con las páginas del PDF.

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

Las capturas en tema claro se obtuvieron con el script de ReqLab `frontend/scripts/capture-thesis-light.cjs`, usando Angular y respuestas de demostración aisladas. No utilizan el corpus ni la ejecución de SIGSAT.

La versión actual incorpora la revisión editorial de los capítulos, los diagramas actualizados y la historia de SIGSAT en el Anexo C: origen, corpus inicial, encargo recuperado y verificación de la versión evaluada. El script [analizar_oe4_humano.py](analisis/analizar_oe4_humano.py) recalcula los resultados descriptivos y el acuerdo a partir de los originales reservados. La consolidación de OE4 no modifica las salidas ni los resultados automáticos.

## Antes de depositar

1. Confirmar el nombre administrativo de carrera, el rol que debe figurar en portada y la fecha de portada en `datos_tesis.tex`. La fecha actual es la de la revisión de trabajo, no la fecha de depósito. Usar la misma fecha en las cláusulas.
2. Conservar intactos los formularios originales, el informe y la clave. Hasta que termine cualquier revisión adicional, enviar al evaluador solo su paquete ciego, no el manuscrito con resultados.
3. Confirmar cualquier revisión académica de OE1/OE2 antes de declarar concluido ese trámite.
4. Cotejar el PDF final con las guías institucionales y enviar las cláusulas firmadas en el archivo aparte indicado por Biblioteca. No entregar la carpeta de evidencias privadas.
5. Confirmar con la carrera si admite la vista integral B.5 apaisada y qué estilo bibliográfico corresponde. Si exige IEEE, ordenar las referencias por primera cita. Los agradecimientos son opcionales según la guía general.

## Código evaluado en T1

Para revisión basta enviar el PDF. El Anexo A enlaza al repositorio de ReqLab y al [commit fijo 0ab8046](https://github.com/JhustynC/reqlab/tree/0ab8046fe622b313dfc5377aacf86477d553406c). T1 se ejecutó sobre el commit base **cb060ac** con un parche local que se incorporó después en **0ab8046**. Se cotejó el contenido de los 73 archivos del inventario histórico normalizando los finales de línea. No difundir la carpeta reservada ni sustituir la referencia por la punta de la rama actual.
