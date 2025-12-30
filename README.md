# Chatbot Empresarial - Módulo Odoo 18

## 📋 Descripción

Asistente virtual inteligente potenciado por IA que permite consultar datos del ERP Odoo mediante lenguaje natural. Integra **Groq API** con modelos de lenguaje de última generación (LLaMA 3.3, Mixtral) para proporcionar respuestas contextuales, análisis avanzado y formateo inteligente de datos.

## ✨ Características Principales

### Backend (ERP)
- **Consultas en Lenguaje Natural**: Pregunta como lo harías a un colega humano
- **Integración Completa**: Ventas, Facturación, Inventario, Clientes y Productos
- **Powered by Groq AI**: Respuestas inteligentes usando LLaMA 3.3 70B
- **Detección Automática**: Identifica el tipo de consulta y período temporal
- **Reformateo Inteligente**: Convierte respuestas a tablas y formatos visuales
- **Análisis de Intenciones**: Comprende qué información necesitas realmente
- **Historial de Conversaciones**: Mantiene contexto de tus consultas
- **API REST**: Integración programática con otras aplicaciones
- **Generación de SQL**: Convierte lenguaje natural a consultas SQL
- **Respuestas Contextuales**: Basadas en datos reales de tu ERP

### Frontend (Sitio Web) 🆕
- **Widget Flotante**: Botón de chat accesible desde cualquier página web
- **Página Dedicada**: Interfaz completa del chatbot en `/chatbot`
- **Diseño Moderno**: Interfaz responsive con gradientes y animaciones
- **Sesiones Persistentes**: Mantiene el historial entre visitas
- **Acceso Público**: Usuarios registrados pueden consultar información
- **Indicadores Visuales**: Typing indicators y animaciones de mensajes

## 🎯 Casos de Uso

- Consultar ventas, inventarios y facturas sin navegar por menús
- Generar reportes rápidos en lenguaje natural
- Análisis de tendencias y KPIs empresariales
- Capacitación de nuevos usuarios del ERP
- Acceso rápido a información crítica desde cualquier módulo

---

## 🚀 Instalación

### 1. Requisitos Previos

- **Odoo 18** instalado y funcionando
- **Python 3.8+**
- **PostgreSQL** como base de datos
- **Cuenta Groq API** (gratis en [console.groq.com](https://console.groq.com))

### 2. Instalar Dependencias de Python

```bash
# Activar el entorno virtual de Odoo (si aplica)
source /opt/odoo/venv/bin/activate  # Ajusta la ruta según tu instalación

# Instalar biblioteca Groq
pip install groq

# Verificar instalación
python -c "import groq; print('Groq instalado correctamente')"
```

### 3. Ubicación del Módulo

El módulo debe estar en la ruta de addons de Odoo:

```bash
/opt/odoo/odoo18/addons/chatbot_empresarial
```

Si clonaste desde un repositorio, copia o enlaza simbólicamente:

```bash
# Ejemplo: enlace simbólico
sudo ln -s /ruta/al/repositorio/chatbot_empresarial /opt/odoo/odoo18/addons/

# Ejemplo: copiar
sudo cp -r /ruta/al/repositorio/chatbot_empresarial /opt/odoo/odoo18/addons/

# Asignar permisos correctos
sudo chown -R odoo:odoo /opt/odoo/odoo18/addons/chatbot_empresarial
```

### 4. Configurar API Key de Groq

Tienes dos opciones para configurar la API Key:

#### Opción A: Variable de Entorno (Recomendado para producción)

```bash
# Editar archivo de configuración de Odoo
sudo nano /etc/odoo/odoo.conf

# Agregar al final:
# [options]
# environment = GROQ_API_KEY=gsk_tu_api_key_aqui

# O exportar en el entorno del sistema
export GROQ_API_KEY="gsk_tu_api_key_aqui"

# Agregar a ~/.bashrc o /etc/environment para que persista
echo 'export GROQ_API_KEY="gsk_tu_api_key_aqui"' >> ~/.bashrc
```

#### Opción B: Configurar desde la Interfaz de Odoo

1. Instalar el módulo (ver pasos siguientes)
2. Ir a **Chatbot → Configuración → Servicio Groq**
3. Ingresar tu API Key en el campo correspondiente
4. Guardar

### 5. Reiniciar Odoo

```bash
sudo systemctl restart odoo

# O si usas el servicio manualmente:
sudo service odoo restart

# Verificar que el servicio esté activo
sudo systemctl status odoo
```

### 6. Instalar el Módulo en Odoo

1. Abrir Odoo en el navegador
2. Ir a **Aplicaciones**
3. Hacer clic en **Actualizar lista de aplicaciones** (eliminar filtros primero)
4. Buscar "**Chatbot Empresarial**"
5. Hacer clic en **Instalar**
6. Esperar a que la instalación complete

### 7. Verificar Instalación

```bash
# Ver logs de Odoo para verificar que no hay errores
sudo tail -f /var/log/odoo/odoo-server.log

# Buscar líneas como:
# INFO ... chatbot_empresarial: Module loaded
# INFO ... Groq API initialized
```

---

## ⚙️ Configuración Inicial

### Configurar Servicio Groq

1. Ir a **Chatbot → Configuración → Servicio Groq**
2. Configurar los parámetros:

| Parámetro | Valor Recomendado | Descripción |
|-----------|-------------------|-------------|
| **Modelo** | llama-3.3-70b-versatile | Modelo más potente y preciso |
| **Temperature** | 0.7 | Balance entre creatividad y precisión |
| **Max Tokens** | 1024 | Longitud máxima de respuesta |
| **Activo** | ✓ | Habilitar uso de Groq API |

3. Guardar cambios

### Opciones de Modelos Disponibles

- **llama-3.3-70b-versatile** ⭐ (Recomendado): Más potente, mejores respuestas
- **llama-3.1-70b-versatile**: Alternativa confiable
- **llama-3.1-8b-instant**: Más rápido, menos preciso
- **mixtral-8x7b-32768**: Contexto largo
- **gemma2-9b-it**: Alternativa ligera

---

## 🎓 Manual de Usuario

### Acceder al Chatbot

#### Desde el Backend (ERP Odoo)

1. Después de instalar, verás un nuevo menú **Chatbot** en la barra superior de Odoo
2. Hacer clic en **Chatbot → Asistente Virtual**
3. Se abrirá la interfaz de chat

#### Desde el Sitio Web 🆕

1. **Página Dedicada**: Visita `https://rendertgm.site/chatbot`
2. **Widget Flotante**:
   - Actívalo desde Sitio Web → Editar → Personalizar → "Chatbot Widget Flotante"
   - Aparecerá un botón flotante en todas las páginas del sitio web
   - Haz clic para abrir/cerrar el chat popup

### Interfaz del Chat

```
┌─────────────────────────────────────┐
│  Chatbot Empresarial         [X]    │
├─────────────────────────────────────┤
│                                     │
│  👤 Usuario: ¿Cuántas ventas...?   │
│                                     │
│  🤖 Bot: En el mes actual tienes... │
│                                     │
│  [Escribe tu pregunta aquí...]      │
└─────────────────────────────────────┘
```

### Ejemplos de Consultas

#### 📊 Ventas

```
- ¿Cuántas ventas tenemos este mes?
- ¿Cuál es el total de ventas del mes pasado?
- Muéstrame las 5 mejores ventas de la semana
- ¿Cuántas órdenes tenemos confirmadas hoy?
- ¿Cuál fue el promedio de ventas en octubre?
- Lista las ventas de los últimos 7 días
```

#### 💰 Facturación

```
- ¿Cuántas facturas pendientes tenemos?
- Muéstrame las facturas del mes actual
- ¿Cuánto dinero nos deben los clientes?
- Lista las facturas pagadas esta semana
- ¿Cuál es el total facturado este año?
```

#### 📦 Inventario

```
- ¿Cuántos productos tenemos en stock?
- Muéstrame los productos con bajo inventario
- ¿Qué productos tienen más de 100 unidades?
- Lista el inventario de la categoría Electrónica
- ¿Cuál es el valor total del inventario?
```

#### 👥 Clientes

```
- ¿Cuántos clientes tenemos registrados?
- Muéstrame los clientes más importantes
- Lista los clientes de Lima
- ¿Quiénes son nuestros 5 mejores clientes?
- Busca el cliente con RUC 20123456789
```

#### 🏷️ Productos

```
- ¿Cuántos productos tenemos en catálogo?
- Muéstrame los productos más caros
- Lista los productos de la categoría X
- ¿Cuál es el producto más vendido?
- Busca productos con precio menor a 100
```

### Funciones Avanzadas

#### 🎨 Reformatear Respuestas

Si recibes una respuesta en formato texto y quieres verla en tabla:

```
Usuario: ¿Cuáles son las ventas de esta semana?
Bot: [respuesta en texto]

Usuario: ponlo en tabla
Bot: [misma información en formato tabla ASCII]
```

Palabras clave para reformatear:
- "ponlo en tabla"
- "formato tabla"
- "hazlo más bonito"
- "organízalo mejor"
- "formatea esto"

#### 📅 Períodos Temporales

El chatbot entiende referencias temporales:

- **Hoy**: "ventas de hoy"
- **Esta semana**: "facturas de esta semana"
- **Este mes**: "inventario del mes actual"
- **Mes pasado**: "ventas del mes pasado"
- **Este año**: "facturación del año"
- **Últimos X días**: "ventas de los últimos 7 días"

#### 🔄 Contexto de Conversación

El chatbot mantiene el contexto de la conversación:

```
Usuario: ¿Cuántas ventas tenemos?
Bot: Tienes 45 ventas confirmadas...

Usuario: ¿Y cuántas están facturadas?
Bot: De esas 45 ventas, 32 están facturadas...

Usuario: Muéstrame las pendientes
Bot: Las 13 ventas pendientes de facturar son...
```

### Tipos de Respuestas

El chatbot puede generar diferentes formatos:

1. **Conteos**: "Tienes 125 productos en inventario"
2. **Listas**: Enumera registros encontrados
3. **Tablas**: Datos organizados en formato tabla
4. **Resúmenes**: Análisis y totales
5. **Detalles**: Información específica de registros

---

## 🏗️ Arquitectura y Desarrollo

### Estructura del Módulo

```
chatbot_empresarial/
├── __init__.py                          # Inicializador del módulo
├── __manifest__.py                      # Metadatos y dependencias
├── README.md                            # Este archivo
├── DEMO_DATA_INSTRUCTIONS.md            # Instrucciones datos demo
├── INSTRUCCIONES_DATOS_DEMO.md          # Versión en español
│
├── models/                              # Modelos de datos (ORM)
│   ├── __init__.py
│   ├── chatbot_conversation.py          # Modelo de conversaciones
│   ├── chatbot_query.py                 # Procesamiento de consultas
│   └── chatbot_groq_service.py          # Integración con Groq API
│
├── views/                               # Vistas XML
│   ├── chatbot_views.xml                # Vistas principales (backend)
│   ├── chatbot_groq_views.xml           # Vistas de configuración Groq
│   ├── chatbot_menu.xml                 # Menús del módulo
│   └── chatbot_website_templates.xml    # Templates web 🆕
│
├── controllers/                         # Controladores HTTP
│   ├── __init__.py
│   ├── main.py                          # API REST endpoints (backend)
│   └── website.py                       # Controlador sitio web 🆕
│
├── security/                            # Seguridad y permisos
│   └── ir.model.access.csv              # Control de acceso a modelos
│
├── static/                              # Recursos estáticos
│   └── src/
│       ├── js/
│       │   ├── chatbot_widget.js        # Widget JavaScript (backend)
│       │   └── chatbot_website.js       # JavaScript sitio web 🆕
│       ├── css/
│       │   ├── chatbot.css              # Estilos backend
│       │   └── chatbot_website.css      # Estilos sitio web 🆕
│       ├── xml/
│       │   └── chatbot_templates.xml    # Templates QWeb
│       └── description/
│           └── index.html               # Descripción del módulo
│
└── scripts/                             # Scripts auxiliares
    ├── generate_demo_data.py            # Generador de datos demo
    ├── generate_robust_demo_data.py     # Generador robusto
    └── run_demo_data.sh                 # Script ejecutor
```

### Modelos Principales

#### 1. chatbot.conversation

Gestiona las conversaciones entre usuarios y el chatbot.

```python
# Campos principales:
- user_id: Usuario propietario
- name: Nombre de la conversación
- state: Estado (active/closed)
- query_ids: Relación con consultas (One2many)
- create_date: Fecha de creación
```

#### 2. chatbot.query

Procesa y almacena cada consulta individual.

```python
# Campos principales:
- conversation_id: Conversación padre
- question: Pregunta del usuario
- answer: Respuesta generada
- query_type: Tipo de consulta (sales/invoice/inventory/etc)
- processing_time: Tiempo de procesamiento

# Métodos importantes:
- process_query(): Procesa consulta en lenguaje natural
- _detect_query_type(): Detecta tipo de consulta
- _generate_answer(): Genera respuesta usando Groq o reglas
- _format_as_table(): Formatea respuesta como tabla
```

#### 3. chatbot.groq.service

Servicio de integración con Groq API.

```python
# Campos principales:
- api_key: Clave API de Groq
- model_name: Modelo a utilizar
- temperature: Parámetro de creatividad
- max_tokens: Tokens máximos
- is_active: Estado del servicio

# Métodos importantes:
- generate_response(): Genera respuesta con LLM
- generate_sql_query(): Convierte pregunta a SQL
- improve_response_format(): Mejora formato de respuesta
- analyze_query_intent(): Analiza intención de consulta
```

### Integración con Sitio Web 🆕

#### Rutas Web Públicas

##### GET `/chatbot`
Página dedicada del chatbot con interfaz completa.

```html
<!-- Características -->
- Diseño responsive con gradientes modernos
- Mensajes con avatares y animaciones
- Botones de sugerencias de consultas
- Historial persistente en localStorage
```

##### POST `/chatbot/api/chat`
API pública para procesar mensajes del chatbot.

```json
// Request:
{
  "message": "¿Cuántas ventas tenemos?",
  "session_id": "web_1234567890_abc123"
}
// Response:
{
  "success": true,
  "answer": "Tienes 45 ventas confirmadas...",
  "session_id": "web_1234567890_abc123",
  "query_id": 789,
  "query_type": "sales"
}
```

##### POST `/chatbot/api/history`
Obtiene el historial de chat de una sesión web.

```json
// Request:
{
  "session_id": "web_1234567890_abc123"
}
// Response:
{
  "success": true,
  "messages": [...]
}
```

#### Widget Flotante

Para activar el widget flotante:

1. Ve a **Sitio Web** en Odoo
2. Clic en **Editar**
3. Clic en **Personalizar** (arriba)
4. Busca **"Chatbot Widget Flotante"**
5. Activa el checkbox
6. Guarda los cambios

El widget incluye:
- Botón flotante circular con icono de chat
- Popup de 380x500px con chat completo
- Animaciones de apertura/cierre
- Indicadores de escritura
- Responsive para móviles

### API REST Endpoints (Backend)

#### POST `/chatbot/conversation/create`
Crea una nueva conversación.

```json
// Request: {}
// Response:
{
  "success": true,
  "conversation_id": 123
}
```

#### POST `/chatbot/conversation/messages`
Obtiene mensajes de una conversación.

```json
// Request:
{
  "conversation_id": 123
}
// Response:
{
  "success": true,
  "messages": [
    {
      "id": 1,
      "question": "¿Cuántas ventas?",
      "answer": "Tienes 45 ventas...",
      "query_type": "sales",
      "processing_time": 1.23
    }
  ]
}
```

#### POST `/chatbot/query/process`
Procesa una consulta.

```json
// Request:
{
  "question": "¿Cuántas ventas tenemos?",
  "conversation_id": 123
}
// Response:
{
  "success": true,
  "query_id": 456,
  "answer": "Tienes 45 ventas confirmadas...",
  "query_type": "sales",
  "processing_time": 1.23
}
```

### Flujo de Procesamiento de Consultas

```
Usuario escribe pregunta
    ↓
Frontend (chatbot_widget.js)
    ↓
POST /chatbot/query/process
    ↓
chatbot.query.process_query()
    ↓
┌─────────────────────────────┐
│ ¿Es reformateo?             │
├─────────────────────────────┤
│ Sí → Reformatea anterior    │
│ No → Continúa procesamiento │
└─────────────────────────────┘
    ↓
_detect_query_type()
    ↓
_generate_answer()
    ↓
┌─────────────────────────────┐
│ Groq API habilitado?        │
├─────────────────────────────┤
│ Sí → Usa Groq LLM           │
│ No → Usa reglas + SQL       │
└─────────────────────────────┘
    ↓
Formatea respuesta
    ↓
Retorna al usuario
```

### Personalización y Extensión

#### Agregar Nuevo Tipo de Consulta

1. Editar `chatbot_query.py`:

```python
# En el campo query_type, agregar:
('mi_tipo', 'Mi Nuevo Tipo'),

# En _detect_query_type(), agregar reglas:
if 'palabra_clave' in question_lower:
    return 'mi_tipo'

# En _generate_answer(), agregar lógica:
if query_type == 'mi_tipo':
    return self._handle_mi_tipo(question)
```

2. Implementar método handler:

```python
def _handle_mi_tipo(self, question):
    # Tu lógica aquí
    data = self.env['mi.modelo'].search([...])
    return f"Resultado: {data}"
```

#### Agregar Nuevo Modelo Groq

Editar `chatbot_groq_service.py`:

```python
model_name = fields.Selection([
    # ... modelos existentes ...
    ('mi-nuevo-modelo', 'Mi Nuevo Modelo'),
], ...)
```

---

## 🗄️ Base de Datos y Datos de Demostración

### Estructura de Tablas

El módulo crea las siguientes tablas en PostgreSQL:

```sql
-- Conversaciones
CREATE TABLE chatbot_conversation (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES res_users(id),
    name VARCHAR,
    state VARCHAR,
    create_date TIMESTAMP,
    write_date TIMESTAMP
);

-- Consultas
CREATE TABLE chatbot_query (
    id SERIAL PRIMARY KEY,
    conversation_id INTEGER REFERENCES chatbot_conversation(id) ON DELETE CASCADE,
    question TEXT,
    answer TEXT,
    query_type VARCHAR,
    processing_time FLOAT,
    create_date TIMESTAMP
);

-- Servicio Groq
CREATE TABLE chatbot_groq_service (
    id SERIAL PRIMARY KEY,
    name VARCHAR,
    api_key VARCHAR,
    model_name VARCHAR,
    temperature FLOAT,
    max_tokens INTEGER,
    is_active BOOLEAN
);
```

### Generar Datos de Demostración

Para probar el chatbot con datos realistas:

#### Opción 1: Script Automatizado (Recomendado)

```bash
cd /opt/odoo/odoo18/addons/chatbot_empresarial
sudo ./run_demo_data.sh nombre_base_datos

# Ejemplo:
sudo ./run_demo_data.sh odoo18
```

#### Opción 2: Ejecución Manual

```bash
sudo -u odoo /opt/odoo/odoo18/odoo-bin shell \
    -d nombre_base_datos \
    --addons-path=/opt/odoo/odoo18/addons \
    -c /etc/odoo/odoo.conf \
    < /opt/odoo/odoo18/addons/chatbot_empresarial/generate_demo_data.py
```

### Datos Generados

El script crea:

- ✅ **10 Clientes** (Distribuidoras, Comerciales)
- ✅ **5 Categorías de Productos** (Electrónica, Alimentos, etc.)
- ✅ **20 Productos** con precios y códigos
- ✅ **30 Órdenes de Venta** (últimos 90 días)
- ✅ **Inventario Inicial** (50-500 unidades por producto)
- ✅ **Facturas** (70% de ventas confirmadas)
- ✅ **Pagos** (60% de facturas)

### Verificar Datos

```sql
-- Contar clientes
SELECT COUNT(*) FROM res_partner WHERE customer_rank > 0;

-- Contar productos
SELECT COUNT(*) FROM product_product;

-- Contar ventas
SELECT COUNT(*) FROM sale_order;

-- Ventas por mes
SELECT 
    DATE_TRUNC('month', date_order) as mes,
    COUNT(*) as ventas,
    SUM(amount_total) as total
FROM sale_order
GROUP BY mes
ORDER BY mes DESC;
```

### Backup y Restauración

#### Crear Backup

```bash
# Backup completo de la base de datos
sudo -u postgres pg_dump nombre_base_datos > backup_$(date +%Y%m%d).sql

# Backup comprimido
sudo -u postgres pg_dump nombre_base_datos | gzip > backup_$(date +%Y%m%d).sql.gz
```

#### Restaurar Backup

```bash
# Desde archivo SQL
sudo -u postgres psql nombre_base_datos < backup.sql

# Desde archivo comprimido
gunzip -c backup.sql.gz | sudo -u postgres psql nombre_base_datos
```

---

## 🚀 Despliegue en Producción

### Checklist de Producción

- [ ] Configurar API Key de Groq como variable de entorno
- [ ] Activar modo producción en Odoo (sin modo desarrollador)
- [ ] Configurar backup automático de base de datos
- [ ] Habilitar SSL/HTTPS
- [ ] Configurar límites de rate-limiting en Groq
- [ ] Revisar permisos de usuarios
- [ ] Configurar logs y monitoreo
- [ ] Documentar configuración

### Configuración Nginx (Proxy Reverso)

```nginx
server {
    listen 80;
    server_name rendertgm.site;
    
    # Redirigir a HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name rendertgm.site;
    
    ssl_certificate /ruta/a/cert.pem;
    ssl_certificate_key /ruta/a/key.pem;
    
    # Proxy a Odoo
    location / {
        proxy_pass http://127.0.0.1:8069;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # WebSocket para chat en tiempo real
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
    
    # Optimización caché estáticos
    location ~* /web/static/ {
        proxy_cache_valid 200 60m;
        proxy_buffering on;
        expires 864000;
        proxy_pass http://127.0.0.1:8069;
    }
}
```

### Configuración Systemd (Servicio)

```ini
# /etc/systemd/system/odoo.service
[Unit]
Description=Odoo 18
Documentation=https://www.odoo.com
After=network.target postgresql.service

[Service]
Type=simple
User=odoo
Group=odoo
Environment="GROQ_API_KEY=gsk_tu_api_key_aqui"
ExecStart=/opt/odoo/odoo18/odoo-bin -c /etc/odoo/odoo.conf
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Activar servicio:

```bash
sudo systemctl daemon-reload
sudo systemctl enable odoo
sudo systemctl start odoo
sudo systemctl status odoo
```

### Variables de Entorno Producción

```bash
# /etc/environment o /etc/odoo/odoo.conf
GROQ_API_KEY=gsk_tu_api_key_de_produccion
ODOO_LOG_LEVEL=warn
ODOO_WORKERS=4
ODOO_MAX_CRON_THREADS=2
```

### Monitoreo y Logs

#### Ver logs en tiempo real

```bash
# Logs de Odoo
sudo tail -f /var/log/odoo/odoo-server.log

# Filtrar errores del chatbot
sudo grep -i "chatbot" /var/log/odoo/odoo-server.log

# Filtrar errores de Groq
sudo grep -i "groq" /var/log/odoo/odoo-server.log
```

#### Rotación de logs

```bash
# /etc/logrotate.d/odoo
/var/log/odoo/*.log {
    daily
    rotate 14
    compress
    delaycompress
    missingok
    notifempty
    create 0640 odoo odoo
    sharedscripts
    postrotate
        systemctl reload odoo > /dev/null
    endscript
}
```

### Rendimiento y Escalabilidad

#### Optimizar PostgreSQL

```sql
-- postgresql.conf
shared_buffers = 256MB
effective_cache_size = 1GB
work_mem = 16MB
maintenance_work_mem = 128MB
max_connections = 100
```

#### Configurar Workers Odoo

```ini
# odoo.conf
[options]
workers = 4
max_cron_threads = 2
limit_memory_hard = 2684354560
limit_memory_soft = 2147483648
limit_request = 8192
limit_time_cpu = 600
limit_time_real = 1200
```

### Seguridad

#### Restringir Acceso por IP

```nginx
# En nginx
location /chatbot {
    allow 192.168.1.0/24;  # Red interna
    allow 10.0.0.0/8;      # VPN
    deny all;
    
    proxy_pass http://127.0.0.1:8069;
}
```

#### Rate Limiting Groq API

```python
# En chatbot_groq_service.py (personalización)
from odoo.exceptions import UserError
import time

_last_call = {}
RATE_LIMIT = 10  # llamadas por minuto

def generate_response(self, ...):
    user_id = self.env.user.id
    now = time.time()
    
    if user_id in _last_call:
        elapsed = now - _last_call[user_id]
        if elapsed < 60/RATE_LIMIT:
            raise UserError("Demasiadas consultas. Espera un momento.")
    
    _last_call[user_id] = now
    # ... resto del código
```

---

## 🔧 Troubleshooting y FAQ

### Problemas Comunes

#### 1. Error: "Groq library not installed"

**Síntoma**: Al instalar el módulo aparece error de biblioteca Groq

**Solución**:
```bash
pip install groq
sudo systemctl restart odoo
```

#### 2. Error: "No se ha configurado la API Key de Groq"

**Síntoma**: El chatbot responde con error de API Key

**Solución**:
```bash
# Opción 1: Variable de entorno
export GROQ_API_KEY="gsk_tu_api_key"
sudo systemctl restart odoo

# Opción 2: Interfaz Odoo
# Ir a Chatbot → Configuración → Servicio Groq
# Ingresar API Key y guardar
```

#### 3. Respuestas Muy Lentas

**Síntoma**: El chatbot tarda mucho en responder

**Solución**:
- Cambiar a modelo más rápido: `llama-3.1-8b-instant`
- Reducir `max_tokens` a 512
- Verificar conexión a internet
- Revisar logs: `sudo tail -f /var/log/odoo/odoo-server.log`

#### 4. No Aparece el Menú del Chatbot

**Síntoma**: Después de instalar no se ve el menú

**Solución**:
```bash
# Actualizar el módulo
# En Odoo: Aplicaciones → Buscar "Chatbot Empresarial"
# Hacer clic en "Actualizar"

# O forzar actualización:
sudo -u odoo /opt/odoo/odoo18/odoo-bin -c /etc/odoo/odoo.conf \
    -d nombre_bd -u chatbot_empresarial --stop-after-init
```

#### 5. Error de Permisos en Archivos

**Síntoma**: Errores de lectura/escritura de archivos

**Solución**:
```bash
sudo chown -R odoo:odoo /opt/odoo/odoo18/addons/chatbot_empresarial
sudo chmod -R 755 /opt/odoo/odoo18/addons/chatbot_empresarial
```

#### 6. Respuestas Incoherentes o Incorrectas

**Síntoma**: El chatbot da respuestas que no coinciden con los datos

**Solución**:
- Verificar que los datos existan en Odoo
- Aumentar `temperature` a 0.9 para más contexto
- Cambiar a modelo más potente: `llama-3.3-70b-versatile`
- Reformular la pregunta de manera más específica

#### 7. Error: "Conversation not found"

**Síntoma**: Al enviar mensaje sale error de conversación

**Solución**:
- Recargar la página del chatbot
- Limpiar caché del navegador
- Crear nueva conversación

#### 8. Los mensajes del chatbot web no se ven (texto blanco) 🆕

**Síntoma**: Los mensajes se envían pero no se visualizan correctamente

**Solución**:
```bash
# Asegurarse de que el CSS tiene los colores correctos
# El archivo chatbot_website.css debe tener:
# color: #333 !important; en .message-content

# Actualizar el módulo
# En Odoo: Aplicaciones → Chatbot Empresarial → Actualizar

# Limpiar caché del navegador
# Presionar Ctrl + Shift + R (o Cmd + Shift + R en Mac)
```

#### 9. Error: "The following modules are needed... @web/core/network/rpc_service" 🆕

**Síntoma**: Error al actualizar el módulo sobre dependencias de módulos

**Solución**:
```bash
# Este error ocurre cuando el JavaScript del frontend intenta
# importar módulos del backend. Ya está corregido en la versión actual.
# El archivo chatbot_website.js ahora tiene su propia implementación de jsonrpc.

# Actualizar el módulo desde Odoo
```

### Preguntas Frecuentes (FAQ)

#### ¿Es gratis usar Groq API?

Sí, Groq ofrece un plan gratuito generoso:
- 14,400 requests por día
- ~30 requests por minuto
- Suficiente para uso empresarial pequeño-mediano

#### ¿Funciona sin Groq API?

Sí, el módulo tiene un modo fallback que usa reglas y consultas SQL directas. No será tan inteligente pero funcionará.

#### ¿Puedo usar otro LLM (OpenAI, Anthropic)?

Sí, pero requiere modificar `chatbot_groq_service.py` para integrar la API correspondiente.

#### ¿Los datos se envían a Groq?

Solo se envían:
- La pregunta del usuario
- Contexto agregado (resultados de consultas)
- NO se envían datos crudos de la base de datos

#### ¿Qué tan seguro es?

- Los datos se envían encriptados (HTTPS)
- Groq no almacena las consultas permanentemente
- Puedes alojar un LLM local para máxima privacidad

#### ¿Funciona en móvil?

Sí, la interfaz es responsive y funciona en navegadores móviles.

#### ¿Puedo personalizar las respuestas?

Sí, editando:
- `system_message` en `chatbot_groq_service.py`
- `temperature` y `max_tokens`
- Métodos `_generate_answer()` en `chatbot_query.py`

#### ¿Cuántos usuarios simultáneos soporta?

Depende de:
- Recursos del servidor (RAM, CPU)
- Configuración de workers en Odoo
- Límites de Groq API (30 req/min en plan gratuito)

Estimación:
- Servidor básico (2GB RAM): 5-10 usuarios
- Servidor medio (4GB RAM): 20-30 usuarios
- Servidor potente (8GB+ RAM): 50+ usuarios

### Obtener Soporte

- **Documentación Oficial Odoo**: [docs.odoo.com](https://www.odoo.com/documentation/18.0/)
- **Documentación Groq**: [console.groq.com/docs](https://console.groq.com/docs)
- **Issues del Proyecto**: [Repositorio Git del proyecto]
- **Email**: soporte@tuempresa.com

---

## 📊 Roadmap y Futuras Mejoras

### En Desarrollo

- [ ] Exportación de respuestas a Excel/PDF
- [ ] Gráficos interactivos en respuestas
- [ ] Sugerencias automáticas de consultas
- [ ] Modo multiidioma (English, Español)

### Planeadas

- [ ] Integración con WhatsApp/Telegram
- [ ] Análisis predictivo con IA
- [ ] Alertas proactivas (inventario bajo, ventas inusuales)
- [ ] Dashboard de analíticas del chatbot
- [ ] Integración con más módulos de Odoo (CRM, Compras, Proyecto)
- [ ] Modo offline con LLM local (Ollama)

### Ideas Futuras

- Comandos de voz (speech-to-text)
- Generación automática de reportes
- Integración con Slack/Microsoft Teams
- Recomendaciones personalizadas por usuario
- Aprendizaje de patrones de uso

---

## 📝 Licencia

**LGPL-3** - Lesser General Public License v3

Este módulo es software libre. Puedes redistribuirlo y/o modificarlo bajo los términos de la GNU Lesser General Public License publicada por la Free Software Foundation.

---

## 👥 Contribuciones

¡Las contribuciones son bienvenidas!

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add: AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

---

## 📧 Contacto y Soporte

- **Desarrollador**: Tu Empresa
- **Website**: https://www.tuempresa.com
- **Email**: soporte@tuempresa.com
- **Documentación**: Ver este README

---

## 🙏 Agradecimientos

- **Odoo Community** - Por el increíble framework
- **Groq** - Por proporcionar acceso gratuito a LLMs potentes
- **Meta AI** - Por los modelos LLaMA

---

**¡Gracias por usar Chatbot Empresarial!** 🎉

_Si este módulo te resulta útil, considera dar una ⭐ en el repositorio y compartirlo con otros usuarios de Odoo._

