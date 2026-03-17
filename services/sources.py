import requests

def get_wikipedia_source(concept):

    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{concept}"

    r = requests.get(url)

    if r.status_code != 200:
        return None

    data = r.json()

    return {
        "title": data.get("title"),
        "description": data.get("extract"),
        "link": f"https://en.wikipedia.org/wiki/{concept}"
    }