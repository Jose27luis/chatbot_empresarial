#!/bin/bash

# Script para ejecutar la generación de datos de demostración
# Uso: ./run_demo_data.sh NOMBRE_BASE_DATOS

if [ -z "$1" ]; then
    echo "❌ Error: Debe proporcionar el nombre de la base de datos"
    echo "Uso: $0 NOMBRE_BASE_DATOS"
    echo ""
    echo "Ejemplo: $0 odoo18"
    exit 1
fi

DB_NAME=$1
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo "🚀 Ejecutando generación de datos de demostración..."
echo "📊 Base de datos: $DB_NAME"
echo ""

sudo -u odoo /opt/odoo/odoo18/odoo-bin shell \
    -d "$DB_NAME" \
    --addons-path=/opt/odoo/odoo18/addons \
    -c /etc/odoo/odoo.conf \
    < "$SCRIPT_DIR/generate_demo_data.py"

echo ""
echo "✅ Proceso completado"
