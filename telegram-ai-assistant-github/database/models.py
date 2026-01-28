"""
Database models for the Telegram AI Assistant
Using SQLAlchemy ORM for database interactions
"""
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()


class User(Base):
    """User model to store Telegram user information"""
    __tablename__ = 'users'
    
    user_id = Column(Integer, primary_key=True)  # Telegram user ID
    username = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)
    preferences = Column(Text)  # JSON string for user preferences
    
    # Relationships
    tasks = relationship("Task", back_populates="user", cascade="all, delete-orphan")
    reminders = relationship("Reminder", back_populates="user", cascade="all, delete-orphan")
    conversations = relationship("Conversation", back_populates="user", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<User(user_id={self.user_id}, username='{self.username}')>"


class Task(Base):
    """Task model for user's tasks"""
    __tablename__ = 'tasks'
    
    task_id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.user_id'), nullable=False)
    description = Column(Text, nullable=False)
    status = Column(String(50), default='pending')  # pending, completed
    priority = Column(String(50), default='medium')  # low, medium, high
    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)
    deadline = Column(DateTime, nullable=True)
    
    # Relationship
    user = relationship("User", back_populates="tasks")
    
    def __repr__(self):
        return f"<Task(task_id={self.task_id}, description='{self.description[:30]}...', status='{self.status}')>"


class Reminder(Base):
    """Reminder model for scheduled reminders"""
    __tablename__ = 'reminders'
    
    reminder_id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.user_id'), nullable=False)
    message = Column(Text, nullable=False)
    scheduled_time = Column(DateTime, nullable=False)
    is_recurring = Column(Boolean, default=False)
    recurrence_pattern = Column(String(50), nullable=True)  # daily, weekly, etc.
    created_at = Column(DateTime, default=datetime.utcnow)
    sent = Column(Boolean, default=False)
    
    # Relationship
    user = relationship("User", back_populates="reminders")
    
    def __repr__(self):
        return f"<Reminder(reminder_id={self.reminder_id}, message='{self.message[:30]}...', scheduled_time='{self.scheduled_time}')>"


class Conversation(Base):
    """Conversation history for AI interactions"""
    __tablename__ = 'conversations'
    
    conversation_id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.user_id'), nullable=False)
    message = Column(Text, nullable=False)
    response = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    user = relationship("User", back_populates="conversations")
    
    def __repr__(self):
        return f"<Conversation(conversation_id={self.conversation_id}, timestamp='{self.timestamp}')>"
