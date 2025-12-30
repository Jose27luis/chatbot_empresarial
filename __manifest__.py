{
    'name': 'Chatbot Empresarial',
    'version': '18.0.1.0.0',
    'category': 'Productivity',
    'summary': 'Asistente virtual para consultar datos del ERP mediante lenguaje natural',
    'description': """
        Chatbot Empresarial Integrado
        ==============================
        
        Un asistente virtual inteligente que permite a los usuarios consultar
        datos del ERP mediante lenguaje natural.
        
        Características principales:
        - Interfaz de chat moderna y responsiva
        - Consultas en lenguaje natural con procesamiento inteligente
        - Integración completa con módulos de Ventas, Facturación e Inventario
        - Respuestas contextuales basadas en datos reales del ERP
        - Detección automática de periodos (mes pasado, semana actual, etc.)
        - Estadísticas y reportes en tiempo real
        - Historial de conversaciones
        - Integración con Groq API para respuestas mejoradas con LLM
        - Widget flotante en el sitio web
        - Página dedicada del chatbot en el sitio web
    """,
    'author': 'Tu Empresa',
    'website': 'https://www.tuempresa.com',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'web',
        'website',
        'sale_management',
        'account',
        'stock',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/chatbot_views.xml',
        'views/chatbot_groq_views.xml',
        'views/chatbot_menu.xml',
        'views/chatbot_website_templates.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'chatbot_empresarial/static/src/css/chatbot.css',
            'chatbot_empresarial/static/src/js/chatbot_widget.js',
            'chatbot_empresarial/static/src/xml/chatbot_templates.xml',
        ],
        'web.assets_frontend': [
            'chatbot_empresarial/static/src/css/chatbot_website.css',
            'chatbot_empresarial/static/src/js/chatbot_website.js',
        ],
    },
    'external_dependencies': {
        'python': ['groq'],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
}
