"""
Telegram Bot Command Handlers
"""
from telegram import Update
from telegram.ext import ContextTypes
from database.db_manager import db
from bot.ai_integration import ai_assistant
from bot.tasks import task_manager
from bot.reminders import reminder_manager
from utils.helpers import parse_task_command, parse_reminder_command


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command"""
    user = update.effective_user
    
    # Create user in database if doesn't exist
    db.get_or_create_user(user.id, user.username)
    
    welcome_message = f"""
👋 *Welcome {user.first_name}!*

I'm your AI-powered personal assistant! I can help you:

📝 *Manage Tasks*
• Add, view, and complete your daily tasks
• AI suggests priorities automatically

⏰ *Set Reminders*
• One-time or recurring reminders
• Natural language time input

🤖 *AI Chat*
• Ask me anything
• Get intelligent responses

*Quick Commands:*
/help - See all commands
/task - Manage tasks
/remind - Set reminders
/ai - Chat with AI assistant

Let's get organized! 🚀
"""
    
    await update.message.reply_text(welcome_message, parse_mode='Markdown')


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command"""
    help_message = """
📚 *Available Commands*

*Task Management:*
/task add <description> - Add a new task
/task list - Show all pending tasks
/task done <id> - Mark task as complete
/summary - Get task summary

*Reminders:*
/remind <time> <message> - Set one-time reminder
/remind <time> <message> daily - Set daily reminder
/reminders - View upcoming reminders

*AI Assistant:*
/ai <question> - Ask AI anything
Just send a message - I'll respond with AI!

*Examples:*
/task add Buy groceries tomorrow
/task done 3
/remind 5pm Call mom
/remind 9am Take medicine daily
/ai What's the weather like today?

*Tips:*
• Time formats: '5pm', 'tomorrow 9am', 'in 2 hours'
• Tasks get AI-suggested priorities
• I remember conversation context! 💡
"""
    
    await update.message.reply_text(help_message, parse_mode='Markdown')


async def task_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /task command"""
    user_id = update.effective_user.id
    message_text = update.message.text
    
    # Parse task command
    action, content = parse_task_command(message_text)
    
    if action == 'add' and content:
        # Add new task
        task_id, priority = task_manager.add_task(user_id, content)
        
        response = f"✅ *Task added!*\n\n"
        response += f"📝 Task #{task_id}: {content}\n"
        response += f"🎯 AI Priority: {priority.capitalize()}\n\n"
        response += f"Use `/task done {task_id}` to mark as complete."
        
    elif action == 'list':
        # List all tasks
        tasks = task_manager.get_tasks(user_id, status='pending')
        response = task_manager.format_task_list(tasks)
        
        if tasks:
            response += "\n💡 _Use `/task done <id>` to complete a task_"
    
    elif action == 'done' and content:
        # Complete a task
        success = task_manager.complete_task(user_id, content)
        
        if success:
            response = f"✅ *Task #{content} completed!*\n\n"
            response += "Great job! 🎉"
        else:
            response = f"❌ Task #{content} not found.\n\nUse `/task list` to see your tasks."
    
    else:
        # Invalid command
        response = """
❓ *How to use /task:*

/task add <description> - Add a task
/task list - View all tasks
/task done <id> - Complete a task

*Example:*
/task add Finish project report
"""
    
    await update.message.reply_text(response, parse_mode='Markdown')


async def remind_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /remind command"""
    user_id = update.effective_user.id
    message_text = update.message.text
    
    # Parse reminder command
    time_str, message, is_recurring = parse_reminder_command(message_text)
    
    if time_str and message:
        # Add reminder
        success, result = reminder_manager.add_reminder(user_id, time_str, message, is_recurring)
        
        if success:
            recurring_text = " (Daily)" if is_recurring else ""
            response = f"✅ *Reminder set!*{recurring_text}\n\n"
            response += f"⏰ {message}\n"
            response += f"📅 Time: {time_str}\n\n"
            response += "I'll send you a message when it's time! 🔔"
        else:
            response = f"❌ *Error:* {result}\n\n"
            response += "Try formats like: '5pm', 'tomorrow 9am', '18:30'"
    else:
        # Invalid command
        response = """
❓ *How to use /remind:*

/remind <time> <message> - One-time reminder
/remind <time> <message> daily - Daily reminder

*Examples:*
/remind 5pm Call mom
/remind tomorrow 9am Team meeting
/remind 18:30 Workout time daily

*Time formats:*
• 5pm, 9am
• tomorrow 10am
• in 2 hours
• 18:30
"""
    
    await update.message.reply_text(response, parse_mode='Markdown')


async def reminders_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /reminders command - show upcoming reminders"""
    user_id = update.effective_user.id
    
    reminders = reminder_manager.get_user_reminders(user_id)
    response = reminder_manager.format_reminders(reminders)
    
    await update.message.reply_text(response, parse_mode='Markdown')


async def summary_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /summary command"""
    user_id = update.effective_user.id
    
    summary = task_manager.get_task_summary(user_id)
    response = task_manager.format_task_summary(summary)
    
    await update.message.reply_text(response, parse_mode='Markdown')


async def ai_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /ai command for direct AI conversation"""
    user_id = update.effective_user.id
    message_text = update.message.text
    
    # Extract query after /ai
    query = message_text.replace('/ai', '', 1).strip()
    
    if not query:
        response = """
🤖 *AI Assistant*

Ask me anything!

*Example:*
/ai What's the capital of France?
/ai Explain quantum computing simply
/ai Give me a motivational quote
"""
        await update.message.reply_text(response, parse_mode='Markdown')
        return
    
    # Get conversation history for context
    history = db.get_recent_conversations(user_id, limit=3)
    
    # Get AI response
    ai_response = ai_assistant.get_response(query, history)
    
    # Save conversation
    db.save_conversation(user_id, query, ai_response)
    
    # Send response
    await update.message.reply_text(f"🤖 {ai_response}", parse_mode='Markdown')


async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle regular messages (non-command)"""
    user_id = update.effective_user.id
    user_message = update.message.text
    
    # Check if it's a natural language reminder request
    lower_msg = user_message.lower()
    reminder_keywords = ['remind me', 'reminder', 'remind', 'set a reminder', 'alert me']
    task_keywords = ['add task', 'new task', 'create task', 'task:']
    
    is_reminder = any(keyword in lower_msg for keyword in reminder_keywords)
    is_task = any(keyword in lower_msg for keyword in task_keywords)
    
    if is_reminder:
        # Try to parse natural language reminder
        import re
        
        # Pattern to extract time and message
        # Examples: "remind me to call john at 5:30 pm"
        #          "reminder at 9am to take medicine"
        #          "set a reminder for tomorrow 10am meeting"
        
        # Extract time patterns
        time_patterns = [
            r'at\s+(\d{1,2}:\d{2}\s*(?:am|pm|AM|PM))',  # at 5:30 pm
            r'at\s+(\d{1,2}\s*(?:am|pm|AM|PM))',        # at 5pm
            r'at\s+(\d{1,2}:\d{2})',                     # at 17:30
            r'for\s+(tomorrow\s+\d{1,2}(?::\d{2})?\s*(?:am|pm|AM|PM)?)',  # for tomorrow 9am
            r'in\s+(\d+\s*(?:min|minute|minutes|hour|hours))',  # in 5 minutes
        ]
        
        time_str = None
        for pattern in time_patterns:
            match = re.search(pattern, user_message, re.IGNORECASE)
            if match:
                time_str = match.group(1).strip()
                break
        
        if time_str:
            # Extract message (text before "at" or after "to")
            message_match = re.search(r'(?:remind me to|reminder to|remind to)\s+(.+?)\s+(?:at|for|in)', user_message, re.IGNORECASE)
            if not message_match:
                message_match = re.search(r'(?:at|for|in)\s+.+?\s+(.+)', user_message, re.IGNORECASE)
            
            reminder_msg = message_match.group(1).strip() if message_match else "Reminder"
            
            # Check for daily
            is_recurring = 'daily' in lower_msg or 'everyday' in lower_msg or 'every day' in lower_msg
            
            # Set the reminder
            success, result = reminder_manager.add_reminder(user_id, time_str, reminder_msg, is_recurring)
            
            if success:
                recurring_text = " (Daily)" if is_recurring else ""
                response = f"✅ *Reminder set!*{recurring_text}\n\n"
                response += f"⏰ {reminder_msg}\n"
                response += f"📅 Time: {time_str}\n\n"
                response += "I'll send you a message when it's time! 🔔"
            else:
                response = f"❌ *Error:* {result}\n\n"
                response += "Try saying: 'Remind me to [message] at [time]'\n"
                response += "Examples: 'Remind me to call John at 5:30 pm'"
            
            await update.message.reply_text(response, parse_mode='Markdown')
            return
    
    elif is_task:
        # Try to parse natural language task
        import re
        
        # Extract task description
        task_match = re.search(r'(?:add task|new task|create task|task:)\s*(.+)', user_message, re.IGNORECASE)
        if task_match:
            description = task_match.group(1).strip()
            
            # Add the task
            task_id, priority = task_manager.add_task(user_id, description)
            
            response = f"✅ *Task added!*\n\n"
            response += f"📝 Task #{task_id}: {description}\n"
            response += f"🎯 AI Priority: {priority.capitalize()}\n\n"
            response += f"Use `/task done {task_id}` to mark as complete."
            
            await update.message.reply_text(response, parse_mode='Markdown')
            return
    
    # If not a reminder or task, use AI response
    # Get conversation history
    history = db.get_recent_conversations(user_id, limit=5)
    
    # Get AI response
    ai_response = ai_assistant.get_response(user_message, history)
    
    # Save conversation
    db.save_conversation(user_id, user_message, ai_response)
    
    # Send response
    await update.message.reply_text(ai_response)


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle errors"""
    print(f'Update {update} caused error {context.error}')
    
    if update and update.effective_message:
        await update.effective_message.reply_text(
            "❌ An error occurred. Please try again or use /help for assistance."
        )
