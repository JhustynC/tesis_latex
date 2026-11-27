# Edición institucional en LaTeX

Esta carpeta contiene una copia de trabajo independiente del manuscrito con formato UCuenca. El punto de entrada es **main.tex**. Los capítulos originales y su PDF permanecen fuera de esta carpeta. Desde ahora, aplicar a esta edición las correcciones destinadas al depósito, evitando editar las dos copias en paralelo.

## Compilar el PDF

Ejecutar en esta carpeta, con XeLaTeX y la fuente Arial instalada:

~~~powershell
New-Item -ItemType Directory -Force -Path build,build/capitulos,build/anexos | Out-Null
1..3 | ForEach-Object {
    xelatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build main.tex
    if ($LASTEXITCODE -ne 0) { throw "La compilación de XeLaTeX falló." }
}
~~~

Resultado: `build/main.pdf`. Las pasadas múltiples resuelven referencias e índices. No es necesario convertir el manuscrito a Word.

## Qué quedó incorporado

- Formato de Biblioteca: A4 vertical, márgenes de 2,54 cm, Arial 11, interlineado de 1,5, texto justificado y sin sangría. Portada, resumen bilingüe, marca, paginación continua y referencias antes de anexos.
- La marca, el número de página y el pie se cotejaron con una exportación PDF de la plantilla oficial en Microsoft Word. El margen de 2,54 cm aplica al cuerpo: los ajustes de la cabecera no lo desplazan.
- Los recursos de marca, ORCID y licencia se tomaron de la plantilla Word. El nombre y ORCID de la directora se cotejaron con su [perfil institucional](https://investigacion.ucuenca.edu.ec/en/persons/ana-gabriela-nu%C3%B1ez-avila/).
- Vistas simplificadas en el cuerpo y vista integral apaisada en el Anexo B. Las tablas de respaldo técnico están en el Anexo D. El capítulo de implementación muestra la definición y la trazabilidad del prototipo, con capturas complementarias en el Anexo E. Se conservaron las tablas editables del manuscrito; no se copiaron como capturas las tablas de UIC 2.
- Los resultados del juez LLM están diferenciados de la comparación humana. Se integró una tabla de resultados descriptivos por ficha y por conjunto, y dos ejemplos del informe de evaluación complementaria. El formulario humano original y los registros reservados no están en esta carpeta.

## Revisión del 26 de noviembre de 2026

Trabaja en la carpeta **edicion_ucuenca** después de sincronizar la rama **main**. El PDF se genera en **edicion_ucuenca/build/main.pdf** siguiendo las tres pasadas indicadas arriba. El archivo compilado queda en **build/** y el repositorio contiene los archivos fuente y los recursos necesarios para reproducirlo.

| Ubicación | Cambio |
| --- | --- |
| [Configuración institucional](configuracion.tex) | Arial en el texto, las tablas y los identificadores. Se conserva el interlineado de 1,5 y se añade separación entre párrafos, espacio entre filas y divisiones suaves en las tablas. |
| [Capítulo 4](capitulos/04_metodologia.tex) | La figura 4.1 conserva las seis fases agrupadas en fundamentación y diseño, y construcción y evaluación. |
| [Capítulo 5](capitulos/05_arquitectura_multiagente.tex) | Las figuras 5.1 a 5.3 muestran la arquitectura por capas, la generación secuencial y el recorrido de la evidencia. |
| [Capítulo 6](capitulos/06_proceso_transformacion.tex) | La figura 6.1 presenta los doce pasos de preparación, transformación y control humano. Los números de esta figura y de la metodología se alinean en la esquina superior izquierda de cada tarjeta. |
| [Anexo B](anexos/anexo_b_vistas_arquitectura.tex) | Contiene las vistas de interfaz web, API, aplicación y persistencia. La figura B.5 presenta la arquitectura integral en una página apaisada. Las diez figuras de la revisión son PDF vectoriales con rótulos en Arial. |
| [Anexo D](anexos/anexo_d_tablas_tecnicas.tex) | Reúne diez tablas de respaldo, incluidas las de contratos, módulos, registros y matrices técnicas. Sus etiquetas y datos se conservaron. Los indicadores y resultados comparativos se consultan en el capítulo 8. |
| [Capítulo 7](capitulos/07_implementacion.tex) y [Anexo E](anexos/anexo_e_capturas_prototipo.tex) | El cuerpo muestra el espacio de trabajo completo, la definición y la trazabilidad. El anexo detalla fuentes, generación y exportación del mismo proyecto sintético. |

La revisión posterior conserva la figura B.5 apaisada, ajusta saltos y tablas, y presenta las capturas de la interfaz en tema claro. El juez LLM se documenta como una evaluación exploratoria complementaria, separada de la evaluación humana. La validación de los resultados humanos de OE4 sigue pendiente.

Las capturas en tema claro se obtuvieron con el script de ReqLab `frontend/scripts/capture-thesis-light.cjs`, usando Angular y respuestas de demostración aisladas. No utilizan el corpus ni la ejecución de SIGSAT.

La versión actual incorpora la revisión editorial de los capítulos, los diagramas actualizados y la historia de SIGSAT en el Anexo C: origen, corpus inicial, encargo recuperado y verificación de la versión evaluada. Se eliminaron las fechas narrativas prescindibles y se conservaron los cortes y las fechas que identifican evidencias. El corte del juicio humano en el capítulo 8 es provisional; no afecta los resultados técnicos y automáticos ya reportados.

## Antes de depositar

1. Confirmar el nombre administrativo de carrera, el rol que debe figurar en portada y la fecha de portada en `datos_tesis.tex`. La fecha actual es la de la revisión de trabajo, no la fecha de depósito. Usar la misma fecha en las cláusulas.
2. Verificar las devoluciones humanas de OE4 y sustituir el estado provisional del capítulo 8 por el análisis al cierre. Mantener el juez LLM separado. Si solo hay una devolución válida, informar el juicio experto individual sin estimar acuerdo. Con más devoluciones, calcularlo solo si hay suficientes calificaciones comparables.
3. Actualizar la discusión, las conclusiones, la tabla de estado de objetivos, el resumen y el abstract según los resultados humanos verificados. Confirmar cualquier revisión académica de OE1/OE2 antes de declarar concluido ese trámite.
4. Cotejar el PDF final con las guías institucionales y enviar las cláusulas firmadas en el archivo aparte indicado por Biblioteca. No entregar la carpeta de evidencias privadas.
