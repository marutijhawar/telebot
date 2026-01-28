"""
Main bot initialization and startup
Telegram AI Personal Assistant
"""
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from utils.config import Config
from bot.handlers import (
    start_command,
    help_command,
    task_command,
    remind_command,
    reminders_command,
    summary_command,
    ai_command,
    message_handler,
    error_handler
)
from bot.reminders import reminder_manager
from database.db_manager import db


def main():
    """Main function to start the bot"""
    
    print("🤖 Starting Telegram AI Personal Assistant...\n")
    
    # Validate configuration
    try:
        Config.validate()
        print("✅ Configuration validated")
    except ValueError as e:
        print(f"❌ {e}")
        print("\n📝 Setup steps:")
        print("1. Copy .env.example to .env")
        print("2. Get Telegram bot token from @BotFather")
        print("3. Get Groq API key from console.groq.com")
        print("4. Fill in your .env file\n")
        return
    
    # Create application
    app = Application.builder().token(Config.TELEGRAM_BOT_TOKEN).build()
    
    # Set bot reference and application for reminder manager
    reminder_manager.set_bot(app.bot)
    reminder_manager.set_application(app)
    
    # Start reminder scheduler
    reminder_manager.start()
    
    print("✅ Database initialized")
    print("✅ Reminder scheduler started")
    
    # Register command handlers
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("task", task_command))
    app.add_handler(CommandHandler("remind", remind_command))
    app.add_handler(CommandHandler("reminders", reminders_command))
    app.add_handler(CommandHandler("summary", summary_command))
    app.add_handler(CommandHandler("ai", ai_command))
    
    # Register message handler (for non-command messages)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))
    
    # Register error handler
    app.add_error_handler(error_handler)
    
    print("✅ Command handlers registered")
    print("\n🚀 Bot is running! Press Ctrl+C to stop.\n")
    print("📱 Open Telegram and message your bot to get started!")
    print("💡 Use /start to see the welcome message\n")
    
    # Start polling
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()
