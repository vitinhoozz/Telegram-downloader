import asyncio
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
from utils.validators import extract_url, identify_platform
from downloaders.tiktok import download_tiktok
from downloaders.youtube import download_youtube
from downloaders.instagram import download_instagram
from downloaders.errors import DownloadError

import config

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logging.getLogger("httpx").setLevel(logging.WARNING)  # não imprime o token no terminal


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Olá! Me envie um link do TikTok, Instagram ou YouTube Shorts "
        "e eu baixo o vídeo pra você."
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = extract_url(update.message.text)

    if url is None:
        await update.message.reply_text("Não encontrei nenhum link na sua mensagem.")
        return

    platform = identify_platform(url)
    if platform is None:
        await update.message.reply_text(
            "Por enquanto só aceito links do TikTok, Instagram e YouTube Shorts."
        )
        return

    if platform != "tiktok" and platform != "youtube" and platform != "instagram":
        await update.message.reply_text(f"Ainda não sei baixar de {platform}. Em breve!")
        return

    await update.message.reply_text("Baixando, aguarde...")

    try:
        if platform == "tiktok":
            file_path = await asyncio.to_thread(download_tiktok, url)
        elif platform == "youtube":
            file_path = await asyncio.to_thread(download_youtube, url)
        elif platform == "instagram":
            file_path = await asyncio.to_thread(download_instagram, url)
    except DownloadError as e:
        await update.message.reply_text(str(e))
        return

    try:
        with open(file_path, "rb") as video:
            await update.message.reply_video(
                video,
                supports_streaming=True,
                read_timeout=120,
                write_timeout=120,
                connect_timeout=30,
            )
    finally:
        file_path.unlink(missing_ok=True)


def main():
    app = Application.builder().token(config.TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()


if __name__ == "__main__":
    main()