Dashboard (Análisis y reportes)

- 

## Terceros

**Contactos**
    - Listar
        - Importación y exportaciÓn
        - Crear
        - Editar
        - Eliminar/Deshabilitar
        - Ver
            - Estado/Resumen de cuenta (CxC, CxP, Prestamos)
            - Datos personales
            - Historial de operaciones y documentos (Ventas, compras, notas, cotizaciones, remisiones, ordenes, comprobantes, ajustes, etc)
    - TENER EN CUENTA:
        - ClasificaciÓn (Clientes, proveedores, empleados y socios)
        - Tipo de contacto/persona (Natural, juridica)
**Categorías y etiquetas** 
    - Listar
        - Crear
        - Editar
        - Eliminar/Deshabilitar
        - Ver
    - TENER EN CUENTA:
        - CUENTA CONTABLE (CxC, CxP, Prestamos)
**Configuración**

## Inventario

**Productos**
    - Listar
        - Crear
        - Editar
        - Eliminar/Deshabilitar
        - Ver
        - Categorías y etiquetas
            - Listar
                - Crear
                - Editar
                - Eliminar/Deshabilitar
                - Ver
            - TENER EN CUENTA:
                - CUENTA CONTABLE (Ingresos, Costos)
        - Lista de precios
            - Listar
                - Crear
                - Editar
                - Eliminar/Deshabilitar
                - Ver
            - TENER EN CUENTA:
                - La lista puede ser por cliente
                - Condiciones y vigencias
    - TENER EN CUENTA:
        - Tipo (Articulo o servicio)
        - Referencia
        - Marca/Fabricante/Codigo de barras
        - Unidad de medida fija por ahora
        - Precio base para cuando no se utiliza una lista incluye el impuesto
        - Ubicación (Expresion regular)
        - Campos personalizados

**Bodegas**
    - Listar
        - Crear
        - Editar
        - Eliminar/Deshabilitar
        - Ver
    - TENER EN CUENTA:
        - CUENTA CONTABLE (Inventario, Costo(esta bien? ya el categoria del producto define el costo))
        - Hay que elegir una sede
**Informe de existencias**
    - Listar
**Informe de movimientos**
    - Listar
        - Ver
    - TENER EN CUENTAS:
        - Efecto (Entradas y salidas)
        - Origen (Manual, Traslado, Compra, Venta, Devolución, Nota crédito)

**Traslados**
    - Listar
        - Crear
        - Ver
**Entradas/Salidas**
    - Listar
        - Ver
        - Crear
    - TENER EN CUENTA:
        - Una en un entrada se debe elegir el motivo (sobrante, obsequio)
        - Una en una salida se debe elegir el motivo (faltante, avería, garantía, otros)
        - Hay que definir el costo para las entradas y salidas
**Re-costeo**
    - Listar
        - Crear
        - Ver
    - TENER EN CUENTA:
        
## Ventas

**Cotizaciones**
- listar
    - Crear
    - Editar
    - Anular
    - Ver
- TENER EN CUENTA
    - Tiene una fecha de vencimiento donde se debe cumplir con el precio
    - De una cotizacion se pueda pasar a pedido, remision o factura

**Pedidos**
- Listas
    - Crear
    - Editar
    - Anular
    - Ver
- TENER EN CUENTA
    - Un pedido bloquea disponibilidad de producto 
    - Cuando se elija un producto debera mostrar la dispnibilidad y lo comprometido y los pedidos que tengan el compromiso
    - De un pedido se pueda pasar a remision o factura

**Remisiones/Despachos/Entregas**
- Listas
    - Crear
    - Editar
    - Anular
    - Ver
- TENER EN CUENTA
    - Al crear este objeto/documento significa que la mercancia salio de la bodega y se deberá mover inventario 
    - De una remisión se pueda pasar a facturar y devolución
    - Una anulación lo que hace es crear un registro contrario de inventario y cuentas contable

**Facturas de venta**
    - Listar
        - Crear
        - Editar
        - Anular -> nota credito electronica
        - Ver
    - TENER EN CUENTA
        - Status (Borrador, Abierto, Cerrado, Cancelado)
        - Linkeado (Comprobante contable, CxC, Cliente)
        - De una factura se pueda pasar a una nota credito de venta pero esto es cuando solo sea necesario 
**Devoluciones**
     - Listar
        - Crear
        - Editar
        - Anular
        - Ver
    - TENER EN CUENTA
        - Toda devolucion debe de estar relacionada a una remision y su efecto es el inverso parcial de la remision
        - Para anular una devolucion la remision no puede haber pasado a facturada
**Notas credito de venta**
     - Listar
        - Crear
        - Editar
        - Ver
    - TENER EN CUENTA
        - La nota credito es el inverso de la factura
        - Al crearla ingresa inventario y cuando fue pagada crear un saldo favor osea una CxP (Reconocer una deuda)
        - La nota credito es la devolucion de la factura la cual puede ser parcial
        
**Informes**
    - Ventas por cliente
    - Ventas por producto
    - Ventas por vendedor

- POS (Pendiente)
    - Arqueos

## Compras

**Ordenes**
    - Listas
        - Crear
        - Editar
        - Anular
        - Ver
    - TENER EN CUENTA
        - Fecha de vencimiento -> Fecha probable de entrega
        - Se asocia el proveedor
        - Asociar información de transporte (opcional)
        - De una orden se pueda pasar a una recepción o a una factura de compra

**Recepciones/Entradas**
    - Listas
        - Crear
        - Editar
        - Anular
        - Ver
    - TENER EN CUENTA
        - Un recepcion debe estar amarrada a una orden
        - Mueve inventario
        - De una recepcion solo puedo pasar a factura o a devolución


**Facturas de compra** (Documento soporte)
    - Listas
        - Crear
        - Editar
        - Anular
        - Ver
    - TENER EN CUENTA
        - Cuando la compra no tiene factura electronica hay que anexa y informar a la dian el documento soporte
        - Status (Borrador, Abierto, Cerrado, Cancelado)
        - Linkeado (Comprobante contable, CxP, Proveedor)
        - De una factura se pueda pasar a una nota credito de compra pero esto es cuando solo sea necesario

**Devoluciones**
    - Listar
        - Crear
        - Editar
        - Anular
        - Ver
    - TENER EN CUENTA
        - Toda devolucion debe de estar relacionada a una recepcion y su efecto es el inverso parcial de la recepcion
        - Para anular una devolucion la recepcion no puede haber pasado a facturada
        - Para poder mover el producto debe haber existencias

**Notas credito de compra**
     - Listar
        - Crear
        - Editar
        - Ver
    - TENER EN CUENTA
        - La nota credito es el inverso de la factura de compra
        - Al crearla saca inventario y cuando fue pagada crear un saldo favor osea una CxC al proveedor (Reconocer una deuda)
        - La nota credito es la devolucion de la factura la cual puede ser parcial
        - Para poder mover el producto debe haber existencias

**Informes**
    - Compras por proveedor
    - Compras por producto

## Cartera/Cobros y pagos

**Cuentas por cobrar**
    - Listar
        - Ver
            - Listar los pagos
            - Pagar
        - Pagar
    - TENER EN CUENTA
        - La relacion con la factura y el comprobante contable
        - Cada pago deberia estar relacionado con cxc, con la factura y comprobante contable del pago
        - El pago como tal debeir ser el mismo pago que se haria en otra parte por ejemplo un recibo para coherencia trasversal
        - El pago puedo se con un saldo a favor al cliente entonces es un tipo que se debe tener en cuenta

**Cuentas por pagar**
    - Listar
        - Ver
            - Listar los pagos
            - Pagar
    - TENER EN CUENTA
        - La relacion con la factura y el comprobante contable
        - Cada pago deberia estar relacionado con cxc, con la factura y comprobante contable del pago
        - El pago como tal debeir ser el mismo pago que se haria en otra parte por ejemplo un recibo para coherencia trasversal
        - El pago puedo se con un saldo a favor al proveedor entonces es un tipo que se debe tener en cuenta

- Prestamos (Pendiente)

## Tesorería 

**Fondos (Cajas , bancos y tarjetas)**
    - Listar
        - Crear
        - Editar
        - Ver
            - Saldo actual
            - Lista de movimientos (Entrada y salidas)
    - TENER EN CUENTA
        - Los tipos de movimiento (factura, compra, cartera, prestamo, traslado)

**Medios de pago**
    - Listar
        - Crear
        - Editar
        - Eliminar/deshabilitar
        - Ver
            - Fondos asociados
    - TENER EN CUENTA
        - Puede tener varios fondos
        - El medio de pago es mas informativo o para filtros

**Recibos/Entradas** 
    - listar
        - Crear (Por cliente (CxC, CxP, prestamo), extraordinario (Sobrante, Anticipo))
        - Ver
    - TENER EN CUENTA
        - (Anticipos, Cobro cartera, Prestamos, Otros)
        - El anticipo hay que crear un saldo a favor al cliente y un cxp
**Egresos/Salidas**
    - listar
        - Crear (Por cliente (CxC, CxP, prestamo), extraordinario (Sobrante, Anticipo))
        - Ver
    - TENER EN CUENTA
        - (Anticipos, Pago factura, Prestamos, Otros)
        - El anticipo hay que crear un saldo a favor al cliente y un cxp
    
**Traslados**
    - listar
        - Crear
        - Ver
    - TENER EN CUENTA
        - Deberia de crear un solo comprobante contable

**Conciliaciones bancarias** (Pendiente)
    - Listar
        - Crear

Reportes

- Saldos y movimientos (Pendiente)
- Contabilidad
    - Balance de prueba
    - Libro mayor
    - Auxiliar por tercero


Gestion

- Perfil de empresa
- Sedes
- Calendario y horarios
- Usuarios
- Trazabilidad general

Configuración

- Impuestos



PARA QUE NO SE ME OLVIDE
- Al crear una ubicacion se debe elegir una estructura/nivel y tambien una bodega? o cuando se crea la bodega se elige un conjuntos de ubicaciones?
- Al crear un producto se elige una ubicacion? o esta se elige cuando se compra? y si es asi hay algun limite en la ubicacion osea si esa ubicacion ya tiene producto asignado y hay existencias se debe permitir elegir esa ubicacion en la compra?
- Como deberia ser el inventario inicial, es un tipo de ajuste especial que aplica una sola vez aun producto recien creado
La merma/averiados seria un tipo de ajuste en inventario?
- Que es costeo y valorizacion en inventario

- Campañas, promociones, 


PARA UNA V2
**Ubicaciones**
    - Listar
        - Crear
        - Editar
        - Eliminar/Deshabilitar
        - Ver
        - Estructuras (Niveles)
            - Listar
                - Crear
                - Editar
                - Eliminar/Deshabilitar
                - Ver

**Conteos/Auditoria**
    - Listar
        - Crear
        - Ver