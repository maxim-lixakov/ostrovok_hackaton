#!/usr/bin/env python3
"""
Minimalistic Telegram Bot for Secret Guest Program
"""

import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Bot token from environment
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
WEB_APP_URL = os.getenv("WEB_APP_URL", "https://mtsetl.ru")

if not BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN environment variable is required")


async def start_command(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Handle the /start command"""
    welcome_message = (
        '🏨 Добро пожаловать в программу "Секретный гость"!\n\n'
        "Это уникальная программа, где вы можете стать тайным "
        "инспектором отелей и получать вознаграждения за честные отзывы.\n\n"
        "🎯 Что вас ждет:\n"
        "• Бесплатные ночевки в отелях\n"
        "• Секретные задания по проверке сервиса\n"
        "• Промокоды и бонусы за участие\n"
        "• Возможность помочь улучшить качество сервиса\n\n"
        "🚀 Для участия в программе:\n"
        "• Используйте мини-приложение в этом боте\n"
        "• Или перейдите на [сайт программы]({})\n\n"
        "Начните свое путешествие в мир секретных проверок!"
    ).format(WEB_APP_URL)

    await update.message.reply_text(
        welcome_message,
        parse_mode="Markdown",
        disable_web_page_preview=True
    )


async def error_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Handle errors"""
    logger.error(f"Update {update} caused error {context.error}")


def main() -> None:
    """Start the bot"""
    if not BOT_TOKEN:
        logger.error("TELEGRAM_BOT_TOKEN not found in environment variables")
        return

    # Create application
    application = Application.builder().token(BOT_TOKEN).build()

    # Add command handlers
    application.add_handler(CommandHandler("start", start_command))

    # Add error handler
    application.add_error_handler(error_handler)

    # Start the bot
    logger.info("Starting Secret Guest Telegram Bot...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
