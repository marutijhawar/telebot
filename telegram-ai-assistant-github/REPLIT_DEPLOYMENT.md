# Replit Deployment Guide

## Prerequisites
Before deploying on Replit, you need:
1. **Telegram Bot Token** - Get from [@BotFather](https://t.me/BotFather) on Telegram
2. **Groq API Key** - Get from [console.groq.com](https://console.groq.com)

## Step-by-Step Deployment on Replit

### 1. Import Your Project
- Go to [Replit.com](https://replit.com)
- Click "Create Repl"
- Choose "Import from GitHub"
- Paste your GitHub repository URL
- Click "Import from GitHub"

### 2. Configure Environment Variables (SECRETS)
⚠️ **CRITICAL STEP** - Without these, your bot will NOT work!

In your Repl, click on **"Tools" → "Secrets"** (or the lock icon 🔒) and add:

| Secret Key | Value | Where to Get It |
|------------|-------|-----------------|
| `TELEGRAM_BOT_TOKEN` | Your bot token | [@BotFather](https://t.me/BotFather) - `/newbot` command |
| `AI_API_KEY` | Your Groq API key | [console.groq.com](https://console.groq.com) |
| `AI_MODEL` | `llama3-8b-8192` | (Use this value) |
| `DATABASE_URL` | `sqlite:///assistant.db` | (Use this value) |
| `TIMEZONE` | `Asia/Kolkata` | (Or your timezone) |

### 3. Install Dependencies
Replit should automatically install dependencies from `requirements.txt`, but if not:

Click "Shell" and run:
```bash
pip install -r requirements.txt
```

### 4. Run Your Bot
Click the **"Run"** button at the top!

Your bot should start with:
```
🤖 Starting Telegram AI Personal Assistant...
✅ Configuration validated
✅ Database initialized
✅ Reminder scheduler started
✅ Command handlers registered
🚀 Bot is running!
```

### 5. Test Your Bot
1. Open Telegram
2. Search for your bot by username
3. Send `/start`
4. Your bot should respond!

## Common Issues & Solutions

### Issue: "Configuration validation failed"
**Solution:** Make sure you've added all required Secrets (Step 2 above)

### Issue: "ModuleNotFoundError"
**Solution:** Run in Shell:
```bash
pip install -r requirements.txt
```

### Issue: "Bot doesn't respond"
**Solution:** 
1. Check if your `TELEGRAM_BOT_TOKEN` is correct
2. Make sure the bot is running (green dot next to "Run")
3. Check Console for error messages

### Issue: "AI commands not working"
**Solution:** 
1. Verify your `AI_API_KEY` is correct
2. Check your Groq API quota at [console.groq.com](https://console.groq.com)

## Keeping Your Bot Running 24/7

**Free Tier Limitation:** Replit free tier stops your Repl after inactivity.

**Solutions:**
1. **Upgrade to Replit Hacker Plan** ($7/month) - Always-on Repls
2. **Use UptimeRobot** - Free service to ping your Repl every 5 minutes
3. **Deploy to other platforms** - See `DEPLOYMENT.md` for alternatives

## Files Created for Replit
- `.replit` - Tells Replit how to run your project
- `replit.nix` - Sets up Python environment
- `requirements.txt` - Python dependencies (already exists)

## Need Help?
- Check the Console tab for error messages
- Check the Shell tab to run diagnostic commands
- Verify all Secrets are configured correctly
