from services.llm import ask_llm

def extract_concepts(text):

    prompt = f"""
Extract the important academic concepts from this lecture transcript.
Return only a comma separated list.

{text}
"""

    result = ask_llm(prompt)

    concepts = [c.strip() for c in result.split(",")]

    return concepts