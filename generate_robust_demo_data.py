# -*- coding: utf-8 -*-
"""
Script ROBUSTO para generar 100+ registros de datos de demostración
Para Chatbot Empresarial - Odoo 18
"""

import random
from datetime import datetime, timedelta

def generate_robust_demo_data():
    """Genera datos masivos de demostración"""
    
    print("=" * 100)
    print("GENERACIÓN MASIVA DE DATOS DE DEMOSTRACIÓN - CHATBOT EMPRESARIAL".center(100))
    print("=" * 100)
    print(f"\nFecha de ejecución: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Base de datos: {env.cr.dbname}")
    
    # ==================== PARTE 1: CLIENTES (100) ==================== #
    print("\n" + "=" * 100)
    print("📋 GENERANDO 100 CLIENTES".center(100))
    print("=" * 100)
    
    # Nombres base para generar clientes
    prefijos_empresa = ['Distribuidora', 'Comercial', 'Inversiones', 'Textiles', 'Alimentos', 
                       'Tecnología', 'Construcciones', 'Retail', 'Servicios', 'Exportadora',
                       'Importadora', 'Grupo', 'Corporación', 'Industrias', 'Logística',
                       'Transportes', 'Farmacia', 'Laboratorios', 'Minera', 'Pesquera']
    
    nombres_empresa = ['Sol', 'Luna', 'Pacífico', 'Norte', 'Sur', 'Este', 'Oeste', 'Central',
                      'Andina', 'Peruana', 'Global', 'Internacional', 'Nacional', 'Regional',
                      'Continental', 'Amazónica', 'Costera', 'Moderna', 'Tradicional', 'Nueva']
    
    sufijos_empresa = ['SAC', 'EIRL', 'SA', 'SRL', 'SAA', 'SC', 'SAS']
    
    ciudades_peru = ['Lima', 'Arequipa', 'Cusco', 'Trujillo', 'Chiclayo', 'Piura', 'Iquitos',
                     'Huancayo', 'Tacna', 'Puno', 'Ayacucho', 'Cajamarca', 'Ica', 'Tumbes',
                     'Pucallpa', 'Huaraz', 'Tarapoto', 'Juliaca', 'Chimbote', 'Sullana']
    
    clientes = []
    print("\nGenerando clientes...")
    
    for i in range(100):
        prefijo = random.choice(prefijos_empresa)
        nombre = random.choice(nombres_empresa)
        sufijo = random.choice(sufijos_empresa)
        ciudad = random.choice(ciudades_peru)
        
        nombre_empresa = f"{prefijo} {nombre} {sufijo}"
        email_base = nombre.lower().replace(' ', '')
        
        cliente_data = {
            'name': nombre_empresa,
            'email': f"contacto@{email_base}{i}.com.pe",
            'phone': f"+51 9{random.randint(10000000, 99999999)}",
            'city': ciudad,
            'street': f"Av. Principal {random.randint(100, 999)}",
            'zip': str(random.randint(10000, 99999)),
            'country_id': env.ref('base.pe').id,
        }
        
        cliente = env['res.partner'].create(cliente_data)
        clientes.append(cliente)
        
        if (i + 1) % 10 == 0:
            print(f"  ✓ {i + 1}/100 clientes creados...")
    
    print(f"\n✅ Total de clientes creados: {len(clientes)}")
    
    # ==================== PARTE 2: CATEGORÍAS Y PRODUCTOS (100) ==================== #
    print("\n" + "=" * 100)
    print("🏷️  GENERANDO CATEGORÍAS Y 100 PRODUCTOS".center(100))
    print("=" * 100)
    
    # Crear categorías
    categorias_data = {
        'Electrónica': ['Computadoras', 'Periféricos', 'Audio', 'Video', 'Telefonía'],
        'Alimentos': ['Abarrotes', 'Lácteos', 'Bebidas', 'Snacks', 'Congelados'],
        'Textiles': ['Ropa Casual', 'Ropa Formal', 'Deportiva', 'Accesorios', 'Calzado'],
        'Construcción': ['Materiales', 'Herramientas', 'Eléctricos', 'Sanitarios', 'Acabados'],
        'Oficina': ['Papelería', 'Muebles', 'Tecnología', 'Útiles', 'Equipos'],
        'Hogar': ['Muebles', 'Decoración', 'Cocina', 'Baño', 'Jardín'],
        'Salud': ['Medicamentos', 'Suplementos', 'Cuidado Personal', 'Equipos Médicos'],
        'Automotriz': ['Repuestos', 'Accesorios', 'Lubricantes', 'Neumáticos'],
    }
    
    categorias = {}
    print("\nCreando categorías...")
    for cat_padre, subcats in categorias_data.items():
        cat_padre_obj = env['product.category'].create({'name': cat_padre})
        categorias[cat_padre] = cat_padre_obj
        print(f"  ✓ Categoría: {cat_padre}")
    
    # Generar 100 productos variados
    productos = []
    print("\nGenerando 100 productos...")
    
    for i in range(100):
        categoria_nombre = random.choice(list(categorias.keys()))
        categoria = categorias[categoria_nombre]
        
        # Precio base varía según categoría
        if categoria_nombre == 'Electrónica':
            precio_base = random.uniform(100, 5000)
        elif categoria_nombre == 'Construcción':
            precio_base = random.uniform(10, 500)
        elif categoria_nombre == 'Automotriz':
            precio_base = random.uniform(50, 2000)
        elif categoria_nombre == 'Alimentos':
            precio_base = random.uniform(5, 200)
        else:
            precio_base = random.uniform(20, 1000)
        
        costo = precio_base * random.uniform(0.5, 0.7)
        
        producto_data = {
            'name': f"{categoria_nombre} - Producto {i+1:03d}",
            'default_code': f"PROD-{categoria_nombre[:3].upper()}-{i+1:03d}",
            'list_price': round(precio_base, 2),
            'standard_price': round(costo, 2),
            'categ_id': categoria.id,
              # Almacenable
        }
        
        producto = env['product.product'].create(producto_data)
        productos.append(producto)
        
        if (i + 1) % 20 == 0:
            print(f"  ✓ {i + 1}/100 productos creados...")
    
    print(f"\n✅ Total de productos creados: {len(productos)}")
    
    # ==================== PARTE 3: INVENTARIO INICIAL ==================== #
    print("\n" + "=" * 100)
    print("📦 ACTUALIZANDO INVENTARIO INICIAL".center(100))
    print("=" * 100)
    
    ubicacion_stock = env.ref('stock.stock_location_stock')
    
    print("\nAsignando stock a productos...")
    for i, producto in enumerate(productos):
        # Stock variable según el producto
        cantidad = random.randint(10, 1000)
        
        try:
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
            
            if (i + 1) % 20 == 0:
                print(f"  ✓ {i + 1}/100 productos con stock actualizado...")
        except Exception as e:
            print(f"  ! Error en producto {producto.name}: {str(e)[:50]}")
    
    print(f"\n✅ Inventario actualizado para {len(productos)} productos")
    
    # ==================== PARTE 4: ÓRDENES DE VENTA (250) ==================== #
    print("\n" + "=" * 100)
    print("💰 GENERANDO 250 ÓRDENES DE VENTA".center(100))
    print("=" * 100)
    
    fecha_inicio = datetime.now() - timedelta(days=180)  # 6 meses atrás
    ordenes_venta = []
    
    print("\nCreando órdenes de venta...")
    for i in range(250):
        cliente = random.choice(clientes)
        # Distribución más realista: más órdenes recientes
        dias_atras = int(random.expovariate(1/90))  # Favorece fechas recientes
        if dias_atras > 180:
            dias_atras = random.randint(0, 180)
        
        fecha_orden = datetime.now() - timedelta(days=dias_atras)
        
        try:
            orden = env['sale.order'].create({
                'partner_id': cliente.id,
                'date_order': fecha_orden,
                'state': 'draft',
            })
            
            # 2-8 productos por orden (más variado)
            num_lineas = random.choices(
                [2, 3, 4, 5, 6, 7, 8],
                weights=[5, 10, 20, 30, 20, 10, 5]
            )[0]
            
            productos_orden = random.sample(productos, min(num_lineas, len(productos)))
            
            for producto in productos_orden:
                cantidad = random.choices(
                    [1, 2, 3, 5, 10, 20, 50],
                    weights=[20, 25, 20, 15, 10, 7, 3]
                )[0]
                
                env['sale.order.line'].create({
                    'order_id': orden.id,
                    'product_id': producto.id,
                    'product_uom_qty': cantidad,
                    'price_unit': producto.list_price,
                })
            
            # 85% de órdenes se confirman
            if random.random() < 0.85:
                orden.action_confirm()
                ordenes_venta.append(orden)
                
                # 75% de confirmadas se facturan
                if random.random() < 0.75:
                    try:
                        factura = orden._create_invoices()
                        if factura:
                            factura.invoice_date = fecha_orden.date()
                            factura.action_post()
                            
                            # 70% de facturas se pagan
                            if random.random() < 0.7:
                                dias_pago = random.randint(1, 45)
                                pago_wizard = env['account.payment.register'].with_context(
                                    active_model='account.move',
                                    active_ids=factura.ids
                                ).create({
                                    'payment_date': fecha_orden.date() + timedelta(days=dias_pago),
                                })
                                pago_wizard.action_create_payments()
                    except Exception as e:
                        pass  # Continuar si hay error en facturación
            else:
                ordenes_venta.append(orden)
            
            if (i + 1) % 25 == 0:
                print(f"  ✓ {i + 1}/250 órdenes procesadas...")
                env.cr.commit()  # Commit parcial cada 25 órdenes
                
        except Exception as e:
            print(f"  ! Error en orden {i + 1}: {str(e)[:50]}")
    
    print(f"\n✅ Total de órdenes creadas: {len(ordenes_venta)}")
    
    # ==================== RESUMEN FINAL ==================== #
    print("\n" + "=" * 100)
    print("📊 RESUMEN DE DATOS GENERADOS".center(100))
    print("=" * 100)
    
    # Contar registros creados
    total_clientes = env['res.partner'].search_count([('customer_rank', '>', 0)])
    total_productos = env['product.product'].search_count([('type', '=', 'product')])
    total_ordenes = env['sale.order'].search_count([])
    ordenes_confirmadas = env['sale.order'].search_count([('state', 'in', ['sale', 'done'])])
    total_facturas = env['account.move'].search_count([('move_type', '=', 'out_invoice')])
    facturas_pagadas = env['account.move'].search_count([
        ('move_type', '=', 'out_invoice'),
        ('payment_state', '=', 'paid')
    ])
    facturas_pendientes = env['account.move'].search_count([
        ('move_type', '=', 'out_invoice'),
        ('payment_state', 'in', ['not_paid', 'partial'])
    ])
    
    # Calcular totales
    ordenes_conf_obj = env['sale.order'].search([('state', 'in', ['sale', 'done'])])
    total_ventas = sum(ordenes_conf_obj.mapped('amount_total'))
    
    facturas_obj = env['account.move'].search([('move_type', '=', 'out_invoice')])
    total_facturado = sum(facturas_obj.mapped('amount_total'))
    total_por_cobrar = sum(facturas_obj.mapped('amount_residual'))
    
    print(f"""
╔══════════════════════════════════════════════════════════════════════════════════════════╗
║                                    ESTADÍSTICAS FINALES                                  ║
╠══════════════════════════════════════════════════════════════════════════════════════════╣
║                                                                                          ║
║  👥 CLIENTES                                                                             ║
║     • Total de clientes registrados: {total_clientes:>50}  ║
║                                                                                          ║
║  📦 PRODUCTOS E INVENTARIO                                                               ║
║     • Total de productos: {total_productos:>63}  ║
║     • Categorías creadas: {len(categorias):>63}  ║
║                                                                                          ║
║  💰 VENTAS                                                                               ║
║     • Total de órdenes: {total_ordenes:>65}  ║
║     • Órdenes confirmadas: {ordenes_confirmadas:>62}  ║
║     • Total en ventas: S/ {total_ventas:>60,.2f}  ║
║                                                                                          ║
║  💵 FACTURACIÓN                                                                          ║
║     • Facturas emitidas: {total_facturas:>64}  ║
║     • Facturas pagadas: {facturas_pagadas:>65}  ║
║     • Facturas pendientes: {facturas_pendientes:>62}  ║
║     • Total facturado: S/ {total_facturado:>60,.2f}  ║
║     • Por cobrar: S/ {total_por_cobrar:>66,.2f}  ║
║                                                                                          ║
╚══════════════════════════════════════════════════════════════════════════════════════════╝
    """)
    
    print("\n✨ GENERACIÓN MASIVA DE DATOS COMPLETADA EXITOSAMENTE ✨\n")
    print("=" * 100)
    print("Ahora puedes usar el chatbot para hacer consultas sobre:")
    print("  • Lista de clientes")
    print("  • Ventas por periodo")
    print("  • Facturas pendientes")
    print("  • Productos más vendidos")
    print("  • Top clientes")
    print("  • Estado de inventario")
    print("=" * 100)
    
    # Commit final
    env.cr.commit()
    print("\n💾 Cambios guardados en la base de datos")

# Ejecutar la función
generate_robust_demo_data()
