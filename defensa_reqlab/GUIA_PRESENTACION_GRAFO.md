# Guía oral del grafo de temas de defensa

Usa esta guía junto al [grafo interactivo](Grafo-Temas-Defensa-ReqLab-UIC2.html) y a la [presentación Cobalt Grid](Defensa-ReqLab-UIC2-Cobalt-Grid.html). El grafo sirve para orientarte durante la preparación. En la exposición, las diapositivas 6, 14 y 18 marcan el recorrido. El guion de cada diapositiva se abre con `N`.

## Por qué el grafo se lee en este orden

La defensa abre con una pregunta concreta. **¿Cuándo se puede descontar una pausa del tiempo de atención?** Para responderla hay que localizar la regla, saber cómo llegó a la ficha y leer si la ficha conserva su sentido. Ese problema permite explicar la tesis a partir de una decisión que el público puede seguir de principio a fin.

El nodo principal adelanta el mensaje que la exposición tiene que justificar. En SIGSAT, ReqLab produjo propuestas con evidencia consultable y los dos revisores asignaron a sus requisitos funcionales una mediana mayor de completitud que a los de la elaboración manual. Las dos afirmaciones requieren evidencias distintas. La primera se puede inspeccionar en el prototipo y en los controles de citas. La segunda depende del diseño de la comparación y de la valoración de los revisores.

| Bloque | Pregunta que responde | Por qué va ahí |
| --- | --- | --- |
| **Apertura** · 1–6 · 00:00–05:45 | ¿Qué problema resuelve la tesis y qué afirmación va a defender? | Da significado a la trazabilidad con una regla de negocio concreta. Presenta los objetivos y adelanta el hallazgo antes de entrar en decisiones técnicas. |
| **De fuentes a requisitos trazables** · 7–13 · 05:45–15:15 | ¿Cómo llega una fuente a convertirse en una propuesta que alguien puede revisar? | Establece qué insumos entran y cómo se conservan sus referencias. Con esa base se puede entender lo que se verá durante la demo. |
| **Demostración y pruebas de ReqLab** · 14–17 · 15:15–20:45 | ¿Cómo se ve ese recorrido en el prototipo y cómo se comprobó? | Pasa del diseño a una operación visible y después a la evidencia de OE1–OE3. La audiencia ya sabe qué debe buscar al ver la ficha y la cita. |
| **Defender los resultados** · 18–27 · 20:45–34:40 | ¿Qué se observó al comparar las salidas y hasta dónde se puede sostener? | Presenta las condiciones de comparación antes de las cifras. Después contrasta las valoraciones con dos errores concretos y delimita el alcance de OE4. |
| **Cierre** · 28–30 · 34:40–37:30 | ¿Qué aporte respalda la evidencia del caso y qué se investigaría después? | Recupera la tesis defendida y vuelve a la regla de las pausas para mostrar qué gana la persona que tiene que revisar el requisito. |

## Qué decir en cada rama

### 01 · De fuentes a requisitos trazables

Presenta esta rama como un recorrido desde el material disperso hasta una ficha con origen identificable. Cada paso prepara el siguiente.

| Subtema del grafo | Diapositivas | Qué explicar |
| --- | --- | --- |
| Brecha y objetivo | 7 | Explica la combinación que se estudió. ReqLab genera requisitos funcionales, requisitos no funcionales e historias de usuario desde fuentes heterogéneas del mismo proyecto y conserva citas a fragmentos desde la generación. |
| Preparación del caso | 8–10 | Presenta SIGSAT como un caso principalmente sintético. Muestra cómo el documento se convierte en fragmentos identificados y cómo las aclaraciones confirmadas entran al catálogo. Usa la regla de pausas para que se entienda qué se decidió y quién la confirmó. |
| Arquitectura | 11–12 | Empieza por la necesidad de recuperar evidencia distinta para cada tipo de ficha. Sigue con el orquestador, la secuencia RF → RNF → HU y el uso de las fichas previas como contexto. Ubica la confirmación humana, las reglas y la revisión asistida. |
| Trazabilidad | 13 | Separa tres preguntas. La cita indica de dónde viene la evidencia, la relación indica con qué ficha se vincula y el control formal comprueba que el destino existe. La persona analista revisa si lo citado respalda el enunciado. |

**Puente a la demo.** «Ya vimos cómo ReqLab conserva el origen de una propuesta. Ahora voy a abrir una ficha en el prototipo y seguir su cita hasta el fragmento».

### 02 · Demostración y pruebas de ReqLab

La rama va de una operación visible a evidencia de verificación. El jurado puede seguir primero lo que hace el prototipo y luego ver con qué se respaldó su funcionamiento.

| Subtema del grafo | Diapositivas | Qué explicar |
| --- | --- | --- |
| Demostración | 15 | Dedica 90 segundos a recorrer SIGSAT con las flechas. Resalta la aclaración, la ficha generada y la apertura de su cita. Al cerrar la exportación, avanza a la diapositiva 16. |
| Aceptación | 16 | Explica AT15 como un ejemplo de lo que significa comprobar una operación completa. El cambio se aplicaba a la ficha, pero el historial registraba otro estado. Se corrigió el guardado conjunto y se repitió el mismo criterio de aceptación. |
| Verificación | 17 | Vincula una evidencia a cada objetivo. Arquitectura con 10/10 criterios, proceso con 6/6 etapas y 36/36 elementos, prototipo con 24/24 casos de aceptación. La corrección de AT15 se verificó en una versión posterior a la corrida T1 usada para comparar las fichas. |

**Puente a resultados.** «La aceptación comprueba que el prototipo realiza las operaciones previstas. Ahora voy a comparar qué fichas produjo y cómo se valoró su contenido».

### 03 · Defender los resultados

En esta rama, el orden ayuda a interpretar las conclusiones. Primero aclara qué se comparó y con qué criterios. Después da las cifras, señala casos que precisan su significado y cierra con los límites.

| Subtema del grafo | Diapositivas | Qué explicar |
| --- | --- | --- |
| Comparación | 19–20 | Introduce M0 como elaboración manual y T1 como una ejecución de ReqLab. Presenta las entradas comunes, las dos revisiones humanas completas y la rúbrica aplicada por ficha y por conjunto. Ubica la revisión exploratoria con LLM como otra fuente de observaciones. |
| Hallazgos | 21–23 | Da las cifras en el orden de las preguntas. Se produjeron 20 fichas en M0 y 63 en T1. Las 83 tenían al menos una cita localizable. En completitud de requisitos funcionales, los dos revisores dieron una mediana mayor a T1. Cada resultado describe una propiedad distinta. |
| Contraejemplos | 24–26 | Parte de la discrepancia en consistencia entre las valoraciones humanas y el LLM. Examina la reapertura omitida en ambas salidas y vuelve a la regla inicial. T1 usó **O** donde la aclaración exigía **Y**. El ejemplo muestra por qué conviene leer la evidencia aunque la cita se pueda abrir. |
| Alcance | 27 | Sitúa el hallazgo en SIGSAT, con una corrida de ReqLab y dos revisiones completas. Para medir cobertura hace falta un inventario independiente. Para estimar ahorro hacen falta tiempos de actividades equivalentes. El detalle del esfuerzo está en el anexo 40. |

**Puente al cierre.** «En SIGSAT pudimos abrir las citas y contrastar las fichas. La regla de las pausas muestra el valor de ese recorrido: permitió detectar una diferencia que afectaba el requisito».

## Explicación breve del mapa para el ensayo

> Organicé la defensa en tres preguntas. Primero, cómo convierte ReqLab las fuentes en propuestas que todavía se pueden rastrear. Luego, cómo se ve ese recorrido y qué pruebas respaldan al prototipo. Finalmente, qué aprendimos al comparar las fichas con la elaboración manual. La regla de las pausas une los tres bloques. Primero plantea el problema, luego aparece como una decisión confirmada y al final nos permite contrastar la ficha con su evidencia.

En el ensayo, usa los once subtemas para comprobar que puedes explicar de dónde viene cada afirmación. Mantén la exposición dentro de los **37:30 previstos**. Las diapositivas 31–41 están reservadas para la ronda de preguntas.
