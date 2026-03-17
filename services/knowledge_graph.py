from services.llm import ask_llm

def build_graph(concepts):

    concept_text = ", ".join(concepts)

    prompt = f"""
Find relationships between these concepts.

Return pairs in this format:
ConceptA -> ConceptB

Concepts:
{concept_text}
"""

    result = ask_llm(prompt)

    lines = result.split("\n")

    edges = []

    for l in lines:
        if "->" in l:
            a,b = l.split("->")
            edges.append({
                "source":a.strip(),
                "target":b.strip()
            })

    return edges