# Evidencia UI/UX: documento único

Fecha: 2026-12-26. **Revisión cerrada.** Se registraron 130 capturas sintéticas y sus metadatos, con 0 fallos de overflow global. El informe funcional y los límites están en [validación de implementación](../../validation-single-identity.md).

- [Galería navegable](gallery.html): filtrar por viewport, tema o recorrido; abrir cada imagen a tamaño completo.
- [Tablero de revisión](visual-review-board.jpg): doce estados y los seis pares de viewport/tema.
- [Manifest de capturas](captures.json): archivo, dimensiones, tema, URL y comprobación de overflow.
- [Resumen estructurado](validation-summary.json) y [logs](logs/).

## Referencia y composición

Se aplicó el [contrato Kivo](../../../../frontend/docs/design-system/kivo.md): Instrument Sans, colores y radios semánticos, shell y acciones existentes. Composición propia sobre primitivas locales del kit; no se incorporó código premium. Propietarios: [CollectionPanel](../../../../frontend/src/shared/components/collection-panel.stories.tsx), [ListResults](../../../../frontend/src/shared/components/remote-data.stories.tsx) y [DataTable](../../../../frontend/src/shared/components/data-table.stories.tsx).

La superficie compartida es bg-card con borde/radio únicos y separación de encabezado y contenido. La suite polish compara sus estilos calculados en directorio, categorías y etiquetas. Se revisaron forma, tipografía, densidad, controles, foco, nombres largos, tablas y paneles, además de las comprobaciones de interacción. La revisión visual detectó y corrigió una columna de nombre demasiado estrecha en tablet; la revalidación añade ancho mínimo y scroll local. No se afirma coincidencia píxel a píxel con la referencia.

## Matriz de recorridos

Cada estado principal tiene captura a 1440×900, 768×1024 y 390×844, claro/oscuro. En escritorio y móvil se añaden estados alternativos en ambos temas. El reflujo y zoom incluyen verificaciones específicas. Los enlaces de ejemplo abren una captura; la galería y manifest contienen las variantes.

| Recorrido                    | Evidencia e interacción                                                                                                                                                                                                 | Pruebas y resultado                                                                  |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| AX-01 Directorio             | [Escritorio claro](desktop-light-directory.png), [tablet oscuro](tablet-dark-directory.png), [móvil claro](mobile-light-directory.png); filtros URL, recarga/retorno, paginación, nombre largo, vacío/error y reintento | singular, corrective, lifecycle y polish: PASS                                       |
| AX-02 Alta                   | [Alta](desktop-light-create.png), [resultado](mobile-dark-created.png), [jurídica](legal-390.png); único documento, clasificaciones, DV, validación/foco y envío final                                                  | singular, v2 y backend real: PASS                                                    |
| AX-03 Detalle/edición        | [Detalle](tablet-light-detail.png), [edición](mobile-dark-edit.png), [conflicto](desktop-dark-conflict.png); borrador, consulta de versión, cambio de tipo cancelable y cierre                                          | singular, v2, recovery y lifecycle: PASS                                             |
| AX-04 Historial              | [Historial](tablet-dark-history.png), [backend real](real-backend-replacement-history.png); antes/después, actor, hora, reemplazo y paginación                                                                          | singular, Vitest y backend real: PASS                                                |
| AX-05 Estado                 | [Confirmación](mobile-light-status.png), [deshabilitado real](real-backend-disabled.png); cancelar intacto, foco al disparador y confirmación autorizada                                                                | singular, lifecycle y backend real: PASS                                             |
| AX-06 Categorías             | [Tabla](tablet-light-taxonomy.png); árbol profundo, movimiento, cascada, estados y acciones                                                                                                                             | hierarchy y taxonomy, seis pares: PASS                                               |
| AX-07 Etiquetas/asignaciones | [Asignaciones](mobile-dark-assignments.png), [etiquetas](layout-mobile-dark-Etiquetas.png); retirada con documento inalterado, catálogo deshabilitado y superficies compartidas                                         | singular, taxonomy, polish y PostgreSQL: PASS                                        |
| AX-08 Importar               | [Preparación](tablet-dark-import-prepare.png), [revisión](mobile-light-import-review.png), [cero válidas](states-390-dark-zero-valid.png); límite, cancelación y confirmación                                           | singular y corrective: PASS; parser/worker PostgreSQL: PASS                          |
| AX-09 Recuperar importación  | [Progreso](desktop-light-import-progress.png); URL, reanudación, almacenamiento bloqueado y confirmación sin respuesta                                                                                                  | singular y recovery: PASS; reintentos/idempotencia/autorización: PASS en integración |
| AX-10 Exportar               | Filtros enviados completos, sin page/pageSize; cero resultados deshabilita descarga y permiso perdido bloquea reintento                                                                                                 | singular + Vitest + writer/integración HTTP: PASS                                    |
| AX-11 Conformidad            | [Reflujo](reflow-200-percent.png), [zoom nativo](zoom-native-200-directory.png), [pie del formulario](zoom-native-200-form-footer.png)                                                                                  | 12 recorridos finales de layout; zoom nativo; 0 overflow global: PASS                |

## Estados alternativos y roles

Las capturas `states-{1440|390}-{light|dark}-*.png` documentan error del directorio, vacío filtrado, exceso de filas, cero válidas, cancelación y permisos. `missing-record.png` y `ambiguous-record.png` comprueban ausencia y bloqueo de resolución. Las confirmaciones y conflictos aparecen también en los seis pares principales. Los estados sin variante de layout mantienen el mismo propietario compartido; tablet se cubre en el recorrido principal.

Se usaron empresas, personas, nombres largos, documentos y usuarios sintéticos. Las rutas mock usan admin; el recorrido real usa una cuenta super-admin de una base aislada. Las pruebas HTTP cubren permiso revocado, recurso/empresa ajenos y sesión revocada. No se usan datos del directorio habitual.

## Cierre y límites

La matriz general de Playwright terminó con 41 aprobadas y 5 omisiones configuradas (cuatro casos de identidad real y zoom nativo). Se ejecutaron aparte: cinco casos con backend real, incluido terceros, y un caso de zoom nativo. La corrección final de tablet se revalidó con 12 casos existentes; no se cuentan como cobertura única nueva. Logs: [matriz](logs/frontend-browser.txt), [backend real](logs/frontend-browser-real.txt), [zoom](logs/frontend-browser-native-zoom.txt), [layout final](logs/frontend-browser-layout-final.txt).

Las métricas de éxito con 10 participantes de SC-001/SC-002 quedan fuera de estas pruebas automatizadas. No hay bloqueos de entorno pendientes para la implementación. Las evidencias anteriores a este cambio son históricas y no acreditan documento único.
