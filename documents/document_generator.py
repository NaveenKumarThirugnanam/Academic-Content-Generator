# Handles PDF and DOCX generation
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from docx import Document
import os

class DocumentGenerator:
    @staticmethod
    def generate_pdf(content, title, filename):
        doc = SimpleDocTemplate(filename, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=16,
            spaceAfter=30,
            alignment=1
        )
        story.append(Paragraph(title, title_style))
        story.append(Spacer(1, 12))
        content_lines = content.split('\n')
        for line in content_lines:
            if line.strip():
                story.append(Paragraph(line, styles['Normal']))
                story.append(Spacer(1, 6))
        doc.build(story)
    @staticmethod
    def generate_docx(content, title, filename):
        doc = Document()
        doc.add_heading(title, 0)
        content_lines = content.split('\n')
        for line in content_lines:
            if line.strip():
                doc.add_paragraph(line)
        doc.save(filename)
