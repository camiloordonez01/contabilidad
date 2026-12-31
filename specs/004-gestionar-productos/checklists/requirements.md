# Specification Quality Checklist: Inventario > Productos

**Purpose**: Validar que el alcance sea comprensible, verificable y suficiente para planificar.

**Created**: 2026-12-29

**Feature**: [Especificación de Productos](../spec.md)

La revisión evalúa la calidad de los requisitos. Las marcas no acreditan implementación ni pruebas ejecutadas sobre el producto.

## Content Quality

- [x] CHK001 Se evitan detalles de implementación, lenguajes, marcos y contratos técnicos.
- [x] CHK002 Las decisiones responden a necesidades comerciales y de operación.
- [x] CHK003 El texto es comprensible para responsables del negocio y de mostrador.
- [x] CHK004 Todas las secciones obligatorias de la plantilla están completas.

## Requirement Completeness

- [x] CHK005 No quedan aclaraciones bloqueantes ni marcadores pendientes.
- [x] CHK006 Los requisitos son comprobables y no presentan ambigüedades.
- [x] CHK007 Los objetivos de éxito son medibles.
- [x] CHK008 Los objetivos pueden evaluarse sin conocer la implementación.
- [x] CHK009 Los escenarios de aceptación cubren las decisiones de negocio.
- [x] CHK010 Se documentan límites, conflictos, errores, permisos y casos excepcionales.
- [x] CHK011 El alcance separa catálogo, movimientos, documentos y contabilidad futura.
- [x] CHK012 Se identifican dependencias y supuestos adoptados.

## Feature Readiness

- [x] CHK013 Cada requisito funcional tiene criterios de aceptación observables.
- [x] CHK014 Las historias cubren los recorridos principales con pruebas independientes.
- [x] CHK015 Los recorridos se relacionan con resultados medibles en la matriz de aceptación.
- [x] CHK016 Se mantiene la separación entre comportamiento esperado y solución técnica.

## Notes

- **Primera revisión**. CHK006 y CHK013 requieren aclarar la redacción «Ofrecer respectivamente creación autorizada, limpieza, vuelta a primera página o reintento» de FR-024 para asignar una salida a cada estado. CHK009 requiere un escenario que compruebe «tarifa, incluso cero o superior a la base» de FR-017 para el caso superior a la base y un ejemplo del alcance temporal de FR-019.
- **Segunda revisión**. Se resuelven CHK006 y CHK013 con salidas específicas por estado en FR-024. El escenario 6 de H3 comprueba una tarifa actual de 125 000 COP frente a una base de 120 000 COP y aclara qué representa la fecha. Se cierra CHK009.
- **Revisión de alcance**. Se revisaron las cuatro historias y sus criterios tras unificar la ficha para todas las empresas. H2 y H4 cubren búsqueda por texto, alta, edición y retiro de campos personalizados en artículos y servicios. FR-010 y FR-011 describen la búsqueda general. La configuración por industria queda fuera del MVP.
- **Resultado**. 16 de 16 criterios de calidad satisfechos. Cuatro historias, 18 escenarios, 27 requisitos y seis objetivos medibles. Los supuestos comerciales y las ampliaciones están en la sección Assumptions.
- **Siguiente etapa**. El plan debe conservar la trazabilidad de la interfaz. Las pruebas de uso, las mediciones y la evidencia visual corresponden a la implementación y siguen pendientes.
