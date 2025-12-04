#!/bin/bash

################################################################################
# Script de Instalación - Módulo Chatbot Empresarial
# Versión: 1.0.0
# Descripción: Instala y configura el módulo chatbot_empresarial en Odoo 18
################################################################################

set -e  # Salir si hay algún error

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # Sin color

# Variables de configuración
ODOO_PATH="/opt/odoo/odoo18"
MODULE_PATH="${ODOO_PATH}/addons/chatbot_empresarial"
ODOO_USER="odoo"
ODOO_BIN="${ODOO_PATH}/odoo-bin"
ODOO_CONF="/etc/odoo/odoo.conf"
MODULE_NAME="chatbot_empresarial"

################################################################################
# Funciones auxiliares
################################################################################

print_header() {
    echo -e "${BLUE}================================================================${NC}"
    echo -e "${BLUE}  $1${NC}"
    echo -e "${BLUE}================================================================${NC}"
}

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ $1${NC}"
}

check_root() {
    if [[ $EUID -ne 0 ]]; then
        print_error "Este script debe ejecutarse como root o con sudo"
        exit 1
    fi
}

check_odoo_installation() {
    print_info "Verificando instalación de Odoo..."

    if [ ! -f "$ODOO_BIN" ]; then
        print_error "No se encontró odoo-bin en $ODOO_BIN"
        exit 1
    fi

    if [ ! -d "$MODULE_PATH" ]; then
        print_error "No se encontró el módulo en $MODULE_PATH"
        exit 1
    fi

    print_success "Instalación de Odoo verificada"
}

check_odoo_user() {
    print_info "Verificando usuario Odoo..."

    if ! id "$ODOO_USER" &>/dev/null; then
        print_error "Usuario $ODOO_USER no existe"
        exit 1
    fi

    print_success "Usuario Odoo verificado"
}

install_python_dependencies() {
    print_header "Instalando dependencias Python"

    print_info "Instalando biblioteca groq..."

    # Intentar instalar con pip3
    if command -v pip3 &> /dev/null; then
        pip3 install groq
        print_success "Biblioteca groq instalada correctamente"
    elif command -v pip &> /dev/null; then
        pip install groq
        print_success "Biblioteca groq instalada correctamente"
    else
        print_error "No se encontró pip. Instale pip primero"
        exit 1
    fi
}

fix_permissions() {
    print_header "Ajustando permisos del módulo"

    print_info "Configurando permisos para $MODULE_PATH..."
    chown -R ${ODOO_USER}:${ODOO_USER} "$MODULE_PATH"
    find "$MODULE_PATH" -type d -exec chmod 755 {} \;
    find "$MODULE_PATH" -type f -exec chmod 644 {} \;
    chmod +x "$MODULE_PATH"/*.sh 2>/dev/null || true

    print_success "Permisos configurados correctamente"
}

check_dependencies() {
    print_header "Verificando dependencias del módulo"

    local required_modules=("base" "web" "sale_management" "account" "stock")

    print_info "Módulos requeridos: ${required_modules[*]}"
    print_warning "Asegúrese de que estos módulos estén instalados en Odoo"
}

get_database_name() {
    print_info "Buscando base de datos en configuración..."

    if [ -f "$ODOO_CONF" ]; then
        local db_name=$(grep "^db_name" "$ODOO_CONF" | cut -d'=' -f2 | tr -d ' ')
        if [ -n "$db_name" ]; then
            echo "$db_name"
            return 0
        fi
    fi

    # Si no está en el config, preguntar al usuario
    echo ""
    read -p "Ingrese el nombre de la base de datos de Odoo: " db_name
    echo "$db_name"
}

update_module_list() {
    print_header "Actualizando lista de módulos"

    local db_name="$1"

    if [ -z "$db_name" ]; then
        print_warning "No se especificó base de datos. Omitiendo actualización de módulos."
        return 0
    fi

    print_info "Actualizando lista de módulos en la base de datos: $db_name"

    su - "$ODOO_USER" -s /bin/bash -c "python3 $ODOO_BIN -c $ODOO_CONF -d $db_name --stop-after-init --update=all" || {
        print_warning "No se pudo actualizar automáticamente. Actualice manualmente desde Odoo."
    }

    print_success "Lista de módulos actualizada"
}

install_module() {
    print_header "Instalando módulo $MODULE_NAME"

    local db_name="$1"

    if [ -z "$db_name" ]; then
        print_warning "No se especificó base de datos."
        print_info "Para instalar el módulo manualmente:"
        echo "  1. Acceda a Odoo como administrador"
        echo "  2. Vaya a Aplicaciones"
        echo "  3. Actualice la lista de aplicaciones"
        echo "  4. Busque 'Chatbot Empresarial'"
        echo "  5. Haga clic en Instalar"
        return 0
    fi

    print_info "Instalando módulo en la base de datos: $db_name"

    su - "$ODOO_USER" -s /bin/bash -c "python3 $ODOO_BIN -c $ODOO_CONF -d $db_name -i $MODULE_NAME --stop-after-init" || {
        print_error "Error al instalar el módulo automáticamente"
        print_info "Instale el módulo manualmente desde la interfaz de Odoo"
        return 1
    }

    print_success "Módulo instalado correctamente"
}

restart_odoo_service() {
    print_header "Reiniciando servicio de Odoo"

    if systemctl is-active --quiet odoo; then
        print_info "Reiniciando servicio odoo..."
        systemctl restart odoo
        sleep 3

        if systemctl is-active --quiet odoo; then
            print_success "Servicio Odoo reiniciado correctamente"
        else
            print_error "El servicio Odoo no se pudo reiniciar"
            systemctl status odoo
            return 1
        fi
    elif systemctl is-active --quiet odoo18; then
        print_info "Reiniciando servicio odoo18..."
        systemctl restart odoo18
        sleep 3

        if systemctl is-active --quiet odoo18; then
            print_success "Servicio Odoo18 reiniciado correctamente"
        else
            print_error "El servicio Odoo18 no se pudo reiniciar"
            systemctl status odoo18
            return 1
        fi
    else
        print_warning "No se detectó servicio de Odoo activo"
        print_info "Reinicie Odoo manualmente si es necesario"
    fi
}

show_post_installation_info() {
    print_header "Instalación Completada"

    echo ""
    print_success "El módulo Chatbot Empresarial ha sido configurado exitosamente"
    echo ""
    print_info "Pasos siguientes:"
    echo "  1. Acceda a su instancia de Odoo"
    echo "  2. Vaya a Aplicaciones y actualice la lista"
    echo "  3. Busque 'Chatbot Empresarial' e instálelo"
    echo "  4. Configure la API key de Groq en Configuración > Chatbot"
    echo ""
    print_warning "Configuración de Groq API:"
    echo "  - Obtenga una API key en: https://console.groq.com/"
    echo "  - Configure la API key en Odoo antes de usar el chatbot"
    echo ""
}

################################################################################
# Flujo principal
################################################################################

main() {
    print_header "Instalador del Módulo Chatbot Empresarial para Odoo 18"

    echo ""
    print_info "Este script instalará y configurará el módulo chatbot_empresarial"
    echo ""

    # Verificaciones previas
    check_root
    check_odoo_installation
    check_odoo_user

    # Instalación de dependencias
    install_python_dependencies

    # Ajustar permisos
    fix_permissions

    # Verificar dependencias de Odoo
    check_dependencies

    # Obtener nombre de la base de datos
    echo ""
    read -p "¿Desea instalar el módulo automáticamente? (s/N): " install_auto

    if [[ "$install_auto" =~ ^[Ss]$ ]]; then
        db_name=$(get_database_name)

        if [ -n "$db_name" ]; then
            update_module_list "$db_name"
            install_module "$db_name"
            restart_odoo_service
        fi
    else
        print_info "Instalación automática omitida"
    fi

    # Información post-instalación
    show_post_installation_info

    print_success "Script completado exitosamente"
}

# Ejecutar script principal
main "$@"
