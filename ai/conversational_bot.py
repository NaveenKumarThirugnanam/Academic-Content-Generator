# Handles chat and feedback refinement
from .llama_client import LlamaAPIClient

class ConversationalBot:
    def __init__(self):
        self.llama_client = LlamaAPIClient()
    def process_feedback(self, original_content, feedback, content_type):
        prompt = f"""
        You are an AI teaching assistant. A teacher has provided feedback on their {content_type}.
        Original {content_type}:
        {original_content[:1000]}...
        Teacher's Feedback:
        {feedback}
        Please provide specific suggestions to improve the {content_type} based on the feedback.
        Include:
        1. What changes to make
        2. Why these changes will help
        3. Specific examples or modifications
        4. Alternative approaches if applicable
        Keep your response practical and actionable.
        """
        try:
            response = self.llama_client.make_request(prompt)
            return response
        except Exception as e:
            return f"Error processing feedback: {str(e)}"
    def chat_response(self, message, context=""):
        prompt = f"""
        You are an AI teaching assistant specializing in educational content creation.
        Context: {context}
        Teacher's Question/Request: {message}
        Provide helpful, specific guidance about:
        - Lesson planning strategies
        - Assessment design
        - Teaching methodologies
        - Content organization
        - Student engagement techniques
        Be practical and actionable in your response.
        """
        try:
            response = self.llama_client.make_request(prompt, max_tokens=800)
            return response
        except Exception as e:
            return f"Error: {str(e)}"
