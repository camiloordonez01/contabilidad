# Resultados ejecutados · recuperación UI/UX

## Checks

| Comando / revisión | Resultado real |
|---|---|
| `pnpm check` | PASS: formato, ESLint sin advertencias, tipos, **46 pruebas unitarias / 10 archivos**, enlaces y stories. |
| `pnpm build` | PASS: compilación TypeScript y aplicación Vite. |
| `pnpm build-storybook` | PASS. Advertencia no bloqueante de chunks de más de 500 kB; no se presenta el build como auditoría visual/a11y. |
| `pnpm test:e2e --workers=2` | **36 aprobadas, 4 omitidas, 0 fallidas**. Incluye seis pares viewport/tema, taxonomía profunda/cascada, zoom nativo y recuperación. |
| Ampliación final de evidencia | **4 aprobadas** a 1440/390 px, claro/oscuro; incorpora fallo del directorio y reintento a la matriz. Prettier y ESLint del archivo modificado también pasaron. No cambió código de aplicación después de la suite completa. |
| XLSX descargados | **19 archivos**: ZIP válido y presencia de `Contactos` e `Identificaciones adicionales`; detalle en [downloads-check.json](downloads-check.json). |
| Análisis documental | 32 FR y 7 SC implementables con cobertura de tareas; 0 nuevas inconsistencias accionables. [Reporte](analysis.md). |

Los logs de las ejecuciones finales están en `logs/`. Las pasadas fallidas intermedias detectaron problemas y no se cuentan como aprobadas. Se corrigieron el foco al cerrar diálogos, el foco tras 422 durante el envío, el falso borrador sucio al recorrer campos opcionales, la recuperación de página fuera de rango, estados de taxonomía y los objetivos táctiles. La ejecución principal final de navegador tiene 40 casos: 36 ejecutados satisfactoriamente y cuatro omitidos por su gate de entorno.

## Comparación visual revisada

Se inspeccionaron [la primera iteración](comparison-initial.jpg) y [el panel comparativo final](review-board.jpg), con **207 capturas indexadas** en la [galería](gallery.html): 201 de la aplicación y 6 de referencia. El [manifiesto](captures.json) registra archivos, dimensiones y tamaño. La referencia Kivo se capturó a los mismos tres tamaños y en ambos temas.

| Área observada | Resultado |
|---|---|
| Marco y jerarquía | Sidebar/marco inset/cabecera existentes; tipografía y tokens compartidos; acción principal y navegación distinguibles. |
| Directorio e historial | Superficie, cabecera, densidad, estados y pie compartidos. En móvil se reducen columnas del directorio y la ficha conserva acceso a los datos. |
| Alta y edición | Panel lateral, una columna en móvil, grupos y errores visibles, contenido desplazable y pie alcanzable. Validación, borrador y conflictos se comprobaron por interacción. |
| Taxonomías | Rutas largas y diez niveles sin desbordamiento global; sangría visual acotada, sin limitar profundidad funcional. Movimiento de rama, cascada y reactivación verificados en los seis pares. |
| Importación y exportación | Jerarquía de pasos, preparación/revisión/progreso/resultado y errores recuperables; estados en español, conteos persistidos y descargas anunciadas sin éxito falso. |
| Claro/oscuro | Superficies, texto, bordes, focos y estados usan tokens existentes. No se observaron diferencias de composición inesperadas entre temas en la matriz revisada. |
| Reflujo y acceso | Sin overflow horizontal del documento en las capturas verificadas; 320 px también para árbol profundo; Tab/Shift+Tab, Enter, Escape, foco inicial/restaurado y controles táctiles verificados. |
| Zoom | CSS 200% y **zoom nativo Chromium 200%**, verificado por DPR 2 e `innerWidth` 720; formulario, último campo y cancelación alcanzables. |

Diferencias justificadas frente a Kivo: directorios y formularios de negocio, sin indicadores ni menús de demostración; texto en español; filtros/paginación remotos y permisos existentes. La comparación es de la composición aplicable, no identidad de contenido o de píxeles. La inspección visual complementa las aserciones, no se deduce de ellas.

## Pendientes y límites reales

- **Cuatro pruebas de integración real omitidas**: `e2e/identity-real.spec.ts`, por falta de `TEST_DATABASE_URL` aislada. No se cuentan como aprobadas.
- No se ejecutaron en esta fase las suites backend/PostgreSQL ni el worker real con 5.000 altas. Los contratos y reglas backend no se modificaron; la UI se verificó contra respuestas sintéticas representativas.
- Las descargas prueban la entrega de la fixture y la selección de filtros en la solicitud; no certifican contenido generado por el servidor real ni los resultados de SC-005–SC-008 sobre persistencia.
- Los estudios con diez participantes de SC-001/SC-002 no se realizaron. No se afirma certificación WCAG.
- Advertencia de tamaño de algunos chunks de Storybook, sin fallo de compilación.

El alcance de implementación y verificación de UI se registra en `tasks.md`: T052–T071 cerradas, incluida la corrección y nueva verificación de T069–T071. Segunda convergencia sin hallazgos, sin cambios a `tasks.md` durante el comando. No se ocultaron verificaciones omitidas ni se equiparó una prueba funcional con conformidad visual. Detalle en [convergence.md](convergence.md).
