from fastapi import FastAPI

from services.transcript import get_transcript
from services.concept import extract_concepts
from services.sources import get_wikipedia_source
from services.knowledge_graph import build_graph
from services.course_generator import generate_course

app = FastAPI()


@app.post("/analyze_videos")
async def analyze_videos(data: dict):

    urls = data["videos"]

    transcripts = []

    for u in urls:
        transcripts.append(get_transcript(u))

    combined_text = " ".join(transcripts)

    concepts = extract_concepts(combined_text)

    sources = []

    for c in concepts:

        src = get_wikipedia_source(c)

        if src:
            sources.append(src)

    graph = build_graph(concepts)

    course = generate_course(concepts)

    return {
        "concepts": concepts,
        "knowledge_graph": graph,
        "sources": sources,
        "generated_course": course
    }