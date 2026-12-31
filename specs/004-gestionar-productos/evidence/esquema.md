# Esquema de referencia · T002

Fecha: 2026-12-29. Fuente: `inventory.dbml`, representación `inventory.svg` y reglas de `data-model.md`.

- Lector `@dbml/core@10.3.1` instalado con `--ignore-scripts --no-audit --no-fund` en `%TEMP%/contabilidad-dbml-v10.3.1`, fuera del proyecto. No se añadieron dependencias de ejecución.
- `new Parser().parse(source, 'dbmlv2')` y `ModelExporter.export(db, 'postgres')`: salida 0; **11 CREATE TABLE / 9 FOREIGN KEY / 18 CHECK**. Se reprodujo el comando de quickstart.
- Contraste estructural SVG/DBML: las 11 tablas y los nombres de todas sus columnas figuran en el SVG: unit_of_measure 2/2, product_category 6/6, product_label 6/6, product 20/20, product_label_link 3/3, product_field 5/5, product_image 7/7, price_list 10/10, price_list_item 4/4, customer_price_list 6/6, write_receipt 8/8. No se modificó ninguna fuente del diagrama.
- El diagrama es referencia del modelo; su exportación SQL no constituye una migración ejecutable de la feature.

## Índices que deben añadirse expresamente en migraciones

| Nombre | Tabla y columnas | Predicado |
| --- | --- | --- |
| `uq_product_unreferenced_name` | `inventory.product (company_id, name_key)` | `reference_key IS NULL` |
| `uq_product_primary_image` | `inventory.product_image (company_id, product_id)` | `is_primary` |

Son los dos índices parciales de data-model.md L40–L47; DBML los documenta mediante notas. No dependen de estado ni tipo. Los índices normales `(company_id, reference_key)` y `(company_id, barcode_key)` permiten múltiples NULL y también conservan la reserva de claves de productos deshabilitados. Las migraciones posteriores deben verificar violaciones reales por nombre de restricción en PostgreSQL.

Las referencias externas de empresa, actor y tercero son lógicas: no añadir FK ni consultas entre esquemas. Las nueve FK físicas pertenecen al esquema inventory. El esquema aún no está implementado: esta comprobación valida el artefacto de diseño y no acredita migraciones futuras.
