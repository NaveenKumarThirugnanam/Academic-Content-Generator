# Handles assessment generation
from .llama_client import LlamaAPIClient

class AssessmentAgent:
    def __init__(self):
        self.llama_client = LlamaAPIClient()
    def generate_assessments(self, syllabus_content, preprocessed_data):
        assessments = {}
        difficulty_levels = ['easy', 'medium', 'hard']
        for level in difficulty_levels:
            prompt = f"""
            Create {level.upper()} level assessments for this AI course:
            Syllabus Topics: {', '.join(preprocessed_data['topics'][:15])}
            Modules: {', '.join(preprocessed_data['modules'])}
            Case Studies: {', '.join(preprocessed_data['case_studies'])}
            For {level.upper()} difficulty, generate:
            1. MULTIPLE CHOICE QUESTIONS (5 questions):
            - Include 4 options each (A, B, C, D)
            - Mark correct answers
            2. SHORT ANSWER QUESTIONS (3 questions):
            - 2-3 sentence expected answers
            3. LONG ANSWER/ESSAY QUESTIONS (2 questions):
            - Detailed explanation required
            - Include marking scheme
            4. PRACTICAL PROBLEMS (2 questions):
            - Algorithm/implementation based
            - Step-by-step solution approach
            5. CASE STUDY ANALYSIS (1 question):
            - Based on provided case studies
            - Real-world application focus
            Format clearly with sections and question numbers.
            """
            try:
                response = self.llama_client.make_request(prompt, max_tokens=1500)
                assessments[level] = response
            except Exception as e:
                assessments[level] = f"Error generating {level} assessment: {str(e)}"
        return assessments
