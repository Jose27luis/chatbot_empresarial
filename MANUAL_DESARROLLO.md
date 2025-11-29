# Manual de Desarrollo - Chatbot Empresarial

## 📋 Tabla de Contenidos

1. [Arquitectura del Sistema](#arquitectura-del-sistema)
2. [Estructura del Módulo](#estructura-del-módulo)
3. [Modelos (ORM)](#modelos-orm)
4. [Vistas y Templates](#vistas-y-templates)
5. [Controladores y API REST](#controladores-y-api-rest)
6. [Frontend (JavaScript)](#frontend-javascript)
7. [Integración con Groq API](#integración-con-groq-api)
8. [Procesamiento de Consultas](#procesamiento-de-consultas)
9. [Personalización y Extensión](#personalización-y-extensión)
10. [Testing y Depuración](#testing-y-depuración)

---

## 1. Arquitectura del Sistema

### Diagrama de Componentes

```
┌─────────────────────────────────────────────────────────────┐
│                        FRONTEND                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  chatbot_widget.js (Owl Component)                    │   │
│  │  - Interfaz de chat                                   │   │
│  │  - Gestión de conversaciones                          │   │
│  │  - Envío/recepción de mensajes                        │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                           ↕ HTTP/JSON
┌─────────────────────────────────────────────────────────────┐
│                    CONTROLADORES (API REST)                  │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  main.py                                              │   │
│  │  - /chatbot/conversation/create                       │   │
│  │  - /chatbot/conversation/messages                     │   │
│  │  - /chatbot/query/process                             │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                           ↕
┌─────────────────────────────────────────────────────────────┐
│                    MODELOS (ORM)                             │
│  ┌──────────────────┐  ┌──────────────────┐  ┌───────────┐ │
│  │ chatbot_         │  │ chatbot_query    │  │ chatbot_  │ │
│  │ conversation     │←─│                  │  │ groq_     │ │
│  │                  │  │ - Detecta tipo   │  │ service   │ │
│  │ - Historial      │  │ - Procesa query  │  │           │ │
│  │ - Usuario        │  │ - Genera resp.   │  │ - LLM API │ │
│  └──────────────────┘  └──────────────────┘  └───────────┘ │
└─────────────────────────────────────────────────────────────┘
                           ↕
┌─────────────────────────────────────────────────────────────┐
│                    SERVICIOS EXTERNOS                        │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Groq API (LLaMA 3.3, Mixtral, Gemma)               │   │
│  │  - Generación de respuestas                           │   │
│  │  - Análisis de intenciones                            │   │
│  │  - Generación de SQL                                  │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                           ↕
┌─────────────────────────────────────────────────────────────┐
│                    BASE DE DATOS (PostgreSQL)                │
│  - chatbot_conversation                                      │
│  - chatbot_query                                             │
│  - chatbot_groq_service                                      │
│  - sale_order, account_move, product_product, etc.          │
└─────────────────────────────────────────────────────────────┘
```

### Flujo de Procesamiento

```
Usuario → Widget JS → API REST → Modelo Query → Groq API → Respuesta → Usuario
                                      ↓
                                  Detección
                                      ↓
                                  SQL Query
                                      ↓
                                   Formateo
```

---

## 2. Estructura del Módulo

```
chatbot_empresarial/
├── __init__.py                      # Inicialización del módulo
├── __manifest__.py                  # Metadatos, dependencias, assets
│
├── models/                          # Lógica de negocio (Backend)
│   ├── __init__.py
│   ├── chatbot_conversation.py      # Modelo de conversaciones
│   ├── chatbot_query.py             # Procesamiento de consultas
│   └── chatbot_groq_service.py      # Integración Groq API
│
├── views/                           # Definición de vistas XML
│   ├── chatbot_views.xml            # Vistas conversación/query
│   ├── chatbot_groq_views.xml       # Vista configuración Groq
│   └── chatbot_menu.xml             # Menús principales
│
├── controllers/                     # Endpoints HTTP
│   ├── __init__.py
│   └── main.py                      # API REST
│
├── security/                        # Permisos y acceso
│   └── ir.model.access.csv          # Control acceso modelos
│
├── static/                          # Recursos frontend
│   └── src/
│       ├── js/
│       │   └── chatbot_widget.js    # Widget Owl
│       ├── css/
│       │   └── chatbot.css          # Estilos
│       ├── xml/
│       │   └── chatbot_templates.xml # Templates QWeb
│       └── description/
│           └── index.html           # Descripción módulo
│
└── scripts/                         # Utilidades
    ├── generate_demo_data.py
    └── run_demo_data.sh
```

---

## 3. Modelos (ORM)

### 3.1. chatbot_conversation.py

**Propósito:** Gestiona las conversaciones entre usuarios y el chatbot.

```python
from odoo import models, fields, api

class ChatbotConversation(models.Model):
    _name = 'chatbot.conversation'
    _description = 'Conversación del Chatbot'
    _order = 'create_date desc'

    # Campos
    user_id = fields.Many2one('res.users', string='Usuario', required=True, default=lambda self: self.env.user)
    name = fields.Char(string='Nombre', compute='_compute_name', store=True)
    state = fields.Selection([
        ('active', 'Activa'),
        ('closed', 'Cerrada')
    ], string='Estado', default='active')
    query_ids = fields.One2many('chatbot.query', 'conversation_id', string='Consultas')
    query_count = fields.Integer(string='Número de Consultas', compute='_compute_query_count')

    # Métodos
    @api.depends('query_ids')
    def _compute_query_count(self):
        for record in self:
            record.query_count = len(record.query_ids)

    @api.depends('create_date', 'user_id')
    def _compute_name(self):
        for record in self:
            if record.create_date:
                record.name = f"Conversación {record.user_id.name} - {record.create_date.strftime('%Y-%m-%d %H:%M')}"
```

**Campos Principales:**

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `user_id` | Many2one | Usuario propietario |
| `name` | Char | Nombre generado automáticamente |
| `state` | Selection | Estado (active/closed) |
| `query_ids` | One2many | Relación con consultas |
| `query_count` | Integer | Contador de consultas |

### 3.2. chatbot_query.py

**Propósito:** Procesa y almacena consultas individuales.

```python
from odoo import models, fields, api
import logging

_logger = logging.getLogger(__name__)

class ChatbotQuery(models.Model):
    _name = 'chatbot.query'
    _description = 'Consulta del Chatbot'
    _order = 'create_date desc'

    # Campos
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

    @api.model
    def process_query(self, question, conversation_id):
        """Procesa una consulta y retorna respuesta"""
        import time
        start_time = time.time()

        # Crear consulta
        query = self.create({
            'conversation_id': conversation_id,
            'question': question,
            'query_type': self._detect_query_type(question),
        })

        # Generar respuesta
        answer = self._generate_answer(question, query.query_type)

        # Actualizar
        query.write({
            'answer': answer,
            'processing_time': time.time() - start_time
        })

        return query

    def _detect_query_type(self, question):
        """Detecta el tipo de consulta"""
        # Implementación de detección
        ...

    def _generate_answer(self, question, query_type):
        """Genera respuesta usando Groq o reglas"""
        # Implementación de generación
        ...
```

**Métodos Principales:**

| Método | Descripción |
|--------|-------------|
| `process_query()` | Procesa consulta completa |
| `_detect_query_type()` | Detecta tipo de consulta |
| `_generate_answer()` | Genera respuesta |
| `_format_as_table()` | Formatea como tabla ASCII |
| `_is_reformat_request()` | Detecta solicitud de reformateo |

### 3.3. chatbot_groq_service.py

**Propósito:** Integración con Groq API.

```python
from odoo import models, fields, api
import logging
import os

_logger = logging.getLogger(__name__)

try:
    from groq import Groq
    GROQ_AVAILABLE = True
except ImportError:
    GROQ_AVAILABLE = False

class ChatbotGroqService(models.Model):
    _name = 'chatbot.groq.service'
    _description = 'Servicio de Groq API'

    # Campos
    name = fields.Char(string='Nombre', default='Groq Service', readonly=True)
    api_key = fields.Char(string='API Key de Groq')
    model_name = fields.Selection([
        ('llama-3.3-70b-versatile', 'Llama 3.3 70B Versatile'),
        ('llama-3.1-70b-versatile', 'Llama 3.1 70B Versatile'),
        ('llama-3.1-8b-instant', 'Llama 3.1 8B Instant'),
        ('mixtral-8x7b-32768', 'Mixtral 8x7B'),
        ('gemma2-9b-it', 'Gemma 2 9B IT'),
    ], string='Modelo', default='llama-3.3-70b-versatile', required=True)
    temperature = fields.Float(string='Temperature', default=0.7)
    max_tokens = fields.Integer(string='Max Tokens', default=1024)
    is_active = fields.Boolean(string='Activo', default=True)

    def generate_response(self, prompt, system_message=None, context_data=None):
        """Genera respuesta usando Groq API"""
        self.ensure_one()

        client = Groq(api_key=self.api_key or os.getenv('GROQ_API_KEY'))

        messages = []
        if system_message:
            messages.append({"role": "system", "content": system_message})

        messages.append({"role": "user", "content": prompt})

        response = client.chat.completions.create(
            messages=messages,
            model=self.model_name,
            temperature=self.temperature,
            max_tokens=self.max_tokens,
        )

        return response.choices[0].message.content
```

**Métodos Principales:**

| Método | Descripción |
|--------|-------------|
| `generate_response()` | Genera respuesta con LLM |
| `generate_sql_query()` | Convierte pregunta a SQL |
| `improve_response_format()` | Mejora formato respuesta |
| `analyze_query_intent()` | Analiza intención consulta |

---

## 4. Vistas y Templates

### 4.1. chatbot_views.xml

Define las vistas de formulario, lista y búsqueda:

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Vista de formulario de conversación -->
    <record id="view_chatbot_conversation_form" model="ir.ui.view">
        <field name="name">chatbot.conversation.form</field>
        <field name="model">chatbot.conversation</field>
        <field name="arch" type="xml">
            <form string="Conversación">
                <sheet>
                    <group>
                        <field name="user_id"/>
                        <field name="state"/>
                        <field name="create_date"/>
                    </group>
                    <notebook>
                        <page string="Consultas">
                            <field name="query_ids">
                                <tree>
                                    <field name="question"/>
                                    <field name="query_type"/>
                                    <field name="create_date"/>
                                </tree>
                            </field>
                        </page>
                    </notebook>
                </sheet>
            </form>
        </field>
    </record>

    <!-- Vista de lista -->
    <record id="view_chatbot_conversation_tree" model="ir.ui.view">
        <field name="name">chatbot.conversation.tree</field>
        <field name="model">chatbot.conversation</field>
        <field name="arch" type="xml">
            <tree string="Conversaciones">
                <field name="name"/>
                <field name="user_id"/>
                <field name="query_count"/>
                <field name="state"/>
                <field name="create_date"/>
            </tree>
        </field>
    </record>

    <!-- Acción de ventana -->
    <record id="action_chatbot_conversation" model="ir.actions.act_window">
        <field name="name">Conversaciones</field>
        <field name="res_model">chatbot.conversation</field>
        <field name="view_mode">tree,form</field>
    </record>
</odoo>
```

### 4.2. chatbot_templates.xml

Templates QWeb para el widget:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<templates xml:space="preserve">
    <t t-name="chatbot_empresarial.ChatWidget" owl="1">
        <div class="chatbot-container">
            <div class="chatbot-header">
                <h3>Chatbot Empresarial</h3>
                <button t-on-click="closeChat">×</button>
            </div>

            <div class="chatbot-messages" t-ref="messageContainer">
                <t t-foreach="messages" t-as="message" t-key="message.id">
                    <div t-att-class="'message ' + (message.type === 'user' ? 'user-message' : 'bot-message')">
                        <div class="message-content">
                            <t t-esc="message.text"/>
                        </div>
                        <div class="message-time">
                            <t t-esc="message.time"/>
                        </div>
                    </div>
                </t>
            </div>

            <div class="chatbot-input">
                <input
                    type="text"
                    t-model="inputText"
                    t-on-keypress="onKeyPress"
                    placeholder="Escribe tu pregunta..." />
                <button t-on-click="sendMessage">Enviar</button>
            </div>
        </div>
    </t>
</templates>
```

---

## 5. Controladores y API REST

### main.py

```python
from odoo import http
from odoo.http import request
import logging

_logger = logging.getLogger(__name__)

class ChatbotController(http.Controller):

    @http.route('/chatbot/conversation/create', type='json', auth='user', methods=['POST'])
    def create_conversation(self, **kwargs):
        """Crea una nueva conversación"""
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
            return {'success': False, 'error': str(e)}

    @http.route('/chatbot/conversation/messages', type='json', auth='user', methods=['POST'])
    def get_conversation_messages(self, conversation_id, **kwargs):
        """Obtiene mensajes de una conversación"""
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
                    'create_date': query.create_date.strftime('%Y-%m-%d %H:%M:%S')
                })

            return {'success': True, 'messages': messages}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    @http.route('/chatbot/query/process', type='json', auth='user', methods=['POST'])
    def process_query(self, question, conversation_id, **kwargs):
        """Procesa una consulta del usuario"""
        try:
            query = request.env['chatbot.query'].process_query(question, conversation_id)

            return {
                'success': True,
                'query_id': query.id,
                'answer': query.answer,
                'query_type': query.query_type,
                'processing_time': query.processing_time
            }
        except Exception as e:
            _logger.error(f"Error processing query: {str(e)}")
            return {'success': False, 'error': str(e)}
```

**Endpoints Disponibles:**

| Endpoint | Método | Autenticación | Descripción |
|----------|--------|---------------|-------------|
| `/chatbot/conversation/create` | POST | user | Crea conversación |
| `/chatbot/conversation/messages` | POST | user | Obtiene mensajes |
| `/chatbot/query/process` | POST | user | Procesa consulta |

---

## 6. Frontend (JavaScript)

### chatbot_widget.js

```javascript
/** @odoo-module **/
import { Component, useState, useRef, onMounted } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

class ChatbotWidget extends Component {
    setup() {
        this.rpc = useService("rpc");
        this.state = useState({
            messages: [],
            conversationId: null,
            inputText: "",
            isLoading: false,
        });
        this.messageContainer = useRef("messageContainer");

        onMounted(async () => {
            await this.createConversation();
        });
    }

    async createConversation() {
        const result = await this.rpc("/chatbot/conversation/create", {});
        if (result.success) {
            this.state.conversationId = result.conversation_id;
        }
    }

    async sendMessage() {
        if (!this.state.inputText.trim()) return;

        const userMessage = {
            type: "user",
            text: this.state.inputText,
            time: new Date().toLocaleTimeString(),
        };
        this.state.messages.push(userMessage);

        const question = this.state.inputText;
        this.state.inputText = "";
        this.state.isLoading = true;

        try {
            const result = await this.rpc("/chatbot/query/process", {
                question: question,
                conversation_id: this.state.conversationId,
            });

            if (result.success) {
                const botMessage = {
                    type: "bot",
                    text: result.answer,
                    time: new Date().toLocaleTimeString(),
                };
                this.state.messages.push(botMessage);
            }
        } finally {
            this.state.isLoading = false;
            this.scrollToBottom();
        }
    }

    scrollToBottom() {
        if (this.messageContainer.el) {
            this.messageContainer.el.scrollTop = this.messageContainer.el.scrollHeight;
        }
    }

    onKeyPress(ev) {
        if (ev.key === "Enter") {
            this.sendMessage();
        }
    }
}

ChatbotWidget.template = "chatbot_empresarial.ChatWidget";

registry.category("actions").add("chatbot_widget", ChatbotWidget);
```

---

## 7. Integración con Groq API

### Configuración

```python
# Obtener servicio activo
groq_service = self.env['chatbot.groq.service'].get_active_service()

# Generar respuesta simple
response = groq_service.generate_response(
    prompt="¿Cuántas ventas tenemos?",
    system_message="Eres un asistente de ERP Odoo"
)

# Generar con contexto
context_data = "Ventas: 45 órdenes confirmadas"
response = groq_service.generate_response(
    prompt="Resume las ventas",
    context_data=context_data
)

# Generar SQL
sql_query = groq_service.generate_sql_query(
    question="¿Cuáles son las ventas del mes?"
)

# Mejorar formato
formatted = groq_service.improve_response_format(
    raw_data="Datos crudos...",
    question="¿Cuántas ventas?"
)
```

---

## 8. Procesamiento de Consultas

### Flujo Completo

```python
def process_query(self, question, conversation_id):
    # 1. Detectar tipo
    query_type = self._detect_query_type(question)

    # 2. Extraer datos
    data = self._fetch_data(query_type, question)

    # 3. Usar Groq si está activo
    groq_service = self.env['chatbot.groq.service'].get_active_service()
    if groq_service.is_active:
        answer = groq_service.generate_response(
            prompt=question,
            context_data=str(data)
        )
    else:
        # Fallback a reglas
        answer = self._format_response(data, query_type)

    return answer
```

---

## 9. Personalización y Extensión

### 9.1. Agregar Nuevo Tipo de Consulta

```python
# En chatbot_query.py

# 1. Agregar al campo query_type
query_type = fields.Selection([
    # ... tipos existentes ...
    ('my_type', 'Mi Tipo'),
])

# 2. Detectar en _detect_query_type()
def _detect_query_type(self, question):
    if 'mi_keyword' in question.lower():
        return 'my_type'
    # ... resto

# 3. Implementar handler
def _handle_my_type(self, question):
    data = self.env['mi.modelo'].search([])
    return f"Encontrados {len(data)} registros"
```

### 9.2. Modificar System Message de Groq

```python
# En chatbot_groq_service.py
def generate_response(self, prompt, system_message=None, context_data=None):
    if not system_message:
        system_message = """
        Eres un asistente experto en [TU DOMINIO].
        [TUS INSTRUCCIONES PERSONALIZADAS]
        """
    # ... resto
```

---

## 10. Testing y Depuración

### 10.1. Logging

```python
import logging
_logger = logging.getLogger(__name__)

# En tus métodos
_logger.info(f"Processing query: {question}")
_logger.debug(f"Query type detected: {query_type}")
_logger.error(f"Error: {str(e)}")
_logger.warning(f"Groq API not available")
```

### 10.2. Debugging

```python
# Insertar breakpoint
import pdb; pdb.set_trace()

# O usar ipdb (mejor)
import ipdb; ipdb.set_trace()
```

### 10.3. Tests Unitarios

```python
from odoo.tests import TransactionCase

class TestChatbotQuery(TransactionCase):

    def setUp(self):
        super().setUp()
        self.ChatbotQuery = self.env['chatbot.query']

    def test_detect_sales_query(self):
        query_type = self.ChatbotQuery._detect_query_type("¿Cuántas ventas?")
        self.assertEqual(query_type, 'sales')

    def test_process_query(self):
        conversation = self.env['chatbot.conversation'].create({
            'user_id': self.env.user.id
        })
        query = self.ChatbotQuery.process_query("Hola", conversation.id)
        self.assertTrue(query.answer)
```

---

## 📚 Recursos Adicionales

- [Documentación Odoo ORM](https://www.odoo.com/documentation/18.0/developer/reference/backend/orm.html)
- [Documentación Groq API](https://console.groq.com/docs)
- [Owl Framework](https://github.com/odoo/owl)

---

**¡Listo para desarrollar! 🚀**

Continúa con:
- [Manual de Instalación](MANUAL_INSTALACION.md)
- [Manual de Usuario](MANUAL_USUARIO.md)
- [Manual de Base de Datos](MANUAL_BASE_DATOS.md)
- [Manual de Despliegue](MANUAL_DESPLIEGUE.md)
