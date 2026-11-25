            except Exception as exc:
                log.exception(
                    "Fallo Groq en canal %s (%s): %s",
                    message.channel.id,
                    type(exc).__name__,
                    exc,
                )

                try:
                    await message.reply(
                        user_friendly_groq_error(exc),
                        mention_author=False,
                    )
                except discord.HTTPException:
                    log.exception("Tampoco se pudo enviar el mensaje de error.")


# ============================================================
# COMANDOS SLASH
# ============================================================

@bot.tree.command(
    name="soporte",
    description="Muestra información sobre el asistente de RBXCONDOS."
)
async def soporte(interaction: discord.Interaction):
    await interaction.response.send_message(
        f"¡Hola! Soy **RBXCONDOS Support**. Puedo ayudarte con dudas sobre "
        f"{WEBSITE_URL}. Escribe tu consulta en este ticket y te responderé "
        "en tu idioma.",
        ephemeral=True,
    )


@bot.tree.command(
    name="limpiar_contexto",
    description="Reinicia la memoria de conversación de este ticket."
)
async def limpiar_contexto(interaction: discord.Interaction):
    if not is_ticket_channel(interaction.channel):
        await interaction.response.send_message(
            "Este comando solo funciona dentro de la categoría de tickets.",
            ephemeral=True,
        )
        return

    ticket_history.pop(interaction.channel_id, None)
    await interaction.response.send_message(
        "He reiniciado el contexto de este ticket.",
        ephemeral=True,
    )


@bot.tree.command(
    name="ia_estado",
    description="Comprueba si el asistente de IA está conectado."
)
async def ia_estado(interaction: discord.Interaction):
    await interaction.response.send_message(
        f"**Estado:** {'Online' if bot.is_ready() else 'Conectando'}\n"
        f"**Modelo:** `{ACTIVE_GROQ_MODEL}`\n"
        f"**Categoría de tickets:** `{TICKET_CATEGORY_ID}`",
        ephemeral=True,
    )


# ============================================================
# SERVIDOR WEB PARA RENDER
# ============================================================

async def health(request: web.Request):
    return web.json_response({
        "status": "ok",
        "service": "rbxcondos-discord-support",
        "discord_connected": bot.is_ready(),
        "bot": str(bot.user) if bot.user else None,
        "model": ACTIVE_GROQ_MODEL,
    })


async def start_web_server():
    app = web.Application()
    app.router.add_get("/", health)
    app.router.add_get("/health", health)

    runner = web.AppRunner(app)
    await runner.setup()

    site = web.TCPSite(runner, host="0.0.0.0", port=PORT)
    await site.start()

    log.info("Servidor web escuchando en 0.0.0.0:%s", PORT)
    return runner


# ============================================================
# INICIO
# ============================================================

ACTIVE_GROQ_MODEL = GROQ_MODEL


async def main():
    global ACTIVE_GROQ_MODEL

    ACTIVE_GROQ_MODEL = await choose_available_model()
    runner = await start_web_server()

    try:
        await bot.start(DISCORD_TOKEN)
    finally:
        await runner.cleanup()
        await groq_client.close()


if __name__ == "__main__":
    asyncio.run(main())
