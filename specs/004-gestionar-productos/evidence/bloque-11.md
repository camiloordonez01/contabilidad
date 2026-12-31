# Bloque 11 · cierre técnico

Se ejecutó únicamente T086–T094. **8/9 tareas completas**: T086–T092 y T094.
T093 permanece pendiente por las mediciones con diez participantes reales,
diferidas explícitamente por el usuario. No se declara aceptación total.

| Verificación final | Resultado |
| --- | --- |
| Backend verify | 547 unitarias, 105 arquitectura, tipos/lint/formato y builds OK |
| Integración global | 33 suites / 246 pruebas OK |
| HTTP global | 22 suites / 215 pruebas OK |
| Multipart adicional por Nginx y aplicación | 7/7; frontera total exacta y primer exceso, chunked, JPEG y WebP previo |
| Frontend check | 29 suites / 166 pruebas y todos sus controles OK |
| Build / Storybook | Ambos OK |
| Playwright sintético | 155/155, zoom nativo incluido, cero omisiones |
| Regresión tras ajustes de UI | 13/13 |
| Playwright real | 61/61, cero omisiones |
| SC-002 | 40/40, 86,7–139,9 ms, cero duplicados |
| Evidencia renderizada | 66 capturas integradas + 54 compartidas, seis combinaciones |

## Evidencia

- [Backend y compatibilidad](backend.md), [operación](operacion.md).
- [Frontend y V1–V7](frontend.md), [mediciones](sc002-results.json), [resumen SC-002](sc002-summary.json).
- [Revisión visual](revision-visual.md), [galería](bloque-11-visual.html), [manifiesto](integrated-manifest.json).
- [Aceptación humana pendiente](aceptacion.md), [plantilla sin mediciones](participantes.csv).
- [Repositorios](bloque-11-repos.json), [archivo de regresiones de consumidores](consumer-regression-manifest.json).

Los logs finales están en `bloque-11-prepare-final.log`,
`bloque-11-verify-final.log`, `bloque-11-integration-final.log`,
`bloque-11-http-final.log`, `bloque-11-multipart-final.log`,
`bloque-11-frontend-final.log`, `bloque-11-playwright-final.log`,
`bloque-11-affected-final.log` y `bloque-11-real-final.log`.
Se conservan los intentos fallidos y sus correcciones; no se presentan como verdes.

Se corrigieron límites y errores multipart, representación JPEG/compatibilidad
WebP, acceso privado a fotos, nombres accesibles, recibos de estado y foco,
además de fixtures/expectativas de consumidores y reutilización del pool de
Terceros. El logo transparente vuelve a usar su fondo blanco contractual.

Las bases y almacenamiento son fixtures locales. No hubo commits, despliegues
ni cambios a `.env`. Los cambios heredados se conservaron. Los 274 outputs de
consumidores se archivaron antes de restaurar sus baselines. PostgreSQL y Garage
de pruebas quedaron detenidos. No existen hooks en extensions.yml y la checklist
16/16 no se modificó. No hay bloque 12: resta T093 del mismo bloque.
