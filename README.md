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

### Conocimiento de RBXCONDOS y del servidor

El bot incluye una base de conocimiento contrastada con el repositorio público
`anthonypinedasantos-beep/muu`, especialmente `CNAME`, `index.html`,
`requestor/index.html`, `cloudflare-worker.js` y las páginas legales e informativas.

La base documenta, entre otras cosas:
- Dominio oficial `rbxcondos.xyz` y sus secciones públicas.
- Condo Requestor: verificación Cloudflare Turnstile, selección de experiencias
  públicas de miembros del grupo Roblox configurado y filtro de capacidad máxima
  exactamente igual a 3 jugadores.
- Límite del backend: 5 solicitudes por cada 60 segundos y por IP.
- Clave comunitaria mostrada en la interfaz: `opi`; no confundirla con la
  invitación de Discord.
- Resultados y enlaces de Roblox, historial y favoritos locales (máximo 30 por lista).
- Settings, notificaciones, actualizaciones, cookies, publicidad y páginas legales.
- La política de privacidad publicada indica uso exclusivo para mayores de 18 años.
- No se inventan tiendas, pagos, precios, cuentas, sincronización ni funciones que
  no estén confirmadas por el código público.

La base está escrita en `main.py`. Si cambias la web, revisa y actualiza esa
sección para mantener las respuestas sincronizadas. No hace falta configurar
ninguna variable nueva en Render.

En cada consulta de ticket el bot también obtiene datos visibles de Discord:
- Nombre, descripción y cantidad aproximada de miembros del servidor.
- Categorías, canales visibles y temas.
- Canal de reglas, canal de bienvenida y roles del usuario.
- Mensajes fijados por moderadores o bots en canales informativos públicos.

Solo consulta mensajes fijados en canales informativos; no lee el historial
completo de conversaciones ni otros tickets. Para que conozca una norma o
procedimiento específico del servidor, el equipo puede publicarlo y fijarlo en
el canal informativo correspondiente. El bot necesita permiso para ver el canal
y leer su historial.

### Idioma y forma de responder

El bot mantiene un historial independiente para cada participante de cada ticket.
Responde en el idioma que esa persona está utilizando, conserva el idioma cuando
recibe respuestas cortas como «sí», «no» u «ok», y solo cambia cuando detecta
claramente otro idioma o se lo piden. También interpreta faltas y abreviaturas,
evita repetir preguntas y utiliza un tono natural, claro y breve.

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
