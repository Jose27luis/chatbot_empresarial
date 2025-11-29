# Manual de Base de Datos - Chatbot Empresarial

## 📋 Tabla de Contenidos

1. [Estructura de la Base de Datos](#estructura-de-la-base-de-datos)
2. [Tablas del Módulo](#tablas-del-módulo)
3. [Relaciones entre Tablas](#relaciones-entre-tablas)
4. [Datos de Demostración](#datos-de-demostración)
5. [Consultas SQL Útiles](#consultas-sql-útiles)
6. [Backup y Restauración](#backup-y-restauración)
7. [Migración de Datos](#migración-de-datos)
8. [Optimización](#optimización)

---

## 1. Estructura de la Base de Datos

### Esquema General

El módulo Chatbot Empresarial crea 3 tablas principales en PostgreSQL:

```
chatbot_conversation (Conversaciones)
    ↓ One2many
chatbot_query (Consultas individuales)

chatbot_groq_service (Configuración Groq API)
```

### Diagrama ER

```
┌─────────────────────────────────┐
│   chatbot_conversation          │
├─────────────────────────────────┤
│ id (PK)                         │
│ user_id (FK → res_users)        │
│ name                            │
│ state                           │
│ create_date                     │
│ write_date                      │
└─────────────────────────────────┘
            │
            │ 1:N
            ↓
┌─────────────────────────────────┐
│   chatbot_query                 │
├─────────────────────────────────┤
│ id (PK)                         │
│ conversation_id (FK) CASCADE    │
│ question                        │
│ answer                          │
│ query_type                      │
│ processing_time                 │
│ create_date                     │
└─────────────────────────────────┘

┌─────────────────────────────────┐
│   chatbot_groq_service          │
├─────────────────────────────────┤
│ id (PK)                         │
│ name                            │
│ api_key                         │
│ model_name                      │
│ temperature                     │
│ max_tokens                      │
│ is_active                       │
│ create_date                     │
│ write_date                      │
└─────────────────────────────────┘
```

---

## 2. Tablas del Módulo

### 2.1. chatbot_conversation

Almacena las conversaciones entre usuarios y el chatbot.

```sql
CREATE TABLE chatbot_conversation (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES res_users(id) ON DELETE SET NULL,
    name VARCHAR,
    state VARCHAR DEFAULT 'active',
    create_uid INTEGER REFERENCES res_users(id),
    write_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC'),
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC')
);

-- Índices
CREATE INDEX idx_chatbot_conversation_user ON chatbot_conversation(user_id);
CREATE INDEX idx_chatbot_conversation_state ON chatbot_conversation(state);
CREATE INDEX idx_chatbot_conversation_create_date ON chatbot_conversation(create_date);
```

**Campos:**

| Campo | Tipo | Nulo | Descripción |
|-------|------|------|-------------|
| `id` | INTEGER | NO | Identificador único |
| `user_id` | INTEGER | NO | Usuario propietario (FK a res_users) |
| `name` | VARCHAR | SÍ | Nombre de la conversación |
| `state` | VARCHAR | SÍ | Estado: 'active' o 'closed' |
| `create_uid` | INTEGER | SÍ | Usuario que creó el registro |
| `write_uid` | INTEGER | SÍ | Último usuario que modificó |
| `create_date` | TIMESTAMP | SÍ | Fecha de creación |
| `write_date` | TIMESTAMP | SÍ | Fecha de última modificación |

### 2.2. chatbot_query

Almacena cada consulta individual dentro de una conversación.

```sql
CREATE TABLE chatbot_query (
    id SERIAL PRIMARY KEY,
    conversation_id INTEGER NOT NULL REFERENCES chatbot_conversation(id) ON DELETE CASCADE,
    question TEXT NOT NULL,
    answer TEXT,
    query_type VARCHAR DEFAULT 'general',
    processing_time DOUBLE PRECISION,
    create_uid INTEGER REFERENCES res_users(id),
    write_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC'),
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC')
);

-- Índices
CREATE INDEX idx_chatbot_query_conversation ON chatbot_query(conversation_id);
CREATE INDEX idx_chatbot_query_type ON chatbot_query(query_type);
CREATE INDEX idx_chatbot_query_create_date ON chatbot_query(create_date);

-- Índice de texto completo para búsquedas
CREATE INDEX idx_chatbot_query_question_fts ON chatbot_query USING gin(to_tsvector('spanish', question));
CREATE INDEX idx_chatbot_query_answer_fts ON chatbot_query USING gin(to_tsvector('spanish', answer));
```

**Campos:**

| Campo | Tipo | Nulo | Descripción |
|-------|------|------|-------------|
| `id` | INTEGER | NO | Identificador único |
| `conversation_id` | INTEGER | NO | Conversación padre (FK con CASCADE) |
| `question` | TEXT | NO | Pregunta del usuario |
| `answer` | TEXT | SÍ | Respuesta generada |
| `query_type` | VARCHAR | SÍ | Tipo: sales, invoice, inventory, etc. |
| `processing_time` | DOUBLE PRECISION | SÍ | Tiempo de procesamiento en segundos |
| `create_date` | TIMESTAMP | SÍ | Fecha de creación |
| `write_date` | TIMESTAMP | SÍ | Fecha de modificación |

**Valores de query_type:**

- `sales` - Consultas sobre ventas
- `invoice` - Consultas sobre facturación
- `inventory` - Consultas sobre inventario
- `customer` - Consultas sobre clientes
- `product` - Consultas sobre productos
- `general` - Consultas generales
- `unknown` - Tipo desconocido

### 2.3. chatbot_groq_service

Configuración del servicio Groq API.

```sql
CREATE TABLE chatbot_groq_service (
    id SERIAL PRIMARY KEY,
    name VARCHAR DEFAULT 'Groq Service',
    api_key VARCHAR,
    model_name VARCHAR DEFAULT 'llama-3.3-70b-versatile',
    temperature DOUBLE PRECISION DEFAULT 0.7,
    max_tokens INTEGER DEFAULT 1024,
    is_active BOOLEAN DEFAULT TRUE,
    create_uid INTEGER REFERENCES res_users(id),
    write_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC'),
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC')
);
```

**Campos:**

| Campo | Tipo | Nulo | Descripción |
|-------|------|------|-------------|
| `id` | INTEGER | NO | Identificador único |
| `name` | VARCHAR | SÍ | Nombre del servicio |
| `api_key` | VARCHAR | SÍ | API Key de Groq |
| `model_name` | VARCHAR | SÍ | Modelo: llama-3.3-70b-versatile, etc. |
| `temperature` | DOUBLE PRECISION | SÍ | Temperatura (0.0 - 2.0) |
| `max_tokens` | INTEGER | SÍ | Tokens máximos |
| `is_active` | BOOLEAN | SÍ | Si el servicio está activo |

---

## 3. Relaciones entre Tablas

### Relaciones con Tablas de Odoo

El módulo se relaciona con tablas estándar de Odoo:

```
res_users ←─ chatbot_conversation (user_id)
           ←─ chatbot_query (create_uid, write_uid)

sale_order ← Consultado por chatbot_query (query_type='sales')
account_move ← Consultado por chatbot_query (query_type='invoice')
product_product ← Consultado por chatbot_query (query_type='product')
res_partner ← Consultado por chatbot_query (query_type='customer')
stock_quant ← Consultado por chatbot_query (query_type='inventory')
```

### Integridad Referencial

```sql
-- Conversación se elimina → Queries se eliminan (CASCADE)
ALTER TABLE chatbot_query
ADD CONSTRAINT fk_chatbot_query_conversation
FOREIGN KEY (conversation_id) REFERENCES chatbot_conversation(id) ON DELETE CASCADE;

-- Usuario se elimina → Conversación user_id = NULL
ALTER TABLE chatbot_conversation
ADD CONSTRAINT fk_chatbot_conversation_user
FOREIGN KEY (user_id) REFERENCES res_users(id) ON DELETE SET NULL;
```

---

## 4. Datos de Demostración

### 4.1. Generar Datos de Prueba

El módulo incluye scripts para generar datos de demostración.

#### Método 1: Script Automatizado

```bash
cd /opt/odoo/odoo18/addons/chatbot_empresarial
sudo ./run_demo_data.sh nombre_base_datos

# Ejemplo
sudo ./run_demo_data.sh odoo18
```

#### Método 2: Ejecución Manual

```bash
sudo -u odoo /opt/odoo/odoo18/odoo-bin shell \
    -d nombre_base_datos \
    --addons-path=/opt/odoo/odoo18/addons \
    -c /etc/odoo/odoo.conf \
    < /opt/odoo/odoo18/addons/chatbot_empresarial/generate_demo_data.py
```

### 4.2. Datos Generados

El script crea:

| Tipo | Cantidad | Descripción |
|------|----------|-------------|
| **Clientes** | 10 | Distribuidoras, comerciales, etc. |
| **Categorías** | 5 | Electrónica, Alimentos, Textiles, etc. |
| **Productos** | 20 | Con precios, códigos, categorías |
| **Inventario** | 20 lotes | 50-500 unidades por producto |
| **Órdenes de Venta** | 30 | Últimos 90 días |
| **Facturas** | ~21 | 70% de ventas confirmadas |
| **Pagos** | ~13 | 60% de facturas |

### 4.3. Verificar Datos Generados

```bash
# Conectar a PostgreSQL
sudo -u postgres psql nombre_base_datos

# Verificar datos
SELECT COUNT(*) FROM res_partner WHERE customer_rank > 0;  -- Clientes
SELECT COUNT(*) FROM product_product;                      -- Productos
SELECT COUNT(*) FROM sale_order;                           -- Ventas
SELECT COUNT(*) FROM account_move WHERE move_type = 'out_invoice';  -- Facturas
SELECT COUNT(*) FROM stock_quant WHERE quantity > 0;       -- Inventario

# Salir
\q
```

### 4.4. Limpiar Datos Demo

```sql
-- ⚠️ CUIDADO: Esto elimina TODOS los datos

-- Eliminar ventas demo
DELETE FROM sale_order_line WHERE order_id IN (
    SELECT id FROM sale_order WHERE note LIKE '%DEMO%'
);
DELETE FROM sale_order WHERE note LIKE '%DEMO%';

-- Eliminar productos demo
DELETE FROM product_product WHERE default_code LIKE 'DEMO-%';

-- Eliminar clientes demo
DELETE FROM res_partner WHERE vat LIKE '20%DEMO%';

-- Reiniciar secuencias (opcional)
ALTER SEQUENCE sale_order_id_seq RESTART WITH 1;
ALTER SEQUENCE product_product_id_seq RESTART WITH 1;
```

---

## 5. Consultas SQL Útiles

### 5.1. Estadísticas del Chatbot

```sql
-- Total de conversaciones
SELECT COUNT(*) AS total_conversaciones
FROM chatbot_conversation;

-- Conversaciones por usuario
SELECT u.name AS usuario, COUNT(c.id) AS conversaciones
FROM chatbot_conversation c
JOIN res_users u ON c.user_id = u.id
GROUP BY u.name
ORDER BY conversaciones DESC;

-- Total de consultas
SELECT COUNT(*) AS total_consultas
FROM chatbot_query;

-- Consultas por tipo
SELECT query_type, COUNT(*) AS cantidad
FROM chatbot_query
GROUP BY query_type
ORDER BY cantidad DESC;

-- Tiempo promedio de procesamiento
SELECT
    query_type,
    ROUND(AVG(processing_time)::numeric, 3) AS tiempo_promedio_seg,
    MIN(processing_time) AS tiempo_min,
    MAX(processing_time) AS tiempo_max
FROM chatbot_query
WHERE processing_time IS NOT NULL
GROUP BY query_type
ORDER BY tiempo_promedio_seg DESC;

-- Consultas por día
SELECT
    DATE(create_date) AS fecha,
    COUNT(*) AS consultas
FROM chatbot_query
GROUP BY DATE(create_date)
ORDER BY fecha DESC
LIMIT 30;

-- Preguntas más frecuentes
SELECT
    question,
    COUNT(*) AS veces_preguntada
FROM chatbot_query
GROUP BY question
HAVING COUNT(*) > 1
ORDER BY veces_preguntada DESC
LIMIT 10;
```

### 5.2. Análisis de Uso

```sql
-- Usuarios más activos
SELECT
    u.name AS usuario,
    COUNT(DISTINCT c.id) AS conversaciones,
    COUNT(q.id) AS consultas,
    ROUND(AVG(q.processing_time)::numeric, 3) AS tiempo_promedio
FROM res_users u
JOIN chatbot_conversation c ON u.id = c.user_id
LEFT JOIN chatbot_query q ON c.id = q.conversation_id
GROUP BY u.name
ORDER BY consultas DESC
LIMIT 10;

-- Actividad por hora del día
SELECT
    EXTRACT(HOUR FROM create_date) AS hora,
    COUNT(*) AS consultas
FROM chatbot_query
GROUP BY hora
ORDER BY hora;

-- Tasa de éxito (consultas con respuesta)
SELECT
    COUNT(*) AS total_consultas,
    COUNT(answer) AS con_respuesta,
    ROUND((COUNT(answer)::float / COUNT(*) * 100)::numeric, 2) AS porcentaje_exito
FROM chatbot_query;
```

### 5.3. Búsqueda de Texto

```sql
-- Buscar en preguntas
SELECT id, question, answer, create_date
FROM chatbot_query
WHERE to_tsvector('spanish', question) @@ to_tsquery('spanish', 'ventas');

-- Buscar en respuestas
SELECT id, question, answer, create_date
FROM chatbot_query
WHERE to_tsvector('spanish', answer) @@ to_tsquery('spanish', 'productos');

-- Búsqueda combinada
SELECT id, question, answer
FROM chatbot_query
WHERE question ILIKE '%ventas%'
   OR answer ILIKE '%ventas%'
ORDER BY create_date DESC
LIMIT 20;
```

### 5.4. Datos de Ventas (para Chatbot)

```sql
-- Ventas del mes actual
SELECT COUNT(*) AS ventas, SUM(amount_total) AS total
FROM sale_order
WHERE state IN ('sale', 'done')
  AND DATE_TRUNC('month', date_order) = DATE_TRUNC('month', CURRENT_DATE);

-- Top 5 clientes
SELECT p.name, COUNT(so.id) AS ventas, SUM(so.amount_total) AS total
FROM sale_order so
JOIN res_partner p ON so.partner_id = p.id
WHERE so.state IN ('sale', 'done')
GROUP BY p.name
ORDER BY total DESC
LIMIT 5;

-- Productos en inventario
SELECT pp.default_code, pt.name, SUM(sq.quantity) AS stock
FROM stock_quant sq
JOIN product_product pp ON sq.product_id = pp.id
JOIN product_template pt ON pp.product_tmpl_id = pt.id
WHERE sq.quantity > 0
GROUP BY pp.default_code, pt.name
ORDER BY stock DESC;

-- Facturas pendientes
SELECT COUNT(*) AS facturas_pendientes, SUM(amount_total) AS total_pendiente
FROM account_move
WHERE move_type = 'out_invoice'
  AND payment_state IN ('not_paid', 'partial');
```

---

## 6. Backup y Restauración

### 6.1. Backup Completo

```bash
# Backup de toda la base de datos
sudo -u postgres pg_dump nombre_base_datos > backup_$(date +%Y%m%d_%H%M%S).sql

# Backup comprimido
sudo -u postgres pg_dump nombre_base_datos | gzip > backup_$(date +%Y%m%d_%H%M%S).sql.gz

# Backup solo de tablas del chatbot
sudo -u postgres pg_dump nombre_base_datos \
    -t chatbot_conversation \
    -t chatbot_query \
    -t chatbot_groq_service \
    > chatbot_backup_$(date +%Y%m%d).sql
```

### 6.2. Restauración

```bash
# Restaurar base de datos completa
sudo -u postgres psql nombre_base_datos < backup.sql

# Restaurar desde archivo comprimido
gunzip -c backup.sql.gz | sudo -u postgres psql nombre_base_datos

# Restaurar solo tablas del chatbot
sudo -u postgres psql nombre_base_datos < chatbot_backup.sql
```

### 6.3. Backup Automático (Cron)

```bash
# Editar crontab
sudo crontab -e

# Agregar backup diario a las 2 AM
0 2 * * * /usr/bin/pg_dump -U postgres nombre_base_datos | gzip > /backups/odoo_$(date +\%Y\%m\%d).sql.gz

# Agregar limpieza de backups antiguos (mayores a 30 días)
0 3 * * * find /backups -name "odoo_*.sql.gz" -mtime +30 -delete
```

### 6.4. Exportar Conversaciones

```sql
-- Exportar a CSV
COPY (
    SELECT
        c.id,
        u.name AS usuario,
        c.create_date,
        COUNT(q.id) AS total_consultas
    FROM chatbot_conversation c
    JOIN res_users u ON c.user_id = u.id
    LEFT JOIN chatbot_query q ON c.id = q.conversation_id
    GROUP BY c.id, u.name, c.create_date
) TO '/tmp/conversaciones_export.csv' CSV HEADER;

-- Exportar consultas detalladas
COPY (
    SELECT
        q.id,
        c.id AS conversation_id,
        u.name AS usuario,
        q.question,
        q.answer,
        q.query_type,
        q.processing_time,
        q.create_date
    FROM chatbot_query q
    JOIN chatbot_conversation c ON q.conversation_id = c.id
    JOIN res_users u ON c.user_id = u.id
    ORDER BY q.create_date DESC
) TO '/tmp/consultas_export.csv' CSV HEADER;
```

---

## 7. Migración de Datos

### 7.1. Migrar desde Versión Anterior

```sql
-- Ejemplo: Agregar nueva columna
ALTER TABLE chatbot_query ADD COLUMN sentiment VARCHAR;

-- Actualizar datos existentes
UPDATE chatbot_query SET sentiment = 'neutral' WHERE sentiment IS NULL;

-- Migrar tipos de consulta antiguos
UPDATE chatbot_query SET query_type = 'sales' WHERE query_type = 'ventas';
UPDATE chatbot_query SET query_type = 'invoice' WHERE query_type = 'facturas';
```

### 7.2. Importar Conversaciones Externas

```python
# Script Python para importar desde CSV
import csv
from odoo import api, SUPERUSER_ID

def import_conversations(csv_file):
    with api.Environment.manage():
        env = api.Environment(cr, SUPERUSER_ID, {})

        with open(csv_file, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Buscar o crear usuario
                user = env['res.users'].search([('login', '=', row['user_email'])], limit=1)

                # Crear conversación
                conversation = env['chatbot.conversation'].create({
                    'user_id': user.id,
                    'create_date': row['date']
                })

                # Crear consultas
                env['chatbot.query'].create({
                    'conversation_id': conversation.id,
                    'question': row['question'],
                    'answer': row['answer'],
                    'query_type': row['type']
                })

        env.cr.commit()
```

---

## 8. Optimización

### 8.1. Índices Recomendados

```sql
-- Índices para mejorar rendimiento

-- Conversaciones
CREATE INDEX IF NOT EXISTS idx_chatbot_conv_user_date ON chatbot_conversation(user_id, create_date DESC);
CREATE INDEX IF NOT EXISTS idx_chatbot_conv_state_date ON chatbot_conversation(state, create_date DESC);

-- Consultas
CREATE INDEX IF NOT EXISTS idx_chatbot_query_conv_date ON chatbot_query(conversation_id, create_date DESC);
CREATE INDEX IF NOT EXISTS idx_chatbot_query_type_date ON chatbot_query(query_type, create_date DESC);

-- Búsqueda de texto completo
CREATE INDEX IF NOT EXISTS idx_chatbot_query_question_gin ON chatbot_query USING gin(to_tsvector('spanish', question));
CREATE INDEX IF NOT EXISTS idx_chatbot_query_answer_gin ON chatbot_query USING gin(to_tsvector('spanish', answer));
```

### 8.2. Análisis de Rendimiento

```sql
-- Ver tamaño de tablas
SELECT
    schemaname,
    tablename,
    pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) AS size
FROM pg_tables
WHERE tablename LIKE 'chatbot%'
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;

-- Ver índices y su uso
SELECT
    schemaname,
    tablename,
    indexname,
    pg_size_pretty(pg_relation_size(indexrelid)) AS index_size,
    idx_scan AS index_scans
FROM pg_stat_user_indexes
WHERE schemaname = 'public' AND tablename LIKE 'chatbot%'
ORDER BY idx_scan DESC;

-- Consultas lentas (requiere pg_stat_statements)
SELECT
    query,
    calls,
    total_time,
    mean_time,
    max_time
FROM pg_stat_statements
WHERE query LIKE '%chatbot%'
ORDER BY mean_time DESC
LIMIT 10;
```

### 8.3. Mantenimiento

```sql
-- Vacuuming (limpieza de espacio)
VACUUM ANALYZE chatbot_conversation;
VACUUM ANALYZE chatbot_query;
VACUUM ANALYZE chatbot_groq_service;

-- Reindexar
REINDEX TABLE chatbot_conversation;
REINDEX TABLE chatbot_query;

-- Actualizar estadísticas
ANALYZE chatbot_conversation;
ANALYZE chatbot_query;
```

### 8.4. Limpieza de Datos Antiguos

```sql
-- Eliminar conversaciones inactivas antiguas (>6 meses)
DELETE FROM chatbot_conversation
WHERE state = 'closed'
  AND create_date < NOW() - INTERVAL '6 months';

-- Archivar consultas antiguas (>1 año)
-- Primero crear tabla de archivo
CREATE TABLE IF NOT EXISTS chatbot_query_archive (LIKE chatbot_query INCLUDING ALL);

-- Mover datos antiguos
INSERT INTO chatbot_query_archive
SELECT * FROM chatbot_query
WHERE create_date < NOW() - INTERVAL '1 year';

-- Eliminar de tabla principal
DELETE FROM chatbot_query
WHERE create_date < NOW() - INTERVAL '1 year';
```

---

## 📊 Monitoreo de Base de Datos

### Consultas de Monitoreo

```sql
-- Conexiones activas
SELECT COUNT(*) FROM pg_stat_activity WHERE datname = 'nombre_base_datos';

-- Tamaño total de la base de datos
SELECT pg_size_pretty(pg_database_size('nombre_base_datos'));

-- Actividad de escritura/lectura
SELECT
    schemaname,
    tablename,
    seq_scan,
    idx_scan,
    n_tup_ins AS inserts,
    n_tup_upd AS updates,
    n_tup_del AS deletes
FROM pg_stat_user_tables
WHERE tablename LIKE 'chatbot%';
```

---

## 🔒 Seguridad

### Permisos Recomendados

```sql
-- Crear rol solo lectura para análisis
CREATE ROLE chatbot_analyst;
GRANT SELECT ON chatbot_conversation TO chatbot_analyst;
GRANT SELECT ON chatbot_query TO chatbot_analyst;
GRANT SELECT ON chatbot_groq_service TO chatbot_analyst;

-- Usuario de aplicación (lectura/escritura limitada)
CREATE ROLE chatbot_app;
GRANT SELECT, INSERT, UPDATE ON chatbot_conversation TO chatbot_app;
GRANT SELECT, INSERT, UPDATE ON chatbot_query TO chatbot_app;
GRANT SELECT ON chatbot_groq_service TO chatbot_app;
```

---

**¡Base de datos optimizada! 🗄️**

Continúa con:
- [Manual de Instalación](MANUAL_INSTALACION.md)
- [Manual de Usuario](MANUAL_USUARIO.md)
- [Manual de Desarrollo](MANUAL_DESARROLLO.md)
- [Manual de Despliegue](MANUAL_DESPLIEGUE.md)
