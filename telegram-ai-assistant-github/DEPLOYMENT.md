# 🌐 Free 24/7 Hosting Guide for Telegram AI Assistant

## Best Free Hosting Options

### Option 1: Render.com (Recommended - Easiest)

**Pros:**
- ✅ Free tier available
- ✅ Easy setup (5 minutes)
- ✅ Automatic deploys from GitHub
- ✅ Environment variables dashboard

**Cons:**
- ⚠️ Free tier sleeps after 15 min of inactivity
- Solution: Use UptimeRobot (free) to ping every 5 minutes

**Setup Steps:**

1. **Push code to GitHub**
   ```bash
   cd "/Users/marutijhawar/Desktop/personal assistent "
   git init
   git add .
   git commit -m "Initial commit - Telegram AI Assistant"
   # Create repo on GitHub, then:
   git remote add origin https://github.com/YOUR_USERNAME/telegram-ai-assistant.git
   git push -u origin main
   ```

2. **Sign up for Render.com**
   - Go to https://render.com
   - Sign up with GitHub

3. **Create New Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name:** `telegram-ai-assistant`
     - **Environment:** Python 3
     - **Build Command:** `pip install -r requirements.txt`
     - **Start Command:** `python -m bot.main`

4. **Add Environment Variables**
   Click "Environment" tab and add:
   ```
   TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
   AI_API_KEY=your_groq_api_key_here
   AI_MODEL=llama-3.3-70b-versatile
   DATABASE_URL=sqlite:///assistant.db
   TIMEZONE=Asia/Kolkata
   ```

5. **Deploy!**
   - Click "Create Web Service"
   - Wait 2-3 minutes for deployment

6. **Keep it Awake (Important!)**
   - Go to https://uptimerobot.com (free)
   - Sign up
   - Add New Monitor:
     - Type: HTTP(s)
     - URL: Your Render service URL (e.g., https://telegram-ai-assistant.onrender.com)
     - Interval: 5 minutes
   - This pings your service to prevent sleep

---

### Option 2: Fly.io (Good Alternative)

**Pros:**
- ✅ Truly free tier
- ✅ No sleep limitations
- ✅ Good performance

**Cons:**
- Slightly more complex setup

**Setup Steps:**

1. **Install Fly CLI**
   ```bash
   curl -L https://fly.io/install.sh | sh
   ```

2. **Login to Fly**
   ```bash
   fly auth login
   ```

3. **Initialize Fly App**
   ```bash
   cd "/Users/marutijhawar/Desktop/personal assistent "
   fly launch
   ```
   - Choose app name
   - Select region (closest to you)
   - Say NO to PostgreSQL
   - Say NO to Deploy now

4. **Set Environment Variables**
   ```bash
   fly secrets set TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
   fly secrets set AI_API_KEY=your_groq_api_key_here
   fly secrets set AI_MODEL=llama-3.3-70b-versatile
   fly secrets set TIMEZONE=Asia/Kolkata
   ```

5. **Deploy**
   ```bash
   fly deploy
   ```

---

### Option 3: PythonAnywhere (Free Forever)

**Pros:**
- ✅ Free tier forever
- ✅ No credit card required
- ✅ Simple Python hosting

**Cons:**
- ⚠️ Limited to running scheduled tasks (not continuous)
- Better for bots that don't need 24/7 uptime

**Setup Steps:**

1. Sign up at https://www.pythonanywhere.com
2. Go to "Files" → Upload your project
3. Open Bash console
4. Install dependencies: `pip install -r requirements.txt`
5. Add environment variables to `.env`
6. Run: `python bot/main.py &`
7. Add to startup tasks

---

### Option 4: Replit (Easy for Beginners)

**Pros:**
- ✅ Very easy setup
- ✅ Web-based IDE
- ✅ Free tier

**Cons:**
- ⚠️ May have uptime limitations

**Setup Steps:**

1. Go to https://replit.com
2. Sign up
3. Create new Repl → Import from GitHub
4. Or manually upload files
5. Add Secrets (environment variables)
6. Click "Run"
7. Use UptimeRobot to keep alive

---

## 📝 Quick Deployment Checklist

Before deploying, make sure you have:

- [x] `.env.example` file (template)
- [x] `requirements.txt` (dependencies)
- [x] `Procfile` (for Render/Railway)
- [x] `.gitignore` (excludes `.env`)
- [ ] GitHub repository (if deploying from GitHub)

---

## 🚀 Recommended Path

**For absolute easiest deployment:**
1. Use **Render.com**
2. Set up **UptimeRobot** to prevent sleep
3. Total setup time: ~10 minutes

**For best free experience:**
1. Use **Fly.io**
2. No need for keep-alive service
3. Truly always online

---

## 💡 Tips

- Never commit `.env` file to GitHub (already in `.gitignore`)
- Use environment variables on hosting platform
- Monitor logs for any errors
- Database (SQLite) will persist on most platforms

---

Would you like me to help you set up on a specific platform? I can guide you through the deployment step by step!
