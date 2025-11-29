# Generación de Datos de Demostración para Chatbot Empresarial

Este script genera datos de prueba realistas para entrenar y probar el chatbot empresarial.

## 📋 Datos que se generan

### 1. **Clientes (res.partner)** - 10 clientes
- Distribuidoras
- Comerciales
- Empresas de diversos rubros
- Con datos completos (RUC, teléfono, email, ciudad)

### 2. **Categorías de Productos** - 5 categorías
- Electrónica
- Alimentos y Bebidas
- Textiles
- Construcción
- Oficina

### 3. **Productos (product.product)** - 20 productos
- Con códigos internos
- Precios de venta y costo
- Distribuidos en las 5 categorías

### 4. **Inventario Inicial**
- Stock entre 50 y 500 unidades por producto
- Actualización automática de cantidades

### 5. **Órdenes de Venta** - 30 órdenes
- Distribuidas en los últimos 90 días
- 80% confirmadas
- 70% de las confirmadas facturadas
- 60% de las facturas pagadas
- Entre 2 y 5 productos por orden

## 🚀 Cómo ejecutar

### Método 1: Usando el script auxiliar (Recomendado)

```bash
cd /opt/odoo/odoo18/addons/chatbot_empresarial
sudo ./run_demo_data.sh NOMBRE_BASE_DATOS
```

Ejemplo:
```bash
sudo ./run_demo_data.sh odoo18
```

### Método 2: Ejecución manual

```bash
sudo -u odoo /opt/odoo/odoo18/odoo-bin shell \
    -d NOMBRE_BASE_DATOS \
    --addons-path=/opt/odoo/odoo18/addons \
    -c /etc/odoo/odoo.conf \
    < /opt/odoo/odoo18/addons/chatbot_empresarial/generate_demo_data.py
```

## ⚠️ Importante

1. **Asegúrate de tener el módulo instalado** antes de ejecutar el script
2. **El script crea datos nuevos**, no borra datos existentes
3. **Puede ejecutarse múltiples veces** (creará más datos cada vez)
4. **Tiempo estimado de ejecución**: 30-60 segundos

## 📊 Verificar los datos generados

Después de ejecutar el script, puedes verificar los datos en Odoo:

1. **Clientes**: Ventas → Clientes
2. **Productos**: Inventario → Productos
3. **Órdenes de Venta**: Ventas → Órdenes
4. **Facturas**: Facturación → Facturas de Cliente
5. **Inventario**: Inventario → Productos → Ver stock

## 🤖 Probar el Chatbot

Una vez generados los datos, puedes probar el chatbot con preguntas como:

- "¿Cuántas ventas tenemos este mes?"
- "Muéstrame el top 5 de clientes"
- "¿Qué productos tenemos en stock?"
- "¿Cuáles son las facturas pendientes de pago?"
- "Dame un resumen de ventas de la última semana"
- "¿Cuál es el producto más vendido?"

## 🔧 Personalización

Puedes modificar el archivo `generate_demo_data.py` para:

- Cambiar la cantidad de registros generados
- Agregar más productos o clientes
- Modificar el rango de fechas
- Ajustar los porcentajes de órdenes confirmadas/facturadas

## 📝 Notas

- Los datos generados son ficticios y están diseñados para pruebas
- Se utilizan nombres de empresas y RUCs de ejemplo
- Los montos y cantidades son aleatorios pero realistas
- Las fechas están distribuidas en los últimos 90 días

---

✨ **¡Listo para entrenar tu chatbot!**
