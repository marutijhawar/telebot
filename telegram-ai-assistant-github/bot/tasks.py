"""
Task management functionality
"""
from database.db_manager import db
from bot.ai_integration import ai_assistant
from utils.helpers import format_datetime


class TaskManager:
    """Manage user tasks"""
    
    def add_task(self, user_id, description):
        """Add a new task with AI-suggested priority"""
        # Get AI suggestion for priority
        priority = ai_assistant.suggest_task_action(description)
        
        # Add task to database
        task_id = db.add_task(user_id, description, priority=priority)
        
        return task_id, priority
    
    def get_tasks(self, user_id, status='pending'):
        """Get user's tasks"""
        tasks = db.get_user_tasks(user_id, status=status)
        return tasks
    
    def complete_task(self, user_id, task_id):
        """Mark task as complete"""
        try:
            task_id_int = int(task_id)
            success = db.complete_task(user_id, task_id_int)
            return success
        except ValueError:
            return False
    
    def get_task_summary(self, user_id):
        """Get a summary of user's tasks"""
        pending_tasks = db.get_user_tasks(user_id, status='pending')
        completed_tasks = db.get_user_tasks(user_id, status='completed')
        
        summary = {
            'pending_count': len(pending_tasks),
            'completed_count': len(completed_tasks),
            'pending_tasks': pending_tasks[:5]  # Show top 5
        }
        
        return summary
    
    def format_task_list(self, tasks):
        """Format tasks for display"""
        if not tasks:
            return "📝 No tasks found."
        
        message = "📝 *Your Tasks:*\n\n"
        
        for task in tasks:
            priority_emoji = {
                'high': '🔴',
                'medium': '🟡',
                'low': '🟢'
            }
            emoji = priority_emoji.get(task['priority'], '⚪')
            
            message += f"{emoji} *Task #{task['task_id']}*\n"
            message += f"   {task['description']}\n"
            message += f"   _Priority: {task['priority'].capitalize()}_\n"
            message += f"   _Created: {format_datetime(task['created_at'])}_\n\n"
        
        return message
    
    def format_task_summary(self, summary):
        """Format task summary for display"""
        message = "📊 *Task Summary*\n\n"
        message += f"✅ Completed: {summary['completed_count']}\n"
        message += f"⏳ Pending: {summary['pending_count']}\n\n"
        
        if summary['pending_tasks']:
            message += "*Top Pending Tasks:*\n"
            for task in summary['pending_tasks']:
                message += f"• Task #{task['task_id']}: {task['description']}\n"
        
        return message


# Global task manager instance
task_manager = TaskManager()
