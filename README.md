# RBXCONDOS Discord Support Bot

Bot de soporte con Python, discord.py y Groq. Responde automáticamente en los canales
que estén dentro de la categoría de tickets configurada. Responde en el idioma que cada participante esté usando, manteniendo la continuidad cuando envía respuestas cortas como «no», «sí» u «ok». Interpreta esos mensajes con el contexto de la conversación y no los trata como un cambio de idioma. Cada participante mantiene un historial independiente dentro del ticket para evitar mezclar conversaciones. Los mensajes consecutivos no se descartan por un cooldown. El bot también interpreta mensajes con faltas y abreviaturas, formula preguntas de aclaración concretas, clasifica automáticamente los tickets, estima su prioridad, detecta señales de spam/abuso e intentos de manipular las instrucciones, y prepara avisos internos para moderadores.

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
- `/ticket_resumen`: muestra un resumen privado del ticket a moderadores con permisos Manage Messages o Administrator.

## Clasificación, seguridad y moderación

- Cada mensaje se clasifica por tipo: consulta general, Requestor, error técnico, cuenta, pago/compra o seguridad.
- Se asigna prioridad baja, normal, alta o urgente mediante señales del mensaje y del contexto reciente.
- Pagos, seguridad, cuentas comprometidas, amenazas, intentos de manipular instrucciones y repeticiones idénticas se marcan para revisión humana.
- El bot busca un canal privado de staff con uno de estos nombres: `support-log`, `ticket-log`, `mod-log`, `staff-log`, `staff-chat`, `moderation-log` o `soporte-log`. Para enviar avisos, el canal debe estar oculto a @everyone y permitir que el bot envíe mensajes.
- Los avisos incluyen categoría, prioridad, motivo y un resumen del problema. Se evita repetir la misma alerta en cada mensaje.
- El comando `/ticket_resumen` permite a moderadores con permiso Manage Messages o Administrator consultar un resumen privado del historial reciente.
- El detector de spam solo marca repeticiones idénticas frecuentes; no bloquea respuestas breves normales como «sí» o «no».
- La detección de insultos, amenazas e inyección de instrucciones es preventiva y puede generar falsos positivos. No aplica sanciones automáticas.
- Se ocultan patrones comunes de credenciales antes de incluir mensajes en resúmenes internos. No se debe compartir información sensible en tickets.

## Límites actuales

- Solo responde en canales que cuelgan directamente de la categoría configurada.
- El contexto reciente, las prioridades y las alertas se guardan en memoria; se pierden al reiniciar el servicio.
- La clasificación combina reglas y palabras clave; no es una decisión infalible ni sustituye la revisión de moderadores.
- Los avisos automáticos requieren un canal privado de staff con uno de los nombres admitidos. Si no existe, el bot deja constancia en los registros de Render.
- No analiza imágenes ni archivos adjuntos. Pide al usuario que describa el problema.
- La IA no puede consultar por sí sola datos privados o el estado real de pedidos/cuentas.
