# -*- coding: utf-8 -*-

from odoo import models, fields, api


class ChatbotConversation(models.Model):
    _name = 'chatbot.conversation'
    _description = 'Conversación del Chatbot'
    _order = 'create_date desc'

    name = fields.Char(string='Título', compute='_compute_name', store=True)
    user_id = fields.Many2one('res.users', string='Usuario', default=lambda self: self.env.user, required=True)
    query_ids = fields.One2many('chatbot.query', 'conversation_id', string='Consultas')
    state = fields.Selection([
        ('active', 'Activa'),
        ('closed', 'Cerrada')
    ], string='Estado', default='active')
    query_count = fields.Integer(string='Número de Consultas', compute='_compute_query_count')

    @api.depends('query_ids')
    def _compute_query_count(self):
        for record in self:
            record.query_count = len(record.query_ids)

    @api.depends('create_date', 'query_ids')
    def _compute_name(self):
        for record in self:
            if record.query_ids:
                first_query = record.query_ids.sorted('create_date')[0]
                record.name = first_query.question[:50] if first_query.question else 'Conversación sin título'
            else:
                record.name = f'Conversación {record.create_date.strftime("%d/%m/%Y %H:%M") if record.create_date else ""}'
