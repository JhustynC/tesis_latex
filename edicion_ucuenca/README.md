# Edición institucional en LaTeX

Esta carpeta contiene una copia de trabajo independiente del manuscrito con formato UCuenca. El punto de entrada es **main.tex**. Los capítulos originales y su PDF permanecen fuera de esta carpeta. Desde ahora, aplicar a esta edición las correcciones destinadas al depósito, evitando editar las dos copias en paralelo.

## Compilar el PDF

Ejecutar en esta carpeta, con XeLaTeX y las fuentes Arial y Courier New instaladas:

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
- Vista principal por capas en arquitectura. Cuatro vistas de detalle y la vista integral en el Anexo B. Se conservaron las tablas editables del manuscrito; no se copiaron como capturas las tablas de UIC 2.
- Los resultados del juez LLM están diferenciados de la comparación humana. Se integró una tabla de resultados descriptivos por ficha y por conjunto, y dos ejemplos del informe de evaluación complementaria. El formulario humano original y los registros reservados no están en esta carpeta.

## Antes de depositar

1. Confirmar el nombre administrativo de carrera, el rol que debe figurar en portada y la fecha de portada en `datos_tesis.tex`. La fecha actual es la de la revisión de trabajo, no la fecha de depósito. Usar la misma fecha en las cláusulas.
2. Verificar las devoluciones humanas de OE4 que lleguen. Mantener los resultados separados por evaluador y no usar el juez LLM como segunda calificación humana. Si al corte se dispone de una sola devolución válida, reportar el juicio como individual y explicitar la ausencia de acuerdo entre evaluadores.
3. Cerrar la comparación humana, la discusión y las conclusiones; actualizar el resumen y el abstract si cambia la evidencia. Confirmar cualquier revisión académica de OE1/OE2 antes de declarar concluido ese trámite.
4. Cotejar el PDF final con las guías institucionales y enviar las cláusulas firmadas en el archivo aparte indicado por Biblioteca. No entregar la carpeta de evidencias privadas.
