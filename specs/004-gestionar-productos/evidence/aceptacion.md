# Aceptación conjunta · bloque 11

## Participantes: pendiente, sin resultados inventados

El usuario confirmó en este chat dejar pendientes las mediciones con diez
participantes reales. SC-001 y SC-003 y, por tanto, T093 no se consideran
completados. Se han evaluado **cero participantes** en este bloque. Las pruebas
de navegador con datos sintéticos no sustituyen la aceptación humana.

La plantilla [participantes.csv](participantes.csv) contiene diez códigos y campos vacíos; no representa una evaluación realizada.

Protocolo: en el mismo entorno y sin ayuda, cada participante crea un artículo
y un servicio con nombre, tipo y unidad; registrar tiempo y acierto por ficha.
Después identifica las presentaciones indicadas mediante nombre, referencia y
características y valora la facilidad de identificación de 1 a 5. Usar códigos
P01–P10, sin nombres, documentos ni otra información personal.

Registrar por participante: dispositivo, tiempo de alta de artículo, acierto y
ayuda; tiempo de alta de servicio, acierto y ayuda; tiempo y acierto de
identificación; valoración de 1 a 5 e incidencias. Conservar todos los intentos.
Metas: 9/10 altas sin ayuda en menos de tres minutos por ficha, 9/10
identificaciones en menos de un minuto y 8/10 valoraciones de 4 o 5.

## Criterios automáticos

SC-002 dispone de su serie completa en `sc002-results.json`; se conserva también
el primer intento fallido del instrumento en `sc002-attempt-1.json`.
SC-004 y SC-005 se contrastaron con resolución de precios, integración transaccional, HTTP, acceso y navegador: extremos de Bogotá, tarifa manual, base positiva/cero/ausente, sustitución y retiro, conflictos de versión/impacto e idempotencia, dos empresas y perfiles. Backend global 547 unitarias, 105 arquitectura, 246 integración y 215 HTTP en verde; V7 8/8 y sintética global 155/155, además de la regresión afectada 13/13. Cero exposiciones o duplicados observados en los escenarios de prueba. Los reintentos fallidos de infraestructura/instrumentación se conservan y no se contabilizan como aceptación humana.
SC-006 cuenta con la revisión renderizada de los tres tamaños y ambos temas, tabulación/Enter y tacto, foco, corrección de errores y recuperación. El ciclo de estado conserva la foto; el error de descarga conserva la ficha. Consultar `integrated-manifest.json` y `revision-visual.md`, que registra la inspección, diferencias justificadas y alcance. La existencia de capturas por sí sola no se usó para acreditar conformidad.

## Estado final

SC-002 final: 40/40, 86,7–139,9 ms, cero duplicados, 20 búsquedas por dispositivo y ficha accesible en las cuarenta. SC-004/SC-005 y la evidencia de SC-006 están aprobadas en el alcance documentado: backend 547/105/246/215, navegador 155 sintéticas y 61 reales, sin omisiones finales. T093 conserva [ ] porque SC-001 y SC-003 no se midieron con personas. Cero participantes evaluados, por decisión explícita del usuario; no hay tiempos ni valoraciones humanas que comunicar.
