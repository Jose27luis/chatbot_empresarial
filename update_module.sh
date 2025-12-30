#!/bin/bash

echo "========================================="
echo "Actualizando Chatbot Empresarial"
echo "========================================="

# Colores
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}1. Reiniciando servicio Odoo...${NC}"
sudo systemctl restart odoo

echo -e "${GREEN}✓ Servicio reiniciado${NC}"
echo ""
echo "========================================="
echo "Actualización completada!"
echo "========================================="
echo ""
echo "Pasos siguientes:"
echo "1. Ve a tu navegador y accede a Odoo"
echo "2. Ve a Aplicaciones"
echo "3. Busca 'Chatbot Empresarial'"
echo "4. Haz clic en 'Actualizar'"
echo ""
echo "O visita directamente:"
echo "- Página del chatbot: http://tu-dominio/chatbot"
echo "- El widget flotante aparecerá en todas las páginas del sitio web"
echo ""
echo "========================================="
