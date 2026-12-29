# Evidencia UI/UX — Perfil empresa

**Estado final tras el polish:** **T072 completada y SC-005 acreditado en el alcance ejecutado.** Hay 42 capturas A–G, seis referencias y 18 capturas adicionales de consumidores del avatar. La advertencia de contraste de Phase 5–6 se conserva como historial y su resolución tiene medidas y auditoría. SC-001 y SC-002 siguen abiertos: el usuario confirmó que no dispone de participantes reales.

## Phase 6 — Recorrido G · US4 · 2026-12-28

La implementación incorpora el recorrido de recuperación en el panel de edición. Un rechazo confirmado (`organizations.profile.not_applied`) conserva los textos y el archivo y deja «Reintentar»; un timeout, desconexión, 500 o 503 genérico conserva la propuesta, muestra «Comprobar cambios» y bloquea otro PATCH hasta obtener un GET. El conflicto presenta por campo «Valor actual» y «Tu propuesta», incluyendo «Sin logo», «Imagen vigente» y «Tu logo propuesto». «Usar ficha actual» descarta la propuesta; «Reaplicar seleccionados» toma la versión vigente y genera un nuevo `changeId` antes de exigir otra confirmación.

| Superficie | Evidencia disponible | Estado visual |
|---|---|---|
| `CompanyProfileConflict` | [Story de revisión](../../../frontend/src/modules/organizations/company-profile/components/company-profile-conflict.stories.tsx) y capturas G reales ([desktop](phase6-g-desktop-light.png), [tablet](phase6-g-tablet-light.png), [390 px](phase6-g-mobile-dark.png)) con texto largo, «Valor actual», «Tu propuesta», ausencia de logo, foco inicial y selección por campo. | Verificado en claro/oscuro y los tres tamaños. |
| Editor + comprobación | [Modelo y pruebas](../../../frontend/src/modules/organizations/company-profile/model/profile-recovery.test.ts) cubren equivalencia, identificador, cambios posteriores, logo y selección; [company-profile-recovery.spec.ts](../../../frontend/e2e/company-profile-recovery.spec.ts) ejecutó 5/5 escenarios con backend real e interceptores para los fallos controlados. | Sin reenvío automático; GET fallido conserva la propuesta. |
| Permisos / sesión | `useCompanyProfile` y `useUpdateCompanyProfile` cancelan y retiran consultas al perder permisos, sesión o empresa. Capturas B reales ([desktop](phase6-b-desktop-light.png), [tablet](phase6-b-tablet-light.png), [390 px](phase6-b-mobile-dark.png)) con cuenta de solo lectura. | Verificado en claro/oscuro y los tres tamaños. |

La comparación con Kivo reutiliza las referencias equivalentes de Phase 5 (`phase5-kivo-*`) y el mismo shell, tokens, radios, espaciado y anillos de foco. La advertencia de contraste preexistente de `.group-data-\[size=sm\]\/avatar\:text-xs` se conserva y sigue fuera de esta superficie.

## Phase 5 — Recorridos D–F · US3 · 2026-12-28

La vista reutiliza `Sheet`, `FormSheetContent`, `Button`, `Label` y los tokens existentes, con panel lateral contextual y pie de acciones al estilo Kivo. El logo usa un contenedor blanco, `object-contain` y proporción completa; la transparencia se explica antes de seleccionar y se comprueba sobre blanco al publicar.

| Viewport | Tema | Recorrido D | Recorrido E | Recorrido F | Evidencia |
|---|---|---|---|---|---|
| 1440×900 | Claro | Descarte enfocado en «Seguir editando» | Guardado solo-logo, anuncio y retorno de foco | Horizontal, vertical, transparente, error y retirada | `phase5-d/e/f-*-desktop-light.png` |
| 1440×900 | Oscuro | Igual | Igual | Igual | `phase5-d/e/f-*-desktop-dark.png` |
| 768×1024 | Claro | Igual | Igual | Igual | `phase5-d/e/f-*-tablet-light.png` |
| 768×1024 | Oscuro | Igual | Igual | Igual | `phase5-d/e/f-*-tablet-dark.png` |
| 390×844 | Claro | Igual, sin desplazamiento horizontal | Igual | Acciones accesibles al desplazarse, preview completo | `phase5-d/e/f-*-mobile-light.png` |
| 390×844 | Oscuro | Igual, sin desplazamiento horizontal | Igual | Acciones accesibles al desplazarse, preview completo | `phase5-d/e/f-*-mobile-dark.png` |

**Interacción comprobada:** teclado en selector, deshacer, Cancelar, Escape y diálogo de descarte; foco visible y contenido dentro del ancho; última imagen válida y textos permanecen tras rechazo; URL temporal se revoca al reemplazar/deshacer/cerrar. `phase5-captures.jsonl` registra viewport, tema, foco, tipografía, ancho del documento y pasos de cada captura. `phase5-kivo-captures.json` contiene seis capturas renderizadas de Kivo en los mismos temas y referencias de viewport. La comparación conserva jerarquía, Instrument Sans, bordes redondeados, panel contextual, colores semánticos y densidad del contrato Kivo; el editor de logo es composición propia del módulo.

Fecha de preparación: 2026-12-27. Fuente de requisitos: [ui-ux.md](../ui-ux.md), [constitution](../../../.specify/memory/constitution.md), [política visual](../../../frontend/docs/design-system/shadcnuikit.md) y [verificación](../../../frontend/docs/engineering/verification.md).

## Verificación vigente de C–E · Phase 4 · 2026-12-28

Alcance exclusivo: T030–T044, edición de textos con `keep`. Esta sección sustituye las lagunas de preparación C–E de las tablas históricas; no certifica F, G, Phase 5 ni Phase 6. Se reutilizaron la ficha y el cliente de US1, Sheet, FormSheetContent, Dialog, Input, Label, Button y los tokens del proyecto. El formulario pertenece ahora al editor con React Hook Form y Zod. No se incorporó código privado de Kivo.

### Capturas reales y comparación

Chromium, DPR 1. Cada enlace es un PNG original del navegador. El [manifiesto](phase4-captures.jsonl) registra archivo, instante UTC real del navegador, viewport CSS, dimensiones PNG, tema comprobado en `html`, DPR, ancho del documento, foco, pasos y resultado de las aserciones. Los PNG completos pueden superar la altura del viewport al mostrar contenido largo; no se confunden ambas medidas. Se espera el final de las animaciones finitas antes de capturar.

| Viewport CSS | Tema | C · Editor | D · Descarte | E · Confirmación | Comparación con Kivo |
|---|---|---|---|---|---|
| 1440×900 | Claro | [C](phase4-c-desktop-light.png) | [D](phase4-d-desktop-light.png) | [E](phase4-e-desktop-light.png) | Conforme; panel lateral, pares de campos, pie y foco visibles. |
| 1440×900 | Oscuro | [C](phase4-c-desktop-dark.png) | [D](phase4-d-desktop-dark.png) | [E](phase4-e-desktop-dark.png) | Conforme; superficies y texto legibles, anillo violeta visible. |
| 768×1024 | Claro | [C](phase4-c-tablet-light.png) | [D](phase4-d-tablet-light.png) | [E](phase4-e-tablet-light.png) | Conforme; formulario sin comprimir etiquetas, diálogo contenido. |
| 768×1024 | Oscuro | [C](phase4-c-tablet-dark.png) | [D](phase4-d-tablet-dark.png) | [E](phase4-e-tablet-dark.png) | Conforme; jerarquía, bordes y acciones coherentes con los tokens. |
| 390×844 | Claro | [C](phase4-c-mobile-light.png) | [D](phase4-d-mobile-light.png) | [E](phase4-e-mobile-light.png) | Conforme; una columna, acciones apiladas, desplazamiento interior y nombre largo ajustado. |
| 390×844 | Oscuro | [C](phase4-c-mobile-dark.png) | [D](phase4-d-mobile-dark.png) | [E](phase4-e-mobile-dark.png) | Conforme; foco y contraste visual conservados, sin texto recortado ni desbordamiento lateral. |

Adicional: [seis errores simultáneos, foco en nombre](phase4-c-validation.png), 1280×720, claro. Total: **19 capturas originales**.

Se cotejaron con las seis referencias locales Kivo enlazadas más abajo. Las hojas [clara](phase4-review-light.png), [oscura](phase4-review-dark.png) y [conjunta](phase4-review-final.png) facilitan la inspección; son derivados con recortes y escalado, no sustituyen los PNG originales. Se reproducen con [este script](build_phase4_review.py).

La comparación revisó tipografía, jerarquía, marcos, bordes, radios, superficies, acciones y anillos de foco. La referencia es un dashboard, no una pantalla original de Perfil empresa: se justifica una ficha única, un editor lateral y un diálogo de decisión con las piezas locales. Se conserva el marco Kivo sin copiar sus tarjetas funcionales. No quedaron diferencias visuales abiertas en C–E. El contraste se revisó visualmente; no se presenta un build de Storybook como auditoría automática de accesibilidad.

### Recorridos e interacción verificados

- **C:** foco inicial en nombre; etiquetas, ayudas y autocompletado; NIT `800.197.268` → `4`, dígito vacío ante NIT vacío o inválido; seis errores junto a sus campos y enlazados con `aria-describedby`/`aria-invalid`; foco al primero. Los errores 422 del servidor también enfocan el primer campo después de habilitar los controles. Tab permanece en el editor.
- **D:** Cancelar, Escape, botón Cerrar, clic en el exterior, Atrás y navegación interna. El diálogo enfoca «Seguir editando», Shift+Tab permanece dentro, Escape equivale a continuar y conserva la propuesta. Descartar cierra o sigue el destino una vez; retorna foco al disparador o al encabezado de destino. Volver a abrir recupera el estado confirmado.
- **E:** propuesta equivalente deshabilita Guardar; clics duplicados generan un PATCH; campos, Cancelar y cierres quedan bloqueados durante envío. La base y el `changeId` no cambian por reconsultas. Un 503 `not_applied` conserva datos y permite un reintento decidido por el usuario; un resultado incierto o 409 solo permite comprobar mediante GET. Un fallo de comprobación mantiene el borrador y no habilita un PATCH. Tras éxito, ficha y nombre se actualizan, el panel cierra y el aviso y foco son verificables.
- **Permisos durante edición:** revocar edición descarta el borrador y vuelve a lectura con aviso y foco en el título. Revocar lectura retira ficha, logo y borrador, cancela consultas y elimina sus entradas de caché. La mutación comprueba el acceso vigente antes de actualizar la caché.
- **Persistencia real:** una segunda cuenta consulta los cambios; vaciar los opcionales retira también el dígito. B y «Mi perfil» permanecen intactos al editar A. Guardar solo texto con descarga de logo interrumpida conserva su referencia y bytes.

La revisión encontró y corrigió capturas previas al final de la animación y nombres largos recortados por una utilidad antigua. Se recapturó el conjunto tras usar `wrap-anywhere` y comprobar tanto el ancho del documento como el de los valores visibles. Las primeras capturas de esta ejecución fueron reemplazadas por las estables del manifiesto.

## Preparación histórica · 2026-12-28 · T003

Se conserva abajo el registro histórico del 27 de diciembre; sus marcas no cierran recorridos. Esta revisión documental inventaría archivos existentes y sus dimensiones PNG, sin ejecutar ni declarar terminada la UI de fases posteriores. La composición es propia: ficha única y panel lateral con componentes y tokens existentes, según el contrato de interfaz. No se atribuye código privado de Kivo.

| Recorrido del contrato | Requisitos | Cobertura histórica localizada | Evidencia pendiente para cerrar el recorrido |
|---|---|---|---|
| A · Consultar | FR-001, FR-003, FR-011; SC-001, SC-005 | [A](company-profile-a.png), 1280×720. | Carga, ausencia confirmada, error/reintento, empresa no disponible, recarga y enlace directo; seis combinaciones de tamaño/tema y comparación. |
| B · Permisos | FR-002, FR-012; SC-004 | [B](company-profile-b.png), 1280×720; el registro afirma consulta y logo privado. | Solo lectura, sin lectura, enlace directo, pérdida de edición y de consulta, limpieza de datos y foco. Una captura con datos no acredita permisos. |
| C · Corregir | FR-004–FR-006, FR-011; SC-001, SC-003 | [Escritorio](company-profile-edit-c-desktop.png), [validación](company-profile-edit-c-validation.png), [tableta](company-profile-edit-c-tablet.png). | Foco inicial, ayudas, autocompletado, primer error, dígito inválido/vacío, conservación del resto; tamaños/temas restantes y comparación. |
| D · Descartar | FR-007, FR-014; SC-002 | [Diálogo](company-profile-edit-d-discard.png), 390×844. | Todos los cierres y navegación/Atrás, retorno de foco y borrador, destino ejecutado una vez; comparación y matriz visual. |
| E · Guardar | FR-008, FR-014; SC-001–SC-003 | [Guardado](company-profile-edit-e-saved.png), 1440×900. | Sin cambios normalizados, doble envío/Intro, bloqueo de edición y cierre, anuncios, nombre actualizado y retorno de foco; matriz visual. |
| F · Logo | **FR-012–FR-014**; SC-003, SC-005 | [Vista previa](company-profile-edit-f-logo.png), 1440×900; B solo acredita una imagen histórica de lectura. | Añadir/cambiar/quitar, límites JPEG/PNG/2 MiB/16 MPx y blanco, «Cambio pendiente», deshacer sin perder textos, publicación solo al guardar; comparación en seis combinaciones. |
| G · Recuperar | **FR-009–FR-010, FR-014**; SC-002, SC-004 | [Conflicto](company-profile-edit-g-conflict.png), 1440×900. | Fallo temporal confirmado, resultado incierto, «Comprobar cambios» y solo reconsulta hasta obtener ficha, valores actual/propuesto por campo y logo, selección/revisión sin sobrescritura; matriz visual. |

G corresponde a **recuperación**, no a tema/contenido. Tema, vacío, error, contenido largo, teclado, foco y desplazamiento son controles transversales A–G. El archivo [móvil oscuro](company-profile-edit-g-mobile-dark.png) no demuestra por su nombre la recuperación ni una comparación Kivo. F usa FR-012–FR-014, no la numeración histórica de recuperación.

## Referencias Kivo por tamaño y tema

Fuente local reutilizable: [revisión de Terceros](../../001-gestionar-terceros/evidence/ui-ux/results.md) y contrato [Kivo](../../../frontend/docs/design-system/kivo.md), vigente desde 2026-12-13. Son referencias del marco, tipografía, superficies y tema; no una pantalla original de Perfil empresa. Dimensiones verificadas por cabecera PNG el 2026-12-28:

| Tamaño | Claro | Oscuro | Comparación exigida |
|---|---|---|---|
| Escritorio · 1440×900 | [Referencia](../../001-gestionar-terceros/evidence/ui-ux/reference/kivo-desktop-light.png) | [Referencia](../../001-gestionar-terceros/evidence/ui-ux/reference/kivo-desktop-dark.png) | Capturar la aplicación con tamaño y tema coincidentes; cotejar shell, panel y formulario contextual. |
| Tableta · 768×1024 | [Referencia](../../001-gestionar-terceros/evidence/ui-ux/reference/kivo-tablet-light.png) | [Referencia](../../001-gestionar-terceros/evidence/ui-ux/reference/kivo-tablet-dark.png) | La captura histórica de aplicación mide 768×900: hace falta recaptura coincidente. |
| Móvil · 390×844 | [Referencia](../../001-gestionar-terceros/evidence/ui-ux/reference/kivo-mobile-light.png) | [Referencia](../../001-gestionar-terceros/evidence/ui-ux/reference/kivo-mobile-dark.png) | Apilado, desplazamiento, acciones y foco sin desbordamiento; registrar la inspección. |

## Inventario y lagunas de la evidencia previa

- A y B son 1280×720; no sirven simultáneamente como capturas de 1440 y 768 px ni como evidencia de ambos temas.
- Escritorio, validación, guardado, logo y conflicto miden 1440×900; tableta, 768×900; descarte y móvil oscuro, 390×844. Las dimensiones del archivo no prueban por sí solas el viewport CSS, DPR ni el tema.
- La fecha de ejecución y los temas se declararon en el registro histórico, sin manifiesto por captura, DPR, identificador de ejecución, pasos/assertions ni comparación emparejada. No se pueden certificar retrospectivamente; registrar esos metadatos y el resultado observado en próximas ejecuciones.
- No se añadieron capturas ni cambios de interfaz en T001–T016. Quedan pendientes las verificaciones renderizadas de las fases propietarias; esta matriz completa la preparación T003 y no cierra T029 ni tareas posteriores.

## Registro histórico · 2026-12-27 · sustituido por la matriz vigente

La siguiente matriz conserva el registro original, incluidas sus atribuciones incorrectas de tamaños y de F/G. No representa el estado de conformidad actual. La pantalla ya existe parcialmente según la reconciliación; las frases «Vista aún no existe» y «Phase 3» describen la preparación histórica.

| Recorrido | Matriz | Navegación previa / referencia | 1440 px claro y oscuro | 768 px claro y oscuro | 390 px claro y oscuro | Estado al 2026-12-27 |
|---|---|---|---|---|---|---|
| A · Consultar | FR-001, FR-003, FR-011; SC-001, SC-005 | Inicio → Configuraciones → Perfil empresa. Equivalente visual Kivo: dashboard con encabezado y panel único. | [company-profile-a.png](company-profile-a.png) | [company-profile-a.png](company-profile-a.png) | Apilado sin desplazamiento lateral; captura A registrada. | Ejecutado con cuenta sintética A, recarga y enlace directo. |
| B · Permisos | FR-002, FR-012; SC-004 | Acceso directo protegido por permisos efectivos. Kivo: estados de acción permitida/oculta. | [company-profile-b.png](company-profile-b.png) | [company-profile-b.png](company-profile-b.png) | Captura B registrada con logo y campos completos. | Ejecutado con cuenta sintética B y descarga privada del logo. |
| C · Corregir | FR-004–FR-006, FR-011; SC-001, SC-003 | Panel de edición con foco en nombre y validación por campo. Kivo: formulario de panel. | Pendiente de render. | Pendiente de render. | Campos y acciones apilados; pendiente de render. | Vista aún no existe. |
| D · Descartar | FR-007, FR-014; SC-002 | Cancelar/Escape/cierre exterior/Atrás deben confirmar cambios. Kivo: diálogo de confirmación. | Pendiente de interacción. | Pendiente de interacción. | Pendiente de interacción. | Vista aún no existe. |
| E · Guardar | FR-008, FR-014; SC-001–SC-003 | Guardar bloquea doble envío y anuncia estados. Kivo: acción primaria de formulario. | Pendiente de interacción. | Pendiente de interacción. | Pendiente de interacción. | Vista aún no existe. |
| F · Logo | FR-009–FR-011; SC-003, SC-005 | Añadir/Cambiar/Quitar logo y previsualización privada. Kivo: avatar/logo sobre panel. | [company-profile-b.png](company-profile-b.png) | [company-profile-b.png](company-profile-b.png) | Logo accesible y proporcionado sobre tarjeta. | Lectura privada validada con Garage de prueba; edición queda fuera de este rango. |
| G · Tema y contenido | FR-011–FR-014; SC-005 | Estados vacío, error, contenido largo y foco en claro/oscuro. Kivo y tokens Shadcn UI Kit. | Pendiente de comparación. | Pendiente de comparación. | Pendiente de comparación. | Requiere implementación y verificación visual de Phase 3. |

## Fuentes y límites

## Estado de Phase 4 — 2026-12-27

La pantalla de edición lateral, validación por campo, confirmación de descarte,
gestión de logo y estados de guardado/recuperación están implementados en
`CompanyProfileView`. El recorrido C se verificó en escritorio, tableta y móvil
oscuro; D se verificó con el diálogo de descarte. Las capturas quedan en
`company-profile-edit-c-desktop.png`, `company-profile-edit-c-validation.png`,
`company-profile-edit-c-tablet.png`, `company-profile-edit-g-mobile-dark.png`,
`company-profile-edit-d-discard.png`, `company-profile-edit-e-saved.png`,
`company-profile-edit-f-logo.png` y `company-profile-edit-g-conflict.png`.

- Referencia Kivo consultada en la política del repositorio: <https://nextjs-project-management-dashboard-kivo.shadcnadmin.com/> (fecha 2026-12-27).
- Patrones locales: `frontend/docs/patterns/form-page.md`, `frontend/docs/patterns/list-page.md` y `frontend/docs/design-system/kivo.md`.
- No se guardan credenciales ni datos de producción. Las futuras capturas deben usar datos sintéticos y registrar viewport, tema y fecha.

## Estado de Phase 3 — US1 · 2026-12-28

- El código conserva la composición Kivo existente: `AreaShell`, `PageHeader`, `Card`, estados anunciados y foco del panel; la navegación visible ahora dice «Configuraciones».
- Se añadió una story de estados para carga, ausencia de logo y logo no disponible, y una prueba móvil de solo lectura. La prueba de navegación antes del login pasó en Chromium.
- La revisión renderizada real se ejecutó después de levantar PostgreSQL y Garage: A en escritorio, tableta y móvil claro/oscuro; B en escritorio claro/oscuro. Capturas nuevas: `company-profile-a.png`, `company-profile-a-tablet.png`, `company-profile-a-mobile.png`, `company-profile-a-mobile-dark.png`, `company-profile-b.png` y `company-profile-b-dark.png`.
- La comparación con Kivo confirma la composición de panel, tarjeta, tipografía, bordes, espaciado, jerarquía de encabezado y adaptación sin desplazamiento horizontal. Se verificaron vacío, permisos de solo lectura, foco de navegación, enlace previo al login, carga lenta, reintento, respuesta tardía sin datos de otra empresa y logo privado. Las stories cubren ficha vacía, completa, solo lectura, reintento y logo inaccesible.

## Phase 7 — consolidación UI/UX · T072 · 2026-12-28

La ejecución real final pasó **45/45**, incluyendo lectura, edición, logo, recuperación, estados, cuenta, Terceros y la nueva matriz de contraste de 18 casos. Hay **42 capturas de aplicación** para A–G y **seis referencias Kivo**, inventariadas con tamaño PNG y SHA-256 en [el manifiesto](phase7-review-manifest.json). Se comprobaron anchuras 1440, 768 y 390, con alturas no inferiores al viewport CSS previsto; una captura de página completa puede superar esa altura. A incorpora seis capturas y [metadatos de foco, tema, DPR y ancho](phase7-a-captures.jsonl). Los nombres Phase 4–6 de C–G se conservan como rutas reproducibles, aunque las suites los recapturaron en esta verificación.

| Recorrido | Estado y pasos comprobados | Viewports/temas | Evidencia | Diferencia o pendiente |
| --- | --- | --- | --- | --- |
| A · Consultar | Ruta, recarga, enlace directo, vacío confirmado, Enter/Escape y retorno de foco; carga/error por suite de estados | 1440×900, 768×1024, 390×844; claro/oscuro | `phase7-a-*.png` y manifiesto | Matriz principal completa; no se afirman seis capturas de cada estado transitorio ni descubrimiento medido con personas. |
| B · Permisos | Solo lectura, pérdida de lectura/edición, limpieza, foco y logo privado | 1440×900, 768×1024, 390×844; claro/oscuro | `phase6-b-*.png` | Conforme; contraste global preexistente conservado |
| C · Corregir | Validación, primer error, foco, NIT, textos largos y teclado | 1440×900, 768×1024, 390×844; claro/oscuro | `phase4-c-*.png`, `phase4-c-validation.png` | Suite final de edición 16/16 con origen 4175 y fixture 4176. |
| D · Descartar | Cancelar, Escape, cierre, Atrás, confirmación y retorno de foco | Tres tamaños; claro/oscuro | `phase4-d-*.png`, `phase5-d-*.png` | Conforme |
| E · Guardar | Doble envío bloqueado, éxito, error, propuesta conservada y anuncio | Tres tamaños; claro/oscuro | `phase4-e-*.png`, `phase5-e-*.png` | Conforme |
| F · Logo | Añadir/cambiar/quitar, transparencia sobre blanco, límites, deshacer y error | Tres tamaños; claro/oscuro | `phase5-f-*.png` | Conforme; advertencia de contraste fuera del editor |
| G · Recuperar | Conflicto, comparación por campo, reconsulta, propuesta conservada y foco inicial | 1440×900, 768×1024, 390×844; claro/oscuro | `phase6-g-*.png`, manifiesto geométrico y story de conflicto | 5/5; tema estable, comparación completa sobre el pie y Tab/Espacio comprobados en seis combinaciones. |

Las pruebas de interacción verifican teclado, foco, descarte, doble envío, propuesta conservada, desplazamiento y contenido largo; las imágenes no sustituyen esas aserciones. La [hoja C–E existente](phase4-review-final.png), la [comparación A/B/F/G](phase7-review-combined.png) y las nuevas hojas antes/después se inspeccionaron visualmente. El primer intento mediante PAL no produjo análisis de imagen y no acredita conformidad; el cierre usa los PNG renderizados, geometría, métricas CSS y axe descritos a continuación.

### Capturas por tamaño y tema

| Recorrido | 1440×900 claro | 1440×900 oscuro | 768×1024 claro | 768×1024 oscuro | 390×844 claro | 390×844 oscuro |
| --- | --- | --- | --- | --- | --- | --- |
| A | [A](phase7-a-desktop-light.png) | [A](phase7-a-desktop-dark.png) | [A](phase7-a-tablet-light.png) | [A](phase7-a-tablet-dark.png) | [A](phase7-a-mobile-light.png) | [A](phase7-a-mobile-dark.png) |
| B | [B](phase6-b-desktop-light.png) | [B](phase6-b-desktop-dark.png) | [B](phase6-b-tablet-light.png) | [B](phase6-b-tablet-dark.png) | [B](phase6-b-mobile-light.png) | [B](phase6-b-mobile-dark.png) |
| C | [C](phase4-c-desktop-light.png) | [C](phase4-c-desktop-dark.png) | [C](phase4-c-tablet-light.png) | [C](phase4-c-tablet-dark.png) | [C](phase4-c-mobile-light.png) | [C](phase4-c-mobile-dark.png) |
| D | [D](phase5-d-desktop-light.png) | [D](phase5-d-desktop-dark.png) | [D](phase5-d-tablet-light.png) | [D](phase5-d-tablet-dark.png) | [D](phase5-d-mobile-light.png) | [D](phase5-d-mobile-dark.png) |
| E | [E](phase5-e-desktop-light.png) | [E](phase5-e-desktop-dark.png) | [E](phase5-e-tablet-light.png) | [E](phase5-e-tablet-dark.png) | [E](phase5-e-mobile-light.png) | [E](phase5-e-mobile-dark.png) |
| F · transparente | [F](phase5-f-transparent-desktop-light.png) | [F](phase5-f-transparent-desktop-dark.png) | [F](phase5-f-transparent-tablet-light.png) | [F](phase5-f-transparent-tablet-dark.png) | [F](phase5-f-transparent-mobile-light.png) | [F](phase5-f-transparent-mobile-dark.png) |
| G | [G](phase6-g-desktop-light.png) | [G](phase6-g-desktop-dark.png) | [G](phase6-g-tablet-light.png) | [G](phase6-g-tablet-dark.png) | [G](phase6-g-mobile-light.png) | [G](phase6-g-mobile-dark.png) |

### Comparación, hallazgos y resolución

- A/B conservan el shell, la jerarquía tipográfica, las superficies, bordes, radios y foco de la referencia; la ficha única sustituye las métricas del dashboard Kivo por decisión de alcance documentada. B oculta la edición según permisos. El contenido se apila en una columna a 390 px.
- C/D/E muestran el panel lateral, diálogo centrado, foco destacado, acciones apiladas y nombres largos ajustados en el detalle. La etiqueta del formulario mantiene su ancho propio y el pie permanece accesible al desplazarse. Los controles de negocio son composición local, no una pantalla original de Kivo.
- F conserva la proporción y el fondo blanco de la transparencia en ambos temas; el blanco de la vista previa es una diferencia intencional explicada antes de seleccionar. Los casos horizontal, vertical, error, retirada y deshacer permanecen en el manifiesto de Phase 5 y en la suite de nueve pruebas.
- **G oscuro, hallazgo resuelto:** los originales anteriores [tableta](phase7-before-g-tablet-dark.png) y [móvil](phase7-before-g-mobile-dark.png) se tomaron antes de estabilizar la transición de fondo del panel. Ahora se espera la clase de tema efectiva y el final de transiciones finitas y se captura con animaciones deshabilitadas. El [manifiesto](phase7-g-captures.jsonl) registra fondo `rgb(24, 24, 27)` en oscuro y blanco en claro. La [comparación antes/después](phase7-g-polish-comparison.png) muestra texto y superficies legibles en las seis combinaciones; el blanco de la vista de logo conserva su función de transparencia.
- **G móvil, hallazgo resuelto:** se desplaza el contenedor interior hasta la región de conflicto completa. Las seis combinaciones comprueban intersección total con el viewport, borde inferior por encima del pie fijo y «Valor actual»/«Tu propuesta» visibles. Tab enfoca la selección; Espacio desmarca y vuelve a marcar, comprobando el botón de reaplicación. El cambio de posición de captura permite leer ambos valores y las dos acciones sin recorte ni superposición del pie.
- **Advertencia de Phase 5–6 conservada:** contraste preexistente de `.group-data-\[size=sm\]\/avatar\:text-xs`. El primer corte no la corrigió ni justificó con medidas; los builds y e2e por sí solos no la resolvían. La corrección y las medidas posteriores se documentan a continuación, manteniendo intacto ese historial.

### Resolución acreditada del contraste histórico

Se mantiene la advertencia anterior como registro de Phase 5–6. La corrección cambia únicamente el consumidor `PanelSidebar`: `text-highlight` pasa a `text-highlight-foreground`, manteniendo `bg-highlight-soft` y la primitiva de proveedor intacta. El color más oscuro en claro es una adaptación de legibilidad mediante un token ya vigente.

| Tema | Color anterior / fondo | Ratio anterior | Color actual / fondo | Ratio actual |
| --- | --- | --- | --- | --- |
| Claro | `#6e5bf0` / `#ede9ff` | 4,007:1 | `#5944cd` / `#ede9ff` | **5,649:1** |
| Oscuro | `#b8adff` / `#2d2448` | 7,176:1 | Mismos colores | **7,176:1** |

El [registro de contraste](phase7-avatar-contrast.jsonl) calcula luminancia WCAG a partir de los colores CSS resueltos y verifica fondo opaco, texto de 12 px y ratio mínimo 4,5. Axe audita el pie de navegación sin excepciones, con nodos evaluados y cero resultados incompletos. Se repite en cuenta, perfil empresarial y Terceros, en los tres tamaños y ambos temas: **18 verificaciones técnicas**, no personas. La [hoja de consumidores](phase7-avatar-polish-comparison.png) permite cotejar los renders y la [decisión de diseño](../../../frontend/docs/design-system/avatar-contrast.md) registra el motivo. La suite de logo elimina la excepción general de `color-contrast` y pasa 9/9.

**T072 completada y SC-005 acreditado en estos recorridos.** Se conservaron los originales previos y su manifiesto. Las suites posteriores pasan 77/77 simuladas y 45/45 reales; los consumidores compartidos y el catálogo Storybook se verificaron de nuevo. Carga/error/vacío/éxito y permisos tienen pruebas y stories; no se afirma una captura por cada estado transitorio ni una certificación universal de accesibilidad. T073 y SC-001/SC-002 requieren participantes reales y siguen abiertos.
