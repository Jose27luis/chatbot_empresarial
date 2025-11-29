# Manual de Despliegue - Chatbot Empresarial

## 📋 Tabla de Contenidos

1. [Preparación para Producción](#preparación-para-producción)
2. [Configuración del Servidor](#configuración-del-servidor)
3. [Nginx como Proxy Reverso](#nginx-como-proxy-reverso)
4. [SSL/HTTPS con Let's Encrypt](#sslhttps-con-lets-encrypt)
5. [Systemd Service](#systemd-service)
6. [Variables de Entorno](#variables-de-entorno)
7. [Monitoreo y Logs](#monitoreo-y-logs)
8. [Seguridad](#seguridad)
9. [Rendimiento y Escalabilidad](#rendimiento-y-escalabilidad)
10. [Troubleshooting Producción](#troubleshooting-producción)

---

## 1. Preparación para Producción

### 1.1. Checklist Pre-Despliegue

Antes de desplegar a producción, verifica:

- [ ] Módulo instalado y funcionando en desarrollo
- [ ] Todos los tests pasando correctamente
- [ ] API Key de Groq configurada
- [ ] Datos de demostración removidos (si no son necesarios)
- [ ] Backup de base de datos realizado
- [ ] Documentación actualizada
- [ ] Permisos de usuario configurados
- [ ] Logs configurados
- [ ] Certificado SSL preparado
- [ ] Dominio DNS configurado

### 1.2. Requisitos del Servidor

**Servidor Mínimo:**
- CPU: 2 cores
- RAM: 4 GB
- Disco: 40 GB SSD
- Red: 100 Mbps

**Servidor Recomendado (Producción):**
- CPU: 4+ cores
- RAM: 8+ GB
- Disco: 100+ GB SSD
- Red: 1 Gbps

**Sistema Operativo:**
- Ubuntu 20.04 LTS / 22.04 LTS (recomendado)
- Debian 11+
- CentOS 8+ / Rocky Linux 8+

### 1.3. Software Necesario

```bash
# Actualizar sistema
sudo apt update && sudo apt upgrade -y

# Instalar dependencias
sudo apt install -y \
    python3 \
    python3-pip \
    postgresql \
    postgresql-client \
    nginx \
    git \
    supervisor \
    certbot \
    python3-certbot-nginx
```

---

## 2. Configuración del Servidor

### 2.1. PostgreSQL

```bash
# Configurar PostgreSQL para producción
sudo nano /etc/postgresql/14/main/postgresql.conf
```

Ajustar parámetros:

```conf
# Conexiones
max_connections = 100

# Memoria
shared_buffers = 256MB
effective_cache_size = 1GB
maintenance_work_mem = 128MB
work_mem = 16MB

# WAL (Write-Ahead Logging)
wal_buffers = 16MB
checkpoint_completion_target = 0.9

# Query Planner
random_page_cost = 1.1  # Para SSD
effective_io_concurrency = 200

# Logging
log_destination = 'stderr'
logging_collector = on
log_directory = '/var/log/postgresql'
log_filename = 'postgresql-%Y-%m-%d.log'
log_line_prefix = '%t [%p]: [%l-1] user=%u,db=%d,app=%a,client=%h '
log_min_duration_statement = 1000  # Log queries > 1s
```

Reiniciar PostgreSQL:

```bash
sudo systemctl restart postgresql
```

### 2.2. Configuración Odoo

```bash
# Editar configuración de Odoo
sudo nano /etc/odoo/odoo.conf
```

```ini
[options]
# Servidor
http_port = 8069
db_host = localhost
db_port = 5432
db_user = odoo
db_password = tu_password_seguro

# Workers (4 cores = 9 workers)
workers = 9
max_cron_threads = 2

# Límites de memoria
limit_memory_hard = 2684354560  # 2.5 GB
limit_memory_soft = 2147483648  # 2 GB
limit_request = 8192
limit_time_cpu = 600
limit_time_real = 1200

# Logs
logfile = /var/log/odoo/odoo-server.log
log_level = warn

# Seguridad
admin_passwd = tu_password_master_seguro
list_db = False
dbfilter = ^nombre_base_datos$

# Proxy
proxy_mode = True

# Addons
addons_path = /opt/odoo/odoo18/addons,/opt/odoo/custom-addons
```

### 2.3. Fórmula de Workers

```
workers = (número_cpus * 2) + 1

Ejemplos:
- 2 CPUs = 5 workers
- 4 CPUs = 9 workers
- 8 CPUs = 17 workers
```

---

## 3. Nginx como Proxy Reverso

### 3.1. Instalar y Configurar Nginx

```bash
# Instalar Nginx
sudo apt install nginx -y

# Crear configuración para Odoo
sudo nano /etc/nginx/sites-available/odoo
```

### 3.2. Configuración Nginx (HTTP - Temporal)

```nginx
# Upstream Odoo
upstream odoo {
    server 127.0.0.1:8069;
}

upstream odoochat {
    server 127.0.0.1:8072;
}

# Redirigir HTTP a HTTPS
server {
    listen 80;
    server_name tu-dominio.com www.tu-dominio.com;

    # Temporal: permitir HTTP para configurar SSL
    # Después cambiar a: return 301 https://$server_name$request_uri;

    location / {
        proxy_pass http://odoo;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_redirect off;
    }

    # WebSocket (para chat en tiempo real)
    location /websocket {
        proxy_pass http://odoochat;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
    }

    # Caché de archivos estáticos
    location ~* /web/static/ {
        proxy_cache_valid 200 60m;
        proxy_buffering on;
        expires 864000;
        proxy_pass http://odoo;
    }

    # Tamaño máximo de subida
    client_max_body_size 100M;
}
```

### 3.3. Activar Sitio

```bash
# Crear enlace simbólico
sudo ln -s /etc/nginx/sites-available/odoo /etc/nginx/sites-enabled/odoo

# Eliminar sitio por defecto
sudo rm /etc/nginx/sites-enabled/default

# Verificar configuración
sudo nginx -t

# Reiniciar Nginx
sudo systemctl restart nginx
sudo systemctl enable nginx
```

---

## 4. SSL/HTTPS con Let's Encrypt

### 4.1. Obtener Certificado SSL

```bash
# Instalar Certbot
sudo apt install certbot python3-certbot-nginx -y

# Obtener certificado (automático con Nginx)
sudo certbot --nginx -d tu-dominio.com -d www.tu-dominio.com

# Responder las preguntas:
# - Email: tu@email.com
# - Aceptar términos: Y
# - Compartir email: N (opcional)
# - Redirigir HTTP a HTTPS: 2 (Sí)
```

### 4.2. Configuración HTTPS (Post-Certbot)

Certbot modifica automáticamente la configuración. Verifica:

```bash
sudo nano /etc/nginx/sites-available/odoo
```

Debería verse así:

```nginx
# HTTP → HTTPS redirect
server {
    listen 80;
    server_name tu-dominio.com www.tu-dominio.com;
    return 301 https://$server_name$request_uri;
}

# HTTPS server
server {
    listen 443 ssl http2;
    server_name tu-dominio.com www.tu-dominio.com;

    # SSL Certificates (gestionado por Certbot)
    ssl_certificate /etc/letsencrypt/live/tu-dominio.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/tu-dominio.com/privkey.pem;
    include /etc/letsencrypt/options-ssl-nginx.conf;
    ssl_dhparam /etc/letsencrypt/ssl-dhparams.pem;

    # Security headers
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;

    # Logs
    access_log /var/log/nginx/odoo-access.log;
    error_log /var/log/nginx/odoo-error.log;

    # Proxy settings
    location / {
        proxy_pass http://odoo;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_redirect off;

        # Timeouts
        proxy_connect_timeout 600s;
        proxy_send_timeout 600s;
        proxy_read_timeout 600s;
    }

    # WebSocket
    location /websocket {
        proxy_pass http://odoochat;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Static files caching
    location ~* /web/static/ {
        proxy_cache_valid 200 60m;
        proxy_buffering on;
        expires 864000;
        proxy_pass http://odoo;
        add_header Cache-Control "public, max-age=864000";
    }

    # Client body size
    client_max_body_size 100M;

    # Gzip compression
    gzip on;
    gzip_types text/css text/javascript application/javascript application/json;
    gzip_min_length 1000;
}
```

### 4.3. Renovación Automática SSL

```bash
# Verificar renovación automática
sudo certbot renew --dry-run

# Certbot crea automáticamente un cron job en:
# /etc/cron.d/certbot
# O un timer systemd:
sudo systemctl list-timers | grep certbot
```

---

## 5. Systemd Service

### 5.1. Crear Servicio Systemd

```bash
sudo nano /etc/systemd/system/odoo.service
```

```ini
[Unit]
Description=Odoo 18
Documentation=https://www.odoo.com
After=network.target postgresql.service
Requires=postgresql.service

[Service]
Type=simple
User=odoo
Group=odoo
WorkingDirectory=/opt/odoo/odoo18

# Variables de entorno
Environment="GROQ_API_KEY=gsk_tu_api_key_de_produccion"
Environment="ODOO_RC=/etc/odoo/odoo.conf"

# Comando de ejecución
ExecStart=/opt/odoo/odoo18/odoo-bin -c /etc/odoo/odoo.conf

# Restart policy
Restart=always
RestartSec=10

# Límites de recursos
LimitNOFILE=65535
LimitNPROC=8192

# Logging
StandardOutput=journal
StandardError=journal
SyslogIdentifier=odoo

[Install]
WantedBy=multi-user.target
```

### 5.2. Activar y Gestionar Servicio

```bash
# Recargar systemd
sudo systemctl daemon-reload

# Habilitar inicio automático
sudo systemctl enable odoo

# Iniciar servicio
sudo systemctl start odoo

# Ver estado
sudo systemctl status odoo

# Ver logs
sudo journalctl -u odoo -f

# Reiniciar
sudo systemctl restart odoo

# Detener
sudo systemctl stop odoo
```

---

## 6. Variables de Entorno

### 6.1. Configuración Segura de API Keys

**Opción 1: Systemd Service (Recomendado)**

Ya configurado en la sección anterior en el archivo `/etc/systemd/system/odoo.service`.

**Opción 2: Archivo .env**

```bash
# Crear archivo de entorno
sudo nano /opt/odoo/.env
```

```bash
# API Keys
GROQ_API_KEY=gsk_tu_api_key_de_produccion

# Database
DB_HOST=localhost
DB_PORT=5432
DB_USER=odoo
DB_PASSWORD=tu_password_seguro
```

Proteger el archivo:

```bash
sudo chown odoo:odoo /opt/odoo/.env
sudo chmod 600 /opt/odoo/.env
```

Cargar en el servicio:

```ini
[Service]
EnvironmentFile=/opt/odoo/.env
```

---

## 7. Monitoreo y Logs

### 7.1. Configurar Logs

```bash
# Crear directorio de logs
sudo mkdir -p /var/log/odoo
sudo chown odoo:odoo /var/log/odoo

# Configurar rotación de logs
sudo nano /etc/logrotate.d/odoo
```

```conf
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

### 7.2. Ver Logs

```bash
# Logs de Odoo
sudo tail -f /var/log/odoo/odoo-server.log

# Logs de systemd
sudo journalctl -u odoo -f

# Filtrar errores
sudo tail -f /var/log/odoo/odoo-server.log | grep ERROR

# Filtrar chatbot
sudo tail -f /var/log/odoo/odoo-server.log | grep -i chatbot

# Logs de Nginx
sudo tail -f /var/log/nginx/odoo-access.log
sudo tail -f /var/log/nginx/odoo-error.log
```

### 7.3. Monitoreo con Prometheus (Opcional)

```bash
# Instalar node_exporter
wget https://github.com/prometheus/node_exporter/releases/download/v1.6.1/node_exporter-1.6.1.linux-amd64.tar.gz
tar xvfz node_exporter-1.6.1.linux-amd64.tar.gz
sudo mv node_exporter-1.6.1.linux-amd64/node_exporter /usr/local/bin/
sudo useradd -rs /bin/false node_exporter

# Crear servicio
sudo nano /etc/systemd/system/node_exporter.service
```

```ini
[Unit]
Description=Node Exporter
After=network.target

[Service]
User=node_exporter
Group=node_exporter
Type=simple
ExecStart=/usr/local/bin/node_exporter

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable node_exporter
sudo systemctl start node_exporter
```

---

## 8. Seguridad

### 8.1. Firewall (UFW)

```bash
# Instalar UFW
sudo apt install ufw -y

# Permitir SSH
sudo ufw allow 22/tcp

# Permitir HTTP y HTTPS
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp

# Denegar acceso directo a Odoo desde exterior
sudo ufw deny 8069/tcp

# Activar firewall
sudo ufw enable

# Ver estado
sudo ufw status
```

### 8.2. Fail2Ban para SSH

```bash
# Instalar fail2ban
sudo apt install fail2ban -y

# Configurar
sudo nano /etc/fail2ban/jail.local
```

```ini
[sshd]
enabled = true
port = 22
filter = sshd
logpath = /var/log/auth.log
maxretry = 3
bantime = 3600
```

```bash
sudo systemctl enable fail2ban
sudo systemctl start fail2ban
```

### 8.3. Seguridad PostgreSQL

```bash
# Editar pg_hba.conf
sudo nano /etc/postgresql/14/main/pg_hba.conf
```

```conf
# Solo permitir conexiones locales
local   all             postgres                                peer
local   all             odoo                                    md5
host    all             odoo            127.0.0.1/32            md5
host    all             odoo            ::1/128                 md5

# Denegar todo lo demás
host    all             all             0.0.0.0/0               reject
```

```bash
sudo systemctl restart postgresql
```

### 8.4. Rate Limiting Nginx

```nginx
# Agregar al bloque http en /etc/nginx/nginx.conf
http {
    # ... configuración existente ...

    # Rate limiting
    limit_req_zone $binary_remote_addr zone=chatbot:10m rate=10r/s;

    # ...
}

# En el server block del chatbot
location /chatbot/ {
    limit_req zone=chatbot burst=20 nodelay;
    proxy_pass http://odoo;
    # ... resto de configuración ...
}
```

---

## 9. Rendimiento y Escalabilidad

### 9.1. Caché con Redis (Opcional)

```bash
# Instalar Redis
sudo apt install redis-server -y

# Configurar Odoo para usar Redis
sudo pip3 install redis
```

En `odoo.conf`:

```ini
[options]
# ... otras configuraciones ...
session_store = redis
redis_host = localhost
redis_port = 6379
redis_dbindex = 1
redis_pass = tu_password_redis
```

### 9.2. CDN para Archivos Estáticos

Configurar Nginx para servir estáticos desde CDN:

```nginx
location ~* /web/static/ {
    # Si tienes CDN, agregar header
    add_header Access-Control-Allow-Origin "https://tu-cdn.com";

    # Caché agresivo
    expires 365d;
    add_header Cache-Control "public, immutable";

    proxy_pass http://odoo;
}
```

### 9.3. Optimización PostgreSQL

```sql
-- Vacuum automático
ALTER SYSTEM SET autovacuum = on;
ALTER SYSTEM SET autovacuum_max_workers = 3;

-- Análisis de queries lentas
ALTER SYSTEM SET log_min_duration_statement = 500;

-- Recargar configuración
SELECT pg_reload_conf();
```

---

## 10. Troubleshooting Producción

### 10.1. Odoo No Inicia

```bash
# Ver logs detallados
sudo journalctl -u odoo -n 100 --no-pager

# Verificar permisos
sudo chown -R odoo:odoo /opt/odoo
sudo chown -R odoo:odoo /var/log/odoo

# Verificar configuración
sudo -u odoo /opt/odoo/odoo18/odoo-bin -c /etc/odoo/odoo.conf --test-enable --stop-after-init

# Verificar puerto
sudo netstat -tlnp | grep 8069
```

### 10.2. Nginx 502 Bad Gateway

```bash
# Verificar que Odoo está corriendo
sudo systemctl status odoo

# Ver logs de Nginx
sudo tail -f /var/log/nginx/odoo-error.log

# Verificar conectividad
curl http://localhost:8069/web/database/selector
```

### 10.3. Alto Uso de Memoria

```bash
# Ver uso de memoria
free -h
htop

# Ver procesos de Odoo
ps aux | grep odoo

# Reducir workers si es necesario
# Editar /etc/odoo/odoo.conf y reducir 'workers'
sudo systemctl restart odoo
```

### 10.4. Certificado SSL Expirado

```bash
# Ver fecha de expiración
sudo certbot certificates

# Renovar manualmente
sudo certbot renew

# Forzar renovación
sudo certbot renew --force-renewal
```

---

## 📊 Checklist de Producción

- [ ] Servidor configurado con requisitos adecuados
- [ ] PostgreSQL optimizado
- [ ] Odoo configurado con workers
- [ ] Nginx instalado y configurado
- [ ] SSL/HTTPS activo (Let's Encrypt)
- [ ] Systemd service creado y activo
- [ ] Variables de entorno configuradas (GROQ_API_KEY)
- [ ] Logs configurados y rotando
- [ ] Firewall (UFW) activado
- [ ] Fail2Ban configurado
- [ ] Backup automático programado
- [ ] Monitoreo activo
- [ ] Dominio DNS apuntando al servidor
- [ ] Rate limiting configurado
- [ ] Módulo chatbot instalado y funcionando

---

**¡Listo para producción! 🚀**

Continúa con:
- [Manual de Instalación](MANUAL_INSTALACION.md)
- [Manual de Usuario](MANUAL_USUARIO.md)
- [Manual de Desarrollo](MANUAL_DESARROLLO.md)
- [Manual de Base de Datos](MANUAL_BASE_DATOS.md)
