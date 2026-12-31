# Fase 0 · Decisiones de diseño de Productos

**Fecha** 2026-12-29 · [Especificación](spec.md) · [Plan](plan.md)

Las decisiones siguientes concretan las cinco aclaraciones. Se distinguen las capacidades existentes de las ampliaciones propuestas. La revisión se hizo sobre el repositorio local.

## 1. Propiedad de los datos y clientes · FR-001 a FR-003, FR-016

**Decisión.** Crear el contexto `inventory` con un solo módulo funcional `products` para este alcance, esquema y pool propios. Las clasificaciones pertenecen al catálogo. Identity autentica y aporta permisos efectivos. Terceros expone búsqueda y lectura acotada de clientes mediante una capacidad pública nueva. Conservar solo el identificador del tercero en la asociación.

**Motivo.** [Arquitectura](../../backend/docs/architecture.md) y [ADR 0008](../../backend/docs/adr/0008-public-capability-modules.md) separan contratos públicos, módulos y persistencia. El puerto de acceso de Terceros autoriza, pero no ofrece las proyecciones necesarias. La [migración de Terceros](../../backend/src/contexts/third-parties/infrastructure/persistence/migrations/1800000000000-CreateThirdParties.ts) distingue ficha, estado y clasificación. Una sede no es propietaria de precios ni productos.

**Alternativas descartadas.** Las FK y consultas directas entre esquemas romperían el límite. Copiar nombre, documento y estado del cliente introduce divergencias. No hace falta una cola para consultar el estado actual. Si Terceros falla, la consulta comercial falla explícitamente.

## 2. Identidad y concurrencia · FR-003 a FR-011

**Decisión.** Identidades UUID estables. Índices de expresión para los valores que requieren unicidad. Código automático por empresa y código de barras informado único. La jerarquía sigue las reglas de Terceros con datos de Inventario. Bloqueo ordenado, versión esperada, recibo de escritura y restricciones en la misma transacción de Inventario.

**Motivo.** La [guía de persistencia](../../backend/docs/persistence.md) usa READ COMMITTED. Una comprobación previa mejora el mensaje pero no resuelve dos altas simultáneas. Los recibos conservan solo huella, destino y resultado mínimo, nunca el cuerpo con fotos. La operación de Terceros se revalida durante la confirmación, sin prometer exclusión mutua entre contextos.

**Alternativas descartadas.** La unicidad de la pareja nombre–referencia impediría registrar dos fichas con ambos valores iguales. La unicidad del nombre en todo el catálogo impediría presentaciones legítimas. Una cola de comandos añade infraestructura sin beneficio para estas escrituras.

## 3. Dinero y fecha · FR-014 a FR-019

**Decisión.** COP, rango 0 a 999 999 999 999,99. Validar el texto antes de persistir en `numeric(14,2)`, rechazar más de dos decimales, conservar el decimal como cadena y completar ceros al presentar. Sin redondeos ni conversiones. La tarifa es fija e incluye impuestos. Vigencia por fecha civil inclusiva, hoy en `America/Bogota`. La operación selecciona un importe existente, no calcula impuestos. Distinguir cero, ausencia e indisponibilidad.

**Motivo.** [Fundamentos](../../frontend/docs/domain/accounting-foundations.md) y [persistencia](../../backend/docs/persistence.md) impiden usar aproximaciones. El [formateador](../../frontend/src/shared/money/format-money.ts) actual redondea a enteros. Incorporar una opción explícita de dos decimales preservando los consumidores anteriores.

**Alternativas descartadas.** Centavos enteros también serían exactos, pero exigirían convertir todas las entradas y salidas. Porcentajes, historia de tarifas y contabilidad exceden la ficha acordada.

## 4. Fotos y escrituras completas · FR-012, FR-013

**Decisión.** Un envío multipart por guardado. Preparar originales procesados y miniaturas privadas en Garage antes de bloquear filas. Usar dos perfiles disjuntos de `FileStorageFactory` bajo `inventory/products/`, un proveedor por prefijo. Conservar solo referencias a imágenes procesadas. Ampliar la aceptación de WebP estático en la estrategia de imagen compartida, habilitada expresamente por perfil. Validar firma, formato, dimensiones y decodificación real.

**Motivo.** [Storage](../../backend/src/platform/storage/README.md) y [ADR 0005](../../backend/docs/adr/0005-managed-files-and-maintenance.md) ya resuelven procesamiento, límites, claves inmutables y barrido. Revisar `file-storage.factory.ts`, `processing/file-processor.ts` y `processing/sharp-image.processor.ts`, que hoy limitan los formatos. El contexto administra referencias, retención y compensación. No introducir un tercer procesador ni ampliar los permisos de perfiles existentes.

**Alternativas descartadas.** Guardar binarios en la ficha aumenta el coste del listado. Subir cada archivo como cambio publicado dejaría ediciones parciales. Servir originales en cada fila penalizaría especialmente la navegación móvil.

## 5. Búsqueda y experiencia · FR-010, FR-020 a FR-027

**Decisión.** Consulta paginada con valores normalizados, coincidencia exacta prioritaria y búsquedas parciales literales. Usar EXISTS para campos y etiquetas. Medir con 10 000 productos antes de introducir índices de trigramas. Vista dentro del shell, directorios compartidos, detalle enlazable y paneles laterales. Guardar solo filtros compartibles en la URL.

**Motivo.** [Listados](../../frontend/docs/patterns/list-page.md), [formularios](../../frontend/docs/patterns/form-page.md) y [Kivo](../../frontend/docs/design-system/kivo.md) definen esas composiciones. [Terceros](../../frontend/src/pages/third-parties/third-parties-page.tsx) ya separa sesión, permisos y consultas. La medición debe incluir la presentación de resultados utilizables. La carga de imágenes es independiente.

**Alternativas descartadas.** Descargar el catálogo al navegador, repetir filas por coincidencia o añadir un motor de búsqueda externo complica paginación, aislamiento y operación. Si la prueba incumple SC-002, medir con EXPLAIN y contrastar trigramas en PostgreSQL antes de aprobar la entrega.

## Resultado

Las decisiones técnicas quedan resueltas para diseño. Los límites operativos propuestos se validan en [quickstart](quickstart.md). La base local, el almacenamiento, el proxy de despliegue y la representación visual deberán probarse al implementar. No se ha cambiado ninguna aplicación ni se ha ejecutado una migración.
