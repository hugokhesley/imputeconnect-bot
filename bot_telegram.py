"""
BOT_TELEGRAM.PY — imputeconnect_bot
Connect Group · Portal Impute

Funções:
  /start  → responde com o chat_id do usuário
  /id     → mesmo que /start
  /status → mostra status de pedidos do usuário (futuro)

Como rodar:
  pip install python-telegram-bot
  python bot_telegram.py

Ou via systemd / Railway / Render para rodar 24h.

Token: configure em TELEGRAM_TOKEN abaixo ou via variável de ambiente.
"""

import os
import logging
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
)

# ─── Token do bot ─────────────────────────────────────────────────
# Coloque o token do @imputeconnect_bot aqui ou defina a variável
# de ambiente TELEGRAM_TOKEN
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "SEU_TOKEN_AQUI")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)


# ─── Handlers ─────────────────────────────────────────────────────

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Responde com o chat_id do usuário."""
    user     = update.effective_user
    chat_id  = update.effective_chat.id
    nome     = user.first_name or "usuário"

    mensagem = (
        f"👋 Olá, <b>{nome}</b>!\n\n"
        f"Bem-vindo ao <b>Portal Impute — Connect Group</b>.\n\n"
        f"🆔 Seu <b>Telegram ID</b> é:\n"
        f"<code>{chat_id}</code>\n\n"
        f"📋 <i>Copie esse número e informe ao administrador "
        f"para receber notificações de status dos seus pedidos.</i>"
    )

    await update.message.reply_text(mensagem, parse_mode="HTML")
    logger.info(f"Usuário {nome} ({user.username}) — chat_id: {chat_id}")


async def get_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Alias de /start."""
    await start(update, context)


async def ajuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "ℹ️ <b>Comandos disponíveis:</b>\n\n"
        "/start ou /id — mostra seu Telegram ID\n"
        "/ajuda — mostra esta mensagem",
        parse_mode="HTML"
    )


# ─── Main ─────────────────────────────────────────────────────────

def main():
    if TELEGRAM_TOKEN == "SEU_TOKEN_AQUI":
        print("❌ Configure o TELEGRAM_TOKEN antes de rodar o bot.")
        print("   Exemplo: TELEGRAM_TOKEN=123:ABC python bot_telegram.py")
        return

    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("id",    get_id))
    app.add_handler(CommandHandler("ajuda", ajuda))

    print("✅ Bot imputeconnect_bot rodando... (Ctrl+C para parar)")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
