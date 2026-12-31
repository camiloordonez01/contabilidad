---
name: "definir-feature"
description: "Define a nivel funcional una feature, módulo o cambio mediante preguntas guiadas y genera su documento en docs/features/ para que ingeniería lo especifique e implemente. Usar cuando el usuario quiera definir, refinar, aterrizar o retomar la definición de una funcionalidad antes de spec-kit. No usar para escribir spec.md, planes técnicos ni código."
---

# Definir una feature

Entrada del usuario: el texto que acompaña la invocación. Puede ser una idea nueva, un cambio a algo existente o la ruta de un documento por retomar. Si no hay texto, preguntar qué se quiere definir.

**Resultado:** un archivo `docs/features/<modulo>/<feature>.md`, basado en `docs/plantillas/feature.md`, que permita a ingeniería saber exactamente qué se quiere lograr y decidir cómo implementarlo.

## Límites

- Hablar en español y en lenguaje de negocio. El usuario decide el qué; ingeniería decide el cómo.
- Escribir solo en `docs/`. No modificar código ni `specs/`, y no ejecutar comandos de spec-kit.
- No proponer tablas, endpoints, componentes, librerías ni tareas. Si el usuario plantea una solución técnica, preguntar qué necesidad resuelve y documentar esa necesidad. Si insiste en la solución, registrarla en «Restricciones del solicitante».
- No inventar políticas contables, fiscales ni de permisos. Lo que no esté confirmado es una propuesta o una pregunta abierta.

## 1. Cargar el contexto

Leer, en este orden y solo lo pertinente:

1. `docs/README.md`: convenciones e índice.
2. El documento de `docs/features/` si se está retomando, y los de features vecinas.
3. `docs/modulos/<modulo>.md`, si existe.
4. La sección correspondiente de `borrador funcionalidades MVP.md`.
5. El `spec.md` de las features relacionadas en `specs/`. Si contradice un documento funcional, no elegir en silencio: preguntar cuál está vigente.
6. `frontend/docs/domain/accounting-foundations.md`, si intervienen dinero, impuestos, costos o cuentas.

Consultar el código solo para comprobar si algo existe hoy. No preguntar al usuario lo que estas fuentes ya responden.

## 2. Confirmar el punto de partida

Antes de preguntar, mostrar brevemente:

- Lo entendido: problema, para quién y resultado esperado.
- Lo que ya está definido o existe y condiciona la feature.
- Si es demasiado grande: una división propuesta y por cuál parte empezar. Señal habitual: hay partes que podrían entregarse y usarse por separado. Cada parte tendrá su propio documento.

Continuar en el mismo mensaje con la primera ronda de preguntas.

## 3. Preguntar por rondas

Hacer entre 1 y 4 preguntas por ronda y esperar la respuesta. Usar la herramienta de preguntas con opciones si está disponible; si no, numerarlas en el chat con opciones A, B, C.

Cada pregunta debe:

- Tratar una sola decisión y entenderse por sí misma, con un ejemplo concreto si ayuda.
- Ofrecer opciones reales, con la recomendada primero y su motivo. Si no hay base para recomendar, decirlo.
- Cambiar algo del documento según la respuesta. Si no cambia nada, no hacerla.

Orden de prioridad:

1. Problema, alcance y exclusiones.
2. Flujo principal y reglas de negocio.
3. Excepciones: duplicados, anulación, eliminación, datos incompletos y cambios posteriores.
4. Permisos y alcance por empresa o sede.
5. Información requerida.
6. Secciones opcionales que apliquen según los comentarios de la plantilla.

Adaptar cada ronda a las respuestas anteriores. Si una respuesta contradice otra o un acuerdo existente, señalarlo y resolverlo antes de avanzar. Si el usuario no sabe, proponer una opción o registrar la pregunta como abierta. Si delega la decisión («como lo veas mejor»), decidir y registrarlo en «Decisiones» como delegado.

No hay un número fijo de rondas: terminar cuando no queden dudas que cambien el resultado, o cuando el usuario quiera parar.

## 4. Guardar el avance

Crear el archivo después de la primera ronda respondida y actualizarlo tras cada una. Así se puede retomar en otra conversación.

- Usar nombres en minúsculas, sin tildes y separados por guiones.
- Mantener las secciones obligatorias en su orden. Incluir únicamente las opcionales que apliquen.
- Usar identificadores con prefijo de módulo y feature, como `INV-BOD-R01`. No renumerarlos ni reutilizar los retirados.
- Marcar como **Acordado** solo lo que el usuario confirmó o delegó. El silencio no es confirmación.
- Al resolver una pregunta, actualizar todas las secciones afectadas, registrar la decisión y retirar la pregunta de las abiertas.
- Añadir la feature al índice de `docs/README.md`.

Si el cambio es sobre una feature que ya tiene documento, editar ese documento. Si solo tiene `spec.md`, crear el documento con esa especificación como fuente y limitarlo a lo necesario para entender el cambio.

## 5. Revisar y cerrar

Releer el documento completo y corregir lo que falle:

- [ ] Alguien ajeno a la conversación puede entenderlo sin preguntar.
- [ ] Cada capacidad incluida tiene un flujo o una regla y al menos un criterio de aceptación.
- [ ] Las excepciones importantes tienen un resultado definido.
- [ ] No hay contradicciones internas, con el módulo ni con features vecinas.
- [ ] No hay términos vagos como «rápido», «fácil» o «etc.» sin concretar.
- [ ] Los cálculos tienen un ejemplo numérico validado por el usuario.
- [ ] No contiene decisiones de implementación, salvo restricciones explícitas del solicitante.
- [ ] No quedan comentarios ni textos entre corchetes de la plantilla.

Después, presentar un resumen breve con el alcance, las decisiones delegadas, las propuestas por validar y las preguntas abiertas, y pedir la aprobación.

Cambiar el estado a **Listo para ingeniería** solo si se cumplen las tres condiciones: el usuario aprueba expresamente, no quedan preguntas bloqueantes y no quedan reglas como «Propuesta por validar». Registrar quién aprobó y la fecha, y actualizar el índice. En otro caso, dejarlo en **Borrador** e indicar qué falta.

Si hubo un acuerdo que afecta a todo el módulo y existe su documento, proponer actualizarlo allí con un enlace, sin copiar el detalle.

## 6. Entregar a ingeniería

Terminar con la ruta del documento y este texto listo para copiar:

```text
$speckit-specify Usa docs/features/<modulo>/<feature>.md como fuente funcional.
Conserva la trazabilidad con sus identificadores. No cambies sus reglas ni su alcance:
si falta o se contradice algo funcional, pregúntalo para actualizar primero ese documento.
```
