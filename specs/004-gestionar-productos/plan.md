# Implementation Plan: Inventario > Productos

**Branch** · `004-gestionar-productos` según Spec Kit · **Rama Git actual** `feature/branches` · **Fecha** 2026-12-29 · [Especificación](spec.md)

**Estado** · Fases 0 y 1 de diseño completadas. Implementación y validación funcional y visual pendientes.

## Summary

Construir el catálogo general de artículos y servicios por empresa dentro de Inventario. El alta solo exige tipo, nombre y unidad fija. El formulario permite referencia opcional, campos personalizados, ubicación libre y hasta cinco fotos. La búsqueda debe distinguir presentaciones sin incorporar campos sectoriales. Una sola lista por cliente aporta una tarifa fija por producto. Si falta una tarifa aplicable, usar la base opcional o mostrar «Sin precio definido». Un fallo de consulta impide ofrecer un precio.

El backend será propietario del catálogo, clasificaciones, listas y asociación comercial. Terceros mantiene la identidad y elegibilidad del cliente. Identity conserva acceso y permisos. El frontend integra el recorrido en el shell de Balance. No se crean movimientos, inventario inicial, bodegas, costos, documentos, imputaciones contables ni configuración por industria. Conservar identificadores estables permitirá relacionar categorías y productos con contabilidad más adelante.

**Diagrama del modelo** · [Importar el DBML](inventory.dbml) · [Abrir en SVG](inventory.svg) · [Reglas de integridad](data-model.md)

![Modelo relacional de Inventario](inventory.svg)

## Technical Context

| Dimensión | Decisión |
| --- | --- |
| Lenguaje y versiones | Node.js 24.11–24.x. TypeScript 5.9 en backend y 6.0 en frontend, según sus manifiestos. |
| Dependencias principales | NestJS 12, TypeORM 1.1, pg y Sharp mediante StorageModule. React 19, Vite 8, TanStack Router y Query, React Hook Form, Zod y componentes actuales de Balance. Sin nueva dependencia de ejecución para DBML. |
| Persistencia | PostgreSQL 18, esquema y pool `inventory`. Archivos privados en Garage con perfiles de almacenamiento gestionado. Migraciones explícitas por contexto. |
| Pruebas | Jest unitarias, arquitectura, integración real y e2e en backend. Vitest, Storybook, Playwright con API simulada y con backend real, pruebas de uso y comparación visual. |
| Plataforma objetivo | Aplicación web autenticada de escritorio, tableta y móvil. Servidor de la plataforma actual y almacenamiento S3 compatible. |
| Tipo de proyecto | Frontend y backend independientes en el mismo espacio de trabajo. Infraestructura conserva operación y despliegue. |
| Rendimiento | SC-002 exige 38 de 40 búsquedas en 2 000 ms o menos sobre 10 000 productos, sin duplicados. Medir desde la última entrada hasta la primera página correcta, identificable y seleccionable, sin esperar miniaturas. Aplicar el [protocolo](quickstart.md#medición-de-sc-002). |
| Restricciones | Empresa como límite, permisos efectivos, sin partición por sede, escrituras atómicas e idempotentes, fotos ≤ 5 MB cada una. COP con impuestos incluidos, 0 a 999 999 999 999,99, dos decimales sin redondeo, día comercial en América/Bogotá. |
| Escala y alcance | Cuatro historias, 27 requisitos, 18 escenarios, seis objetivos. Directorios paginados, ficha, galería, clasificaciones, tarifas, asignación y consulta. Once tablas internas y nueve FK físicas. |

Los [manifiestos del backend](../../backend/package.json) y [frontend](../../frontend/package.json) fijan herramientas y scripts. La [investigación](research.md) recoge alternativas y motivos. Para FR-012 se adoptan los límites del diseño de imágenes estáticas de 5 MB y 25 megapíxeles por foto. Los límites internos de procesamiento y las concesiones iniciales son propuestas de implementación sujetas a pruebas.

## Constitution Check

Revisión según la [constitución](../../.specify/memory/constitution.md). La columna inicial evalúa la viabilidad previa al diseño. La columna final comprueba los artefactos de fase 1. Ambas se refieren al plan.

| Principio | Entrada a fase 0 | Salida de fase 1 |
| --- | --- | --- |
| I. Límites arquitectónicos | Conforme. Capacidades dentro de sus propietarios y módulo específico de Productos. | Conforme. [Estructura](#source-code-repository-root), [integraciones públicas](contracts/access.md), sin acceso cruzado a modelos o esquemas. |
| II. Compatibilidad | Conforme. Rutas nuevas bajo empresa, sin modificar operaciones previas. | Conforme. [Contrato HTTP](contracts/http.md), DTO, errores, multipart, binarios y verificación OpenAPI. Mantener el formato monetario previo por defecto. |
| III. Autorización efectiva | Conforme. Sesión, actor y permisos comprobados por la aplicación. | Conforme. [Matriz](contracts/access.md), control antes de confirmar, pruebas de alcance, revocación y acceso directo. |
| IV. Exactitud y persistencia | Conforme. Selección de importes sin cálculo fiscal ni movimiento. | Conforme. [Modelo](data-model.md), política decimal, fechas, FK, índices parciales, versiones y recuperación ante fallos. |
| V. Pruebas por riesgo | Conforme. Necesarios PostgreSQL y Garage aislados, pruebas de contratos y carreras. | Conforme. [Guía de validación](quickstart.md) cubre migraciones, rollback, concurrencia, archivos, precios, rendimiento y regresión. |
| VI. UI y UX | Conforme. Cuatro recorridos con estados y criterios definidos. | Conforme para diseño. [Contrato UI/UX](ui-ux.md) vincula Kivo, teclado, móvil y evidencia. Sin declaración de conformidad visual hasta ejecutar la revisión. |

**Resultado** · Sin excepciones ni bloqueos de diseño. Antes de implementar, las tareas deberán conservar las referencias de la matriz de trazabilidad y el análisis deberá comprobarlas.

## Project Structure

### Documentation (this feature)

| Archivo en `specs/004-gestionar-productos/` | Propósito |
| --- | --- |
| [spec.md](spec.md) y [checklists/requirements.md](checklists/requirements.md) | Alcance y cinco decisiones aceptadas, sin cambios durante la planificación. |
| [research.md](research.md) | Fase 0. Decisiones sobre contexto, clientes, dinero, concurrencia, archivos y búsqueda. |
| [data-model.md](data-model.md), [inventory.dbml](inventory.dbml) e [inventory.svg](inventory.svg) | Entidades, relaciones, índices, invariantes y ciclo de vida. |
| [contracts/http.md](contracts/http.md) y [contracts/access.md](contracts/access.md) | Contrato de la API, capacidades públicas y permisos. |
| [ui-ux.md](ui-ux.md) | Pantallas y estados, navegación, componentes y evidencia requerida. |
| [quickstart.md](quickstart.md) | Preparación, pruebas y resultados esperados. |

### Source Code (repository root)

Estructura prevista. Los directorios de Inventario se crearán durante la implementación.

```text
backend/
  src/app.module.ts
  src/contexts/
    inventory/
      inventory.module.ts
      infrastructure/persistence/         definición, pool y migraciones
      modules/products/
        domain/                           entidades e invariantes
        application/                      casos de uso, puertos y errores
        infrastructure/adapters/
          in/http/                        controllers, DTO y mappers
          out/typeorm/                    adaptadores, models y mappers
          out/                            acceso y proyecciones de clientes
        products.module.ts
    identity/                             códigos y migración de concesiones
    third-parties/                        lectura pública autorizada de clientes
  src/platform/storage/                   formato WebP habilitado por perfil
  scripts/                                registro de migración y capacidad pública
  tests/                                  fixtures aislados, integración y e2e
frontend/
  src/app/router.tsx
  src/pages/                              shell, navegación e inventory/products-page.tsx
  src/modules/inventory/products/          API pública, consultas, vistas, formularios
  src/modules/organizations/branches/      mensaje de alcance configurable
  src/shared/                             dinero exacto, componentes y stories
  e2e/                                    recorridos simulados y reales
```

**Structure Decision** · Usar un único módulo funcional para el catálogo y sus precios. Mantener juntos los cambios que requieren una transacción y evitar dependencias de negocio circulares. Un archivo por entidad, modelo decorado y mapper con métodos estáticos. Errores de operación en `application/errors`. Dominio, aplicación y contratos puros sin frameworks. Aplicación solo importa los contratos de almacenamiento permitidos. Componer el adaptador transaccional en el módulo, usando el mecanismo de plataforma. Si otro módulo necesita la misma coordinación, extraerla al contexto siguiendo [persistencia](../../backend/docs/persistence.md).

La raíz [AppModule](../../backend/src/app.module.ts) compone el contexto. Registrar la definición en [CLI](../../backend/scripts/migrations.ts) incluida la ejecución compilada y adaptar arranque, fixtures y pruebas de arquitectura que enumeran contextos. Exponer solo la capacidad de clientes en la [lista permitida](../../backend/scripts/architecture.ts). En frontend, [app](../../frontend/src/app/router.tsx) y páginas consumen la API pública del módulo. `shared` permanece independiente de páginas y negocio. Seguir la [organización por capacidad](../../frontend/docs/engineering/module-organization.md).

## Secuencia de implementación y trazabilidad

La secuencia corresponde a las siete fases de [tasks.md](tasks.md). Se incorporan los campos personalizados de FR-008 en H2 porque su búsqueda los necesita. H4 completa las clasificaciones y su integración con los campos. H3 puede iniciarse tras H1 y avanzar sin H2, coordinando la integración de archivos compartidos.

Comparar bajo bloqueo las versiones del vínculo y de todas las listas afectadas antes de asignar, sustituir o desvincular. Para el retiro de tarifas, verificar la base presentada mediante la versión del producto. Para deshabilitar, verificar el conjunto de relaciones según el [modelo](data-model.md#impacto-de-deshabilitar) y el [contrato](contracts/http.md#confirmaciones-y-conflictos). Probar conflictos sin efectos parciales y reintentos de operaciones ya confirmadas.

| Orden y entrega | Dependencias y decisión principal | Criterio para pasar al siguiente alcance |
| --- | --- | --- |
| 1 · Preparación · T001–T004 | Verificar herramientas, DBML, referencias visuales y datos sintéticos. | Entorno aislado y línea de base documentada. |
| 2 · Fundamentos · T005–T016 | Incorporar permisos, esquema, recibos, normalización y pruebas transversales. FR-001 a FR-003 y FR-018. | Migraciones, permisos y reintentos verificados en la base aislada. SC-005. |
| 3 · H1 Alta y mantenimiento · T017–T034 | Unidades fijas en T021 y ruta protegida en T033. Directorio, producto, unicidad, estado, versión y base opcional. FR-004 a FR-006 y FR-009. | V1 y parte de V7 aplicable a rutas y permisos. SC-001, SC-005 y SC-006. |
| 4 · H2 Identificación · T035–T051 | Campos personalizados, búsqueda, fotos privadas, principal, miniaturas y barrido. FR-008, FR-010 a FR-013 y FR-021 a FR-023. | V2 y V3, comprobación de acceso a binarios de V7, fallos y recuperación de archivos. SC-002, SC-003 y SC-006. |
| 5 · H3 Precios · T052–T072 | Incorporar la capacidad pública de clientes, listas, tarifas manuales, asignación y consulta. FR-014 a FR-019. | V4 y V5, fechas, ausencia, cero, conflictos de listas, tarifas y vínculos. SC-004 a SC-006. |
| 6 · H4 Clasificación · T073–T085 | Tras H1 y el soporte de campos de H2, completar categorías, etiquetas, asociaciones y filtros. FR-007 a FR-009 y FR-022. | V6 y revisión de impacto con cambio de vínculos. SC-001, SC-005 y SC-006. |
| 7 · Verificación conjunta · T086–T094 | Generar OpenAPI antes de sus pruebas. En cada historia incluir desde el inicio FR-020 a FR-027 y [UI/UX](ui-ux.md). | V1–V7 completos, seis objetivos, medición con 10 000 productos y evidencia de teclado, tacto, claro/oscuro, escritorio, tableta y móvil. |

**Despliegue previsto.** Validar el tamaño de multipart de extremo a extremo y la configuración de los perfiles de Garage. Aplicar primero migraciones compatibles de Identity e Inventario, después el backend con sus controles y finalmente el frontend. Ante regresión retirar la exposición de la pantalla, conservar datos y referencias y aplicar la estrategia de [recuperación](data-model.md#evolución). No retirar concesiones ni ejecutar una reversión destructiva mientras existan consumidores o datos reales.

## Complexity Tracking

Sin infracciones constitucionales que justifiquen excepciones. El coste adicional de la capacidad pública de clientes y el recibo de escritura responde al aislamiento entre contextos y a FR-003. No se introduce un servicio separado, un buscador externo ni un sistema de eventos. El siguiente artefacto corresponde a `$speckit-tasks`.

## Evolución de la 004

Actualizar la 004 en los bloques 12 a 18. Desplegar conjuntamente la migración, el backend y el frontend, con respaldo y escrituras de Inventario detenidas. Validar recuentos y vínculos antes y después. Tras admitir duplicados, recuperar hacia delante o restaurar el respaldo. Revisar el contrato de interfaz, el modelo y las tareas por recorrido.
