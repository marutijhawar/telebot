"""
Reminder scheduling and management
"""
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.date import DateTrigger
from apscheduler.triggers.cron import CronTrigger
import dateparser
import pytz
from datetime import datetime, timedelta
from database.db_manager import db
from utils.config import Config
from utils.helpers import format_datetime


class ReminderManager:
    """Manage reminders and scheduling"""
    
    def __init__(self, bot=None):
        """Initialize scheduler"""
        self.scheduler = BackgroundScheduler(timezone=Config.TIMEZONE)
        self.bot = bot
        self.application = None
        self.tz = pytz.timezone(Config.TIMEZONE)
    
    def start(self):
        """Start the scheduler"""
        self.scheduler.start()
        print("✅ Reminder scheduler started")
    
    def stop(self):
        """Stop the scheduler"""
        self.scheduler.shutdown()
    
    def set_bot(self, bot):
        """Set the bot instance for sending messages"""
        self.bot = bot
    
    def set_application(self, application):
        """Set the application instance for accessing the event loop"""
        self.application = application
    
    def parse_time(self, time_str):
        """
        Parse natural language time string
        Examples: '5pm', 'tomorrow 9am', 'in 2 hours', '18:30'
        """
        # Use dateparser to handle natural language
        parsed_time = dateparser.parse(
            time_str,
            settings={
                'TIMEZONE': Config.TIMEZONE,
                'RETURN_AS_TIMEZONE_AWARE': True,
                'PREFER_DATES_FROM': 'future'
            }
        )
        
        return parsed_time
    
    def add_reminder(self, user_id, time_str, message, is_recurring=False):
        """
        Add a new reminder
        
        Args:
            user_id: Telegram user ID
            time_str: Time string (e.g., '5pm', 'tomorrow 9am')
            message: Reminder message
            is_recurring: Whether it's a daily recurring reminder
        
        Returns:
            (success, reminder_id or error_message)
        """
        # Parse the time
        scheduled_time = self.parse_time(time_str)
        
        if not scheduled_time:
            return False, "Could not understand the time. Try formats like '5pm', 'tomorrow 9am', or '18:30'"
        
        # Check if time is in the past
        now = datetime.now(self.tz)
        if scheduled_time < now and not is_recurring:
            return False, "Cannot set reminder in the past. Please specify a future time."
        
        # If time is in the past for recurring, move to next occurrence
        if scheduled_time < now and is_recurring:
            scheduled_time = scheduled_time + timedelta(days=1)
        
        # Save to database
        recurrence_pattern = 'daily' if is_recurring else None
        reminder_id = db.add_reminder(
            user_id=user_id,
            message=message,
            scheduled_time=scheduled_time,
            is_recurring=is_recurring,
            recurrence_pattern=recurrence_pattern
        )
        
        # Schedule the reminder
        if is_recurring:
            # For daily reminders, use cron trigger
            trigger = CronTrigger(
                hour=scheduled_time.hour,
                minute=scheduled_time.minute,
                timezone=self.tz
            )
        else:
            # For one-time reminders, use date trigger
            trigger = DateTrigger(run_date=scheduled_time, timezone=self.tz)
        
        self.scheduler.add_job(
            func=self.send_reminder,
            trigger=trigger,
            args=[user_id, reminder_id, message, is_recurring],
            id=f'reminder_{reminder_id}',
            replace_existing=True
        )
        
        return True, reminder_id
    
    def send_reminder(self, user_id, reminder_id, message, is_recurring):
        """Send reminder to user"""
        import asyncio
        import concurrent.futures
        
        async def _send_message():
            try:
                reminder_text = f"⏰ *Reminder:*\n\n{message}"
                
                if self.bot:
                    await self.bot.send_message(
                        chat_id=user_id,
                        text=reminder_text,
                        parse_mode='Markdown'
                    )
                
                # Mark as sent in database (for non-recurring)
                if not is_recurring:
                    db.mark_reminder_sent(reminder_id)
                
                print(f"✅ Reminder sent to user {user_id}: {message}")
                    
            except Exception as e:
                print(f"Error sending reminder: {e}")
        
        # Use the application's update queue to send the message
        try:
            if self.application and self.application.bot:
                # Create a coroutine and run it in the application's event loop
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                try:
                    loop.run_until_complete(_send_message())
                finally:
                    loop.close()
        except Exception as e:
            print(f"Error in send_reminder: {e}")
    
    def get_user_reminders(self, user_id):
        """Get all upcoming reminders for a user"""
        reminders = db.get_user_reminders(user_id)
        return reminders
    
    def format_reminders(self, reminders):
        """Format reminders for display"""
        if not reminders:
            return "⏰ No upcoming reminders."
        
        message = "⏰ *Your Reminders:*\n\n"
        
        for reminder in reminders:
            recurring_text = " (Daily)" if reminder['is_recurring'] else ""
            message += f"🔔 *Reminder #{reminder['reminder_id']}*{recurring_text}\n"
            message += f"   {reminder['message']}\n"
            message += f"   _Scheduled: {format_datetime(reminder['scheduled_time'])}_\n\n"
        
        return message


# Global reminder manager instance
reminder_manager = ReminderManager()
