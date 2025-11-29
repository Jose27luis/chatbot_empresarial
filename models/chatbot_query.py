# -*- coding: utf-8 -*-

from odoo import models, fields, api
import logging
import re
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta

_logger = logging.getLogger(__name__)


class ChatbotQuery(models.Model):
    _name = 'chatbot.query'
    _description = 'Consulta del Chatbot'
    _order = 'create_date desc'

    conversation_id = fields.Many2one('chatbot.conversation', string='Conversación', required=True, ondelete='cascade')
    question = fields.Text(string='Pregunta', required=True)
    answer = fields.Text(string='Respuesta')
    query_type = fields.Selection([
        ('sales', 'Ventas'),
        ('invoice', 'Facturación'),
        ('inventory', 'Inventario'),
        ('customer', 'Clientes'),
        ('product', 'Productos'),
        ('general', 'General'),
        ('unknown', 'Desconocido')
    ], string='Tipo de Consulta', default='general')
    processing_time = fields.Float(string='Tiempo de Procesamiento (s)')
    
    def _is_reformat_request(self, question):
        """Detecta si el usuario quiere reformatear la respuesta anterior"""
        question_lower = question.lower()
        question_normalized = self._normalize_text(question_lower)
        
        reformat_keywords = [
            'tabla', 'ponlo en tabla', 'en tabla', 'formato tabla',
            'bonito', 'mas bonito', 'mejor formato', 'formatea', 'formatear',
            'organiza', 'organizar', 'hazlo', 'mejora', 'formato', 
            'tabula', 'pon en tabla', 'hazlo tabla', 'en formato tabla',
            'arreglalo', 'arregla', 'arreglar'
        ]
        
        return any(keyword in question_normalized for keyword in reformat_keywords)
    
    @api.model
    def process_query(self, question, conversation_id):
        """
        Procesa una consulta en lenguaje natural y retorna una respuesta.
        """
        import time
        start_time = time.time()
        
        # Verificar si es una solicitud de reformateo ANTES de crear la consulta
        if self._is_reformat_request(question):
            # Obtener la consulta anterior de esta conversación
            previous_queries = self.search([
                ('conversation_id', '=', conversation_id)
            ], order='create_date desc', limit=1)
            
            if previous_queries and previous_queries.answer:
                # Crear consulta con la respuesta formateada
                formatted_answer = self._format_as_table(previous_queries.answer, previous_queries.question)
                query = self.create({
                    'conversation_id': conversation_id,
                    'question': question,
                    'query_type': 'general',
                    'answer': formatted_answer,
                    'processing_time': time.time() - start_time
                })
                return query
            else:
                # No hay respuesta anterior
                query = self.create({
                    'conversation_id': conversation_id,
                    'question': question,
                    'query_type': 'general',
                    'answer': "No hay una respuesta anterior para reformatear. Por favor, haga primero una consulta.",
                    'processing_time': time.time() - start_time
                })
                return query
        
        # Crear el registro de consulta para consultas normales
        query = self.create({
            'conversation_id': conversation_id,
            'question': question,
            'query_type': self._detect_query_type(question),
        })
        
        # Procesar la consulta
        answer = self._generate_answer(question, query.query_type)
        
        # Actualizar con la respuesta y tiempo
        processing_time = time.time() - start_time
        query.write({
            'answer': answer,
            'processing_time': processing_time
        })
        
        return query

    def _detect_query_type(self, question):
        """
        Detecta el tipo de consulta basándose en palabras clave.
        """
        question_lower = question.lower()
        
        # Normalizar texto eliminando tildes para mejor detección
        question_normalized = self._normalize_text(question_lower)
        
        if any(word in question_normalized for word in ['venta', 'ventas', 'vendido', 'vender', 'pedido', 'orden', 'cotizacion', 'ordenes']):
            return 'sales'
        elif any(word in question_normalized for word in ['factura', 'facturacion', 'facturado', 'pago', 'cobro', 'deuda', 'pendiente', 'facturas']):
            return 'invoice'
        elif any(word in question_normalized for word in ['inventario', 'stock', 'almacen', 'existencia', 'disponible', 'bodega']):
            return 'inventory'
        elif any(word in question_normalized for word in ['cliente', 'clientes', 'socio', 'comprador', 'compradores', 'reporte']):
            return 'customer'
        elif any(word in question_normalized for word in ['producto', 'productos', 'articulo', 'articulos', 'sku', 'item', 'items']):
            return 'product'
        else:
            return 'general'
    
    def _normalize_text(self, text):
        """Normaliza texto eliminando tildes y caracteres especiales"""
        replacements = {
            'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u',
            'ñ': 'n', 'ü': 'u'
        }
        for old, new in replacements.items():
            text = text.replace(old, new)
        return text
    
    def _detect_intent(self, question):
        """Detecta la intención de la consulta: listar, contar, detallar, etc."""
        question_lower = question.lower()
        question_normalized = self._normalize_text(question_lower)
        
        # Intención de listar/mostrar
        if any(word in question_normalized for word in ['nombre', 'nombres', 'lista', 'listar', 'mostrar', 'cuales', 'que', 'dame', 'muestra', 'muestrame', 'ver', 'dime', 'reporte']):
            return 'list'
        # Intención de contar
        elif any(word in question_normalized for word in ['cuantos', 'cuantas', 'cantidad', 'numero', 'total']):
            return 'count'
        # Intención de detallar
        elif any(word in question_normalized for word in ['detalle', 'detalles', 'informacion', 'info', 'datos']):
            return 'detail'
        # Intención de buscar mejores/top
        elif any(word in question_normalized for word in ['mejor', 'mejores', 'top', 'principal', 'principales']):
            return 'top'
        else:
            return 'general'
    
    def _format_as_table(self, previous_answer, previous_question):
        """Formatea una respuesta en formato tabla si es posible"""
        
        # Detectar si la respuesta anterior es sobre clientes
        if 'Lista de clientes' in previous_answer or 'clientes' in previous_question.lower() or 'reporte' in previous_question.lower():
            return self._format_customers_table(previous_answer)
        
        # Detectar si es sobre productos
        elif 'Lista de productos' in previous_answer or 'productos' in previous_question.lower():
            return self._format_products_table(previous_answer)
        
        # Detectar si es sobre ventas
        elif 'Top' in previous_answer and 'cliente' in previous_answer.lower():
            return self._format_top_customers_table(previous_answer)
        
        # Si no se puede formatear, retornar mensaje
        else:
            return "No puedo formatear la respuesta anterior en tabla. La información ya está en el mejor formato posible."
    
    def _format_customers_table(self, previous_answer):
        """Formatea lista de clientes en tabla"""
        # Extraer información de clientes usando regex
        lines = previous_answer.split('\n')
        
        customers = []
        current_customer = {}
        
        for line in lines:
            # Buscar líneas que empiezan con número (nombre del cliente)
            match = re.match(r'^(\d+)\.\s+(.+)$', line.strip())
            if match:
                # Si ya teníamos un cliente, guardarlo
                if current_customer:
                    customers.append(current_customer)
                
                # Iniciar nuevo cliente
                current_customer = {
                    'num': match.group(1),
                    'nombre': match.group(2),
                    'email': '',
                    'telefono': '',
                    'ciudad': ''
                }
            elif 'Email:' in line or 'Tel:' in line or 'Ciudad:' in line:
                # Extraer detalles
                parts = line.strip().split('|')
                for part in parts:
                    if 'Email:' in part:
                        current_customer['email'] = part.split('Email:')[1].strip()
                    if 'Tel:' in part:
                        current_customer['telefono'] = part.split('Tel:')[1].strip()
                    if 'Ciudad:' in part:
                        current_customer['ciudad'] = part.split('Ciudad:')[1].strip()
        
        # Agregar el último cliente
        if current_customer:
            customers.append(current_customer)
        
        if not customers:
            return previous_answer
        
        # Crear tabla
        table = "╔═══════════════════════════════════════════════════════════════════════════════════════════════════════════════╗\n"
        table += "║                                          LISTA DE CLIENTES                                                    ║\n"
        table += "╠════╦══════════════════════════════╦════════════════════════════════╦══════════════════╦═══════════════════════╣\n"
        table += "║ N° ║ NOMBRE                       ║ EMAIL                          ║ TELÉFONO         ║ CIUDAD                ║\n"
        table += "╠════╬══════════════════════════════╬════════════════════════════════╬══════════════════╬═══════════════════════╣\n"
        
        for customer in customers:
            nombre = customer['nombre'][:28].ljust(28)
            email = customer['email'][:30].ljust(30)
            telefono = customer['telefono'][:16].ljust(16)
            ciudad = customer['ciudad'][:21].ljust(21)
            num = customer['num'].rjust(2)
            
            table += f"║ {num} ║ {nombre} ║ {email} ║ {telefono} ║ {ciudad} ║\n"
        
        table += "╚════╩══════════════════════════════╩════════════════════════════════╩══════════════════╩═══════════════════════╝\n"
        table += f"\nTotal de clientes mostrados: {len(customers)}"
        
        return table
    
    def _format_products_table(self, previous_answer):
        """Formatea lista de productos en tabla"""
        lines = previous_answer.split('\n')
        
        products = []
        current_product = {}
        
        for line in lines:
            match = re.match(r'^(\d+)\.\s+(.+)$', line.strip())
            if match:
                if current_product:
                    products.append(current_product)
                
                current_product = {
                    'num': match.group(1),
                    'nombre': match.group(2),
                    'codigo': '',
                    'precio': ''
                }
            elif 'Código:' in line:
                current_product['codigo'] = line.split('Código:')[1].strip()
            elif 'Precio:' in line:
                current_product['precio'] = line.split('Precio:')[1].strip()
        
        if current_product:
            products.append(current_product)
        
        if not products:
            return previous_answer
        
        # Crear tabla
        table = "╔═══════════════════════════════════════════════════════════════════════════════╗\n"
        table += "║                            LISTA DE PRODUCTOS                                 ║\n"
        table += "╠════╦══════════════════════════════════════════╦═══════════════╦═══════════════╣\n"
        table += "║ N° ║ NOMBRE                                   ║ CÓDIGO        ║ PRECIO        ║\n"
        table += "╠════╬══════════════════════════════════════════╬═══════════════╬═══════════════╣\n"
        
        for product in products:
            nombre = product['nombre'][:42].ljust(42)
            codigo = product['codigo'][:13].ljust(13)
            precio = product['precio'][:13].ljust(13)
            num = product['num'].rjust(2)
            
            table += f"║ {num} ║ {nombre} ║ {codigo} ║ {precio} ║\n"
        
        table += "╚════╩══════════════════════════════════════════╩═══════════════╩═══════════════╝\n"
        table += f"\nTotal de productos mostrados: {len(products)}"
        
        return table
    
    def _format_top_customers_table(self, previous_answer):
        """Formatea top clientes en tabla"""
        lines = previous_answer.split('\n')
        
        customers = []
        current_customer = {}
        
        for line in lines:
            match = re.match(r'^(\d+)\.\s+(.+)$', line.strip())
            if match:
                if current_customer:
                    customers.append(current_customer)
                
                current_customer = {
                    'num': match.group(1),
                    'nombre': match.group(2),
                    'compras': '',
                    'total': ''
                }
            elif 'Compras:' in line:
                current_customer['compras'] = line.split('Compras:')[1].strip()
            elif 'Total:' in line:
                current_customer['total'] = line.split('Total:')[1].strip()
        
        if current_customer:
            customers.append(current_customer)
        
        if not customers:
            return previous_answer
        
        # Crear tabla
        table = "╔═══════════════════════════════════════════════════════════════════════╗\n"
        table += "║                        TOP CLIENTES                                   ║\n"
        table += "╠════╦══════════════════════════════════════╦══════════╦═══════════════╣\n"
        table += "║ N° ║ NOMBRE                               ║ COMPRAS  ║ TOTAL         ║\n"
        table += "╠════╬══════════════════════════════════════╬══════════╬═══════════════╣\n"
        
        for customer in customers:
            nombre = customer['nombre'][:38].ljust(38)
            compras = customer['compras'][:8].ljust(8)
            total = customer['total'][:13].ljust(13)
            num = customer['num'].rjust(2)
            
            table += f"║ {num} ║ {nombre} ║ {compras} ║ {total} ║\n"
        
        table += "╚════╩══════════════════════════════════════╩══════════╩═══════════════╝\n"
        
        return table

    def _generate_answer(self, question, query_type):
        """
        Genera una respuesta basándose en el tipo de consulta.
        Usa Groq API si está activo, de lo contrario usa el método tradicional.
        """
        try:
            # Verificar si se debe usar Groq
            if self._should_use_groq():
                _logger.info("Usando Groq API para generar respuesta")
                return self._generate_answer_with_groq(question, query_type)
            else:
                _logger.info("Usando método tradicional para generar respuesta")
                return self._generate_answer_traditional(question, query_type)
        except Exception as e:
            _logger.error(f"Error generating answer: {str(e)}")
            # Fallback al método tradicional en caso de error
            try:
                return self._generate_answer_traditional(question, query_type)
            except:
                return "Disculpe, encontré un error al procesar su consulta. Por favor intente reformularla o contacte al administrador del sistema."

    def _extract_period(self, question):
        """Extrae el periodo de tiempo de la pregunta"""
        question_lower = question.lower()
        today = fields.Date.today()
        
        if 'hoy' in question_lower or 'día' in question_lower:
            return today, today
        elif 'ayer' in question_lower:
            yesterday = today - timedelta(days=1)
            return yesterday, yesterday
        elif 'semana' in question_lower:
            if 'pasada' in question_lower or 'anterior' in question_lower:
                end_date = today - timedelta(days=today.weekday() + 1)
                start_date = end_date - timedelta(days=6)
            else:
                start_date = today - timedelta(days=today.weekday())
                end_date = today
            return start_date, end_date
        elif 'mes' in question_lower:
            if 'pasado' in question_lower or 'anterior' in question_lower:
                first_day = (today.replace(day=1) - timedelta(days=1)).replace(day=1)
                last_day = today.replace(day=1) - timedelta(days=1)
            else:
                first_day = today.replace(day=1)
                last_day = today
            return first_day, last_day
        elif 'año' in question_lower:
            if 'pasado' in question_lower or 'anterior' in question_lower:
                start_date = datetime(today.year - 1, 1, 1).date()
                end_date = datetime(today.year - 1, 12, 31).date()
            else:
                start_date = datetime(today.year, 1, 1).date()
                end_date = today
            return start_date, end_date
        else:
            # Por defecto, últimos 30 días
            return today - timedelta(days=30), today

    def _query_sales(self, question):
        """Consultas relacionadas con ventas"""
        start_date, end_date = self._extract_period(question)
        
        domain = [
            ('state', 'in', ['sale', 'done']),
            ('date_order', '>=', start_date),
            ('date_order', '<=', end_date)
        ]
        
        sales = self.env['sale.order'].search(domain)
        
        if not sales:
            return f"No se encontraron ventas entre {start_date.strftime('%d/%m/%Y')} y {end_date.strftime('%d/%m/%Y')}."
        
        total_sales = sum(sales.mapped('amount_total'))
        avg_sale = total_sales / len(sales) if sales else 0
        
        # Información adicional
        top_customer = sales.mapped('partner_id').sorted(
            key=lambda p: sum(sales.filtered(lambda s: s.partner_id == p).mapped('amount_total')),
            reverse=True
        )[:1]
        
        response = f"Reporte de ventas del {start_date.strftime('%d/%m/%Y')} al {end_date.strftime('%d/%m/%Y')}:\n\n"
        response += f"• Total de órdenes: {len(sales)}\n"
        response += f"• Monto total: ${total_sales:,.2f}\n"
        response += f"• Promedio por orden: ${avg_sale:,.2f}\n"
        
        if top_customer:
            response += f"• Mejor cliente: {top_customer.name}"
        
        return response

    def _query_invoices(self, question):
        """Consultas relacionadas con facturación"""
        question_lower = question.lower()
        
        # Determinar si busca pendientes o pagadas
        if 'pendiente' in question_lower or 'pagar' in question_lower or 'cobrar' in question_lower:
            domain = [('move_type', '=', 'out_invoice'), ('payment_state', 'in', ['not_paid', 'partial'])]
            status = "pendientes de pago"
        elif 'pagada' in question_lower or 'cobrada' in question_lower:
            domain = [('move_type', '=', 'out_invoice'), ('payment_state', '=', 'paid')]
            status = "pagadas"
        else:
            domain = [('move_type', '=', 'out_invoice'), ('state', '=', 'posted')]
            status = "emitidas"
        
        # Agregar filtro de fecha
        start_date, end_date = self._extract_period(question)
        domain.extend([
            ('invoice_date', '>=', start_date),
            ('invoice_date', '<=', end_date)
        ])
        
        invoices = self.env['account.move'].search(domain)
        
        if not invoices:
            return f"No se encontraron facturas {status} en el periodo consultado."
        
        total_amount = sum(invoices.mapped('amount_total'))
        total_residual = sum(invoices.mapped('amount_residual'))
        
        response = f"Facturas {status} del {start_date.strftime('%d/%m/%Y')} al {end_date.strftime('%d/%m/%Y')}:\n\n"
        response += f"• Cantidad de facturas: {len(invoices)}\n"
        response += f"• Monto total: ${total_amount:,.2f}\n"
        
        if total_residual > 0:
            response += f"• Saldo pendiente: ${total_residual:,.2f}"
        
        return response

    def _query_inventory(self, question):
        """Consultas relacionadas con inventario"""
        question_lower = question.lower()
        
        # Buscar productos almacenables
        domain = [('is_storable', '=', True)]
        
        # Buscar productos específicos si se mencionan
        product_match = re.search(r'producto\s+([a-zA-Z0-9\s]+)', question_lower)
        if product_match:
            product_name = product_match.group(1).strip()
            domain.append(('name', 'ilike', product_name))
        
        products = self.env['product.product'].search(domain)
        
        if not products:
            return "No se encontraron productos almacenables en el sistema."
        
        # Calcular stock
        total_products = len(products)
        products_with_stock = products.filtered(lambda p: p.qty_available > 0)
        products_low_stock = products.filtered(lambda p: 0 < p.qty_available < 10)
        products_no_stock = products.filtered(lambda p: p.qty_available <= 0)
        
        total_value = sum(products.mapped(lambda p: p.qty_available * p.standard_price))
        
        response = "Estado del inventario:\n\n"
        response += f"• Total de productos: {total_products}\n"
        response += f"• Con stock disponible: {len(products_with_stock)}\n"
        response += f"• Stock bajo (<10 unidades): {len(products_low_stock)}\n"
        response += f"• Sin stock: {len(products_no_stock)}\n"
        response += f"• Valor total del inventario: ${total_value:,.2f}"
        
        if products_low_stock and len(products_low_stock) <= 5:
            response += "\n\nProductos con stock bajo:\n"
            for product in products_low_stock:
                response += f"• {product.name}: {product.qty_available:.0f} unidades\n"
        
        return response

    def _query_customers(self, question):
        """Consultas relacionadas con clientes"""
        question_lower = question.lower()
        intent = self._detect_intent(question)
        
        # Buscar clientes
        customers = self.env['res.partner'].search([('customer_rank', '>', 0)])
        
        if not customers:
            return "No se encontraron clientes registrados en el sistema."
        
        total_customers = len(customers)
        
        # Si pregunta por los mejores clientes
        if intent == 'top' or any(word in question_lower for word in ['mejor', 'top', 'principal']):
            start_date, end_date = self._extract_period(question)
            
            sales = self.env['sale.order'].search([
                ('state', 'in', ['sale', 'done']),
                ('date_order', '>=', start_date),
                ('date_order', '<=', end_date)
            ])
            
            # Agrupar por cliente
            customer_sales = {}
            for sale in sales:
                if sale.partner_id.id not in customer_sales:
                    customer_sales[sale.partner_id.id] = {
                        'name': sale.partner_id.name,
                        'email': sale.partner_id.email or 'Sin email',
                        'phone': sale.partner_id.phone or 'Sin teléfono',
                        'total': 0,
                        'count': 0
                    }
                customer_sales[sale.partner_id.id]['total'] += sale.amount_total
                customer_sales[sale.partner_id.id]['count'] += 1
            
            # Ordenar por total
            top_customers = sorted(customer_sales.items(), key=lambda x: x[1]['total'], reverse=True)[:5]
            
            if not top_customers:
                return "No hay datos de ventas de clientes en el periodo consultado."
            
            response = f"Top 5 clientes del {start_date.strftime('%d/%m/%Y')} al {end_date.strftime('%d/%m/%Y')}:\n\n"
            for idx, (customer_id, data) in enumerate(top_customers, 1):
                response += f"{idx}. {data['name']}\n"
                response += f"   • Compras: {data['count']}\n"
                response += f"   • Total: ${data['total']:,.2f}\n\n"
            
            return response
        
        # Si pregunta por lista/nombres de clientes
        elif intent == 'list' or any(word in question_lower for word in ['nombre', 'lista', 'cuáles', 'dame', 'mostrar', 'ver']):
            # Limitar a primeros 20 clientes para no saturar
            customers_to_show = customers[:20]
            
            response = f"Lista de clientes (mostrando {len(customers_to_show)} de {total_customers}):\n\n"
            
            for idx, customer in enumerate(customers_to_show, 1):
                response += f"{idx}. {customer.name}\n"
                
                # Agregar información adicional si está disponible
                details = []
                if customer.email:
                    details.append(f"Email: {customer.email}")
                if customer.phone:
                    details.append(f"Tel: {customer.phone}")
                if customer.city:
                    details.append(f"Ciudad: {customer.city}")
                
                if details:
                    response += f"   {' | '.join(details)}\n"
                response += "\n"
            
            if total_customers > 20:
                response += f"\n(Se muestran solo los primeros 20 de {total_customers} clientes)"
            
            return response
        
        # Si pregunta por detalles
        elif intent == 'detail':
            # Calcular algunas estadísticas
            customers_with_email = customers.filtered(lambda c: c.email)
            customers_with_phone = customers.filtered(lambda c: c.phone)
            
            response = f"Detalles de clientes:\n\n"
            response += f"• Total de clientes: {total_customers}\n"
            response += f"• Con email: {len(customers_with_email)}\n"
            response += f"• Con teléfono: {len(customers_with_phone)}\n"
            
            return response
        
        # Si solo pregunta cuántos (intent count o general)
        else:
            return f"Total de clientes registrados: {total_customers}\n\n¿Desea ver la lista de nombres o información de los mejores clientes?"

    def _query_products(self, question):
        """Consultas relacionadas con productos"""
        question_lower = question.lower()
        intent = self._detect_intent(question)
        
        products = self.env['product.product'].search([('sale_ok', '=', True)])
        
        if not products:
            return "No se encontraron productos en el sistema."
        
        # Si pregunta por productos más vendidos
        if intent == 'top' or any(word in question_lower for word in ['vendido', 'popular', 'mejor']):
            start_date, end_date = self._extract_period(question)
            
            sale_lines = self.env['sale.order.line'].search([
                ('order_id.state', 'in', ['sale', 'done']),
                ('order_id.date_order', '>=', start_date),
                ('order_id.date_order', '<=', end_date)
            ])
            
            product_sales = {}
            for line in sale_lines:
                if line.product_id.id not in product_sales:
                    product_sales[line.product_id.id] = {
                        'name': line.product_id.name,
                        'qty': 0,
                        'amount': 0
                    }
                product_sales[line.product_id.id]['qty'] += line.product_uom_qty
                product_sales[line.product_id.id]['amount'] += line.price_subtotal
            
            top_products = sorted(product_sales.items(), key=lambda x: x[1]['qty'], reverse=True)[:10]
            
            if not top_products:
                return f"No hay datos de ventas de productos en el periodo del {start_date.strftime('%d/%m/%Y')} al {end_date.strftime('%d/%m/%Y')}."
            
            response = f"Top 10 productos más vendidos del {start_date.strftime('%d/%m/%Y')} al {end_date.strftime('%d/%m/%Y')}:\n\n"
            for idx, (product_id, data) in enumerate(top_products, 1):
                response += f"{idx}. {data['name']}\n"
                response += f"   • Cantidad: {data['qty']:.0f} unidades\n"
                response += f"   • Monto: ${data['amount']:,.2f}\n\n"
            
            return response
        
        # Si pregunta por lista de productos
        elif intent == 'list':
            products_to_show = products[:20]
            
            response = f"Lista de productos (mostrando {len(products_to_show)} de {len(products)}):\n\n"
            
            for idx, product in enumerate(products_to_show, 1):
                response += f"{idx}. {product.name}\n"
                if product.default_code:
                    response += f"   Código: {product.default_code}\n"
                response += f"   Precio: ${product.list_price:,.2f}\n\n"
            
            if len(products) > 20:
                response += f"\n(Se muestran solo los primeros 20 de {len(products)} productos)"
            
            return response
        
        # Información general
        else:
            response = f"Información de productos:\n\n"
            response += f"• Total de productos: {len(products)}\n"
            
            # Calcular productos con/sin stock
            products_with_stock = products.filtered(lambda p: p.qty_available > 0)
            response += f"• Con stock disponible: {len(products_with_stock)}\n"
            
            avg_price = sum(products.mapped('list_price')) / len(products) if products else 0
            response += f"• Precio promedio: ${avg_price:,.2f}\n"
            
            return response

    def _general_query(self, question):
        """Respuesta para consultas generales"""
        question_lower = question.lower()
        question_normalized = self._normalize_text(question_lower)
        
        # Saludos
        if any(word in question_normalized for word in ['hola', 'buenos dias', 'buenas tardes', 'buenas noches', 'saludos', 'hey', 'buenas']):
            return "¡Hola! ¿En qué puedo ayudarle hoy? Puede consultarme sobre ventas, inventario, facturación, clientes o productos."
        
        # Ayuda
        if any(word in question_normalized for word in ['ayuda', 'que puedes hacer', 'como funciona', 'opciones', 'comandos']):
            return ("Puedo ayudarle con las siguientes consultas:\n\n"
                   "📊 Ventas: órdenes de venta, reportes por periodo\n"
                   "💰 Facturas: facturas emitidas, pendientes, pagadas\n"
                   "📦 Inventario: stock disponible, productos con stock bajo\n"
                   "👥 Clientes: lista de clientes, mejores clientes, estadísticas\n"
                   "🛍️ Productos: productos más vendidos, listado, información\n\n"
                   "Ejemplos de consultas:\n"
                   "• ¿Cuáles fueron las ventas del mes pasado?\n"
                   "• Dame los nombres de mis clientes\n"
                   "• ¿Cuántas facturas pendientes tengo?\n"
                   "• ¿Qué productos tienen stock bajo?\n"
                   "• Muéstrame los mejores clientes\n"
                   "• Lista de productos más vendidos\n\n"
                   "💡 Tip: Después de recibir una lista, puede pedirme 'ponlo en una tabla' para un mejor formato.")
        
        # Agradecimiento
        if any(word in question_normalized for word in ['gracias', 'graciasgracias', 'muchas gracias', 'te agradezco', 'excelente']):
            return "¡De nada! Estoy aquí para ayudarle. ¿Necesita algo más?"
        
        # Despedida
        if any(word in question_normalized for word in ['adios', 'hasta luego', 'nos vemos', 'chao', 'bye']):
            return "¡Hasta luego! Que tenga un excelente día."
        
        # Si no entiende la consulta
        return ("Disculpe, no logré entender su consulta.\n\n"
                "Puedo ayudarle con información sobre:\n"
                "• Ventas\n"
                "• Facturas\n"
                "• Inventario\n"
                "• Clientes\n"
                "• Productos\n\n"
                "Por favor reformule su consulta o escriba 'ayuda' para ver ejemplos.")
    
    # ========== MÉTODOS DE INTEGRACIÓN CON GROQ API ========== #
    
    def _should_use_groq(self):
        """Determina si se debe usar Groq para generar la respuesta"""
        try:
            groq_service = self.env['chatbot.groq.service'].get_active_service()
            return groq_service and groq_service.is_active
        except Exception as e:
            _logger.warning(f"No se pudo verificar el servicio de Groq: {str(e)}")
            return False
    
    def _extract_data_for_context(self, question, query_type):
        """
        Extrae datos relevantes de Odoo para proporcionar contexto a Groq
        
        Args:
            question: Pregunta del usuario
            query_type: Tipo de consulta detectada
        
        Returns:
            str: Datos formateados como contexto para Groq
        """
        context_data = ""
        
        try:
            if query_type == 'sales':
                start_date, end_date = self._extract_period(question)
                sales = self.env['sale.order'].search([
                    ('state', 'in', ['sale', 'done']),
                    ('date_order', '>=', start_date),
                    ('date_order', '<=', end_date)
                ], limit=100)
                
                if sales:
                    context_data += f"Periodo consultado: {start_date.strftime('%d/%m/%Y')} al {end_date.strftime('%d/%m/%Y')}\n"
                    context_data += f"Total de órdenes de venta: {len(sales)}\n"
                    context_data += f"Monto total: ${sum(sales.mapped('amount_total')):,.2f}\n"
                    context_data += f"Promedio por orden: ${sum(sales.mapped('amount_total'))/len(sales):,.2f}\n\n"
                    
                    # Top clientes en el periodo
                    customer_sales = {}
                    for sale in sales:
                        if sale.partner_id.id not in customer_sales:
                            customer_sales[sale.partner_id.id] = {
                                'name': sale.partner_id.name,
                                'total': 0,
                                'count': 0
                            }
                        customer_sales[sale.partner_id.id]['total'] += sale.amount_total
                        customer_sales[sale.partner_id.id]['count'] += 1
                    
                    top_customers = sorted(customer_sales.items(), key=lambda x: x[1]['total'], reverse=True)[:5]
                    context_data += "Top 5 clientes:\n"
                    for idx, (cust_id, data) in enumerate(top_customers, 1):
                        context_data += f"  {idx}. {data['name']}: {data['count']} órdenes, ${data['total']:,.2f}\n"
                    
            elif query_type == 'invoice':
                start_date, end_date = self._extract_period(question)
                question_lower = question.lower()
                
                if 'pendiente' in question_lower:
                    invoices = self.env['account.move'].search([
                        ('move_type', '=', 'out_invoice'),
                        ('payment_state', 'in', ['not_paid', 'partial']),
                        ('invoice_date', '>=', start_date),
                        ('invoice_date', '<=', end_date)
                    ], limit=100)
                    status = "pendientes"
                else:
                    invoices = self.env['account.move'].search([
                        ('move_type', '=', 'out_invoice'),
                        ('state', '=', 'posted'),
                        ('invoice_date', '>=', start_date),
                        ('invoice_date', '<=', end_date)
                    ], limit=100)
                    status = "emitidas"
                
                if invoices:
                    context_data += f"Periodo consultado: {start_date.strftime('%d/%m/%Y')} al {end_date.strftime('%d/%m/%Y')}\n"
                    context_data += f"Total de facturas {status}: {len(invoices)}\n"
                    context_data += f"Monto total: ${sum(invoices.mapped('amount_total')):,.2f}\n"
                    if sum(invoices.mapped('amount_residual')) > 0:
                        context_data += f"Saldo pendiente: ${sum(invoices.mapped('amount_residual')):,.2f}\n"
                    
            elif query_type == 'customer':
                customers = self.env['res.partner'].search([('customer_rank', '>', 0)], limit=50)
                
                if customers:
                    context_data += f"Total de clientes registrados: {len(customers)}\n"
                    context_data += f"Clientes con email: {len(customers.filtered(lambda c: c.email))}\n"
                    context_data += f"Clientes con teléfono: {len(customers.filtered(lambda c: c.phone))}\n\n"
                    
                    # Si pregunta por mejores clientes
                    if any(word in question.lower() for word in ['mejor', 'top', 'principal']):
                        start_date, end_date = self._extract_period(question)
                        sales = self.env['sale.order'].search([
                            ('state', 'in', ['sale', 'done']),
                            ('date_order', '>=', start_date),
                            ('date_order', '<=', end_date)
                        ])
                        
                        customer_sales = {}
                        for sale in sales:
                            if sale.partner_id.id not in customer_sales:
                                customer_sales[sale.partner_id.id] = {
                                    'name': sale.partner_id.name,
                                    'total': 0,
                                    'count': 0
                                }
                            customer_sales[sale.partner_id.id]['total'] += sale.amount_total
                            customer_sales[sale.partner_id.id]['count'] += 1
                        
                        top_customers = sorted(customer_sales.items(), key=lambda x: x[1]['total'], reverse=True)[:10]
                        context_data += "Top 10 clientes por ventas:\n"
                        for idx, (cust_id, data) in enumerate(top_customers, 1):
                            context_data += f"  {idx}. {data['name']}: {data['count']} compras, ${data['total']:,.2f}\n"
                    else:
                        # Lista de clientes
                        context_data += "Primeros 20 clientes:\n"
                        for idx, customer in enumerate(customers[:20], 1):
                            context_data += f"  {idx}. {customer.name}"
                            if customer.email:
                                context_data += f" | Email: {customer.email}"
                            if customer.phone:
                                context_data += f" | Tel: {customer.phone}"
                            context_data += "\n"
                    
            elif query_type == 'product':
                products = self.env['product.product'].search([('sale_ok', '=', True)], limit=50)
                
                if products:
                    context_data += f"Total de productos: {len(products)}\n"
                    context_data += f"Productos con stock: {len(products.filtered(lambda p: p.qty_available > 0))}\n\n"
                    
                    # Si pregunta por más vendidos
                    if any(word in question.lower() for word in ['vendido', 'popular', 'mejor', 'top']):
                        start_date, end_date = self._extract_period(question)
                        sale_lines = self.env['sale.order.line'].search([
                            ('order_id.state', 'in', ['sale', 'done']),
                            ('order_id.date_order', '>=', start_date),
                            ('order_id.date_order', '<=', end_date)
                        ])
                        
                        product_sales = {}
                        for line in sale_lines:
                            if line.product_id.id not in product_sales:
                                product_sales[line.product_id.id] = {
                                    'name': line.product_id.name,
                                    'qty': 0,
                                    'amount': 0
                                }
                            product_sales[line.product_id.id]['qty'] += line.product_uom_qty
                            product_sales[line.product_id.id]['amount'] += line.price_subtotal
                        
                        top_products = sorted(product_sales.items(), key=lambda x: x[1]['qty'], reverse=True)[:10]
                        context_data += "Top 10 productos más vendidos:\n"
                        for idx, (prod_id, data) in enumerate(top_products, 1):
                            context_data += f"  {idx}. {data['name']}: {data['qty']:.0f} unidades, ${data['amount']:,.2f}\n"
                    else:
                        # Lista de productos
                        context_data += "Primeros 20 productos:\n"
                        for idx, product in enumerate(products[:20], 1):
                            context_data += f"  {idx}. {product.name} - ${product.list_price:,.2f}"
                            if product.default_code:
                                context_data += f" (Código: {product.default_code})"
                            context_data += "\n"
                    
            elif query_type == 'inventory':
                products = self.env['product.product'].search([('is_storable', '=', True)], limit=50)
                
                if products:
                    context_data += f"Total de productos almacenables: {len(products)}\n"
                    context_data += f"Con stock disponible: {len(products.filtered(lambda p: p.qty_available > 0))}\n"
                    context_data += f"Stock bajo (<10 unidades): {len(products.filtered(lambda p: 0 < p.qty_available < 10))}\n"
                    context_data += f"Sin stock: {len(products.filtered(lambda p: p.qty_available <= 0))}\n\n"
                    
                    # Productos con stock bajo
                    low_stock = products.filtered(lambda p: 0 < p.qty_available < 10)
                    if low_stock:
                        context_data += "Productos con stock bajo:\n"
                        for product in low_stock[:10]:
                            context_data += f"  • {product.name}: {product.qty_available:.0f} unidades\n"
                
        except Exception as e:
            _logger.error(f"Error extrayendo datos para contexto: {str(e)}")
            context_data = "No se pudo extraer información detallada de la base de datos."
        
        return context_data
    
    def _generate_answer_with_groq(self, question, query_type):
        """
        Genera una respuesta usando Groq API con contexto de datos de Odoo
        
        Args:
            question: Pregunta del usuario
            query_type: Tipo de consulta
        
        Returns:
            str: Respuesta generada por Groq
        """
        try:
            groq_service = self.env['chatbot.groq.service'].get_active_service()
            
            if not groq_service or not groq_service.is_active:
                # Fallback al método tradicional
                return self._generate_answer_traditional(question, query_type)
            
            # Extraer datos de contexto
            context_data = self._extract_data_for_context(question, query_type)
            
            # Mensaje de sistema personalizado para el chatbot empresarial
            system_message = """Eres un asistente virtual experto en sistemas ERP Odoo para la empresa.
Tu tarea es responder preguntas sobre ventas, clientes, productos, inventario y facturación de manera clara y profesional.

INSTRUCCIONES IMPORTANTES:
1. Usa los datos de contexto proporcionados para generar respuestas precisas y detalladas
2. Presenta la información de manera organizada y fácil de leer
3. Usa tablas ASCII cuando sea apropiado para presentar listas
4. Incluye totales, promedios y resúmenes cuando sea relevante
5. Mantén un tono profesional pero amigable
6. Si los datos de contexto están vacíos o son insuficientes, indícalo claramente
7. Usa emojis ocasionalmente para hacer la respuesta más amigable (📊 💰 📦 👥 🛍️)

Formato de respuesta preferido:
- Para listas de clientes/productos: usar tablas ASCII con bordes
- Para estadísticas: usar viñetas con emojis
- Para resúmenes: párrafos cortos y claros"""
            
            # Generar respuesta con Groq
            response = groq_service.generate_response(
                prompt=question,
                system_message=system_message,
                context_data=context_data
            )
            
            return response
            
        except Exception as e:
            _logger.error(f"Error generando respuesta con Groq: {str(e)}")
            # Fallback al método tradicional
            return self._generate_answer_traditional(question, query_type)
    
    def _generate_answer_traditional(self, question, query_type):
        """
        Método tradicional de generar respuestas (renombrado para claridad)
        Este es el método original que usa lógica de programación
        """
        if query_type == 'sales':
            return self._query_sales(question)
        elif query_type == 'invoice':
            return self._query_invoices(question)
        elif query_type == 'inventory':
            return self._query_inventory(question)
        elif query_type == 'customer':
            return self._query_customers(question)
        elif query_type == 'product':
            return self._query_products(question)
        else:
            return self._general_query(question)
