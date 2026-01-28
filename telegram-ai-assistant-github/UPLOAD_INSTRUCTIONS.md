# 📁 FILES READY FOR GITHUB UPLOAD

This folder contains **ONLY** the safe files to upload to GitHub.

## ✅ What's Included (Safe to Upload):
- All Python code files (`.py`)
- Configuration files (`requirements.txt`, `Procfile`, etc.)
- Documentation files (`README.md`, `SETUP.md`, `DEPLOYMENT.md`)
- `.env.example` (template WITHOUT real credentials)
- `.gitignore` (protection rules)
- `Dockerfile`, `fly.toml`, `render.yaml` (deployment configs)

## 🔒 What's EXCLUDED (Protected):
- ❌ `.env` - Your API keys and tokens
- ❌ `assistant.db` - Your database
- ❌ `__pycache__/` - Python cache
- ❌ `.venv/` - Virtual environment

## 📤 How to Upload to GitHub Manually:

### Step 1: Create Repository on GitHub
1. Go to https://github.com/new
2. Repository name: `telegram-ai-assistant`
3. Description: "AI-powered Telegram personal assistant bot"
4. Keep it **Public** or **Private** (your choice)
5. **Don't** check "Initialize with README"
6. Click "Create repository"

### Step 2: Upload Files
**Option A: Drag & Drop (Easiest)**
1. In your new GitHub repository, click "uploading an existing file"
2. Drag ALL files from this folder into the browser
3. Commit message: "Initial commit"
4. Click "Commit changes"

**Option B: GitHub Desktop**
1. Download GitHub Desktop
2. Add this folder
3. Commit and push

### Step 3: Deploy to Render.com
1. Go to https://render.com
2. Sign up with GitHub
3. Click "New +" → "Web Service"
4. Select your `telegram-ai-assistant` repository
5. Configure:
   - **Name:** `telegram-ai-assistant`
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python -m bot.main`
6. Add Environment Variables (click "Advanced"):
   ```
   TELEGRAM_BOT_TOKEN = your_telegram_bot_token_here
   AI_API_KEY = your_groq_api_key_here
   AI_MODEL = llama-3.3-70b-versatile
   TIMEZONE = Asia/Kolkata
   ```
7. Click "Create Web Service"
8. Wait 2-3 minutes for deployment ✅

### Step 4: Keep It Awake (Important!)
1. Go to https://uptimerobot.com
2. Sign up (free)
3. Click "Add New Monitor"
4. Configure:
   - Type: HTTP(s)
   - Friendly Name: `Telegram Bot`
   - URL: Your Render service URL (copy from Render dashboard)
   - Monitoring Interval: 5 minutes
5. Click "Create Monitor"

## ✅ Your Bot Will Be Live 24/7!

Total Time: ~15 minutes
Cost: **FREE** ✅

---

**IMPORTANT:** Never upload the `.env` file or `assistant.db` to GitHub!
This folder is already clean - just upload everything here safely.
