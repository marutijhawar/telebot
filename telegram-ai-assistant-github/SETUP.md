# 🚀 Quick Setup Guide

Follow these steps to get your Telegram AI Personal Assistant running!

## Step 1: Get Telegram Bot Token

1. Open Telegram and search for `@BotFather`
2. Send `/newbot`
3. Choose a name (e.g., "My Personal Assistant")
4. Choose a username (must end in 'bot', e.g., "my_assistant_bot")
5. **Copy the token** that BotFather gives you
   - It looks like: `123456789:ABCdefGhIjKlmNoPQRsTUVwxyZ`

## Step 2: Get Free Groq AI API Key

1. Visit https://console.groq.com
2. Click "Sign Up" and create a free account
3. Go to API Keys section
4. Click "Create API Key"
5. **Copy the API key**
   - It looks like: `gsk_xxxxxxxxxxxxxxxxxxxx`

## Step 3: Configure Your Bot

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Open `.env` file in a text editor

3. Replace the placeholder values:
   ```env
   TELEGRAM_BOT_TOKEN=<paste your bot token here>
   AI_API_KEY=<paste your Groq API key here>
   AI_MODEL=llama3-8b-8192
   DATABASE_URL=sqlite:///assistant.db
   TIMEZONE=Asia/Kolkata
   ```

4. Save the file

## Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 5: Run the Bot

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

## Step 6: Test Your Bot

1. Open Telegram on your phone or desktop
2. Search for your bot username (the one you created in Step 1)
3. Click "Start" or send `/start`
4. You should see the welcome message!

## Test Commands

Try these commands:

```
/help
/task add Buy groceries tomorrow
/task list
/remind 2min Test reminder
/ai Tell me a joke
```

## Troubleshooting

### "Configuration errors: TELEGRAM_BOT_TOKEN is not set"
- Make sure you copied `.env.example` to `.env`
- Verify you pasted the token correctly (no extra spaces)
- The `.env` file must be in the project root directory

### "AI Error"
- Verify your Groq API key is correct
- Check your internet connection
- Make sure you have API quota remaining at console.groq.com

### Bot doesn't respond in Telegram
- Make sure the bot is running (you should see "Bot is running!")
- Check that you're messaging the correct bot
- Verify the bot token is correct

## Next Steps

Once your bot is working:

1. **Deploy for 24/7 operation** - See README.md for deployment options
2. **Customize** - Edit the code to add your own features
3. **Enjoy** - Start using your personal assistant!

## Need Help?

Check the full README.md for:
- Detailed deployment guides
- All available commands
- Configuration options
- Advanced troubleshooting
