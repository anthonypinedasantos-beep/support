# RBXCONDOS Discord Support Bot

Bot de soporte con Python, discord.py y Groq. Responde automáticamente en los canales
que estén dentro de la categoría de tickets configurada. Responde en el idioma que cada participante esté usando, manteniendo la continuidad cuando envía respuestas cortas como «no», «sí» u «ok». Interpreta esos mensajes con el contexto de la conversación y no los trata como un cambio de idioma. Cada participante mantiene un historial independiente dentro del ticket para evitar mezclar conversaciones. Los mensajes consecutivos no se descartan por un cooldown.

## Variables de entorno

- `DISCORD_TOKEN`: token del bot de Discord.
- `GROQ_API_KEY`: clave API de Groq.
- `TICKET_CATEGORY_ID`: ID de la categoría de tickets (por defecto `1570176049541677147`).
- `GROQ_MODEL`: modelo de Groq (por defecto `openai/gpt-oss-20b`).
- `WEBSITE_URL`: web que conoce el asistente.
- `SERVER_KNOWLEDGE_BASE` (opcional): información oficial del servidor para la IA. Puedes escribir varias líneas con normas, sistemas, roles, canales importantes, cómo abrir tickets, enlaces oficiales, horarios del equipo, preguntas frecuentes y procedimientos. No incluyas contraseñas, tokens ni datos privados.
- `PORT`: Render lo proporciona automáticamente.

### Cómo hacer que conozca tu servidor

En cada consulta de un ticket, el bot añade automáticamente información que Discord le permite ver: nombre y descripción del servidor, canal y tema del ticket, categorías, canales de texto y sus temas, canal de reglas y roles del usuario. Esto le permite responder preguntas como «¿dónde está el canal de anuncios?» o «¿qué rol tengo?» sin inventarse los datos.

Para enseñarle normas y detalles que no aparecen en los nombres o temas de canales, configura `SERVER_KNOWLEDGE_BASE` en Render. Ejemplo:

```text
NORMAS:
- Respeta a los demás miembros.
- No hagas spam ni promociones sin permiso.

TICKETS:
- Para pedir ayuda, abre un ticket en la categoría de soporte.
- Para compras, espera a que un moderador atienda el ticket.

CANALES IMPORTANTES:
- #announcements: avisos oficiales.
- #general: conversación de la comunidad.

EQUIPO:
- Los moderadores atienden consultas y compras.
- No prometas tiempos de respuesta.
```

Sustituye el ejemplo por las normas y procesos reales de tu servidor. El bot no puede conocer automáticamente mensajes antiguos, mensajes fijados, el contenido de todos los canales ni sistemas privados; añádelos a esta variable si quieres que los use como conocimiento fiable.

## Configuración de Discord

1. En Discord Developer Portal, crea una aplicación y añade un Bot.
2. Activa **Message Content Intent** en la sección Bot.
3. Invita el bot al servidor con permisos para ver canales, leer historial,
   enviar mensajes, insertar enlaces y usar comandos de aplicación.
4. Copia el ID de la categoría de tickets y comprueba que coincide con
   `TICKET_CATEGORY_ID`.

## Despliegue en Render

1. Sube estos archivos a un repositorio GitHub.
2. En Render, crea un **New Web Service** y conecta ese repositorio.
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `python main.py`
5. Añade `DISCORD_TOKEN` y `GROQ_API_KEY` en Environment.
6. Despliega y comprueba `https://TU-SERVICIO.onrender.com/health`.

No pongas tus claves dentro del código ni las subas a GitHub.

## Comandos

- `/soporte`: muestra qué hace el asistente.
- `/limpiar_contexto`: reinicia el contexto de conversación del ticket actual.

## Límites actuales

- Solo responde en canales que cuelgan directamente de la categoría configurada.
- El contexto reciente se guarda en memoria; se pierde al reiniciar el servicio.
- No analiza imágenes ni archivos adjuntos. Pide al usuario que describa el problema.
- La IA no puede consultar por sí sola datos privados o el estado real de pedidos/cuentas.
