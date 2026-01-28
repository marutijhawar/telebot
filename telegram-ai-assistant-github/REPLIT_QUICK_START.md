# Quick Reference for Replit

## Build Command
```bash
pip install -r requirements.txt
```

## Run Command
```bash
python bot/main.py
```

## Required Environment Variables (Secrets)
Add these in Replit's Secrets tab (🔒 icon):

```
TELEGRAM_BOT_TOKEN=<your_bot_token>
AI_API_KEY=<your_groq_api_key>
AI_MODEL=llama3-8b-8192
DATABASE_URL=sqlite:///assistant.db
TIMEZONE=Asia/Kolkata
```

## How to Get API Keys

### Telegram Bot Token:
1. Open Telegram
2. Search for @BotFather
3. Send `/newbot`
4. Follow instructions
5. Copy the token

### Groq API Key:
1. Visit https://console.groq.com
2. Sign up/Login
3. Go to API Keys section
4. Create new API key
5. Copy the key

## Testing
After starting the bot, send these commands in Telegram:
- `/start` - Welcome message
- `/help` - See all commands
- `/ai What is AI?` - Test AI integration
