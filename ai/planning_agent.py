# Handles lesson plan generation
from .llama_client import LlamaAPIClient

class PlanningAgent:
    def __init__(self):
        self.llama_client = LlamaAPIClient()

    def generate_weekly_timetable(
        self,
        syllabus_content,
        preprocessed_data,
        available_days,
        teaching_style=None,
        student_level=None,
        learning_objectives=None
    ):
        """
        Generate a personalized lesson plan.
        teaching_style: e.g., 'interactive', 'lecture', 'project-based', etc.
        student_level: e.g., 'beginner', 'intermediate', 'advanced'.
        learning_objectives: list of objectives or a string.
        """
        weeks_needed = max(1, (len(preprocessed_data['topics']) + available_days - 1) // available_days)

        # Build personalization string
        personalization = ""
        if teaching_style:
            personalization += f"\n- Teaching Style: {teaching_style}"
        if student_level:
            personalization += f"\n- Student Level: {student_level}"
        if learning_objectives:
            if isinstance(learning_objectives, list):
                personalization += f"\n- Learning Objectives: {', '.join(learning_objectives)}"
            else:
                personalization += f"\n- Learning Objectives: {learning_objectives}"

        prompt = f"""
        You are an expert educational planner. Create a detailed, personalized lesson plan based on the following:

        Syllabus Content: {syllabus_content}

        Available Information:
        - Modules: {', '.join(preprocessed_data['modules'])}
        - Topics: {', '.join(preprocessed_data['topics'][:20])}
        - Case Studies: {', '.join(preprocessed_data['case_studies'])}
        - Teacher Available Days: {available_days} days
        - Estimated Duration: {weeks_needed} weeks
        {personalization}

        Create a comprehensive lesson plan with:
        1. Weekly schedule for {weeks_needed} weeks
        2. Daily lesson objectives for each of the {available_days} available days
        3. Topic allocation per day
        4. Teaching methodologies (tailored to the teaching style and student level)
        5. Required resources (suggest videos, articles, or activities for each lesson)
        6. Assessment checkpoints

        Format the response as structured text with clear sections and subsections.
        Include practical activities, resource suggestions, and case study integrations where applicable.
        """
        try:
            response = self.llama_client.make_request(prompt)
            structured_plan = {
                "total_weeks": weeks_needed,
                "available_days": available_days,
                "modules": preprocessed_data['modules'],
                "detailed_plan": response,
                "topics_covered": preprocessed_data['topics'],
                "case_studies": preprocessed_data['case_studies'],
                "teaching_style": teaching_style,
                "student_level": student_level,
                "learning_objectives": learning_objectives
            }
            return structured_plan
        except Exception as e:
            return {"error": f"Lesson plan generation failed: {str(e)}"}
