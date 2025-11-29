# Manual de Instalación - Chatbot Empresarial

## 📋 Tabla de Contenidos

1. [Requisitos Previos](#requisitos-previos)
2. [Instalación de Dependencias](#instalación-de-dependencias)
3. [Ubicación del Módulo](#ubicación-del-módulo)
4. [Configuración de Groq API](#configuración-de-groq-api)
5. [Instalación en Odoo](#instalación-en-odoo)
6. [Verificación de Instalación](#verificación-de-instalación)
7. [Configuración Inicial](#configuración-inicial)
8. [Solución de Problemas](#solución-de-problemas)

---

## 1. Requisitos Previos

### Software Requerido

| Software | Versión Mínima | Recomendada | Notas |
|----------|----------------|-------------|-------|
| **Odoo** | 18.0 | 18.0+ | Framework ERP |
| **Python** | 3.8 | 3.10+ | Lenguaje de programación |
| **PostgreSQL** | 12 | 14+ | Base de datos |
| **pip** | 20.0 | Latest | Gestor de paquetes Python |
| **Git** | 2.20 | Latest | Control de versiones (opcional) |

### Cuenta Groq API

Necesitarás una cuenta en Groq para usar el asistente con IA:

1. Visita: [https://console.groq.com](https://console.groq.com)
2. Crea una cuenta gratuita
3. Ve a "API Keys" en el panel
4. Genera una nueva API Key
5. Guarda la API Key (formato: `gsk_...`)

**Plan Gratuito de Groq:**
- ✅ 14,400 requests por día
- ✅ ~30 requests por minuto
- ✅ Acceso a modelos LLaMA 3.3, Mixtral, Gemma
- ✅ Sin tarjeta de crédito requerida

### Verificar Odoo Instalado

```bash
# Verificar que Odoo está instalado
odoo --version

# O si usas servicio systemd
sudo systemctl status odoo

# Verificar ubicación de instalación
which odoo-bin
# Salida esperada: /opt/odoo/odoo18/odoo-bin o similar
```

### Verificar Python y PostgreSQL

```bash
# Verificar Python
python3 --version
# Salida esperada: Python 3.8.x o superior

# Verificar pip
pip3 --version

# Verificar PostgreSQL
sudo -u postgres psql --version
# Salida esperada: psql (PostgreSQL) 12.x o superior

# Verificar servicio PostgreSQL
sudo systemctl status postgresql
```

---

## 2. Instalación de Dependencias

### 2.1. Activar Entorno Virtual (si aplica)

Si tu instalación de Odoo usa un entorno virtual:

```bash
# Ubicación común del entorno virtual
source /opt/odoo/venv/bin/activate

# O según tu instalación
source /usr/local/odoo/venv/bin/activate

# Verificar que estás en el entorno virtual
which python
# Debe mostrar: /opt/odoo/venv/bin/python (o similar)
```

### 2.2. Instalar Biblioteca Groq

```bash
# Instalar groq
pip install groq

# O con pip3
pip3 install groq

# Verificar instalación
python -c "import groq; print('✅ Groq instalado correctamente')"
python -c "import groq; print(groq.__version__)"
```

**Si hay errores de permisos:**

```bash
# Instalar con usuario
pip install --user groq

# O con sudo (solo si no usas entorno virtual)
sudo pip3 install groq
```

### 2.3. Dependencias Adicionales (Opcionales)

Estas dependencias ya deberían estar instaladas con Odoo:

```bash
# Si necesitas instalarlas manualmente
pip install python-dateutil requests psycopg2-binary
```

---

## 3. Ubicación del Módulo

### 3.1. Opción A: Clonar desde GitHub

```bash
# Ir al directorio de addons de Odoo
cd /opt/odoo/odoo18/addons

# Clonar el repositorio
sudo git clone https://github.com/Jose27luis/chatbot_empresarial.git

# Asignar permisos al usuario odoo
sudo chown -R odoo:odoo /opt/odoo/odoo18/addons/chatbot_empresarial

# Verificar contenido
ls -la /opt/odoo/odoo18/addons/chatbot_empresarial
```

### 3.2. Opción B: Copiar Manualmente

Si tienes el módulo en otra ubicación:

```bash
# Copiar desde ubicación actual
sudo cp -r /ruta/origen/chatbot_empresarial /opt/odoo/odoo18/addons/

# Asignar permisos
sudo chown -R odoo:odoo /opt/odoo/odoo18/addons/chatbot_empresarial
sudo chmod -R 755 /opt/odoo/odoo18/addons/chatbot_empresarial
```

### 3.3. Opción C: Enlace Simbólico

Para desarrollo, puedes usar un enlace simbólico:

```bash
# Crear enlace simbólico desde tu directorio de desarrollo
sudo ln -s /home/tu_usuario/proyectos/chatbot_empresarial /opt/odoo/odoo18/addons/

# Verificar enlace
ls -la /opt/odoo/odoo18/addons/ | grep chatbot
```

### 3.4. Verificar Ubicación

```bash
# Verificar que el módulo está en el lugar correcto
ls -la /opt/odoo/odoo18/addons/chatbot_empresarial

# Debe mostrar:
# __init__.py
# __manifest__.py
# models/
# views/
# controllers/
# etc.
```

---

## 4. Configuración de Groq API

Tienes dos opciones para configurar tu API Key de Groq:

### 4.1. Opción A: Variable de Entorno (Recomendado)

Esta opción es más segura para producción.

#### Método 1: Archivo de Sistema

```bash
# Editar archivo de entorno
sudo nano /etc/environment

# Agregar al final:
GROQ_API_KEY="gsk_tu_api_key_aqui"

# Guardar y salir (Ctrl+O, Enter, Ctrl+X)

# Recargar entorno
source /etc/environment

# Verificar
echo $GROQ_API_KEY
```

#### Método 2: Profile del Usuario Odoo

```bash
# Editar .bashrc del usuario odoo
sudo -u odoo nano /home/odoo/.bashrc

# Agregar al final:
export GROQ_API_KEY="gsk_tu_api_key_aqui"

# Guardar y recargar
source /home/odoo/.bashrc
```

#### Método 3: Systemd Service (Más Seguro)

```bash
# Editar el servicio de Odoo
sudo systemctl edit odoo

# Agregar:
[Service]
Environment="GROQ_API_KEY=gsk_tu_api_key_aqui"

# Guardar y recargar
sudo systemctl daemon-reload
```

### 4.2. Opción B: Desde Interfaz de Odoo

Puedes configurar la API Key después de instalar el módulo:

1. Instalar el módulo (ver sección siguiente)
2. Ir a: **Chatbot → Configuración → Servicio Groq**
3. Ingresar tu API Key en el campo "API Key de Groq"
4. Configurar otros parámetros
5. Guardar

---

## 5. Instalación en Odoo

### 5.1. Reiniciar Odoo

Primero, reinicia Odoo para que reconozca el nuevo módulo:

```bash
# Si usas systemd
sudo systemctl restart odoo

# Verificar que el servicio está corriendo
sudo systemctl status odoo

# O si usas service
sudo service odoo restart

# Verificar logs para errores
sudo tail -f /var/log/odoo/odoo-server.log
```

### 5.2. Actualizar Lista de Aplicaciones

1. Abrir Odoo en el navegador
   - URL: `http://tu-servidor:8069` o `https://tu-dominio.com`

2. Iniciar sesión como administrador

3. Ir al menú **Aplicaciones**

4. Remover filtros de búsqueda
   - Hacer clic en la "X" del filtro "Apps"
   - Esto es importante para ver módulos no oficiales

5. Hacer clic en el botón "⚙️ Actualizar lista de aplicaciones"
   - Confirmar la actualización

6. Esperar a que termine la actualización

### 5.3. Buscar e Instalar el Módulo

1. En el buscador de Aplicaciones, escribir: **Chatbot Empresarial**

2. Deberías ver el módulo con:
   - Nombre: "Chatbot Empresarial"
   - Descripción: "Asistente virtual para consultar datos del ERP..."

3. Hacer clic en el botón **Instalar**

4. Esperar a que complete la instalación (puede tardar 30-60 segundos)

5. El sistema puede recargar la página automáticamente

### 5.4. Verificar Instalación desde Terminal

```bash
# Ver logs de instalación
sudo tail -100 /var/log/odoo/odoo-server.log | grep chatbot

# Buscar líneas como:
# INFO ... odoo.modules.loading: loading module chatbot_empresarial
# INFO ... odoo.modules.registry: module chatbot_empresarial: creating or updating database tables
```

---

## 6. Verificación de Instalación

### 6.1. Verificar en Interfaz de Odoo

1. **Verificar Menú Principal**
   - Después de instalar, deberías ver un nuevo menú **Chatbot** en la barra superior
   - Si no aparece, actualizar la página (F5)

2. **Acceder al Asistente Virtual**
   - Hacer clic en **Chatbot → Asistente Virtual**
   - Debería abrirse la interfaz del chat

3. **Verificar Configuración**
   - Ir a **Chatbot → Configuración → Servicio Groq**
   - Verificar que existe un registro de servicio

### 6.2. Verificar en Base de Datos

```bash
# Conectar a la base de datos
sudo -u postgres psql nombre_base_datos

# Verificar tablas creadas
\dt chatbot*

# Salida esperada:
# chatbot_conversation
# chatbot_query
# chatbot_groq_service

# Verificar servicio Groq
SELECT id, name, model_name, is_active FROM chatbot_groq_service;

# Salir
\q
```

### 6.3. Prueba Básica

1. Abrir **Chatbot → Asistente Virtual**

2. Escribir una pregunta simple:
   ```
   Hola
   ```

3. Deberías recibir una respuesta del chatbot

4. Probar con una consulta de datos:
   ```
   ¿Cuántos productos tenemos?
   ```

---

## 7. Configuración Inicial

### 7.1. Configurar Servicio Groq

1. Ir a **Chatbot → Configuración → Servicio Groq**

2. Configurar los siguientes parámetros:

| Parámetro | Valor Recomendado | Descripción |
|-----------|-------------------|-------------|
| **API Key** | gsk_tu_api_key | Tu API Key de Groq (si no usas variable de entorno) |
| **Modelo** | llama-3.3-70b-versatile | Modelo más potente y preciso |
| **Temperature** | 0.7 | Balance creatividad/precisión (0.0 - 2.0) |
| **Max Tokens** | 1024 | Longitud máxima de respuesta |
| **Activo** | ✓ Marcado | Habilitar uso de Groq API |

3. Hacer clic en **Guardar**

### 7.2. Opciones de Modelos

| Modelo | Velocidad | Calidad | Uso Recomendado |
|--------|-----------|---------|-----------------|
| **llama-3.3-70b-versatile** ⭐ | Media | Excelente | Producción (recomendado) |
| llama-3.1-70b-versatile | Media | Muy Buena | Alternativa confiable |
| llama-3.1-8b-instant | Rápida | Buena | Desarrollo/pruebas |
| mixtral-8x7b-32768 | Media | Muy Buena | Contexto largo |
| gemma2-9b-it | Rápida | Buena | Uso ligero |

### 7.3. Ajustar Temperature

- **0.0 - 0.3**: Respuestas muy precisas y deterministas
- **0.4 - 0.7**: Balance entre precisión y naturalidad (recomendado)
- **0.8 - 1.2**: Respuestas más creativas y variadas
- **1.3 - 2.0**: Máxima creatividad

---

## 8. Solución de Problemas

### 8.1. Error: "Groq library not installed"

**Síntoma:**
```
ImportError: No module named 'groq'
```

**Solución:**
```bash
# Activar entorno virtual si aplica
source /opt/odoo/venv/bin/activate

# Instalar groq
pip install groq

# Reiniciar Odoo
sudo systemctl restart odoo
```

### 8.2. Error: "No se ha configurado la API Key de Groq"

**Síntoma:**
```
Exception: No se ha configurado la API Key de Groq
```

**Solución:**
```bash
# Opción 1: Variable de entorno
export GROQ_API_KEY="gsk_tu_api_key"
sudo systemctl restart odoo

# Opción 2: Configurar desde Odoo
# Ir a Chatbot → Configuración → Servicio Groq
# Ingresar API Key y guardar
```

### 8.3. No Aparece el Menú del Chatbot

**Síntoma:**
No se ve el menú "Chatbot" después de instalar

**Solución:**
```bash
# Actualizar el módulo desde terminal
sudo -u odoo /opt/odoo/odoo18/odoo-bin \
    -c /etc/odoo/odoo.conf \
    -d nombre_base_datos \
    -u chatbot_empresarial \
    --stop-after-init

# Reiniciar Odoo
sudo systemctl restart odoo

# Recargar página en el navegador (Ctrl+F5)
```

### 8.4. Error de Permisos

**Síntoma:**
```
PermissionError: [Errno 13] Permission denied
```

**Solución:**
```bash
# Asignar permisos correctos
sudo chown -R odoo:odoo /opt/odoo/odoo18/addons/chatbot_empresarial
sudo chmod -R 755 /opt/odoo/odoo18/addons/chatbot_empresarial

# Reiniciar Odoo
sudo systemctl restart odoo
```

### 8.5. Ver Logs Detallados

```bash
# Logs en tiempo real
sudo tail -f /var/log/odoo/odoo-server.log

# Filtrar solo errores
sudo tail -f /var/log/odoo/odoo-server.log | grep ERROR

# Filtrar solo chatbot
sudo tail -f /var/log/odoo/odoo-server.log | grep -i chatbot
```

---

## 🎯 Checklist de Instalación Completa

- [ ] Odoo 18 instalado y funcionando
- [ ] Python 3.8+ verificado
- [ ] PostgreSQL funcionando
- [ ] Biblioteca Groq instalada (`pip install groq`)
- [ ] Módulo en `/opt/odoo/odoo18/addons/chatbot_empresarial`
- [ ] Permisos correctos (odoo:odoo)
- [ ] API Key de Groq configurada
- [ ] Odoo reiniciado
- [ ] Lista de aplicaciones actualizada
- [ ] Módulo "Chatbot Empresarial" instalado
- [ ] Menú "Chatbot" visible en barra superior
- [ ] Servicio Groq configurado
- [ ] Prueba básica realizada

---

**¡Instalación completa! 🎉**

Continúa con:
- [Manual de Usuario](MANUAL_USUARIO.md) - Aprende a usar el chatbot
- [Manual de Base de Datos](MANUAL_BASE_DATOS.md) - Genera datos de prueba
- [Manual de Desarrollo](MANUAL_DESARROLLO.md) - Personaliza el módulo
- [Manual de Despliegue](MANUAL_DESPLIEGUE.md) - Lleva a producción
