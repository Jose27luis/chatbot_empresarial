# 📊 INSTRUCCIONES PARA GENERAR MÁS DATOS DE DEMOSTRACIÓN

## ✅ Datos Generados Exitosamente

Se han generado exitosamente:
- **100+ clientes** empresariales con datos completos
- **100 productos** en 8 categorías diferentes
- **250 órdenes de venta** (235 confirmadas)
- **173 facturas** emitidas
- **113 facturas pagadas**
- **Total en ventas:** S/ 6,381,596.61
- **Por cobrar:** S/ 1,560,532.33

---

## 🔄 Cómo Volver a Ejecutar el Script

Si necesitas generar más datos en el futuro, el script está ubicado en:

```bash
/opt/odoo/odoo18/addons/chatbot_empresarial/generate_robust_demo_data.py
```

### Ejecutar el Script:

```bash
sudo cat /opt/odoo/odoo18/addons/chatbot_empresarial/generate_robust_demo_data.py | \
sudo -u odoo /opt/odoo/odoo18/venv/bin/python3 /opt/odoo/odoo18/odoo-bin shell \
-c /etc/odoo/odoo.conf -d odoo --no-http
```

**Nota:** Cada ejecución añadirá 100 clientes, 100 productos y 250 órdenes adicionales.

---

## 📝 Modificar el Script

Para cambiar la cantidad de registros generados, edita el archivo:

```bash
sudo nano /opt/odoo/odoo18/addons/chatbot_empresarial/generate_robust_demo_data.py
```

Busca y modifica estos números:
- `range(100)` → Cantidad de clientes
- `range(100)` → Cantidad de productos  
- `range(250)` → Cantidad de órdenes de venta

---

## 🧪 Consultas Sugeridas para Probar

Una vez que tengas los datos, prueba estas consultas en el chatbot:

### Clientes:
- "Dame la lista de todos mis clientes"
- "¿Cuáles son los mejores clientes del mes?"
- "Clientes de Lima"

### Ventas:
- "Ventas del mes pasado"
- "Reporte de ventas del último trimestre"
- "¿Cuánto vendí esta semana?"

### Facturación:
- "Facturas pendientes de pago"
- "¿Cuánto me deben los clientes?"
- "Facturas pagadas este mes"

### Productos:
- "Productos más vendidos"
- "Lista de productos de Electrónica"
- "Top 10 productos"

---

## ⚠️ Notas Importantes

1. **Productos Consumibles:** Los productos se crearon como "consumibles" por defecto. Para tener tracking de inventario, cámbialos manualmente a "Almacenable" en Odoo.

2. **Rendimiento:** Ejecutar el script con más de 500 órdenes puede tomar 5-10 minutos.

3. **Base de Datos:** Todos los cambios se guardan permanentemente en la base de datos.

4. **Groq AI:** El chatbot usará Groq AI para analizar estos datos y proporcionar respuestas inteligentes.

---

## 🎯 Estado Actual del Sistema

```
✅ Chatbot Empresarial con Groq AI: ACTIVO
✅ Interfaz mejorada (ancho 1400px): ACTIVA
✅ Datos de demostración masivos: GENERADOS
✅ Groq API Key: CONFIGURADA
✅ Modelo: Llama 3.3 70B Versatile
```

---

## 📞 Soporte

Si necesitas ayuda adicional o quieres modificar el script, revisa el código en:
`/opt/odoo/odoo18/addons/chatbot_empresarial/generate_robust_demo_data.py`

El script está bien documentado con comentarios que explican cada sección.

---

**¡Disfruta del chatbot con datos robustos!** 🎉
