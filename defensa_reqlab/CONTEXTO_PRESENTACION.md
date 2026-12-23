# Contexto de la presentación de defensa de ReqLab

Este archivo registra las decisiones de diseño y contenido para continuar la presentación desde otra computadora o en otra conversación con Codex. La [guía de lectura y defensa](../GUIA_LECTURA_DEFENSA.md) contiene los tiempos y las referencias para responder preguntas. La [guía oral del grafo](GUIA_PRESENTACION_GRAFO.md) explica por qué se ordenaron así los temas y cómo exponerlos.

## Punto de partida

- **Edita** [Defensa-ReqLab-UIC2-Cobalt-Grid.html](Defensa-ReqLab-UIC2-Cobalt-Grid.html). Es la presentación vigente y su archivo fuente en la rama `revision/tutora-2026-12-04` del repositorio `tesis_latex`. En el equipo original se usó también una copia de trabajo con el sufijo `-pulida.html`. El nombre versionado es el que usan el grafo y la documentación.
- **Abre por separado** el [grafo de temas](Grafo-Temas-Defensa-ReqLab-UIC2.html). Sirve para consultar los temas y subtemas y saltar a sus diapositivas. Guarda ambos HTML en la misma carpeta para que funcionen los enlaces relativos.
- **Contrasta las afirmaciones** con la [edición institucional UCuenca](../edicion_ucuenca/README.md), en especial los capítulos 4–9. Para diseñar la estructura se consultaron la transcripción de la clase y el PDF *Taller 2 presentaciones efectivas* de UIC2. La consigna del taller fijó una exposición de **35 a 40 minutos**.

### Skill y formato

Se utilizó el skill **Frontend Slides** con **Cobalt Grid**, de la *Bold Template Gallery*. Se consultaron `SKILL.md`, las reglas de edición de un HTML existente y la receta `bold-template-pack/templates/cobalt-grid/design.md`. En otro equipo, si quieres trabajar con la misma guía en Codex, instala `frontend-slides` desde su repositorio y abre esta nota con el HTML versionado. [Repositorio de Frontend Slides](https://github.com/zarazhangrui/frontend-slides)

La implementación usa un lienzo fijo de **1920 × 1080** en proporción 16:9. El CSS y el JavaScript van dentro del HTML, junto con las fuentes tipográficas, las imágenes y el contenido de la demo. El navegador escala el conjunto al tamaño de la pantalla. Basta abrir el archivo localmente, incluso sin conexión.

## Qué se pidió y cómo quedó

| Solicitud | Decisión aplicada |
| --- | --- |
| Diseñar desde cero un flujo que ayude a defender la tesis y un estilo con identidad propia. | El recorrido se construyó a partir del manuscrito y del taller de UIC2. Las presentaciones anteriores quedaron fuera como base de estructura, texto y diseño. |
| Pasar del encargo inicial de 20–30 minutos al intervalo de 35–40 minutos del taller. | El guion distribuye **37:30** entre 30 diapositivas principales. Los 11 anexos se consultan durante las preguntas. |
| Evitar el indicador de progreso `01/30 … n/30`, conservar el número, retirar `§§` y centrar el contenido cuando quedara desbalanceado. | El pie proyectado muestra solo el folio. La cabecera y el contenido se agrupan en la zona útil del lienzo. El guion conserva las marcas de tiempo para el ensayo. |
| Hacer que los títulos principales del grafo digan con claridad qué se va a explicar. | El recorrido quedó en **De fuentes a requisitos trazables**, **Demostración y pruebas de ReqLab** y **Defender los resultados**. Las diapositivas 6, 14 y 18 reutilizan el mismo mapa para situar al público. |
| Introducir color sin perder el carácter minimalista y técnico. Uniformar casos como «Evidencia» frente a «Contexto» y «Control» en la 13, la ruta de la 18 y la comparación de la 26. | Se mantuvo Cobalt Grid con una paleta de acentos semánticos. Se alinearon las etiquetas, títulos y descripciones de tarjetas equivalentes. En la 26, **Y** y **O** ocupan la misma posición para comparar las dos reglas de pausas. |
| Mostrar la interfaz de ReqLab en una demo de uno a dos minutos, con zooms y pasos guiados por flechas. Partir de la interfaz real y de SIGSAT, sin reutilizar las capturas antiguas para construir la demo. | La diapositiva 15 dura **90 segundos**. Usa vistas HTML de la aplicación con datos conservados, resalta el elemento que se explica y permite abrir la cita con el teclado. La última flecha vuelve a la presentación en la diapositiva 16. |
| Revisar afirmaciones y transiciones contra el manuscrito. Completar la arquitectura de la diapositiva 12. | La 12 muestra confirmación humana, orquestador, generación RF/RNF/HU, servicios compartidos, catálogo, control por reglas y revisión asistida. Incluye **seis roles lógicos** y **nueve contratos tipados**. El detalle de roles y contratos queda en los anexos 32 y 33. |
| Dejar fuera de la presentación el anexo propuesto sobre corpus previsto y realizado. | El comparativo se conserva para preguntas en la **Tabla 4.2 del manuscrito**. |

## Sistema visual

Se conservaron del preset **la cuadrícula de fondo, el marfil del papel, el cobalto como tinta principal, las líneas finas y la jerarquía tipográfica**. La adaptación para la tesis añadió contraste entre tipos de evidencia y un patrón repetible para tarjetas y transiciones. La interfaz de la demo conserva la apariencia de ReqLab.

| Uso | Variable CSS | Color |
| --- | --- | --- |
| Fondo del lienzo | `--slide-bg` | Marfil `#F0EBDE` |
| Títulos, estructura, orquestación y T1 en las comparaciones | `--blue` | Cobalto `#1F2BE0` |
| Texto de lectura | `--body-ink` | Carbón `#272C39` |
| Referencia manual M0, etiquetas de contexto y control determinista en el diagrama | `--slate`, `--slate-wash` | Pizarra `#4F5C72`, fondo `#E3E6EB` |
| Evidencia, citas y decisiones confirmadas | `--teal`, `--teal-wash` | Verde petróleo `#17665D`, fondo `#DCECE5` |
| Advertencias, discrepancias y límites | `--ochre`, `--ochre-wash` | Ocre `#874719`, fondo `#F3E4CC` |

**Newsreader** para titulares, **Hanken Grotesk** para el cuerpo y **DM Mono** para etiquetas, folios e identificadores. Las familias se cargan desde `@font-face` en el propio HTML. Los tonos se ajustan en `:root` y se aplican con `.tone-evidence`, `.tone-context` y `.tone-caution`. En una comparación, alinea los elementos equivalentes y acompaña el color con un rótulo explícito.

## Hilo y límites que sostienen la defensa

La pregunta inicial sobre cuándo descontar una pausa regresa en la definición confirmada (10), en la demo (15) y en el contraejemplo de la regla (26). Eso conecta el problema, la trazabilidad y los resultados. La diapositiva 25 aporta el otro contraejemplo, la omisión del flujo de reapertura.

- **Arquitectura y proceso (12–17).** Las flechas del diagrama muestran al orquestador entregando evidencia a cada generador. Los RF sirven de contexto para los RNF y ambos para las historias de usuario. Las seis etapas de OE2 pertenecen al proceso metodológico y las cinco pantallas de la demo al recorrido del prototipo. La corrección de AT15 pertenece a la aceptación funcional posterior a T1.
- **Comparación (19–28).** Expón por separado el volumen de fichas, la existencia de destinos citables y la pertinencia de las citas. El hallazgo principal es una **mediana mayor de completitud para los RF de T1**, según los dos revisores humanos en SIGSAT. El juicio exploratorio con LLM se presenta aparte. Para defender cobertura, ahorro total o el efecto aislado de un componente harían falta otras mediciones. El anexo 40 explica qué intervalo cubre cada cifra de esfuerzo.

## Cómo continuar en otro equipo

En una computadora sin el repositorio, clona directamente la rama de revisión. Si ya tienes el repositorio, comprueba tu árbol de trabajo y usa las instrucciones de [continuidad de la tesis](../CONTINUIDAD_TESIS.md#retomar-desde-otra-computadora).

```powershell
git clone --branch revision/tutora-2026-12-04 https://github.com/JhustynC/tesis_latex.git
Set-Location tesis_latex
Invoke-Item .\defensa_reqlab\Defensa-ReqLab-UIC2-Cobalt-Grid.html
```

| Para cambiar | Dónde editar y qué comprobar |
| --- | --- |
| Diapositivas y diagrama | Busca `data-page="N"` y su encabezado `slide-N`. El diagrama de la 12 usa `.arch-map` y estilos bajo «Vista de coordinación de ReqLab». Mantén los folios y el grafo sincronizados si cambias el orden. |
| Colores, tipografía y escala | Edita `:root`, las reglas `@font-face` y los estilos de tarjetas en el HTML. Conserva el lienzo 16:9 y verifica la proyección a 1280 × 720 y en una pantalla móvil. |
| Guion, fuentes y duración | Actualiza el bloque JSON `id="items"`. Cada entrada contiene `notes`, `source` y `seconds`. Los anexos tienen cero segundos. Vuelve a sumar el guion tras editar los tiempos. |
| Demo y cámara | El bloque JSON `id="rq-tour-data"` contiene las escenas HTML, los estilos y los ocho pasos. Las funciones de cámara gestionan el zoom sobre cada zona. Si necesitas cambiar una escena, toma una vista nueva desde ReqLab con SIGSAT y comprueba la apertura de la cita y la salida a la diapositiva 16 con flechas. |
| Edición rápida en el navegador | `E` abre el modo de edición y `Ctrl+S` descarga una copia. Para compartir cambios con otra computadora, revisa el resultado y actualiza el HTML versionado. Las ediciones guardadas en el navegador son locales a ese perfil. |

Antes de subir otra revisión, abre el HTML sin conexión, prueba las flechas y el guion con `N`, revisa la presentación a tamaño de proyección y abre los enlaces del grafo. En la revisión del diagrama se comprobó el paso 12 → 13 → 12 y el ajuste del lienzo en proyección y móvil. El [commit de publicación de la revisión](https://github.com/JhustynC/tesis_latex/commit/426df912bc4d0f21c9bd0b4a14971279e9e2d498) reúne el HTML, el grafo y la actualización de la guía de ensayo.
