# -*- coding: utf-8 -*-

from odoo import http
from odoo.http import request
import json
import logging

_logger = logging.getLogger(__name__)


class ChatbotController(http.Controller):

    @http.route('/chatbot/conversation/create', type='json', auth='user', methods=['POST'])
    def create_conversation(self, **kwargs):
        """Crea una nueva conversación para el usuario actual"""
        try:
            conversation = request.env['chatbot.conversation'].create({
                'user_id': request.env.user.id,
                'state': 'active'
            })
            return {
                'success': True,
                'conversation_id': conversation.id
            }
        except Exception as e:
            _logger.error(f"Error creating conversation: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }

    @http.route('/chatbot/conversation/messages', type='json', auth='user', methods=['POST'])
    def get_conversation_messages(self, conversation_id, **kwargs):
        """Obtiene los mensajes de una conversación"""
        try:
            conversation = request.env['chatbot.conversation'].browse(conversation_id)
            if not conversation.exists():
                return {'success': False, 'error': 'Conversation not found'}
            
            messages = []
            for query in conversation.query_ids.sorted('create_date'):
                messages.append({
                    'id': query.id,
                    'question': query.question,
                    'answer': query.answer,
                    'query_type': query.query_type,
                    'processing_time': query.processing_time,
                    'create_date': query.create_date.strftime('%Y-%m-%d %H:%M:%S') if query.create_date else None
                })
            
            return {
                'success': True,
                'messages': messages
            }
        except Exception as e:
            _logger.error(f"Error getting messages: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }

    @http.route('/chatbot/query/process', type='json', auth='user', methods=['POST'])
    def process_query(self, question, conversation_id, **kwargs):
        """Procesa una consulta del usuario"""
        try:
            ChatbotQuery = request.env['chatbot.query']
            query = ChatbotQuery.process_query(question, conversation_id)
            
            return {
                'success': True,
                'query_id': query.id,
                'answer': query.answer,
                'query_type': query.query_type,
                'processing_time': query.processing_time
            }
        except Exception as e:
            _logger.error(f"Error processing query: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'answer': 'Lo siento, ocurrió un error al procesar su consulta. Por favor intente nuevamente.'
            }

    @http.route('/chatbot/conversation/close', type='json', auth='user', methods=['POST'])
    def close_conversation(self, conversation_id, **kwargs):
        """Cierra una conversación"""
        try:
            conversation = request.env['chatbot.conversation'].browse(conversation_id)
            if conversation.exists():
                conversation.write({'state': 'closed'})
                return {'success': True}
            return {'success': False, 'error': 'Conversation not found'}
        except Exception as e:
            _logger.error(f"Error closing conversation: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
