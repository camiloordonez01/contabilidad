No es obligatorio hacerlo en un solo chat. Los artefactos (`spec.md`, `plan.md`, `tasks.md`) son la memoria durable del proceso; el chat solo es el espacio temporal de trabajo.

Para una tarea pequeña, recomiendo un solo chat:

```text
$speckit-specify
$speckit-plan
$speckit-tasks
$speckit-implement
$speckit-converge
```

Así se conserva fácilmente el contexto y se evita repetir explicaciones.

Para una funcionalidad completa, recomiendo varios chats secuenciales:

1. **Especificación**

   ```text
   $speckit-specify
   $speckit-clarify
   $speckit-checklist
   ```

2. **Diseño y tareas**

   ```text
   $speckit-plan
   $speckit-tasks
   $speckit-analyze
   ```

3. **Implementación**

   Uno o varios chats, separados por historia de usuario o por bloque funcional. Por ejemplo:

   ```text
   $speckit-implement
   ```

   Puedes pedir que implemente solamente una fase o historia concreta.

4. **Verificación**

   ```text
   $speckit-converge
   ```

Al iniciar un chat nuevo, basta con indicar:

```text
Estamos trabajando en la funcionalidad specs/001-cierre-mensual.
Lee spec.md, plan.md y tasks.md, revisa el estado actual del código
y continúa desde la primera tarea pendiente.
```

La documentación de Spec Kit indica que la funcionalidad activa se resuelve mediante `.specify/feature.json` o `SPECIFY_FEATURE_DIRECTORY`, no simplemente por la rama Git. Por eso conviene que los chats trabajen de forma secuencial sobre el mismo checkout; varios chats simultáneos podrían cambiar la funcionalidad activa o editar los mismos artefactos. [`Quickstart`](https://github.github.io/spec-kit/quickstart.html)

Mi regla práctica sería:

- **Tarea pequeña:** un chat.
- **Feature mediana:** dos chats, especificación/diseño y luego implementación.
- **Feature grande:** un chat para requisitos, uno para plan, uno por historia de usuario y uno final para convergencia.

No conviene abrir un chat nuevo para cada comando. Conviene abrirlo cuando cambia el tipo de trabajo o cuando el contexto de implementación ya es demasiado grande. Los archivos en `specs/` deben ser la fuente de continuidad entre chats, no el historial de conversación.