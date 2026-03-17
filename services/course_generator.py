from services.llm import ask_llm

def generate_course(concepts):

    topic_text = ", ".join(concepts)

    prompt = f"""
Create a university course syllabus from these topics.

Topics:
{topic_text}

Return modules and topics.
"""

    result = ask_llm(prompt)

    return result