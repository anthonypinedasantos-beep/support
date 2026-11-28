# RBXCONDOS Discord Support Bot

Bot de soporte con Python, discord.py y Groq. Responde automáticamente en los canales
que estén dentro de la categoría de tickets configurada. Responde en el idioma que cada participante esté usando, manteniendo la continuidad cuando envía respuestas cortas como «no», «sí» u «ok». Interpreta esos mensajes con el contexto de la conversación y no los trata como un cambio de idioma. Cada participante mantiene un historial independiente dentro del ticket para evitar mezclar conversaciones. Los mensajes consecutivos no se descartan por un cooldown.

## Variables de entorno

- `DISCORD_TOKEN`: token del bot de Discord.
- `GROQ_API_KEY`: clave API de Groq.
- `TICKET_CATEGORY_ID`: ID de la categoría de tickets (por defecto `1570176049541677147`).
- `GROQ_MODEL`: modelo de Groq (por defecto `openai/gpt-oss-20b`).
- `WEBSITE_URL`: web que conoce el asistente.
- `PORT`: Render lo proporciona automáticamente.

### Conocimiento automático del producto y del servidor

No hace falta configurar ninguna variable adicional en Render.

El bot incluye una base de conocimiento construida a partir de las páginas públicas y el código del repositorio oficial de RBXCONDOS: funcionamiento del Condo Requestor, límite de 3 jugadores, verificación de Cloudflare, límite de solicitudes, historial, favoritos, ajustes, cookies, privacidad, enlaces oficiales y preguntas frecuentes. La base también aclara que no hay una tienda ni un checkout integrado documentado, por lo que las consultas de compra se derivan a un moderador.

Además, en cada mensaje de un ticket el bot obtiene datos actuales de Discord:
- Nombre, descripción y cantidad aproximada de miembros del servidor.
- Categorías y canales que el bot puede ver, junto con sus temas.
- Canal de reglas, canal de bienvenida y roles del usuario.
- Mensajes fijados por moderadores o bots en canales informativos públicos (reglas, FAQ, ayuda, anuncios, compras, etc.).

Solo consulta mensajes fijados en canales informativos; no lee el historial completo de conversaciones ni otros tickets. Para que conozca una norma o procedimiento específico del servidor, el equipo puede publicarlo y fijarlo en el canal informativo correspondiente. El bot necesita permiso para ver el canal y leer su historial.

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
