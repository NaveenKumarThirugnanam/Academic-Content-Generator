# Handles syllabus and text preprocessing
import re

class TextPreprocessor:
    @staticmethod
    def preprocess_syllabus(text):
        cleaned_text = re.sub(r'\s+', ' ', text.strip())
        cleaned_text = re.sub(r'[^\w\s.,!?\-()]', '', cleaned_text)
        modules = []
        topics = []
        module_pattern = r'MODULE\s+([IVX]+)\s*[–-]\s*([^*\n]+)'
        module_matches = re.findall(module_pattern, cleaned_text, re.IGNORECASE)
        for module_num, module_title in module_matches:
            modules.append(f"Module {module_num}: {module_title.strip()}")
        bullet_pattern = r'\*\s*([^*\n]+)'
        topic_matches = re.findall(bullet_pattern, cleaned_text)
        for topic in topic_matches:
            topic = topic.strip()
            if len(topic) > 5 and not topic.startswith('Case Study'):
                topics.append(topic)
        case_studies = []
        case_study_pattern = r'\*Case Study:\*\s*([^*\n]+)'
        case_study_matches = re.findall(case_study_pattern, cleaned_text)
        case_studies = [cs.strip() for cs in case_study_matches]
        return {
            'cleaned_text': cleaned_text,
            'modules': modules,
            'topics': topics,
            'case_studies': case_studies,
            'word_count': len(cleaned_text.split())
        }
