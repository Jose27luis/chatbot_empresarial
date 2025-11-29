# Manual de Usuario - Chatbot Empresarial

## 📋 Tabla de Contenidos

1. [Introducción](#introducción)
2. [Acceso al Chatbot](#acceso-al-chatbot)
3. [Interfaz del Chat](#interfaz-del-chat)
4. [Tipos de Consultas](#tipos-de-consultas)
5. [Ejemplos de Preguntas](#ejemplos-de-preguntas)
6. [Funciones Avanzadas](#funciones-avanzadas)
7. [Consejos y Mejores Prácticas](#consejos-y-mejores-prácticas)
8. [Preguntas Frecuentes (FAQ)](#preguntas-frecuentes-faq)
9. [Solución de Problemas](#solución-de-problemas)

---

## 1. Introducción

### ¿Qué es el Chatbot Empresarial?

El Chatbot Empresarial es un asistente virtual inteligente que te permite consultar información de tu ERP Odoo usando lenguaje natural. En lugar de navegar por múltiples menús y formularios, simplemente pregunta lo que necesitas saber.

### ¿Qué puedo consultar?

- 📊 **Ventas**: Órdenes, totales, estadísticas
- 💰 **Facturación**: Facturas, pagos, pendientes
- 📦 **Inventario**: Stock, productos, disponibilidad
- 👥 **Clientes**: Información de clientes, contactos
- 🏷️ **Productos**: Catálogo, precios, categorías
- 📈 **Reportes**: Análisis, tendencias, resúmenes

### Ventajas

- ✅ **Rápido**: Obtén información en segundos
- ✅ **Intuitivo**: Pregunta en lenguaje natural
- ✅ **Preciso**: Datos en tiempo real del ERP
- ✅ **Inteligente**: Comprende contexto y períodos
- ✅ **Formatos**: Respuestas en texto o tablas

---

## 2. Acceso al Chatbot

### 2.1. Iniciar Sesión en Odoo

1. Abre tu navegador web
2. Ve a la URL de tu Odoo: `https://tu-dominio.com`
3. Ingresa tu **usuario** y **contraseña**
4. Haz clic en **Iniciar Sesión**

### 2.2. Ubicar el Chatbot

Una vez en Odoo, verás el menú **Chatbot** en la barra superior:

```
┌────────────────────────────────────────────────────────────┐
│  Odoo  │  Ventas │  Facturas │  Inventario │ [Chatbot] ⭐ │
└────────────────────────────────────────────────────────────┘
```

### 2.3. Abrir el Asistente Virtual

1. Haz clic en **Chatbot** en el menú superior
2. Selecciona **Asistente Virtual**
3. Se abrirá la ventana del chat

---

## 3. Interfaz del Chat

### 3.1. Componentes de la Interfaz

```
┌─────────────────────────────────────────────────────────┐
│  Chatbot Empresarial                            [X]     │  ← Barra superior
├─────────────────────────────────────────────────────────┤
│                                                         │
│  👤 Usuario: ¿Cuántas ventas tenemos este mes?         │  ← Tu pregunta
│                                                         │
│  🤖 Chatbot: En el mes actual tienes 45 ventas...      │  ← Respuesta
│                                                         │
│  👤 Usuario: ¿Y cuánto en total?                       │
│                                                         │
│  🤖 Chatbot: El total es S/ 125,450.00                 │
│                                                         │
├─────────────────────────────────────────────────────────┤
│  [ Escribe tu pregunta aquí... ]            [Enviar]   │  ← Campo de entrada
└─────────────────────────────────────────────────────────┘
```

### 3.2. Elementos de la Interfaz

| Elemento | Descripción |
|----------|-------------|
| **Barra superior** | Título y botón cerrar (X) |
| **Área de mensajes** | Historial de conversación |
| **Mensaje usuario** | Tus preguntas (👤) |
| **Mensaje chatbot** | Respuestas del asistente (🤖) |
| **Campo de entrada** | Donde escribes tus preguntas |
| **Botón Enviar** | Envía tu pregunta |

### 3.3. Cómo Hacer una Pregunta

1. **Escribe** tu pregunta en el campo de texto
2. **Presiona Enter** o haz clic en **Enviar**
3. **Espera** la respuesta (normalmente 1-3 segundos)
4. **Lee** la respuesta del chatbot

---

## 4. Tipos de Consultas

El chatbot detecta automáticamente el tipo de consulta:

### 4.1. Ventas (📊)

Consultas sobre órdenes de venta, clientes compradores, totales.

**Palabras clave:** ventas, órdenes, compras, vendido

**Ejemplos:**
- "¿Cuántas ventas tenemos?"
- "Total de ventas del mes"
- "Órdenes confirmadas esta semana"

### 4.2. Facturación (💰)

Consultas sobre facturas, pagos, cuentas por cobrar.

**Palabras clave:** facturas, pagos, cobrar, pendiente

**Ejemplos:**
- "¿Cuántas facturas pendientes?"
- "Total facturado este mes"
- "Facturas pagadas hoy"

### 4.3. Inventario (📦)

Consultas sobre stock, disponibilidad, productos almacenados.

**Palabras clave:** inventario, stock, almacén, disponible

**Ejemplos:**
- "¿Cuántos productos en stock?"
- "Stock de producto X"
- "Productos con bajo inventario"

### 4.4. Clientes (👥)

Consultas sobre clientes, contactos, información de compradores.

**Palabras clave:** clientes, contactos, compradores

**Ejemplos:**
- "¿Cuántos clientes tenemos?"
- "Top 5 clientes"
- "Buscar cliente ABC"

### 4.5. Productos (🏷️)

Consultas sobre catálogo de productos, precios, categorías.

**Palabras clave:** productos, artículos, catálogo, precio

**Ejemplos:**
- "¿Cuántos productos tenemos?"
- "Productos de categoría X"
- "Precio del producto Y"

---

## 5. Ejemplos de Preguntas

### 5.1. Consultas Básicas

```
Usuario: Hola
Chatbot: ¡Hola! Soy tu asistente virtual. ¿En qué puedo ayudarte?

Usuario: ¿Cuántas ventas tenemos?
Chatbot: Tienes 45 ventas confirmadas en total.

Usuario: ¿Cuántos productos?
Chatbot: Hay 127 productos en el catálogo.
```

### 5.2. Consultas con Período de Tiempo

```
Usuario: ¿Cuántas ventas tenemos este mes?
Chatbot: En el mes actual (noviembre 2025) tienes 12 ventas confirmadas.

Usuario: ¿Y el mes pasado?
Chatbot: En octubre 2025 tuviste 18 ventas confirmadas.

Usuario: ¿Ventas de hoy?
Chatbot: Hoy has realizado 3 ventas confirmadas.

Usuario: ¿Esta semana?
Chatbot: Esta semana llevas 8 ventas confirmadas.

Usuario: ¿Los últimos 7 días?
Chatbot: En los últimos 7 días has realizado 9 ventas.
```

### 5.3. Consultas con Totales

```
Usuario: ¿Cuál es el total de ventas?
Chatbot: El total de ventas confirmadas es S/ 456,789.50

Usuario: ¿Total facturado este mes?
Chatbot: El total facturado en noviembre es S/ 125,430.00

Usuario: ¿Cuánto nos deben los clientes?
Chatbot: Las cuentas por cobrar suman S/ 45,600.00
```

### 5.4. Consultas de Rankings/Top

```
Usuario: ¿Cuáles son los 5 mejores clientes?
Chatbot:
Top 5 Clientes por Ventas:
1. Distribuidora Norte S.A. - S/ 125,450.00
2. Comercial Sur EIRL - S/ 98,230.00
3. Importaciones Lima - S/ 76,890.00
4. Retail Express - S/ 65,420.00
5. Mayorista ABC - S/ 54,320.00

Usuario: ¿Producto más vendido?
Chatbot: El producto más vendido es "Laptop HP 15" con 45 unidades.
```

### 5.5. Consultas de Inventario

```
Usuario: ¿Cuánto stock tenemos?
Chatbot: Hay 2,456 unidades en inventario distribuidas en 127 productos.

Usuario: ¿Productos con bajo stock?
Chatbot: Hay 8 productos con menos de 10 unidades en stock.

Usuario: ¿Stock del producto "Laptop HP 15"?
Chatbot: El producto "Laptop HP 15" tiene 23 unidades disponibles.
```

### 5.6. Consultas Específicas

```
Usuario: ¿Facturas pendientes de pago?
Chatbot: Hay 12 facturas pendientes de pago por un total de S/ 45,600.00

Usuario: ¿Ventas confirmadas pendientes de facturar?
Chatbot: Hay 7 órdenes confirmadas pendientes de facturar por S/ 28,900.00

Usuario: ¿Clientes de Lima?
Chatbot: Tienes 34 clientes registrados en Lima.
```

---

## 6. Funciones Avanzadas

### 6.1. Reformatear Respuestas

Si recibes una respuesta en formato de texto y quieres verla como tabla:

```
Usuario: ¿Cuáles son las ventas de esta semana?
Chatbot: [Respuesta en formato texto]

Usuario: ponlo en tabla
Chatbot:
╔═══════════════════════════════════════════════════════╗
║ Orden    Cliente           Fecha      Total          ║
╠═══════════════════════════════════════════════════════╣
║ SO001    ABC Corp         2025-11-25  S/ 12,500.00  ║
║ SO002    XYZ Ltd          2025-11-26  S/ 8,900.00   ║
║ SO003    DEF Inc          2025-11-27  S/ 15,600.00  ║
╚═══════════════════════════════════════════════════════╝
```

**Palabras clave para reformatear:**
- "ponlo en tabla"
- "formato tabla"
- "hazlo más bonito"
- "organízalo mejor"
- "en tabla"

### 6.2. Consultas con Contexto

El chatbot recuerda el contexto de la conversación:

```
Usuario: ¿Cuántas ventas tenemos?
Chatbot: Tienes 45 ventas confirmadas.

Usuario: ¿Y cuántas están facturadas?
Chatbot: De esas 45 ventas, 32 están facturadas.

Usuario: Muéstrame las pendientes
Chatbot: Las 13 ventas pendientes de facturar son: [lista...]
```

### 6.3. Períodos Temporales Reconocidos

El chatbot entiende referencias temporales en español:

| Expresión | Interpretación |
|-----------|----------------|
| "hoy" | Día actual |
| "ayer" | Día anterior |
| "esta semana" | Semana actual (lunes a domingo) |
| "semana pasada" | Semana anterior |
| "este mes" | Mes actual |
| "mes pasado" | Mes anterior |
| "este año" | Año actual |
| "últimos 7 días" | Últimos 7 días desde hoy |
| "últimos 30 días" | Último mes |
| "últimos 3 meses" | Último trimestre |

### 6.4. Filtros y Condiciones

```
Usuario: Productos de la categoría Electrónica
Chatbot: [Lista de productos de electrónica]

Usuario: Facturas mayores a 10000
Chatbot: [Facturas con monto > S/ 10,000]

Usuario: Clientes de Lima con más de 5 compras
Chatbot: [Lista filtrada de clientes]
```

---

## 7. Consejos y Mejores Prácticas

### 7.1. Cómo Hacer Buenas Preguntas

✅ **Hacer:**
- Ser específico: "Ventas de noviembre" en lugar de "ventas"
- Usar períodos claros: "este mes", "última semana"
- Pedir reformateos si necesitas mejor visualización
- Hacer preguntas de seguimiento para detalles

❌ **Evitar:**
- Preguntas muy ambiguas: "¿Cómo va todo?"
- Consultas sin contexto: "¿Y eso?"
- Múltiples preguntas en una: "¿Ventas, facturas y clientes?"

### 7.2. Ejemplos de Preguntas Efectivas

| ❌ Menos Efectiva | ✅ Más Efectiva |
|-------------------|-----------------|
| "¿Ventas?" | "¿Cuántas ventas tenemos este mes?" |
| "¿Dinero?" | "¿Cuál es el total facturado este mes?" |
| "¿Productos?" | "¿Cuántos productos tenemos en stock?" |
| "¿Clientes?" | "¿Quiénes son nuestros top 5 clientes?" |

### 7.3. Interpretar Respuestas

- **Números**: Generalmente son conteos o totales
- **Listas**: Enumeraciones de registros encontrados
- **Tablas**: Datos organizados con múltiples campos
- **Mensajes de error**: El chatbot no pudo encontrar datos o entender la consulta

### 7.4. Qué Hacer si No Obtienes Respuesta

1. **Reformula la pregunta**: Intenta con otras palabras
2. **Sé más específico**: Agrega detalles y contexto
3. **Divide la pregunta**: Pregunta por partes
4. **Verifica los datos**: Asegúrate de que existan en Odoo

---

## 8. Preguntas Frecuentes (FAQ)

### ¿El chatbot tiene acceso a todos mis datos?

Sí, el chatbot consulta datos reales de tu base de datos Odoo en tiempo real.

### ¿Las respuestas están actualizadas?

Sí, todas las respuestas muestran datos actuales del sistema.

### ¿Puedo usar el chatbot desde mi móvil?

Sí, la interfaz es responsive y funciona en navegadores móviles.

### ¿El chatbot aprende de mis preguntas?

El chatbot usa IA (Groq/LLaMA) para entender mejor tus consultas, pero no almacena conocimiento entre sesiones.

### ¿Qué pasa si hago una pregunta que el chatbot no entiende?

El chatbot intentará dar una respuesta o te pedirá que reformules la pregunta.

### ¿Puedo exportar las respuestas del chatbot?

Actualmente no hay función de exportación directa, pero puedes copiar y pegar el texto.

### ¿Cuántas preguntas puedo hacer?

No hay límite de preguntas, pero en el plan gratuito de Groq hay un límite de ~30 requests por minuto.

### ¿Otros usuarios ven mis conversaciones?

No, cada usuario tiene sus propias conversaciones privadas.

### ¿Puedo ver el historial de conversaciones?

Sí, ve a **Chatbot → Conversaciones** para ver todas tus conversaciones anteriores.

### ¿El chatbot puede modificar datos?

No, el chatbot es de **solo lectura**. Solo consulta información, no modifica ni crea registros.

---

## 9. Solución de Problemas

### 9.1. El chatbot no responde

**Posibles causas:**
- Servidor lento o sobrecargado
- API de Groq no disponible
- Error de red

**Soluciones:**
1. Espera unos segundos más
2. Recarga la página (F5)
3. Revisa tu conexión a internet
4. Contacta al administrador del sistema

### 9.2. Respuesta: "Error al procesar consulta"

**Posibles causas:**
- Consulta mal formada
- Error en la base de datos
- Servicio Groq no configurado

**Soluciones:**
1. Reformula tu pregunta
2. Intenta una consulta más simple
3. Contacta al administrador

### 9.3. Respuesta: "No se encontraron datos"

**Posibles causas:**
- No existen datos para esa consulta
- Filtros muy restrictivos
- Período sin registros

**Soluciones:**
1. Verifica que existan datos en Odoo
2. Amplía el rango de fechas
3. Prueba con otros filtros

### 9.4. El chatbot no entiende mi pregunta

**Soluciones:**
1. **Simplifica**: Haz la pregunta más directa
2. **Sé específico**: Agrega más contexto
3. **Usa palabras clave**: "ventas", "facturas", "stock"
4. **Divide**: Haz preguntas más pequeñas

**Ejemplo:**

❌ "¿Cómo van las cosas con los clientes de Lima que compraron el mes pasado?"

✅ Mejor dividir en:
1. "¿Cuántos clientes de Lima?"
2. "¿Ventas del mes pasado?"
3. "¿Clientes de Lima con ventas en octubre?"

### 9.5. Respuestas Incorrectas o Incompletas

**Soluciones:**
1. **Verifica en Odoo**: Confirma los datos manualmente
2. **Reporta el error**: Contacta al administrador
3. **Reformula**: Intenta preguntar de otra manera

### 9.6. El chatbot está muy lento

**Posibles causas:**
- Servidor sobrecargado
- Consulta muy compleja
- Red lenta

**Soluciones:**
1. Espera a que termine la consulta actual
2. Intenta consultas más simples
3. Usa el chatbot en horas de menor carga
4. Reporta al administrador si persiste

---

## 📚 Glosario de Términos

| Término | Descripción |
|---------|-------------|
| **Orden de Venta** | Pedido de un cliente |
| **Factura** | Documento de cobro |
| **Stock** | Inventario disponible |
| **Cliente** | Persona o empresa que compra |
| **Producto** | Artículo en catálogo |
| **Confirmada** | Orden aprobada |
| **Pendiente** | Sin completar |
| **Pagada** | Factura cobrada |

---

## 🎯 Casos de Uso Comunes

### Caso 1: Revisar Ventas del Día

```
Usuario: ¿Cuántas ventas tenemos hoy?
Chatbot: Hoy has realizado 5 ventas confirmadas por un total de S/ 18,750.00
```

### Caso 2: Verificar Inventario Bajo

```
Usuario: ¿Qué productos tienen poco stock?
Chatbot: Hay 6 productos con menos de 10 unidades:
1. Laptop HP 15 - 8 unidades
2. Mouse Inalámbrico - 5 unidades
...
```

### Caso 3: Consultar Cuentas por Cobrar

```
Usuario: ¿Cuánto nos deben?
Chatbot: Las facturas pendientes de pago suman S/ 67,890.00

Usuario: ¿Cuáles son?
Chatbot: [Lista de facturas pendientes con cliente y monto]
```

### Caso 4: Análisis de Tendencias

```
Usuario: ¿Cómo van las ventas comparado con el mes pasado?
Chatbot: Este mes: S/ 125,000 (15 ventas)
Mes pasado: S/ 98,500 (12 ventas)
Incremento: +26.9%
```

---

## 📞 Soporte

¿Necesitas ayuda adicional?

- **Administrador del Sistema**: Contacta a tu equipo de IT
- **Documentación Técnica**: Ver [MANUAL_INSTALACION.md](MANUAL_INSTALACION.md)
- **Reportar Problemas**: A través de tu administrador

---

**¡Disfruta usando el Chatbot Empresarial! 🎉**

Recuerda: El chatbot está aquí para hacer tu trabajo más fácil y rápido. ¡No dudes en preguntarle cualquier cosa!

---

## 💡 Tips Finales

1. **Experimenta**: Prueba diferentes formas de preguntar
2. **Sé natural**: Pregunta como le preguntarías a un colega
3. **Usa contexto**: El chatbot recuerda la conversación
4. **Pide tablas**: Si necesitas visualizar mejor los datos
5. **Divide preguntas complejas**: En varias preguntas simples

**¡Feliz consulta! 🚀**
