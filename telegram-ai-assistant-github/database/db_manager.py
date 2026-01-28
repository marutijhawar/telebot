"""
Database manager for handling all database operations
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from database.models import Base, User, Task, Reminder, Conversation
from utils.config import Config
from datetime import datetime


class DatabaseManager:
    """Manage database connections and operations"""
    
    def __init__(self):
        """Initialize database connection"""
        self.engine = create_engine(Config.DATABASE_URL, echo=False)
        self.session_factory = sessionmaker(bind=self.engine)
        self.Session = scoped_session(self.session_factory)
        
        # Create all tables
        Base.metadata.create_all(self.engine)
    
    def get_session(self):
        """Get a new database session"""
        return self.Session()
    
    # ============= User Operations =============
    
    def get_or_create_user(self, user_id, username=None):
        """Get existing user or create new one"""
        session = self.get_session()
        try:
            user = session.query(User).filter_by(user_id=user_id).first()
            if not user:
                user = User(user_id=user_id, username=username)
                session.add(user)
                session.commit()
            return user
        finally:
            session.close()
    
    # ============= Task Operations =============
    
    def add_task(self, user_id, description, priority='medium', deadline=None):
        """Add a new task for user"""
        session = self.get_session()
        try:
            task = Task(
                user_id=user_id,
                description=description,
                priority=priority,
                deadline=deadline
            )
            session.add(task)
            session.commit()
            task_id = task.task_id
            return task_id
        finally:
            session.close()
    
    def get_user_tasks(self, user_id, status='pending'):
        """Get all tasks for a user"""
        session = self.get_session()
        try:
            if status:
                tasks = session.query(Task).filter_by(
                    user_id=user_id, 
                    status=status
                ).order_by(Task.created_at.desc()).all()
            else:
                tasks = session.query(Task).filter_by(
                    user_id=user_id
                ).order_by(Task.created_at.desc()).all()
            
            # Convert to list of dicts to avoid session issues
            task_list = []
            for task in tasks:
                task_list.append({
                    'task_id': task.task_id,
                    'description': task.description,
                    'status': task.status,
                    'priority': task.priority,
                    'created_at': task.created_at
                })
            return task_list
        finally:
            session.close()
    
    def complete_task(self, user_id, task_id):
        """Mark a task as completed"""
        session = self.get_session()
        try:
            task = session.query(Task).filter_by(
                task_id=task_id, 
                user_id=user_id
            ).first()
            
            if task:
                task.status = 'completed'
                task.completed_at = datetime.utcnow()
                session.commit()
                return True
            return False
        finally:
            session.close()
    
    def delete_task(self, user_id, task_id):
        """Delete a task"""
        session = self.get_session()
        try:
            task = session.query(Task).filter_by(
                task_id=task_id, 
                user_id=user_id
            ).first()
            
            if task:
                session.delete(task)
                session.commit()
                return True
            return False
        finally:
            session.close()
    
    # ============= Reminder Operations =============
    
    def add_reminder(self, user_id, message, scheduled_time, is_recurring=False, recurrence_pattern=None):
        """Add a new reminder"""
        session = self.get_session()
        try:
            reminder = Reminder(
                user_id=user_id,
                message=message,
                scheduled_time=scheduled_time,
                is_recurring=is_recurring,
                recurrence_pattern=recurrence_pattern
            )
            session.add(reminder)
            session.commit()
            reminder_id = reminder.reminder_id
            return reminder_id
        finally:
            session.close()
    
    def get_pending_reminders(self, current_time):
        """Get all reminders that need to be sent"""
        session = self.get_session()
        try:
            reminders = session.query(Reminder).filter(
                Reminder.scheduled_time <= current_time,
                Reminder.sent == False
            ).all()
            
            # Convert to list of dicts
            reminder_list = []
            for reminder in reminders:
                reminder_list.append({
                    'reminder_id': reminder.reminder_id,
                    'user_id': reminder.user_id,
                    'message': reminder.message,
                    'is_recurring': reminder.is_recurring,
                    'recurrence_pattern': reminder.recurrence_pattern
                })
            return reminder_list
        finally:
            session.close()
    
    def mark_reminder_sent(self, reminder_id):
        """Mark a reminder as sent"""
        session = self.get_session()
        try:
            reminder = session.query(Reminder).filter_by(
                reminder_id=reminder_id
            ).first()
            
            if reminder:
                reminder.sent = True
                session.commit()
                return True
            return False
        finally:
            session.close()
    
    def get_user_reminders(self, user_id):
        """Get all reminders for a user"""
        session = self.get_session()
        try:
            reminders = session.query(Reminder).filter_by(
                user_id=user_id,
                sent=False
            ).order_by(Reminder.scheduled_time).all()
            
            reminder_list = []
            for reminder in reminders:
                reminder_list.append({
                    'reminder_id': reminder.reminder_id,
                    'message': reminder.message,
                    'scheduled_time': reminder.scheduled_time,
                    'is_recurring': reminder.is_recurring
                })
            return reminder_list
        finally:
            session.close()
    
    # ============= Conversation Operations =============
    
    def save_conversation(self, user_id, message, response):
        """Save a conversation exchange"""
        session = self.get_session()
        try:
            conversation = Conversation(
                user_id=user_id,
                message=message,
                response=response
            )
            session.add(conversation)
            session.commit()
        finally:
            session.close()
    
    def get_recent_conversations(self, user_id, limit=5):
        """Get recent conversation history"""
        session = self.get_session()
        try:
            conversations = session.query(Conversation).filter_by(
                user_id=user_id
            ).order_by(Conversation.timestamp.desc()).limit(limit).all()
            
            # Reverse to get chronological order
            conv_list = []
            for conv in reversed(conversations):
                conv_list.append({
                    'message': conv.message,
                    'response': conv.response,
                    'timestamp': conv.timestamp
                })
            return conv_list
        finally:
            session.close()


# Global database instance
db = DatabaseManager()
