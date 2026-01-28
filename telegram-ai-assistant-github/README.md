# 🤖 Telegram AI Personal Assistant

A 24/7 AI-powered personal assistant bot for Telegram that helps manage daily tasks, sends smart reminders, and provides intelligent conversation using free AI APIs.

## ✨ Features

- 📝 **Task Management** - Add, view, and complete tasks with AI-suggested priorities
- ⏰ **Smart Reminders** - One-time and daily recurring reminders with natural language time input
- 🤖 **AI Chat** - Powered by Groq's free API (Llama 3) for intelligent conversations
- 💾 **Persistent Storage** - SQLite database saves all your data
- 🔄 **24/7 Operation** - Runs continuously on cloud platforms
- 🌍 **Timezone Support** - Configurable timezone for accurate reminders

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- Telegram account
- Groq API account (free)

### 1. Clone and Setup

```bash
cd "/Users/marutijhawar/Desktop/personal assistent "

# Install dependencies
pip install -r requirements.txt
```

### 2. Create Telegram Bot

1. Open Telegram and search for [@BotFather](https://t.me/BotFather)
2. Send `/newbot` and follow the instructions
3. Copy your bot token (looks like: `123456789:ABCdefGhIjKlmNoPQRsTUVwxyZ`)

### 3. Get Groq API Key

1. Visit [console.groq.com](https://console.groq.com)
2. Sign up for a free account
3. Create an API key
4. Copy the key

### 4. Configure Environment

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env file and add your credentials
```

Your `.env` file should look like:

```env
TELEGRAM_BOT_TOKEN=123456789:ABCdefGhIjKlmNoPQRsTUVwxyZ
AI_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxx
AI_MODEL=llama3-8b-8192
DATABASE_URL=sqlite:///assistant.db
TIMEZONE=Asia/Kolkata
```

### 5. Run the Bot

```bash
python bot/main.py
```

You should see:
```
🤖 Starting Telegram AI Personal Assistant...
✅ Configuration validated
✅ Database initialized
✅ Reminder scheduler started
✅ Command handlers registered
🚀 Bot is running!
```

### 6. Test Your Bot

1. Open Telegram
2. Search for your bot by username
3. Send `/start`
4. Try commands like:
   - `/task add Buy groceries`
   - `/remind 5pm Call mom`
   - `/ai What's the weather like?`

## 📱 Available Commands

| Command | Description | Example |
|---------|-------------|---------|
| `/start` | Start the bot and see welcome message | `/start` |
| `/help` | Show all available commands | `/help` |
| `/task add <description>` | Add a new task | `/task add Finish project` |
| `/task list` | Show all pending tasks | `/task list` |
| `/task done <id>` | Mark task as complete | `/task done 3` |
| `/remind <time> <message>` | Set one-time reminder | `/remind 5pm Call mom` |
| `/remind <time> <message> daily` | Set daily reminder | `/remind 9am Exercise daily` |
| `/reminders` | View upcoming reminders | `/reminders` |
| `/summary` | Get task summary | `/summary` |
| `/ai <query>` | Ask AI assistant | `/ai Explain quantum computing` |
| *Any message* | Chat with AI | Just type anything! |

## 🌐 Deploy for 24/7 Operation

### Option 1: Railway.app (Recommended - $5/month)

1. Create account at [railway.app](https://railway.app)
2. Click "New Project" → "Deploy from GitHub repo"
3. Connect your GitHub repository
4. Add environment variables in Railway dashboard:
   - `TELEGRAM_BOT_TOKEN`
   - `AI_API_KEY`
   - `AI_MODEL`
   - `TIMEZONE`
5. Deploy!

**Benefits:**
- Always online
- Automatic restarts
- Easy deployment
- Good for production

### Option 2: Render.com (Free with limitations)

1. Create account at [render.com](https://render.com)
2. Click "New" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python bot/main.py`
5. Add environment variables
6. Deploy!

**Note:** Free tier sleeps after 15 minutes of inactivity. Use UptimeRobot to ping every 5 minutes to keep it alive.

### Option 3: Oracle Cloud (Free forever)

1. Create account at [oracle.com/cloud/free](https://www.oracle.com/cloud/free/)
2. Create a free VM instance
3. SSH into the instance
4. Install Python and dependencies
5. Clone your repository
6. Run with `nohup python bot/main.py &`

**Benefits:**
- Truly free forever
- Full control
- No sleep/downtime

**Drawbacks:**
- More setup required
- Manual configuration

## 📁 Project Structure

```
personal-assistant/
├── bot/
│   ├── __init__.py
│   ├── main.py              # Bot initialization
│   ├── handlers.py          # Command handlers
│   ├── ai_integration.py    # Groq AI integration
│   ├── reminders.py         # Reminder scheduler
│   └── tasks.py             # Task management
├── database/
│   ├── __init__.py
│   ├── models.py            # SQLAlchemy models
│   └── db_manager.py        # Database operations
├── utils/
│   ├── __init__.py
│   ├── config.py            # Configuration
│   └── helpers.py           # Utility functions
├── requirements.txt         # Dependencies
├── .env.example            # Environment template
├── .gitignore
├── Procfile                # For deployment
├── runtime.txt             # Python version
└── README.md
```

## 🔧 Configuration

### Timezone

Change the `TIMEZONE` in your `.env` file to match your location:

```env
TIMEZONE=America/New_York
TIMEZONE=Europe/London
TIMEZONE=Asia/Tokyo
TIMEZONE=Asia/Kolkata
```

### AI Model

You can change the AI model by updating `AI_MODEL`:

```env
AI_MODEL=llama3-8b-8192        # Fast, great quality
AI_MODEL=llama3-70b-8192       # Slower, better quality
AI_MODEL=mixtral-8x7b-32768    # Good balance
```

## 🛠️ Development

### Running Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run the bot
python bot/main.py
```

### Database

The bot uses SQLite by default. The database file (`assistant.db`) will be created automatically when you first run the bot.

To reset the database, simply delete the `assistant.db` file and restart the bot.

## 🔒 Security Notes

- Never commit your `.env` file to Git
- Keep your API keys secure
- Use environment variables for sensitive data
- The `.gitignore` file is already configured to exclude sensitive files

## 📊 Features in Detail

### Task Management
- Add tasks with natural language descriptions
- AI automatically suggests priorities (low/medium/high)
- View all pending tasks
- Mark tasks as complete
- Get daily task summaries

### Smart Reminders
- Natural language time parsing ("5pm", "tomorrow 9am", "in 2 hours")
- One-time or daily recurring reminders
- Accurate timezone-aware scheduling
- Persistent storage (survives bot restarts)

### AI Integration
- Conversation context awareness (remembers recent chats)
- Smart task priority suggestions
- Natural language understanding
- Helpful responses for task/reminder guidance

## 🐛 Troubleshooting

### Bot doesn't respond
- Check if bot is running: `ps aux | grep python`
- Verify TELEGRAM_BOT_TOKEN in `.env`
- Check logs for errors

### Reminders not working
- Verify TIMEZONE is correct in `.env`
- Check time format (use natural language like "5pm")
- Ensure scheduler started (check startup logs)

### AI not responding
- Verify AI_API_KEY in `.env`
- Check Groq API quota at console.groq.com
- Ensure internet connection is stable

### Database errors
- Delete `assistant.db` and restart
- Check file permissions
- Ensure SQLite is installed

## 📝 Future Enhancements

- [ ] Voice message support
- [ ] Google Calendar integration
- [ ] Weather-based reminders
- [ ] Location-based reminders
- [ ] Multi-language support
- [ ] Analytics dashboard
- [ ] Group chat support
- [ ] Export/import tasks

## 📄 License

This project is open source and available for personal use.

## 🤝 Contributing

Feel free to fork, modify, and enhance this bot for your needs!

## 💬 Support

For issues or questions:
1. Check the troubleshooting section
2. Review command usage with `/help`
3. Ensure all configuration is correct

---

**Built with ❤️ using Python, Telegram Bot API, and Groq AI**

*Happy organizing! 🚀*
