# Evidencia de permisos explícitos

Generada por `frontend/e2e/third-parties-permissions.spec.ts` el 2026-12-27, con Chromium y datos sintéticos. Referencia visual: composición Kivo existente del directorio y taxonomía; se reutilizan `PageHeader`, `RemoteList`/`DataTable`, controles, foco y tokens vigentes. No se instala ni modifica un bloque compartido.

Las capturas comparan acceso completo y lectura en el mismo tamaño y tema, y muestran la ficha y la taxonomía sin acciones de gestión.

| Tamaño y tema | Completo                      | Lectura                            | Ficha                           | Taxonomía                         |
| ------------- | ----------------------------- | ---------------------------------- | ------------------------------- | --------------------------------- |
| 1440 claro    | [Imagen](1440-light-full.png) | [Imagen](1440-light-read-only.png) | [Imagen](1440-light-detail.png) | [Imagen](1440-light-taxonomy.png) |
| 1440 oscuro   | [Imagen](1440-dark-full.png)  | [Imagen](1440-dark-read-only.png)  | [Imagen](1440-dark-detail.png)  | [Imagen](1440-dark-taxonomy.png)  |
| 768 claro     | [Imagen](768-light-full.png)  | [Imagen](768-light-read-only.png)  | [Imagen](768-light-detail.png)  | [Imagen](768-light-taxonomy.png)  |
| 768 oscuro    | [Imagen](768-dark-full.png)   | [Imagen](768-dark-read-only.png)   | [Imagen](768-dark-detail.png)   | [Imagen](768-dark-taxonomy.png)   |
| 390 claro     | [Imagen](390-light-full.png)  | [Imagen](390-light-read-only.png)  | [Imagen](390-light-detail.png)  | [Imagen](390-light-taxonomy.png)  |
| 390 oscuro    | [Imagen](390-dark-full.png)   | [Imagen](390-dark-read-only.png)   | [Imagen](390-dark-detail.png)   | [Imagen](390-dark-taxonomy.png)   |

Los diez escenarios pasan: seis combinaciones de tamaño/tema, URLs directas sin concesión, revocación de lectura sin consultas, actualización de concesiones tras un 403 conservando el directorio e importación sin permisos de escritura manual. Se comprueban foco del buscador, ausencia de desbordamiento horizontal y visibilidad de acciones por permiso.

Revisión visual directa: directorio 1440 claro de lectura y taxonomía 390 oscuro. Se observan jerarquía y superficies conservadas, foco visible y contenido largo legible; en móvil la taxonomía conserva su jerarquía, estados y paginación sin controles de gestión ni desbordamiento. Las otras capturas quedan disponibles para revisión; las aserciones automáticas no equivalen a una auditoría completa de accesibilidad.

Reproducción desde frontend: `npm run test:e2e -- e2e/third-parties-permissions.spec.ts --workers=2`.
