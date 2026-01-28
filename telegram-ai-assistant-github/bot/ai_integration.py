"""
AI Integration using Groq API
Handles intelligent conversation responses
"""
from groq import Groq
from utils.config import Config


class AIAssistant:
    """AI Assistant powered by Groq"""
    
    def __init__(self):
        """Initialize Groq client"""
        self.client = Groq(api_key=Config.AI_API_KEY)
        self.model = Config.AI_MODEL
        self.system_prompt = """You are a helpful personal assistant integrated into a Telegram bot. 
You help users manage their tasks, set reminders, and answer questions.

IMPORTANT INSTRUCTIONS FOR REMINDERS AND TASKS:
- If the user says anything like "remind me to...", "set a reminder...", "reminder at...", etc., respond with:
  "I'll set that reminder for you! Use this command: /remind [time] [message]"
  Then provide the exact command they should use based on what they said.

- If the user says "add task", "create task", "new task", etc., respond with:
  "I'll add that task! Use: /task add [description]"
  
For example:
- User: "Remind me to call John at 5:30 pm"
  You: "I'll set that reminder! Use: /remind 5:30 pm Call John"
  
- User: "Set a reminder for tomorrow at 9am to go to the gym"
  You: "I'll set that reminder! Use: /remind tomorrow 9am Go to the gym"

For all other questions, be concise, friendly, and helpful. Keep responses short and actionable."""
    
    def get_response(self, user_message, conversation_history=None):
        """
        Get AI response for user message
        
        Args:
            user_message: The user's message
            conversation_history: List of recent conversations for context
        
        Returns:
            AI generated response
        """
        try:
            # Build messages array
            messages = [
                {"role": "system", "content": self.system_prompt}
            ]
            
            # Add conversation history if available
            if conversation_history:
                for conv in conversation_history[-3:]:  # Only last 3 exchanges
                    messages.append({"role": "user", "content": conv['message']})
                    messages.append({"role": "assistant", "content": conv['response']})
            
            # Add current message
            messages.append({"role": "user", "content": user_message})
            
            # Get completion
            chat_completion = self.client.chat.completions.create(
                messages=messages,
                model=self.model,
                temperature=0.7,
                max_tokens=500,
            )
            
            response = chat_completion.choices[0].message.content
            return response
            
        except Exception as e:
            error_message = f"AI Error: {str(e)}"
            print(error_message)
            return "I'm having trouble processing that right now. Please try again later or use /help to see available commands."
    
    def suggest_task_action(self, task_description):
        """Suggest a priority or deadline for a task"""
        try:
            prompt = f"For the task '{task_description}', suggest a priority (low/medium/high) in one word."
            
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": "You are a task management assistant. Respond with only one word: low, medium, or high."},
                    {"role": "user", "content": prompt}
                ],
                model=self.model,
                temperature=0.5,
                max_tokens=10,
            )
            
            priority = chat_completion.choices[0].message.content.strip().lower()
            
            if priority not in ['low', 'medium', 'high']:
                priority = 'medium'
            
            return priority
            
        except Exception as e:
            print(f"Priority suggestion error: {e}")
            return 'medium'


# Global AI assistant instance
ai_assistant = AIAssistant()
