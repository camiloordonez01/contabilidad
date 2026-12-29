# Implementation Plan: Editar el perfil de la empresa

**Branch**: `002-editar-perfil-empresa` (identificador de Spec Kit) | **Date**: 2026-12-27 | **Spec**: [spec.md](spec.md)

**Input**: [Especificación de Perfil empresa](spec.md). Git permaneció en `main` durante la planificación. El directorio activo lo determina `.specify/feature.json`.

## Summary

Incorporar «Configuraciones → Perfil empresa» para consultar y modificar el nombre, NIT con dígito calculado, dirección, ciudad, celular o teléfono opcional, correo y logo de la empresa de la cuenta. Mantener «Mi perfil» independiente. Conservar el nombre como único campo obligatorio y colocar Configuraciones al final de las secciones autorizadas del menú.

Organizations será propietario de la ficha, Identity aportará las concesiones vigentes y el almacenamiento gestionado procesará el logo. Una sola escritura con versión esperada actualizará los textos y la referencia de imagen. Según la revisión solicitada el 2026-12-28, la edición se hará directamente en la tarjeta Kivo de ajustes, con vista previa, descarte confirmado, revisión de conflictos y comprobación de un guardado incierto. La tarjeta permanece visible tras guardar o descartar; véase [UI/UX](ui-ux.md#revisión-vigente-tarjeta-de-ajustes-2026-12-28).

## Technical Context

**Language/Version**: Node.js ≥24.11 y <25. TypeScript 5.9.3 en backend y 6.0 en frontend. npm en backend y pnpm 11.20 en frontend.

**Primary Dependencies**: NestJS 12, TypeORM 1.1, puertos de acceso de Identity, almacenamiento gestionado con Sharp y mantenimiento compartido. React 19, Vite 8, TanStack Router y Query, React Hook Form, Zod y piezas visuales del proyecto. Sin dependencias nuevas previstas. Ver manifiestos de [backend](../../backend/package.json) y [frontend](../../frontend/package.json).

**Storage**: PostgreSQL con esquemas separados de Organizations e Identity. Garage con el prefijo dedicado `organizations/logos/`. Borrador y previsualización solo en memoria.

**Testing**: Jest, pruebas de arquitectura, integración PostgreSQL y Garage, contratos HTTP y OpenAPI, Vitest, Storybook y Playwright con servicio simulado y real. Evaluación de uso y comparación visual según [quickstart](quickstart.md).

**Target Platform**: Aplicación web autenticada en escritorio, tableta y móvil. Servicio HTTP existente bajo `/api/v1`.

**Project Type**: Aplicación web en dos proyectos, con backend monolítico modular. Sin cambios de topología en infrastructure.

**Performance Goals**: 9 de 10 participantes encuentran, corrigen y verifican el teléfono en menos de 90 segundos. Una consulta de ficha y descarga separada del logo solo si existe. Preparar la imagen antes del bloqueo de escritura. Evitar envíos repetidos y consultas de ficha por pulsación.

**Constraints**: Autorizar siempre por empresa y permisos vigentes. Preservar las rutas y envolturas existentes. JPEG o PNG de hasta 2 MiB y 16 millones de píxeles. Generar JPEG sobre blanco, ajustado a 512 × 512 sin ampliar ni recortar. Cero actualizaciones parciales o sobrescrituras obsoletas. Sin acceso a documentos históricos ni importes monetarios.

**Scale/Scope**: Una empresa por cuenta, una ficha por empresa y hasta un logo vigente. Cuatro historias, catorce requisitos, cinco criterios de éxito, tres operaciones HTTP nuevas y dos migraciones aditivas de contextos distintos.

## Constitution Check

[Constitución 1.1.0](../../.specify/memory/constitution.md). Evaluación previa y revisión posterior al diseño. Los resultados corresponden al plan. La ejecución de pruebas y la conformidad visual del producto siguen pendientes.

| Principio                    | Antes de diseñar                                                                | Tras el diseño                                                                                                                                                                                                           |
| ---------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| I. Límites arquitectónicos   | Conforme si Organizations conserva el agregado y se mantiene el árbol acíclico. | Conforme. El módulo de consulta permanece mínimo. El módulo completo usa la entrada pública de acceso. El [acuerdo de cálculo del dígito](research.md) precede a compartirlo. Las capas web se consumen por API pública. |
| II. Compatibilidad           | Conforme con superficie aditiva y consumidores revisados.                       | Conforme. [Contrato](contracts/company-profile.md) independiente, cliente compatible primero, inventario y regresión de permisos y operaciones existentes.                                                               |
| III. Autorización efectiva   | Conforme si se verifican lectura, edición y pertenencia en cada operación.      | Conforme. [Matriz de acceso](data-model.md) en casos de uso, incluyendo imagen, revalidación antes de escribir y pruebas fuera de HTTP.                                                                                  |
| IV. Exactitud y persistencia | Sin cálculos monetarios. Requiere migración y escritura atómica.                | Conforme. [Modelo](data-model.md) con cambios aditivos, versión, bloqueo, UTC, reserva, compensación y recuperación de confirmación incierta.                                                                            |
| V. Pruebas                   | Requiere base aislada, regresión y carreras reales.                             | Conforme en diseño. [Guía de validación](quickstart.md) separa pruebas de dominio, contratos, migraciones, almacenamiento, concurrencia y recorridos. Suites compartidas secuenciales.                                   |
| VI. UI y UX                  | Requiere contrato trazable a las cuatro historias.                              | Conforme en diseño. [UI/UX](ui-ux.md) define navegación, estados, componentes, móvil, teclado y evidencia por recorrido A–G para ambos temas.                                                                            |

## Project Structure

### Documentation (this feature)

```text
specs/002-editar-perfil-empresa/
├── spec.md
├── checklists/requirements.md
├── plan.md
├── research.md
├── data-model.md
├── contracts/company-profile.md
├── ui-ux.md
└── quickstart.md
```

### Source Code (repository root)

Áreas previstas para la implementación. Los directorios nuevos se indican con su propósito.

```text
backend/
├── src/contexts/
│   ├── identity/                    permisos, revisión de roles y migración
│   └── organizations/
│       ├── infrastructure/persistence/   registro y migración compartida
│       ├── modules/organizations/
│       │   ├── domain/              entidad y valores de perfil
│       │   ├── application/         operaciones, errores y puertos
│       │   └── infrastructure/      adaptadores HTTP, acceso y persistencia
│       └── tests/                   contratos, integración y carreras
├── src/shared-kernel/               cálculo puro de dígito acordado
├── src/contexts/third-parties/      consumidor de la regla compartida
└── docs/                            decisiones, permisos y contrato HTTP
frontend/
├── src/app/                         composición, router y sesión
├── src/pages/                       navegación y settings/company-profile-page.tsx
├── src/modules/
│   ├── identity/session/            compatibilidad del acceso efectivo
│   └── organizations/company-profile/   nueva capacidad y API pública
├── src/shared/                      reutilización de UI, layouts y cliente HTTP
└── e2e/                             navegación, sesión y pruebas reales
```

**Structure Decision**: Respetar la [arquitectura backend](../../backend/docs/architecture.md) y la [organización frontend](../../frontend/docs/engineering/module-organization.md). Mantener persistencia y transacciones de cada contexto en su propietario. La implementación de políticas, mappers y adaptadores no atraviesa contextos. El módulo web expone por su índice la vista y las entradas que necesita la página.

## Phase 0 · Investigación resuelta

[research.md](research.md) justifica seis decisiones con alternativas. La principal dependencia de despliegue es el esquema cerrado de permisos del cliente. Otra restricción es la separación entre transacción SQL y archivo. La publicación de la ficha ocurre al confirmar la fila y la limpieza de objetos puede terminar después.

## Phase 1 · Diseño y contratos

1. **Preparar la compatibilidad.** Ampliar el esquema de sesión del frontend a los permisos vigentes y empresariales. Comprobar login, renovación, `/me/access`, perfil personal y Terceros. Antes de otorgar permisos garantizar que todos los consumidores activos reconocen los códigos. Registrar el complemento del ADR 0008 y el acuerdo del cálculo colombiano en las guías de ambos contextos.
2. **Evolucionar los datos.** Introducir las dos migraciones del [modelo](data-model.md) sobre la versión previa. Ejecutar por CLI durante una ventana sin tráfico del backend anterior. Publicar el servicio que conoce las concesiones nuevas tras migrar. Conservar el menú oculto para cuentas sin lectura. Ensayar tanto actualización con datos como recuperación.
3. **Exponer la ficha.** Implementar `GetCompanyProfile`, `UpdateCompanyProfile` y `GetCompanyLogo` como casos de uso con `execute`, puertos específicos y dependencias individuales. Integrar acceso efectivo, transacción y almacenamiento gestionado. Registrar el mantenimiento de huérfanos en la composición. Proyectar DTO y mapear errores en los adaptadores según el [contrato HTTP](contracts/company-profile.md). Aplicar la [matriz de resultados del PATCH](contracts/company-profile.md) para distinguir el rechazo temporal confirmado del resultado desconocido, además de separar errores de estructura, tamaño y validación.
4. **Integrar la pantalla.** Ampliar `AccountPath`, la lista segura de `returnTo` y el árbol autenticado en `app/router.tsx`. Componer el menú y la página con la API pública de la capacidad. Usar `SessionController.request` para la ficha, el blob y el guardado multipart. Claves de consulta por generación de sesión, cuenta y empresa, más versión para el logo. Cancelar consultas y revocar URL temporales al sustituir o abandonar la imagen. No reiniciar el borrador al reconsultar. Ante 403 revalidar acceso y retirar lo que ya no esté permitido.
5. **Probar por recorrido.** Aplicar los criterios de [UI/UX](ui-ux.md) y [quickstart](quickstart.md). Actualizar guías, historias visuales, catálogo, permisos, documentación de Organizations e inventario OpenAPI junto con el código. Registrar resultados y diferencias observadas.

### Trazabilidad para la siguiente fase

| Historia        | Requisitos                            | Contrato y evidencia prevista                                            |
| --------------- | ------------------------------------- | ------------------------------------------------------------------------ |
| US1 · Consultar | FR-001–FR-003, FR-011, FR-012         | GET de ficha y logo, navegación y permisos. A–B, SC-001, SC-004, SC-005. |
| US2 · Editar    | FR-002, FR-004–FR-008, FR-011, FR-014 | PATCH único, validación y descarte. C–E, SC-001–SC-005.                  |
| US3 · Logo      | FR-002, FR-007–FR-008, FR-011–FR-014  | Lectura binaria, subida y compensación. D–F, SC-003–SC-005.              |
| US4 · Recuperar | FR-002, FR-009–FR-011, FR-014         | Relectura, carrera y resultado incierto. B y G, SC-002, SC-004, SC-005.  |

La futura descomposición debe conservar tareas de implementación y verificación visual por recorrido con referencias a este contrato y a cada requisito. La planificación termina en la fase 1.

## Complexity Tracking

Sin excepciones constitucionales. El uso de almacenamiento gestionado y la extracción acotada del cálculo siguen las reglas de dependencias del proyecto. No hay decisiones de diseño pendientes para descomponer en tareas.
