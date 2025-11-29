# Chatbot Empresarial - Módulo Odoo 18

<p align="center">
  <img src="https://img.shields.io/badge/Odoo-18.0-714B67?style=for-the-badge&logo=odoo" alt="Odoo 18">
  <img src="https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/AI-Groq%20%7C%20LLaMA-FF6B6B?style=for-the-badge" alt="AI Powered">
  <img src="https://img.shields.io/badge/License-LGPL--3-green?style=for-the-badge" alt="License LGPL-3">
</p>

## 📋 Descripción

**Asistente virtual inteligente** potenciado por IA que permite consultar datos del ERP Odoo mediante **lenguaje natural**. Integra **Groq API** con modelos de lenguaje de última generación (LLaMA 3.3 70B, Mixtral) para proporcionar respuestas contextuales, análisis avanzado y formateo inteligente de datos.

```
Usuario: ¿Cuántas ventas tenemos este mes?
Chatbot: En el mes actual tienes 45 ventas confirmadas por un total de S/ 125,450.00

Usuario: ¿Y las pendientes de facturar?
Chatbot: Hay 13 ventas confirmadas pendientes de facturar por S/ 28,900.00

Usuario: ponlo en tabla
Chatbot: [Muestra tabla formateada con las ventas]
```

---

## ✨ Características Principales

- 🗣️ **Consultas en Lenguaje Natural** - Pregunta como lo harías a un colega
- 🧠 **Powered by Groq AI** - Respuestas inteligentes con LLaMA 3.3 70B
- 📊 **Integración Completa** - Ventas, Facturación, Inventario, Clientes, Productos
- 🎯 **Detección Automática** - Identifica tipo de consulta y períodos temporales
- 🎨 **Reformateo Inteligente** - Convierte respuestas a tablas ASCII
- 💬 **Contexto de Conversación** - Recuerda el hilo de la conversación
- 🔌 **API REST** - Endpoints para integración externa
- 📝 **Generación de SQL** - Convierte lenguaje natural a consultas SQL
- ⚡ **Tiempo Real** - Datos actualizados del ERP

---

## 🚀 Inicio Rápido

### Instalación en 3 Pasos

```bash
# 1. Clonar repositorio
git clone https://github.com/Jose27luis/chatbot_empresarial.git
cd chatbot_empresarial

# 2. Instalar dependencia
pip install groq

# 3. Configurar API Key
export GROQ_API_KEY="gsk_tu_api_key_aqui"
```

Luego instalar el módulo desde **Odoo → Aplicaciones → Chatbot Empresarial**

> **📖 Para instalación completa, ver:** [Manual de Instalación](MANUAL_INSTALACION.md)

---

## 📚 Documentación Completa

El proyecto incluye 5 manuales completos y detallados:

### 1. 📥 [Manual de Instalación](MANUAL_INSTALACION.md)
Instalación paso a paso del módulo en tu servidor Odoo.

**Contenido:**
- Requisitos previos
- Instalación de dependencias (Python, Groq)
- Ubicación del módulo
- Configuración de Groq API Key
- Instalación en Odoo
- Verificación y troubleshooting

**Para quién:** Administradores de sistemas, DevOps

---

### 2. 👤 [Manual de Usuario](MANUAL_USUARIO.md)
Guía completa para usuarios finales del chatbot.

**Contenido:**
- Cómo acceder al chatbot
- Interfaz y componentes
- Tipos de consultas (ventas, facturas, inventario, clientes, productos)
- 50+ ejemplos de preguntas
- Funciones avanzadas (reformateo, contexto)
- Tips y mejores prácticas
- FAQ y solución de problemas

**Para quién:** Usuarios finales, vendedores, gerentes

---

### 3. 💻 [Manual de Desarrollo](MANUAL_DESARROLLO.md)
Documentación técnica para desarrolladores.

**Contenido:**
- Arquitectura del sistema
- Estructura del módulo
- Modelos ORM (conversation, query, groq_service)
- Vistas y templates XML
- Controladores y API REST
- Frontend (JavaScript/Owl)
- Integración Groq API
- Personalización y extensión
- Testing y debugging

**Para quién:** Desarrolladores Python/Odoo, programadores

---

### 4. 🗄️ [Manual de Base de Datos](MANUAL_BASE_DATOS.md)
Gestión y administración de la base de datos.

**Contenido:**
- Estructura de tablas (DDL completo)
- Relaciones y foreign keys
- Generación de datos de demostración
- Consultas SQL útiles (estadísticas, análisis)
- Backup y restauración
- Migración de datos
- Optimización e índices
- Seguridad y permisos

**Para quién:** DBAs, administradores de sistemas

---

### 5. 🚀 [Manual de Despliegue](MANUAL_DESPLIEGUE.md)
Configuración para ambientes de producción.

**Contenido:**
- Preparación del servidor
- Configuración PostgreSQL/Odoo para producción
- Nginx como proxy reverso
- SSL/HTTPS con Let's Encrypt
- Systemd service
- Variables de entorno seguras
- Monitoreo y logs
- Firewall y seguridad
- Rendimiento y escalabilidad
- Troubleshooting en producción

**Para quién:** DevOps, administradores de sistemas

---

## 🎯 Casos de Uso

| Caso de Uso | Beneficio |
|-------------|-----------|
| **Consultar ventas del día** | Sin navegar por menús complejos |
| **Verificar inventario bajo** | Alertas instantáneas de stock |
| **Analizar tendencias** | Comparaciones y análisis rápidos |
| **Capacitar nuevos usuarios** | Interface intuitiva en lenguaje natural |
| **Reportes ejecutivos** | Información crítica en segundos |
| **Atención al cliente** | Respuestas rápidas sobre pedidos |

---

## 🔧 Tecnologías

| Tecnología | Versión | Uso |
|------------|---------|-----|
| **Odoo** | 18.0+ | Framework ERP |
| **Python** | 3.8+ | Backend |
| **PostgreSQL** | 12+ | Base de datos |
| **Groq API** | Latest | LLM (LLaMA 3.3 70B) |
| **Owl Framework** | 2.0 | Frontend (JavaScript) |
| **Nginx** | Latest | Proxy reverso (opcional) |

---

## 📦 Estructura del Proyecto

```
chatbot_empresarial/
├── 📄 README.md                    # Este archivo
├── 📘 MANUAL_INSTALACION.md        # Guía de instalación
├── 📗 MANUAL_USUARIO.md            # Guía para usuarios
├── 📙 MANUAL_DESARROLLO.md         # Guía para desarrolladores
├── 📕 MANUAL_BASE_DATOS.md         # Guía de base de datos
├── 📔 MANUAL_DESPLIEGUE.md         # Guía de producción
├── 📜 __manifest__.py              # Metadatos del módulo
│
├── 📁 models/                      # Modelos Python (ORM)
│   ├── chatbot_conversation.py
│   ├── chatbot_query.py
│   └── chatbot_groq_service.py
│
├── 📁 views/                       # Vistas XML
│   ├── chatbot_views.xml
│   ├── chatbot_groq_views.xml
│   └── chatbot_menu.xml
│
├── 📁 controllers/                 # API REST
│   └── main.py
│
├── 📁 static/                      # Frontend
│   └── src/
│       ├── js/
│       ├── css/
│       └── xml/
│
├── 📁 security/                    # Permisos
│   └── ir.model.access.csv
│
└── 📁 scripts/                     # Utilidades
    ├── generate_demo_data.py
    └── run_demo_data.sh
```

---

## ⚡ Instalación Rápida

### Requisitos Mínimos

- ✅ Odoo 18 instalado
- ✅ Python 3.8+
- ✅ PostgreSQL 12+
- ✅ Cuenta Groq API (gratis)

### Comandos

```bash
# 1. Ir al directorio de addons
cd /opt/odoo/odoo18/addons

# 2. Clonar repositorio
sudo git clone https://github.com/Jose27luis/chatbot_empresarial.git

# 3. Permisos
sudo chown -R odoo:odoo chatbot_empresarial

# 4. Instalar Groq
pip install groq

# 5. Configurar API Key
echo 'export GROQ_API_KEY="gsk_tu_api_key"' >> ~/.bashrc
source ~/.bashrc

# 6. Reiniciar Odoo
sudo systemctl restart odoo

# 7. Instalar desde Odoo UI:
#    Aplicaciones → Actualizar lista → Buscar "Chatbot Empresarial" → Instalar
```

---

## 🎓 Ejemplos de Uso

### Consultas de Ventas

```
Usuario: ¿Cuántas ventas tenemos este mes?
Bot: En el mes actual tienes 12 ventas confirmadas por S/ 67,890.00

Usuario: ¿Cuál es el top 5 de clientes?
Bot: [Lista formateada con los 5 mejores clientes por monto]
```

### Consultas de Inventario

```
Usuario: ¿Qué productos tienen poco stock?
Bot: Hay 8 productos con menos de 10 unidades:
     1. Laptop HP 15 - 7 unidades
     2. Mouse Logitech - 4 unidades
     ...
```

### Reformateo Inteligente

```
Usuario: Ventas de esta semana
Bot: [Respuesta en texto]

Usuario: ponlo en tabla
Bot: [Misma información en tabla ASCII formateada]
```

> **📖 Ver más ejemplos en:** [Manual de Usuario](MANUAL_USUARIO.md)

---

## 🔐 Seguridad

- ✅ Control de acceso por usuario
- ✅ API Key encriptada
- ✅ Comunicación HTTPS
- ✅ Solo lectura (no modifica datos)
- ✅ Logs de auditoría

---

## 🌟 Características Avanzadas

### Detección de Períodos Temporales

El chatbot entiende referencias temporales:
- "hoy", "ayer"
- "esta semana", "semana pasada"
- "este mes", "mes pasado"
- "últimos 7 días", "últimos 30 días"

### Contexto de Conversación

```
Usuario: ¿Cuántas ventas tenemos?
Bot: Tienes 45 ventas confirmadas

Usuario: ¿Y cuántas están facturadas?  👈 Entiende "de esas 45"
Bot: De esas 45 ventas, 32 están facturadas
```

### Integración con Groq API

- Modelos: LLaMA 3.3 70B, Mixtral 8x7B, Gemma 2 9B
- Plan gratuito: 14,400 requests/día
- Temperature ajustable
- Max tokens configurable

---

## 📊 API REST Endpoints

El módulo expone endpoints REST para integración:

| Endpoint | Método | Descripción |
|----------|--------|-------------|
| `/chatbot/conversation/create` | POST | Crear conversación |
| `/chatbot/conversation/messages` | POST | Obtener mensajes |
| `/chatbot/query/process` | POST | Procesar consulta |

> **📖 Documentación completa:** [Manual de Desarrollo](MANUAL_DESARROLLO.md)

---

## 🧪 Datos de Demostración

Genera datos de prueba para el chatbot:

```bash
cd /opt/odoo/odoo18/addons/chatbot_empresarial
sudo ./run_demo_data.sh nombre_base_datos
```

**Crea:**
- 10 Clientes
- 5 Categorías de productos
- 20 Productos
- 30 Órdenes de venta
- Inventario inicial
- Facturas y pagos

> **📖 Ver más detalles:** [Manual de Base de Datos](MANUAL_BASE_DATOS.md)

---

## 🔧 Configuración

### Servicio Groq

Configurar en: **Chatbot → Configuración → Servicio Groq**

| Parámetro | Recomendado | Descripción |
|-----------|-------------|-------------|
| **Modelo** | llama-3.3-70b-versatile | Modelo LLM |
| **Temperature** | 0.7 | Creatividad (0.0-2.0) |
| **Max Tokens** | 1024 | Longitud respuesta |
| **Activo** | ✓ | Habilitar Groq |

---

## 🚀 Despliegue en Producción

### Checklist

- [ ] Servidor con requisitos adecuados
- [ ] PostgreSQL optimizado
- [ ] Nginx como proxy reverso
- [ ] SSL/HTTPS configurado
- [ ] Firewall activo
- [ ] Backups automáticos
- [ ] Monitoreo configurado
- [ ] API Key en variable de entorno

> **📖 Guía completa de producción:** [Manual de Despliegue](MANUAL_DESPLIEGUE.md)

---

## 📈 Roadmap

### En Desarrollo
- [ ] Exportación a Excel/PDF
- [ ] Gráficos interactivos
- [ ] Sugerencias automáticas
- [ ] Modo multiidioma

### Planeadas
- [ ] Integración WhatsApp/Telegram
- [ ] Análisis predictivo
- [ ] Alertas proactivas
- [ ] Dashboard de analíticas

---

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas!

1. Fork el proyecto
2. Crea tu feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add: AmazingFeature'`)
4. Push a la branch (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

---

## 📝 Licencia

**LGPL-3** - Lesser General Public License v3

Este módulo es software libre. Puedes redistribuirlo y/o modificarlo bajo los términos de la GNU LGPL-3.

---

## 👥 Autor

**Tu Empresa**
- Website: https://www.tuempresa.com
- Email: soporte@tuempresa.com

---

## 🙏 Agradecimientos

- **Odoo Community** - Por el framework ERP
- **Groq** - Por acceso a LLMs potentes
- **Meta AI** - Por los modelos LLaMA

---

## 📧 Soporte

¿Necesitas ayuda?

- 📘 **Instalación**: Ver [MANUAL_INSTALACION.md](MANUAL_INSTALACION.md)
- 📗 **Uso**: Ver [MANUAL_USUARIO.md](MANUAL_USUARIO.md)
- 📙 **Desarrollo**: Ver [MANUAL_DESARROLLO.md](MANUAL_DESARROLLO.md)
- 📕 **Base de Datos**: Ver [MANUAL_BASE_DATOS.md](MANUAL_BASE_DATOS.md)
- 📔 **Producción**: Ver [MANUAL_DESPLIEGUE.md](MANUAL_DESPLIEGUE.md)
- 🐛 **Issues**: [GitHub Issues](https://github.com/Jose27luis/chatbot_empresarial/issues)

---

<p align="center">
  <strong>⭐ Si este proyecto te resulta útil, considera darle una estrella en GitHub ⭐</strong>
</p>

<p align="center">
  <strong>¡Gracias por usar Chatbot Empresarial! 🎉</strong>
</p>

---

**Última actualización:** Noviembre 2025
