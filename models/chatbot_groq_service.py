# -*- coding: utf-8 -*-

from odoo import models, fields, api
import logging
import os

_logger = logging.getLogger(__name__)

try:
    from groq import Groq
    GROQ_AVAILABLE = True
except ImportError:
    GROQ_AVAILABLE = False
    _logger.warning("Groq library not installed. Run: pip install groq")


class ChatbotGroqService(models.Model):
    _name = 'chatbot.groq.service'
    _description = 'Servicio de Groq API para Chatbot'

    name = fields.Char(string='Nombre', default='Groq Service', readonly=True)
    api_key = fields.Char(string='API Key de Groq', help='Clave API de Groq. Obtén una en https://console.groq.com')
    model_name = fields.Selection([
        ('llama-3.3-70b-versatile', 'Llama 3.3 70B Versatile'),
        ('llama-3.1-70b-versatile', 'Llama 3.1 70B Versatile'),
        ('llama-3.1-8b-instant', 'Llama 3.1 8B Instant'),
        ('mixtral-8x7b-32768', 'Mixtral 8x7B'),
        ('gemma2-9b-it', 'Gemma 2 9B IT'),
    ], string='Modelo', default='llama-3.3-70b-versatile', required=True,
       help='Modelo de Groq a utilizar. Llama 3.3 70B es el más potente y recomendado.')
    temperature = fields.Float(string='Temperature', default=0.7, help='Controla la creatividad (0-2). Valores más altos = más creativo.')
    max_tokens = fields.Integer(string='Max Tokens', default=1024, help='Máximo de tokens en la respuesta.')
    is_active = fields.Boolean(string='Activo', default=True, help='Si está activo, usará Groq para generar respuestas.')
    
    @api.model
    def get_active_service(self):
        """Obtiene el servicio activo de Groq"""
        service = self.search([('is_active', '=', True)], limit=1)
        if not service:
            # Crear un servicio por defecto si no existe
            service = self.create({
                'name': 'Groq Service',
                'is_active': True,
                'model_name': 'llama-3.3-70b-versatile',
                'temperature': 0.7,
                'max_tokens': 1024
            })
        return service
    
    def _get_groq_client(self):
        """Obtiene el cliente de Groq configurado"""
        if not GROQ_AVAILABLE:
            raise Exception("La biblioteca Groq no está instalada. Ejecute: pip install groq")
        
        api_key = self.api_key or os.getenv('GROQ_API_KEY')
        
        if not api_key:
            raise Exception(
                "No se ha configurado la API Key de Groq. "
                "Configure el campo 'API Key de Groq' en el servicio o establezca la variable de entorno GROQ_API_KEY"
            )
        
        return Groq(api_key=api_key)
    
    def generate_response(self, prompt, system_message=None, context_data=None):
        """
        Genera una respuesta usando Groq API
        
        Args:
            prompt: La pregunta o prompt del usuario
            system_message: Mensaje de sistema para guiar al modelo (opcional)
            context_data: Datos de contexto adicionales (opcional)
        
        Returns:
            str: La respuesta generada por el modelo
        """
        self.ensure_one()
        
        if not self.is_active:
            raise Exception("El servicio de Groq no está activo")
        
        try:
            client = self._get_groq_client()
            
            # Construir mensajes
            messages = []
            
            # Mensaje de sistema por defecto si no se proporciona uno
            if not system_message:
                system_message = """Eres un asistente virtual experto en sistemas ERP Odoo. 
Tu tarea es ayudar a los usuarios a consultar información sobre ventas, clientes, productos, inventario y facturación.
Proporciona respuestas claras, precisas y bien estructuradas.
Si recibes datos de contexto, úsalos para generar respuestas más precisas."""
            
            messages.append({
                "role": "system",
                "content": system_message
            })
            
            # Agregar contexto si existe
            if context_data:
                context_prompt = f"Contexto de datos:\n{context_data}\n\nPregunta del usuario: {prompt}"
                messages.append({
                    "role": "user",
                    "content": context_prompt
                })
            else:
                messages.append({
                    "role": "user",
                    "content": prompt
                })
            
            # Llamar a Groq API
            _logger.info(f"Llamando a Groq API con modelo {self.model_name}")
            
            chat_completion = client.chat.completions.create(
                messages=messages,
                model=self.model_name,
                temperature=self.temperature,
                max_tokens=self.max_tokens,
                top_p=1,
                stream=False,
            )
            
            response = chat_completion.choices[0].message.content
            
            _logger.info(f"Respuesta de Groq recibida: {len(response)} caracteres")
            
            return response
            
        except Exception as e:
            _logger.error(f"Error al llamar a Groq API: {str(e)}")
            raise Exception(f"Error al generar respuesta con Groq: {str(e)}")
    
    def generate_sql_query(self, question, schema_info=None):
        """
        Genera una consulta SQL basada en una pregunta en lenguaje natural
        
        Args:
            question: Pregunta en lenguaje natural
            schema_info: Información del esquema de la base de datos (opcional)
        
        Returns:
            str: Consulta SQL generada
        """
        self.ensure_one()
        
        system_message = """Eres un experto en SQL y en el esquema de base de datos de Odoo.
Tu tarea es convertir preguntas en lenguaje natural a consultas SQL válidas para PostgreSQL.
Debes generar SOLO la consulta SQL, sin explicaciones adicionales.
Las tablas principales en Odoo son:
- sale_order: Órdenes de venta
- account_move: Facturas
- product_product: Productos
- res_partner: Clientes/Contactos
- stock_quant: Inventario

Responde SOLO con la consulta SQL, nada más."""

        if schema_info:
            prompt = f"Esquema de base de datos:\n{schema_info}\n\nPregunta: {question}\n\nGenera la consulta SQL:"
        else:
            prompt = f"Pregunta: {question}\n\nGenera la consulta SQL para Odoo/PostgreSQL:"
        
        return self.generate_response(prompt, system_message)
    
    def improve_response_format(self, raw_data, question):
        """
        Mejora el formato de una respuesta usando Groq
        
        Args:
            raw_data: Datos crudos a formatear
            question: Pregunta original del usuario
        
        Returns:
            str: Respuesta formateada y mejorada
        """
        self.ensure_one()
        
        system_message = """Eres un experto en presentación de datos.
Tu tarea es tomar datos crudos y presentarlos de manera clara, organizada y fácil de leer.
Usa formato de tabla ASCII cuando sea apropiado.
Usa listas numeradas o con viñetas cuando sea apropiado.
Incluye totales y resúmenes cuando sea relevante.
Mantén un tono profesional pero amigable."""
        
        prompt = f"""Pregunta original: {question}

Datos crudos:
{raw_data}

Formatea estos datos de manera clara y profesional para responder la pregunta del usuario."""
        
        return self.generate_response(prompt, system_message)
    
    def analyze_query_intent(self, question):
        """
        Analiza la intención de una consulta
        
        Args:
            question: Pregunta del usuario
        
        Returns:
            dict: Diccionario con tipo de consulta, entidad, acción, etc.
        """
        self.ensure_one()
        
        system_message = """Eres un experto en análisis de intenciones de consultas.
Analiza la pregunta del usuario y responde en formato JSON con:
{
    "tipo": "sales|invoice|inventory|customer|product|general",
    "accion": "list|count|detail|top|search",
    "periodo": "today|week|month|year|custom|none",
    "entidad": "nombre de la entidad principal"
}

Responde SOLO con el JSON, nada más."""
        
        response = self.generate_response(question, system_message)
        
        try:
            import json
            return json.loads(response)
        except:
            _logger.warning(f"No se pudo parsear la respuesta como JSON: {response}")
            return {
                "tipo": "general",
                "accion": "search",
                "periodo": "none",
                "entidad": "desconocido"
            }
