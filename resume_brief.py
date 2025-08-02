import spacy
import re
from typing import List, Dict, Optional

# Load spaCy model
def load_spacy_model():
    try:
        nlp = spacy.load('en_core_web_sm')
    except OSError:
        spacy.cli.download('en_core_web_sm')
        nlp = spacy.load('en_core_web_sm')
    return nlp

nlp = load_spacy_model()

# Extract entities from resume text
def extract_entities(text: str) -> Dict[str, List[str]]:
    doc = nlp(text)
    roles = []
    skills = set()
    dates = []
    # Custom skill patterns (can be improved)
    skill_pattern = re.compile(r"\b([A-Za-z0-9\-\+\.]{2,})\b")
    for ent in doc.ents:
        if ent.label_ in ['PERSON', 'TITLE']:
            roles.append(ent.text)
        elif ent.label_ in ['ORG', 'PRODUCT']:
            skills.add(ent.text)
        elif ent.label_ in ['DATE', 'TIME']:
            dates.append(ent.text)
    # Regex-based skill extraction (simple)
    for match in skill_pattern.findall(text):
        if match.lower() not in ['and', 'with', 'for', 'the', 'in', 'on', 'at', 'to', 'of', 'a', 'an']:
            skills.add(match)
    return {
        'roles': list(set(roles)),
        'skills': list(skills),
        'dates': list(set(dates)),
    }

# Generate a brief summary from extracted entities
def generate_brief(entities: Dict[str, List[str]], target_role: Optional[str] = None) -> str:
    roles = ', '.join(entities['roles'][:2]) if entities['roles'] else 'professional'
    skills = ', '.join(entities['skills'][:5]) if entities['skills'] else 'varied skills'
    experience = ', '.join(entities['dates'][:2]) if entities['dates'] else 'several years'
    brief = f"Experienced {roles} with expertise in {skills}. Demonstrated experience over {experience}."
    if target_role:
        brief += f" Seeking opportunities as a {target_role}."
    return brief

# Rewrite summary professionally using OpenAI GPT (placeholder)
def rewrite_brief_with_gpt(brief: str, target_role: Optional[str] = None) -> str:
    # Placeholder for GPT API call
    # If OpenAI API key is available, integrate here
    # For now, just return the brief with minor formatting
    return f"Professional Summary: {brief}"

# Main function to process resume text and generate summary
def process_resume(text: str, target_role: Optional[str] = None) -> Dict[str, str]:
    entities = extract_entities(text)
    brief = generate_brief(entities, target_role)
    rewritten = rewrite_brief_with_gpt(brief, target_role)
    return {
        'entities': entities,
        'brief': brief,
        'rewritten': rewritten
    }

# File extraction utilities

def extract_text_from_pdf(file_path: str) -> str:
    try:
        import fitz  # PyMuPDF
        doc = fitz.open(file_path)
        text = "\n".join(page.get_text() for page in doc)
        return text
    except Exception as e:
        return ""

def extract_text_from_docx(file_path: str) -> str:
    try:
        from docx import Document
        doc = Document(file_path)
        text = "\n".join([para.text for para in doc.paragraphs])
        return text
    except Exception as e:
        return ""
