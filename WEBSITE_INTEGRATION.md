# Integración del Chatbot con el Sitio Web de Odoo

## 🎉 Características Implementadas

Tu módulo de Chatbot Empresarial ahora está completamente integrado con el sitio web de Odoo. Estas son las funcionalidades disponibles:

### 1. Página Dedicada del Chatbot ✅
- **URL**: `https://rendertgm.site/chatbot`
- Una página completa dedicada al chatbot con diseño moderno
- Gradientes púrpura/azul con efecto visual atractivo
- Interfaz de chat interactiva con mensajes en tiempo real
- Sugerencias de preguntas frecuentes con botones
- Historial de conversación persistente (localStorage)
- Responsive design para móviles y tablets

### 2. Widget Flotante ✅
- Botón flotante circular en la esquina inferior derecha
- Chat popup de 380x500px que se abre/cierra con un clic
- Persistencia de sesión entre páginas
- Animaciones suaves de entrada/salida
- Mismo historial que la página dedicada
- **Activación**: Sitio Web → Editar → Personalizar → "Chatbot Widget Flotante"

### 3. API Pública ✅
- Endpoint `/chatbot/api/chat` para enviar mensajes
- Endpoint `/chatbot/api/history` para recuperar historial
- Gestión automática de sesiones para usuarios públicos
- Integración con Groq API para respuestas inteligentes

## 🚀 Características Técnicas

### API Pública
- **Endpoint**: `/chatbot/api/chat`
- Permite enviar mensajes al chatbot
- Gestión automática de sesiones para usuarios públicos
- Respuestas en tiempo real usando Groq API

### Assets Frontend
- **CSS**: Diseño moderno con gradientes y animaciones
- **JavaScript**: Manejo de mensajes en tiempo real
- Indicadores de escritura (typing indicators)
- Formato automático de mensajes (markdown básico)

### Gestión de Sesiones
- Sesiones persistentes usando localStorage
- Historial de conversación que se mantiene entre visitas
- Soporte para usuarios anónimos

## 📋 Guía de Activación

### Paso 1: Actualizar el Módulo

Desde la interfaz de Odoo:
1. Ve a **Aplicaciones**
2. Elimina el filtro "Aplicaciones" para ver todos los módulos
3. Busca **"Chatbot Empresarial"**
4. Haz clic en **"Actualizar"**
5. Espera a que complete la actualización

### Paso 2: Verificar la Página del Chatbot

1. Abre tu navegador
2. Ve a `https://rendertgm.site/chatbot`
3. Deberías ver la interfaz completa del chatbot
4. Prueba enviando un mensaje como "¿Cuántas ventas tenemos?"

### Paso 3: Activar el Widget Flotante (Opcional)

1. Ve a **Sitio Web** en Odoo
2. Abre cualquier página del sitio web
3. Haz clic en **Editar** (botón superior derecho)
4. Haz clic en **Personalizar** (menú superior)
5. En el panel lateral, busca **"Chatbot Widget Flotante"**
6. Activa el checkbox
7. Haz clic en **Guardar**
8. El widget aparecerá en la esquina inferior derecha

### Paso 4: Limpiar Caché del Navegador

**Importante**: Después de actualizar, limpia la caché:
- **Windows/Linux**: `Ctrl + Shift + R`
- **Mac**: `Cmd + Shift + R`
- O usa modo incógnito para probar

## 🎨 Personalización

### Cambiar Colores
Edita el archivo: `/static/src/css/chatbot_website.css`

Los colores principales están definidos en los gradientes:
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

### Modificar Mensajes de Bienvenida
Edita el archivo: `/views/chatbot_website_templates.xml`

Busca la sección de mensajes de bienvenida y personalízala.

### Ajustar Comportamiento
Edita el archivo: `/static/src/js/chatbot_website.js`

Puedes modificar:
- Tiempo de respuesta
- Formato de mensajes
- Indicadores visuales

## 🔧 Solución de Problemas

### Problema 1: El widget no aparece

**Causa**: El módulo no está actualizado o la caché no se limpió

**Solución**:
```bash
# 1. Actualizar el módulo desde Odoo
# Aplicaciones → Chatbot Empresarial → Actualizar

# 2. Limpiar caché del navegador
# Ctrl + Shift + R (Windows/Linux)
# Cmd + Shift + R (Mac)

# 3. Verificar que el widget está activado
# Sitio Web → Editar → Personalizar → "Chatbot Widget Flotante" (debe estar marcado)

# 4. Ver el código fuente de la página (Ctrl + U) y buscar:
# "chatbot_website.js" y "chatbot_website.css"
```

### Problema 2: Los mensajes se envían pero no se visualizan (texto blanco)

**Causa**: Problema de CSS con colores de texto

**Solución**:
```bash
# El archivo /static/src/css/chatbot_website.css debe contener:
# .message-content { color: #333 !important; }

# Si no está, actualiza el archivo y luego:
# 1. Actualiza el módulo desde Odoo
# 2. Limpia caché del navegador (Ctrl + Shift + R)
```

### Problema 3: Error al actualizar - "modules are needed... @web/core/network/rpc_service"

**Causa**: Incompatibilidad de importación entre frontend y backend

**Solución**:
```bash
# El archivo chatbot_website.js ya no debe importar desde @web/core
# Debe tener su propia función jsonrpc implementada

# Verifica que la primera línea del archivo sea:
# /** @odoo-module **/
#
# Y que tenga una función jsonrpc local, no una importación

# Si el error persiste, actualiza el módulo
```

### Problema 4: Error al actualizar - "El elemento xpath no se puede localizar"

**Causa**: Template del menú intenta modificar un elemento que no existe en el tema actual

**Solución**:
```bash
# Este error ocurría con el template chatbot_menu_item
# La solución fue eliminar ese template del archivo
# chatbot_website_templates.xml

# Verifica que el archivo NO tenga el template:
# <template id="chatbot_menu_item" ...>

# Si lo tiene, elimínalo y actualiza el módulo
```

### Problema 5: Los mensajes no se envían

**Causa**: Servicio de Odoo no está corriendo o Groq API no configurada

**Solución**:
```bash
# 1. Verificar que Odoo está corriendo
sudo systemctl status odoo

# 2. Ver logs en tiempo real
sudo tail -f /var/log/odoo/odoo-server.log

# 3. Verificar configuración de Groq
# Ir a: Chatbot → Configuración → Servicio Groq
# Asegurar que está configurado y activo

# 4. Probar en la consola del navegador (F12)
# Buscar errores JavaScript o de red
```

### Problema 6: Errores de permisos

**Causa**: Archivos con permisos incorrectos

**Solución**:
```bash
sudo chown -R odoo:odoo /opt/odoo/odoo18/addons/chatbot_empresarial/
sudo chmod -R 755 /opt/odoo/odoo18/addons/chatbot_empresarial/
```

## 📱 Responsive Design

El chatbot está completamente optimizado para dispositivos móviles:
- Widget flotante adaptable
- Chat popup que se ajusta al tamaño de pantalla
- Mensajes optimizados para lectura en móviles

## 🌟 Próximas Mejoras

Posibles características futuras:
- [ ] Integración con WhatsApp
- [ ] Soporte multiidioma
- [ ] Analytics de conversaciones
- [ ] Exportar historial de chat
- [ ] Chatbot voice (reconocimiento de voz)
- [ ] Integraciones con redes sociales

## 📞 Soporte

Si tienes problemas o preguntas, revisa:
1. Los logs de Odoo
2. La consola del navegador (F12)
3. Este archivo de documentación

---

**¡Disfruta de tu nuevo chatbot integrado en el sitio web!** 🎊
