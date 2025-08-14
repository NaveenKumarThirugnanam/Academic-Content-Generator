# Main Flask routes
from flask import Blueprint, render_template, request, jsonify, send_file, flash, redirect, url_for
import os
import json
import tempfile
from database.db_manager import DatabaseManager
from preprocessing.text_preprocessor import TextPreprocessor
from ai.planning_agent import PlanningAgent
from ai.assessment_agent import AssessmentAgent
from ai.conversational_bot import ConversationalBot
from documents.document_generator import DocumentGenerator

main = Blueprint('main', __name__)

db_manager = DatabaseManager()
text_preprocessor = TextPreprocessor()
planning_agent = PlanningAgent()
assessment_agent = AssessmentAgent()
conversational_bot = ConversationalBot()

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/generate_content', methods=['POST'])
def generate_content():
    try:
        syllabus_title = request.form.get('syllabus_title', 'Untitled Syllabus')
        available_days = int(request.form.get('available_days', 5))
        syllabus_file_path = 'processed_syllabus.txt'
        if os.path.exists(syllabus_file_path):
            with open(syllabus_file_path, 'r', encoding='utf-8') as file:
                syllabus_content = file.read()
        else:
            flash('Syllabus file not found. Please ensure processed_syllabus.txt exists.', 'error')
            return redirect(url_for('main.index'))
        preprocessed_data = text_preprocessor.preprocess_syllabus(syllabus_content)
        syllabus_id = db_manager.save_syllabus(syllabus_title, syllabus_content, available_days)

        # Get personalization fields from form
        teaching_style = request.form.get('teaching_style') or None
        student_level = request.form.get('student_level') or None
        learning_objectives = request.form.get('learning_objectives') or None
        if learning_objectives:
            # Split by comma if present
            learning_objectives = [obj.strip() for obj in learning_objectives.split(',') if obj.strip()]

        lesson_plan = planning_agent.generate_weekly_timetable(
            syllabus_content,
            preprocessed_data,
            available_days,
            teaching_style=teaching_style,
            student_level=student_level,
            learning_objectives=learning_objectives
        )
        db_manager.save_lesson_plan(syllabus_id, json.dumps(lesson_plan))
        assessments = assessment_agent.generate_assessments(syllabus_content, preprocessed_data)
        for level, content in assessments.items():
            db_manager.save_assessment(syllabus_id, level, content)
        return jsonify({
            'success': True,
            'syllabus_id': syllabus_id,
            'lesson_plan': lesson_plan,
            'assessments': assessments,
            'preprocessed_data': preprocessed_data
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@main.route('/refine_content', methods=['POST'])
def refine_content():
    try:
        content = request.json.get('content')
        feedback = request.json.get('feedback')
        content_type = request.json.get('content_type', 'lesson plan')
        refined_content = conversational_bot.process_feedback(content, feedback, content_type)
        return jsonify({
            'success': True,
            'refined_content': refined_content
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@main.route('/download/<format>/<content_type>/<int:syllabus_id>')
def download_content(format, content_type, syllabus_id):
    try:
        import sqlite3
        conn = sqlite3.connect(db_manager.db_path)
        cursor = conn.cursor()
        if content_type == 'lesson_plan':
            cursor.execute('SELECT content FROM lesson_plans WHERE syllabus_id = ?', (syllabus_id,))
            result = cursor.fetchone()
            content = json.loads(result[0]) if result else {}
            title = "Lesson Plan"
            text_content = json.dumps(content, indent=2) if isinstance(content, dict) else str(content)
        elif content_type == 'assessments':
            cursor.execute('SELECT difficulty_level, content FROM assessments WHERE syllabus_id = ?', (syllabus_id,))
            results = cursor.fetchall()
            assessments = {row[0]: row[1] for row in results}
            title = "Assessments"
            text_content = '\n\n'.join([f"{level.upper()} LEVEL:\n{content}" for level, content in assessments.items()])
        conn.close()
        temp_dir = tempfile.mkdtemp()
        filename = f"{title.replace(' ', '_')}_{syllabus_id}"
        if format == 'pdf':
            file_path = os.path.join(temp_dir, f"{filename}.pdf")
            DocumentGenerator.generate_pdf(text_content, title, file_path)
        elif format == 'docx':
            file_path = os.path.join(temp_dir, f"{filename}.docx")
            DocumentGenerator.generate_docx(text_content, title, file_path)
        return send_file(file_path, as_attachment=True)
    except Exception as e:
        flash(f'Error generating download: {str(e)}', 'error')
        return redirect(url_for('main.index'))

@main.route('/chat', methods=['POST'])
def chat():
    try:
        message = request.json.get('message')
        context = request.json.get('context', '')
        response = conversational_bot.chat_response(message, context)
        return jsonify({
            'success': True,
            'response': response
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})
