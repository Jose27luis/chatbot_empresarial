# -*- coding: utf-8 -*-
"""
Script para generar datos de demostración para el Chatbot Empresarial
"""

import random
from datetime import datetime, timedelta

def generate_demo_data():
    """Genera datos de demostración para el chatbot"""
    
    print("=" * 80)
    print("INICIANDO GENERACIÓN DE DATOS DE DEMOSTRACIÓN")
    print("=" * 80)
    
    # 1. CREAR CLIENTES
    print("\n📋 Generando clientes...")
    
    clientes_data = [
        {'name': 'Distribuidora El Sol SAC', 'email': 'ventas@elsol.com', 'phone': '+51 987654321', 'city': 'Lima', 'country_id': env.ref('base.pe').id},
        {'name': 'Comercial Luna EIRL', 'email': 'info@lunaeirl.com', 'phone': '+51 912345678', 'city': 'Arequipa', 'country_id': env.ref('base.pe').id},
        {'name': 'Inversiones Pacífico SA', 'email': 'contacto@pacifico.com.pe', 'phone': '+51 965432187', 'city': 'Cusco', 'country_id': env.ref('base.pe').id},
        {'name': 'Textiles del Norte SRL', 'email': 'ventas@textilesnorte.pe', 'phone': '+51 923456789', 'city': 'Trujillo', 'country_id': env.ref('base.pe').id},
        {'name': 'Alimentos Frescos SAC', 'email': 'pedidos@alimentosfrescos.pe', 'phone': '+51 945678912', 'city': 'Lima', 'country_id': env.ref('base.pe').id},
        {'name': 'Tecnología Global Peru', 'email': 'info@tecglobal.pe', 'phone': '+51 978123456', 'city': 'Lima', 'country_id': env.ref('base.pe').id},
        {'name': 'Construcciones Andinas SA', 'email': 'contacto@andinas.com', 'phone': '+51 934567891', 'city': 'Puno', 'country_id': env.ref('base.pe').id},
        {'name': 'Retail Moderno EIRL', 'email': 'ventas@retailmoderno.pe', 'phone': '+51 956781234', 'city': 'Chiclayo', 'country_id': env.ref('base.pe').id},
        {'name': 'Servicios Integrales SAC', 'email': 'info@serviciosintegrales.pe', 'phone': '+51 967894321', 'city': 'Lima', 'country_id': env.ref('base.pe').id},
        {'name': 'Exportadora Sur Peru SA', 'email': 'export@surperu.com', 'phone': '+51 989456123', 'city': 'Tacna', 'country_id': env.ref('base.pe').id},
    ]
    
    clientes = []
    for data in clientes_data:
        cliente = env['res.partner'].create(data)
        clientes.append(cliente)
        print(f"  ✓ Cliente creado: {cliente.name}")
    
    # 2. CREAR CATEGORÍAS DE PRODUCTOS
    print("\n📦 Generando categorías de productos...")
    
    categorias_data = [
        {'name': 'Electrónica'},
        {'name': 'Alimentos y Bebidas'},
        {'name': 'Textiles'},
        {'name': 'Construcción'},
        {'name': 'Oficina'},
    ]
    
    categorias = {}
    for data in categorias_data:
        cat = env['product.category'].create(data)
        categorias[data['name']] = cat
        print(f"  ✓ Categoría creada: {cat.name}")
    
    # 3. CREAR PRODUCTOS
    print("\n🏷️  Generando productos...")
    
    productos_data = [
        # Electrónica
        {'name': 'Laptop HP ProBook 450', 'list_price': 2500.00, 'standard_price': 1800.00, 'categ_id': categorias['Electrónica'].id, 'is_storable': True, 'default_code': 'LAP-HP-450'},
        {'name': 'Monitor Dell 24 pulgadas', 'list_price': 450.00, 'standard_price': 320.00, 'categ_id': categorias['Electrónica'].id, 'is_storable': True, 'default_code': 'MON-DELL-24'},
        {'name': 'Teclado Logitech Mecánico', 'list_price': 120.00, 'standard_price': 75.00, 'categ_id': categorias['Electrónica'].id, 'is_storable': True, 'default_code': 'TEC-LOG-MEC'},
        {'name': 'Mouse Inalámbrico', 'list_price': 35.00, 'standard_price': 20.00, 'categ_id': categorias['Electrónica'].id, 'is_storable': True, 'default_code': 'MOU-INAL-001'},
        {'name': 'Impresora HP LaserJet Pro', 'list_price': 850.00, 'standard_price': 600.00, 'categ_id': categorias['Electrónica'].id, 'is_storable': True, 'default_code': 'IMP-HP-LJ'},
        
        # Alimentos
        {'name': 'Café Premium 1kg', 'list_price': 45.00, 'standard_price': 28.00, 'categ_id': categorias['Alimentos y Bebidas'].id, 'is_storable': True, 'default_code': 'CAF-PREM-1K'},
        {'name': 'Aceite de Oliva Extra Virgen 1L', 'list_price': 32.00, 'standard_price': 22.00, 'categ_id': categorias['Alimentos y Bebidas'].id, 'is_storable': True, 'default_code': 'ACE-OLI-1L'},
        {'name': 'Arroz Premium 5kg', 'list_price': 18.00, 'standard_price': 12.00, 'categ_id': categorias['Alimentos y Bebidas'].id, 'is_storable': True, 'default_code': 'ARR-PREM-5K'},
        {'name': 'Agua Mineral Caja 24 unid', 'list_price': 15.00, 'standard_price': 9.00, 'categ_id': categorias['Alimentos y Bebidas'].id, 'is_storable': True, 'default_code': 'AGU-MIN-24'},
        
        # Textiles
        {'name': 'Camisa Ejecutiva Blanca', 'list_price': 65.00, 'standard_price': 38.00, 'categ_id': categorias['Textiles'].id, 'is_storable': True, 'default_code': 'CAM-EJE-BCO'},
        {'name': 'Pantalón Formal Negro', 'list_price': 85.00, 'standard_price': 52.00, 'categ_id': categorias['Textiles'].id, 'is_storable': True, 'default_code': 'PAN-FOR-NEG'},
        {'name': 'Polo Corporativo', 'list_price': 35.00, 'standard_price': 18.00, 'categ_id': categorias['Textiles'].id, 'is_storable': True, 'default_code': 'POL-COR-001'},
        
        # Construcción
        {'name': 'Cemento Andino 42.5kg', 'list_price': 28.00, 'standard_price': 22.00, 'categ_id': categorias['Construcción'].id, 'is_storable': True, 'default_code': 'CEM-AND-42'},
        {'name': 'Fierro Corrugado 1/2 pulgada', 'list_price': 45.00, 'standard_price': 35.00, 'categ_id': categorias['Construcción'].id, 'is_storable': True, 'default_code': 'FIE-COR-12'},
        {'name': 'Ladrillo King Kong', 'list_price': 1.20, 'standard_price': 0.85, 'categ_id': categorias['Construcción'].id, 'is_storable': True, 'default_code': 'LAD-KK-001'},
        
        # Oficina
        {'name': 'Papel Bond A4 Paquete 500 hojas', 'list_price': 12.00, 'standard_price': 8.50, 'categ_id': categorias['Oficina'].id, 'is_storable': True, 'default_code': 'PAP-A4-500'},
        {'name': 'Archivador de Palanca', 'list_price': 8.50, 'standard_price': 5.20, 'categ_id': categorias['Oficina'].id, 'is_storable': True, 'default_code': 'ARC-PAL-001'},
        {'name': 'Silla Ergonómica Oficina', 'list_price': 320.00, 'standard_price': 220.00, 'categ_id': categorias['Oficina'].id, 'is_storable': True, 'default_code': 'SIL-ERG-001'},
        {'name': 'Escritorio Ejecutivo 1.5m', 'list_price': 550.00, 'standard_price': 380.00, 'categ_id': categorias['Oficina'].id, 'is_storable': True, 'default_code': 'ESC-EJE-15'},
        {'name': 'Pizarra Acrílica 120x80cm', 'list_price': 95.00, 'standard_price': 65.00, 'categ_id': categorias['Oficina'].id, 'is_storable': True, 'default_code': 'PIZ-ACR-120'},
    ]
    
    productos = []
    for data in productos_data:
        producto = env['product.product'].create(data)
        productos.append(producto)
        print(f"  ✓ Producto creado: {producto.name} - Precio: S/ {producto.list_price}")
    
    # 4. ACTUALIZAR INVENTARIO
    print("\n📊 Actualizando inventario inicial...")
    
    ubicacion_stock = env.ref('stock.stock_location_stock')
    
    for producto in productos:
        # Actualizar stock para todos los productos
            cantidad = random.randint(50, 500)
            
            # Crear o actualizar quant
            quant = env['stock.quant'].search([
                ('product_id', '=', producto.id),
                ('location_id', '=', ubicacion_stock.id)
            ], limit=1)
            
            if quant:
                quant.inventory_quantity = cantidad
                quant.action_apply_inventory()
            else:
                env['stock.quant'].with_context(inventory_mode=True).create({
                    'product_id': producto.id,
                    'location_id': ubicacion_stock.id,
                    'inventory_quantity': cantidad,
                }).action_apply_inventory()
            
            print(f"  ✓ Stock actualizado: {producto.name} - Cantidad: {cantidad}")
    
    # 5. CREAR ÓRDENES DE VENTA
    print("\n💰 Generando órdenes de venta...")
    
    fecha_inicio = datetime.now() - timedelta(days=90)
    
    ordenes_venta = []
    for i in range(30):  # Crear 30 órdenes de venta
        cliente = random.choice(clientes)
        fecha_orden = fecha_inicio + timedelta(days=random.randint(0, 90))
        
        orden = env['sale.order'].create({
            'partner_id': cliente.id,
            'date_order': fecha_orden,
            'state': 'draft',
        })
        
        # Agregar líneas de venta (2-5 productos por orden)
        num_productos = random.randint(2, 5)
        productos_orden = random.sample(productos, min(num_productos, len(productos)))
        
        for producto in productos_orden:
            cantidad = random.randint(1, 20)
            env['sale.order.line'].create({
                'order_id': orden.id,
                'product_id': producto.id,
                'product_uom_qty': cantidad,
                'price_unit': producto.list_price,
            })
        
        # Confirmar algunas órdenes (80%)
        if random.random() < 0.8:
            orden.action_confirm()
            print(f"  ✓ Orden confirmada: {orden.name} - Cliente: {cliente.name} - Total: S/ {orden.amount_total:.2f}")
            
            # Facturar algunas órdenes confirmadas (70%)
            if random.random() < 0.7:
                try:
                    # Crear factura
                    factura = orden._create_invoices()
                    if factura:
                        factura.invoice_date = fecha_orden.date()
                        factura.action_post()
                        print(f"    → Factura creada: {factura.name}")
                        
                        # Registrar pago en algunas facturas (60%)
                        if random.random() < 0.6:
                            pago_wizard = env['account.payment.register'].with_context(
                                active_model='account.move',
                                active_ids=factura.ids
                            ).create({
                                'payment_date': fecha_orden.date() + timedelta(days=random.randint(1, 30)),
                            })
                            pago_wizard.action_create_payments()
                            print(f"    → Pago registrado")
                except Exception as e:
                    print(f"    ! Error al crear factura: {str(e)[:50]}")
        else:
            print(f"  ✓ Orden en borrador: {orden.name} - Cliente: {cliente.name}")
        
        ordenes_venta.append(orden)
    
    # 6. RESUMEN
    print("\n" + "=" * 80)
    print("RESUMEN DE DATOS GENERADOS")
    print("=" * 80)
    
    print(f"\n📋 Clientes creados: {len(clientes)}")
    print(f"🏷️  Productos creados: {len(productos)}")
    print(f"💰 Órdenes de venta creadas: {len(ordenes_venta)}")
    
    ordenes_confirmadas = env['sale.order'].search([('state', 'in', ['sale', 'done'])])
    print(f"✅ Órdenes confirmadas: {len(ordenes_confirmadas)}")
    
    facturas = env['account.move'].search([('move_type', '=', 'out_invoice')])
    print(f"📄 Facturas creadas: {len(facturas)}")
    
    facturas_pagadas = facturas.filtered(lambda f: f.payment_state == 'paid')
    print(f"💵 Facturas pagadas: {len(facturas_pagadas)}")
    
    total_ventas = sum(ordenes_confirmadas.mapped('amount_total'))
    print(f"\n💎 Total en ventas confirmadas: S/ {total_ventas:,.2f}")
    
    print("\n✨ Generación de datos completada exitosamente!")
    print("=" * 80)
    
    # Commit de los cambios
    env.cr.commit()

# Ejecutar la función
generate_demo_data()
