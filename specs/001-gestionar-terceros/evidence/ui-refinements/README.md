# Revisión de las ocho correcciones de interfaz

Fecha: 2026-12-26. Implementación propia con los componentes del proyecto. No se copia código premium ni se instala otro kit.

## Referencia y composición

Referencia pública: [Kivo Members](https://nextjs-project-management-dashboard-kivo.shadcnadmin.com/members), consultada y capturada el 2026-12-26 a 1440 × 900. Acceso: demo visual pública; código fuente premium no incorporado. El proveedor no publica versión/commit en esta pantalla. [Captura de referencia](reference-kivo-members.png).

Propietarios: `shared/components/collection-panel.tsx` para marco tenue, cabecera y resultados interiores; `list-filters.tsx` para búsqueda y diálogo; `DataTable`/`Pager` para filas y pie. La nueva composición de categorías/etiquetas pertenece a `modules/third-parties/components/taxonomy/taxonomy-table.tsx`.

Se retoman el marco gris, las herramientas dentro de la cabecera, los controles compactos, las filas identificables y las superficies suaves de los badges. Diferencias justificadas: iconos persona/empresa en lugar de fotos inexistentes; acciones con icono y texto para identificarlas; documento, categoría y clasificaciones conservan el contrato contable; sin selección masiva, carga de trabajo ni menús de demo. En móvil, el directorio reúne información en la primera celda y las tablas conservan desplazamiento local. No hay desbordamiento del documento ni del área principal. El router incluye `#main-content` en `scrollToTopSelectors` para que las vistas nuevas abran desde arriba respetando la restauración del historial.

Los ocho pares de texto/fondo de clasificaciones superan 4,5:1 (mínimo calculado 5,31:1) en los tokens de ambos temas; [cálculo de contraste](badge-contrast.json). El texto sigue identificando cada clasificación sin depender del color. El selector de archivo tiene un botón y estado propios en español, conservando el input nativo para escoger el archivo. El modal mantiene su pie visible con listas extensas.

Stories de referencia: [CollectionPanel / KivoInsetSurface](../../../../frontend/src/shared/components/collection-panel.stories.tsx), [ListFilters / AdvancedFilters](../../../../frontend/src/shared/components/list-filters.stories.tsx), [DataTable](../../../../frontend/src/shared/components/data-table.stories.tsx) y [ListResults / Pager](../../../../frontend/src/shared/components/remote-data.stories.tsx). Se construye Storybook; las comprobaciones de navegador siguientes se realizan sobre sus consumidores reales del frontend.

## Recorridos y evidencia

La prueba reproducible es [third-parties-refinements.spec.ts](../../../../frontend/e2e/third-parties-refinements.spec.ts). Usa Chromium, API simulada, terceros con nombres largos, las cuatro clasificaciones y más de 50 categorías y etiquetas. No acredita integración con una base de datos real ni una auditoría completa de accesibilidad.

| Recorrido            | Verificación                                                                                                                                                                                                          |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Directorio           | Marco/filtros integrados, botones Ver/Editar, badges distintos, página remota, orden devuelto por API, Limpiar ausente sin criterios, URL y conservación de búsqueda al corregir página 999 y al paginar con teclado. |
| Más filtros          | Diálogo desplazable, clasificación combinable, aplicación inmediata, contador al cerrar, Tab dentro del diálogo, Escape y retorno de foco.                                                                            |
| Alta/edición         | Etiquetas opcionales asociadas a cada control; panel lateral y validación/conservación de borrador existentes.                                                                                                        |
| Categorías/etiquetas | Tablas locales de 25 filas, página 2, recarga de URL, búsqueda que vuelve a página 1, limpieza, página fuera de rango, jerarquía y bloqueos de eliminación preservados.                                               |
| Importación          | Preparación de plantilla y carga/validación; Validar deshabilitado sin archivo, enlace de vuelta y conservación del directorio. La regresión existente cubre validación, revisión, confirmación y recuperación.       |
| Estados compartidos  | Carga inicial, datos, contenido largo, error/reintento y vacío en directorio; vacío con búsqueda en etiquetas.                                                                                                        |

Matriz: escritorio 1440 × 900, tablet 768 × 1024 y móvil 390 × 844, en claro y oscuro. Cada combinación registra directorio, modal, campos opcionales, categorías, etiquetas e importación. Los estados adicionales se capturan en escritorio claro y móvil oscuro. Cada PNG tiene un JSON con URL, tamaño y comprobación de desbordamiento.

| Vista             | Escritorio claro                             | Móvil oscuro                               |
| ----------------- | -------------------------------------------- | ------------------------------------------ |
| Directorio        | [Captura](desktop-light-directory.png)       | [Captura](mobile-dark-directory.png)       |
| Filtros en modal  | [Captura](desktop-light-filters-modal.png)   | [Captura](mobile-dark-filters-modal.png)   |
| Campos opcionales | [Captura](desktop-light-optional-fields.png) | [Captura](mobile-dark-optional-fields.png) |
| Categorías        | [Captura](desktop-light-categorías.png)      | [Captura](mobile-dark-categorías.png)      |
| Etiquetas         | [Captura](desktop-light-etiquetas.png)       | [Captura](mobile-dark-etiquetas.png)       |
| Importación       | [Captura](desktop-light-import.png)          | [Captura](mobile-dark-import.png)          |

Comparación histórica: [directorio anterior de escritorio](before-directory-desktop-light.png) y [móvil](before-directory-mobile-light.png) proceden de `evidence/ui-ux/captures/*-light-AX01-directory.png`. Son capturas históricas de la feature, no un snapshot del árbol de trabajo inmediatamente anterior a este cambio. La referencia de Members y las capturas nuevas identifican el estado de esta entrega.

[Panel de revisión visual](review-board.jpg), generado con `python generate-review.py` desde esta carpeta. La captura externa de Kivo se omite en CI para que la regresión no dependa de la disponibilidad de la demo pública; se verificó localmente.

## Validación

| Comprobación                | Resultado final                                                                            |
| --------------------------- | ------------------------------------------------------------------------------------------ |
| `pnpm check`                | Formato, ESLint sin advertencias, tipos, 54 pruebas unitarias y enlaces/stories aprobados. |
| `pnpm build`                | Aprobado.                                                                                  |
| `pnpm build-storybook`      | Aprobado; aviso de tamaño de chunks del catálogo, sin error de construcción.               |
| `pnpm test:e2e --workers=2` | 50 aprobadas y 6 omitidas; incluye navegación, temas, terceros y captura de la referencia. |

Pendientes de entorno: cuatro escenarios de identidad y uno de terceros contra backend/base de datos reales, y un escenario de zoom nativo que requiere habilitación explícita. El reflujo a 320 px y zoom CSS al 200 % sí se ejecutan en la regresión. Las pruebas e2e de esta entrega emplean el API simulado.

Una ejecución de unitarias simultánea con Chromium agotó el límite de 5 segundos de un escenario de identidad. La ejecución final secuencial aprobó las 54 sin modificar los tiempos límite.

Reproducción desde la raíz del proyecto, ejecutando las comprobaciones secuencialmente:

```powershell
cd frontend
$env:Path = "$env:APPDATA\npm;" + $env:Path
pnpm check
pnpm build
pnpm build-storybook
pnpm test:e2e --workers=2
```

La prioridad de `%APPDATA%\npm` evita el shim local de NVM que intenta resolver `v24.x.x`; no se cambió la configuración del proyecto. Registros: [check](check.log), [build](build.log), [Storybook](storybook.log), [e2e](e2e.log).
