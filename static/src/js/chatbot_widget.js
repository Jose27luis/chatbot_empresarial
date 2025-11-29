/** @odoo-module **/

import { Component, useState, useRef, onMounted, markup } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class ChatbotWidget extends Component {
    setup() {
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.state = useState({
            messages: [],
            inputValue: "",
            isTyping: false,
            conversationId: null,
            stats: {
                totalQueries: 0,
                avgResponseTime: 0
            }
        });
        
        this.messagesEndRef = useRef("messagesEnd");
        this.messagesContainerRef = useRef("messagesContainer");
        
        onMounted(() => {
            this.initializeConversation();
        });
    }

    async callRoute(route, params) {
        const response = await fetch(route, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                jsonrpc: "2.0",
                method: "call",
                params: params,
                id: Math.floor(Math.random() * 1000000000),
            }),
        });
        const result = await response.json();
        if (result.error) {
            throw new Error(result.error.message || result.error.data.message);
        }
        return result.result;
    }

    async initializeConversation() {
        try {
            const result = await this.callRoute("/chatbot/conversation/create", {});
            if (result.success) {
                this.state.conversationId = result.conversation_id;
                this.loadPreviousMessages();
            } else {
                console.error("Failed to create conversation:", result.error);
            }
        } catch (error) {
            console.error("Error initializing conversation:", error);
            this.notification.add("Error al inicializar el chatbot", { type: "danger" });
        }
    }

    async loadPreviousMessages() {
        if (!this.state.conversationId) return;
        
        try {
            const result = await this.callRoute("/chatbot/conversation/messages", {
                conversation_id: this.state.conversationId
            });
            
            if (result.success && result.messages && result.messages.length > 0) {
                this.state.messages = [];
                result.messages.forEach(msg => {
                    this.state.messages.push({
                        text: msg.question,
                        isUser: true,
                        time: msg.create_date,
                        id: 'q-' + msg.id
                    });
                    if (msg.answer) {
                        this.state.messages.push({
                            text: msg.answer,
                            isUser: false,
                            time: msg.create_date,
                            processingTime: msg.processing_time,
                            queryType: msg.query_type,
                            id: 'a-' + msg.id
                        });
                    }
                });
            }
            
            this.scrollToBottom();
        } catch (error) {
            console.error("Error loading messages:", error);
        }
    }

    async sendMessage() {
        const question = this.state.inputValue.trim();
        if (!question || !this.state.conversationId) return;

        const tempId = 'temp-' + Date.now();
        this.state.messages.push({
            text: question,
            isUser: true,
            time: new Date().toLocaleTimeString(),
            id: tempId
        });

        this.state.inputValue = "";
        this.state.isTyping = true;
        this.scrollToBottom();

        try {
            const result = await this.callRoute("/chatbot/query/process", {
                question: question,
                conversation_id: this.state.conversationId
            });

            this.state.isTyping = false;
            
            this.state.messages.push({
                text: result.answer || "Lo siento, no pude procesar su consulta.",
                isUser: false,
                time: new Date().toLocaleTimeString(),
                processingTime: result.processing_time,
                queryType: result.query_type,
                id: 'result-' + (result.query_id || Date.now())
            });

            this.state.stats.totalQueries++;
            if (result.processing_time) {
                this.state.stats.avgResponseTime = 
                    ((this.state.stats.avgResponseTime * (this.state.stats.totalQueries - 1)) + 
                    result.processing_time) / this.state.stats.totalQueries;
            }

            this.scrollToBottom();
        } catch (error) {
            this.state.isTyping = false;
            this.state.messages.push({
                text: "Lo siento, ocurrió un error al procesar su consulta. Por favor intente nuevamente.",
                isUser: false,
                time: new Date().toLocaleTimeString(),
                isError: true,
                id: 'error-' + Date.now()
            });
            console.error("Error processing query:", error);
        }
    }

    handleKeyPress(ev) {
        if (ev.key === "Enter" && !ev.shiftKey) {
            ev.preventDefault();
            this.sendMessage();
        }
    }

    handleQuickQuestion(question) {
        this.state.inputValue = question;
        this.sendMessage();
    }

    scrollToBottom() {
        setTimeout(() => {
            if (this.messagesEndRef.el) {
                this.messagesEndRef.el.scrollIntoView({ behavior: "smooth", block: "end" });
            }
            if (this.messagesContainerRef.el) {
                this.messagesContainerRef.el.scrollTop = this.messagesContainerRef.el.scrollHeight;
            }
        }, 150);
    }

    formatTime(time) {
        if (typeof time === 'string') {
            try {
                const date = new Date(time);
                return date.toLocaleTimeString('es-ES', { 
                    hour: '2-digit', 
                    minute: '2-digit' 
                });
            } catch (e) {
                return time;
            }
        }
        return time;
    }

    formatBotMessage(text) {
        if (!text) return markup('');
        
        let formattedText = text;
        const hasAsciiTable = /[╔═╗║╠╣╚╝╦╩╬─│┌┐└┘├┤┬┴┼]/.test(text);
        
        if (hasAsciiTable) {
            formattedText = '<code class="ascii-table">' + this.escapeHtml(text) + '</code>';
        } else {
            formattedText = this.escapeHtml(text);
            formattedText = formattedText.replace(/(https?:\/\/[^\s]+)/g, '<a href="' + '$1" target="_blank">' + '$1</a>');
            formattedText = formattedText.replace(/^([•\-])\s+(.+)$/gm, '<li style="margin-left: 20px;">' + '$2</li>');
            formattedText = formattedText.replace(/(\$[\d,]+\.?\d*|\d+[\d,]*\.?\d+)/g, '<strong>' + '$1</strong>');
            formattedText = formattedText.replace(/\*\*(.+?)\*\*/g, '<strong>' + '$1</strong>');
        }
        
        return markup(formattedText);
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    getQueryTypeLabel(queryType) {
        const labels = {
            'sales': 'Ventas',
            'invoice': 'Facturación',
            'inventory': 'Inventario',
            'customer': 'Clientes',
            'product': 'Productos',
            'general': 'General',
            'unknown': 'Desconocido'
        };
        return labels[queryType] || queryType;
    }
}

ChatbotWidget.template = "chatbot_empresarial.ChatbotWidget";

registry.category("actions").add("chatbot_widget", ChatbotWidget);
