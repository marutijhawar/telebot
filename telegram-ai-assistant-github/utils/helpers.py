"""
Helper utility functions for the bot
"""
from datetime import datetime
import pytz
from utils.config import Config


def get_current_time():
    """Get current time in configured timezone"""
    tz = pytz.timezone(Config.TIMEZONE)
    return datetime.now(tz)


def format_datetime(dt):
    """Format datetime for display"""
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def sanitize_input(text):
    """Sanitize user input to prevent injection"""
    if not text:
        return ""
    # Remove any potentially harmful characters
    return text.strip()


def parse_task_command(text):
    """
    Parse task command from user input
    Examples:
        /task add Buy groceries -> ('add', 'Buy groceries')
        /task list -> ('list', None)
        /task done 3 -> ('done', '3')
    """
    parts = text.split(maxsplit=2)
    
    if len(parts) < 2:
        return None, None
    
    action = parts[1].lower()
    
    if len(parts) == 3:
        content = parts[2]
    else:
        content = None
    
    return action, content


def parse_reminder_command(text):
    """
    Parse reminder command from user input
    Examples:
        /remind 5pm Call mom -> ('5pm', 'Call mom', False)
        /remind 9am Take medicine daily -> ('9am', 'Take medicine', True)
    """
    parts = text.split(maxsplit=2)
    
    if len(parts) < 3:
        return None, None, False
    
    time_str = parts[1]
    message = parts[2]
    
    # Check if it's a recurring reminder
    is_recurring = False
    recurring_keywords = ['daily', 'everyday', 'every day']
    
    for keyword in recurring_keywords:
        if keyword in message.lower():
            is_recurring = True
            message = message.lower().replace(keyword, '').strip()
            break
    
    return time_str, message, is_recurring
