# Importación: columna adicional sin encabezado

Se compararon localmente los archivos suministrados `plantilla-terceros.xlsx` y `errores-terceros.xlsx`, sin incorporar sus datos personales al repositorio ni a fixtures.

## Causa y corrección del archivo

La hoja Contactos del archivo de entrada tiene los 26 encabezados esperados en A:Z. Además, contiene `Activo` en AA2, sin encabezado en AA1. El informe identifica esa celda como `Columna 27`, pero el mensaje anterior la confundía con un tipo de celda no admitido. La plantilla de importación no incluye Estado; la exportación sí lo incluye.

Se creó una copia `plantilla-terceros-corregida.xlsx` en la carpeta Downloads del usuario eliminando únicamente la columna adicional. El original se conserva. Se comprobó que el contenido de A:Z permanezca igual, considerando equivalentes las celdas vacías serializadas como cadena vacía o null.

El parser real devuelve una fila con error de columna adicional para el original y una fila sin errores estructurales para la copia. No se ejecutó una importación contra la empresa ni se crearon terceros: las validaciones de catálogo, elegibilidad, permisos y duplicados siguen perteneciendo al flujo normal de importación.

## Cambio de código

`ThirdPartiesWorkbookParser` distingue ahora las celdas fuera de las columnas admitidas de las fórmulas, booleanos o celdas compuestas. Indica el número de columna, el límite y la acción para corregir el archivo. Conserva el rechazo de columnas desconocidas y los contratos del API. Se agregó una regresión sintética para una fila con `Activo` en la columna adicional, sin copiar datos del usuario.

## Verificación

La suite específica del parser aprobó 8 pruebas. `npm run verify` finalizó con código 0: tipos, lint, formato, 310 pruebas unitarias, 42 pruebas de arquitectura y builds de aplicación/herramientas aprobados. [Registro](evidence/import-extra-column/verify.log).
