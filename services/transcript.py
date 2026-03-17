from youtube_transcript_api import YouTubeTranscriptApi

def extract_video_id(url):

    if "v=" in url:
        return url.split("v=")[1].split("&")[0]

    if "youtu.be/" in url:
        return url.split("youtu.be/")[1]

    return url


def get_transcript(url):

    video_id = extract_video_id(url)

    transcript = YouTubeTranscriptApi().fetch(video_id)

    text = " ".join([t.text for t in transcript])

    return text